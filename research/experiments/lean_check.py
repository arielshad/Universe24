"""Check the Lean formalisation and record evidence (T2.5).

    python research/experiments/lean_check.py

Needs a Lean toolchain (elan, version in research/lean/lean-toolchain). Regenerates the Lean files with
lean_export.py and requires them unchanged (the committed files are the generator's output), runs
`lake build`, prints the axioms of every theorem (each must depend on no axioms: no sorry, no
native_decide), and checks that a planted false theorem is rejected (negative control).
Writes research/evidence/lean-build/.
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from harness import Evidence  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
LEAN = ROOT / 'research' / 'lean'


def run(cmd, cwd, env):
    p = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def main():
    env = dict(os.environ)
    env['PATH'] = str(Path.home() / '.elan' / 'bin') + os.pathsep + env['PATH']
    if not shutil.which('lake', path=env['PATH']):
        raise SystemExit('no Lean toolchain: install elan (see research/lean/README.md)')
    sources = sorted(p for p in LEAN.rglob('*.lean') if '.lake' not in p.parts and p.name != 'lakefile.lean')
    before = {str(p.relative_to(LEAN)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}
    subprocess.run([sys.executable, str(ROOT / 'research' / 'experiments' / 'lean_export.py')], check=True,
                   capture_output=True)
    after = {str(p.relative_to(LEAN)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}
    if before != after:
        raise SystemExit('committed Lean files differ from lean_export.py output; regenerate and commit first')
    ev = Evidence('lean-build', task='Lean formalisation check (T2.5)', command='python research/experiments/lean_check.py',
                  seeds={'randomness': 'none (kernel-checked decide)'})
    code, version = run(['lean', '--version'], LEAN, env)
    code, out = run(['lake', 'build'], LEAN, env)
    build_ok = code == 0
    theorems = []
    for p in sources:
        theorems += re.findall(r'^theorem (\S+)', p.read_text(), flags=re.M)
    with tempfile.TemporaryDirectory() as tmp:
        chk = Path(tmp) / 'Check.lean'
        chk.write_text('import Universe24\nopen Universe24\n' + ''.join(f'#print axioms {t}\n' for t in theorems))
        _, axioms = run(['lake', 'env', 'lean', str(chk)], LEAN, env)
        planted = Path(tmp) / 'Planted.lean'
        planted.write_text('import Universe24\nopen Universe24\n'
                           'theorem planted_false : ∀ g : Fin 48, inT g.val = true := by decide\n')
        pcode, pout = run(['lake', 'env', 'lean', str(planted)], LEAN, env)
    clean = [t for t in theorems if f"'Universe24.{t}' does not depend on any axioms" in axioms]
    for t in theorems:
        ev.row('theorems.csv', {'theorem': t, 'no_axioms': t in clean})
    summary = {'lean_version': version.strip(), 'build_ok': build_ok, 'theorems': len(theorems),
               'theorems_without_axioms': len(clean), 'planted_false_rejected': pcode != 0 and 'is false' in pout,
               'source_sha256': after}
    summary['all_ok'] = build_ok and len(clean) == len(theorems) and summary['planted_false_rejected']
    print(summary, 'digest', ev.finalize(summary)['results_digest'])
    if not summary['all_ok']:
        raise SystemExit('Lean check failed')


if __name__ == '__main__':
    main()
