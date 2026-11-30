"""Evidence harness for Universe24 research runs (zero-trust method, T0.5).

Every experiment writes one directory under ``research/evidence/<run>/``:

  command.txt   exact command that regenerates the directory
  env.json      platform, library versions, git revision, law ID, tensor SHA256
  seed.json     every RNG seed and preparation protocol used
  *.csv         one row per case, written as the run proceeds (small files only)
  summary.json  machine-readable results that claims in 03-results.md cite
  manifest.json SHA256 of every other file plus ``results_digest``

``results_digest`` hashes every file except env.json, runtime.json (wall time)
and manifest.json. The
Engine is exact integer arithmetic, so a rerun on any platform must reproduce
the same digest bit for bit. A mismatch is a reproducibility failure, not noise.

Large outputs (full traces, boards) go to the ignored ``runs/`` directory, as
required by AGENTS.md rule 10. The harness only measures; nothing here feeds
the Engine.
"""
from __future__ import annotations

import csv
import hashlib
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))  # always measure the checked-out source, not an installed copy
EVIDENCE = ROOT / 'research' / 'evidence'
EXCLUDED_FROM_DIGEST = {'env.json', 'manifest.json', 'runtime.json'}  # machine-dependent
MAX_COMMITTED_BYTES = 1_000_000


def _git(*args):
    try:
        return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True,
                              check=True).stdout.strip()
    except Exception:  # pragma: no cover - git missing is recorded, not fatal
        return 'unavailable'


def law_fingerprint():
    from universe24.model import MODEL_ID, coupling_tensor
    tensor = coupling_tensor()
    return {'model_id': MODEL_ID, 'tensor_sha256': tensor.fingerprint,
            'monomials': len(tensor.monomials), 'channels': tensor.G}


def code_hashes():
    """SHA256 of every script that can affect results (S1.4 provenance).

    Recorded in env.json, which is outside the results digest: the digest
    binds the data, env.json binds the data to the code that produced it.
    """
    files = sorted((ROOT / 'research' / 'experiments').glob('*.py'))
    files.append(ROOT / 'universe24' / 'tests' / 'test_model_contract.py')  # the free-transport control
    files.append(ROOT / 'universe24' / 'model.py')
    return {str(f.relative_to(ROOT)): sha256(f) for f in files}


def results_digest(hashes: dict) -> str:
    digest = hashlib.sha256()
    for name in sorted(hashes):
        if name not in EXCLUDED_FROM_DIGEST:
            digest.update(f'{name}\0{hashes[name]}\n'.encode())
    return digest.hexdigest()


def _plain(value):
    if isinstance(value, dict):
        return {str(k): _plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(v) for v in value]
    if isinstance(value, np.integer):
        return int(value)
    if isinstance(value, np.floating):
        return float(value)
    if isinstance(value, np.bool_):
        return bool(value)
    if isinstance(value, np.ndarray):
        return _plain(value.tolist())
    return value


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


class Evidence:
    """One self-contained evidence directory with a SHA256 manifest."""

    def __init__(self, run: str, *, task: str, seeds: dict, command: str, out: Path | None = None):
        self.dir = Path(out) if out else EVIDENCE / run
        self.dir.mkdir(parents=True, exist_ok=True)
        for stale in self.dir.iterdir():
            if stale.is_file():
                stale.unlink()
        self.task = task
        self._csv = {}
        (self.dir / 'command.txt').write_text(command.strip() + '\n')
        self.write_json('seed.json', seeds)
        import sympy
        import universe24
        env = {
            'timestamp_utc': datetime.now(timezone.utc).isoformat(timespec='seconds'),
            'python': sys.version.split()[0],
            'numpy': np.__version__,
            'sympy': sympy.__version__,
            'platform': platform.platform(),
            'machine': platform.machine(),
            'processor': platform.processor() or 'not reported',
            'universe24_package': getattr(universe24, '__version__', 'see pyproject.toml'),
            'universe24_source': str(Path(universe24.__file__).resolve().parent.relative_to(ROOT)),
            'git_head': _git('rev-parse', 'HEAD'),
            'git_dirty': bool(_git('status', '--porcelain', '--', 'universe24', 'research/experiments')),
            'code_sha256': code_hashes(),
            'task': task,
            **law_fingerprint(),
        }
        self.write_json('env.json', env)

    def write_json(self, name: str, data) -> Path:
        path = self.dir / name
        path.write_text(json.dumps(_plain(data), indent=2, sort_keys=True) + '\n')
        return path

    def row(self, name: str, row: dict):
        """Append one CSV row immediately (no buffering of results)."""
        path = self.dir / name
        if name not in self._csv:
            handle = open(path, 'w', newline='')
            writer = csv.DictWriter(handle, fieldnames=list(row), lineterminator='\n')
            writer.writeheader()
            self._csv[name] = (handle, writer)
        handle, writer = self._csv[name]
        writer.writerow(_plain(row))
        handle.flush()

    def finalize(self, summary: dict) -> dict:
        for handle, _ in self._csv.values():
            handle.close()
        self.write_json('summary.json', summary)
        files = sorted(p for p in self.dir.iterdir() if p.is_file() and p.name != 'manifest.json')
        oversized = [p.name for p in files if p.stat().st_size > MAX_COMMITTED_BYTES]
        if oversized:
            raise RuntimeError(f'evidence files exceed {MAX_COMMITTED_BYTES} bytes; move to runs/: {oversized}')
        hashes = {p.name: sha256(p) for p in files}
        manifest = {'files': hashes, 'results_digest': results_digest(hashes),
                    'digest_excludes': sorted(EXCLUDED_FROM_DIGEST), 'task': self.task}
        self.write_json('manifest.json', manifest)
        return manifest


def verify(directory: Path) -> dict:
    """Recompute every hash in a manifest; used by the verifier role."""
    directory = Path(directory)
    manifest = json.loads((directory / 'manifest.json').read_text())
    problems = [name for name, value in manifest['files'].items()
                if not (directory / name).exists() or sha256(directory / name) != value]
    present = {p.name for p in directory.iterdir() if p.is_file() and p.name != 'manifest.json'}
    unlisted = sorted(present - set(manifest['files']))
    digest_ok = results_digest(manifest['files']) == manifest['results_digest']
    return {'directory': str(directory.relative_to(ROOT)) if directory.is_relative_to(ROOT) else str(directory),
            'files': len(manifest['files']), 'mismatches': problems, 'unlisted_files': unlisted,
            'digest_recomputed_matches': digest_ok,
            'results_digest': manifest['results_digest'], 'passed': not problems and not unlisted and digest_ok}


if __name__ == '__main__':
    targets = [Path(p) for p in sys.argv[1:]] or sorted(d for d in EVIDENCE.iterdir() if d.is_dir())
    reports = [verify(t) for t in targets]
    print(json.dumps(reports, indent=2))
    sys.exit(0 if all(r['passed'] for r in reports) else 1)
