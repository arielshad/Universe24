"""Loop 4: P3c protocol for the best coupled candidate versus the current law.

    python research/experiments/p6_candidate_long.py

Protocol: research/loop4/preregistration.md. Writes research/evidence/p6-candidate-long/.
"""
from __future__ import annotations

import sys
from math import sqrt
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidates as C  # noqa: E402
from harness import Evidence  # noqa: E402
from p3b_response import moments, t_quantile_975  # noqa: E402
from universe24.core import Engine  # noqa: E402

L, R, PBG, MARKS, SEEDS = 64, 3, 0.5, (7, 14, 21, 28), 16
CAND = (10, 13)


def seed_run(i):
    co = np.indices((L, L, L)).reshape(3, -1) - L // 2
    ball = (co * co).sum(axis=0) <= R * R
    rng = np.random.default_rng(9_000_000 + i)
    A = (rng.random((48, L**3)) < PBG).astype(np.int64)
    B = A.copy()
    B[:, ball] = 1
    out = []
    for name, (h, o) in (('candidate', CAND), ('current', C.CURRENT)):
        za, zb = A, B
        for t in range(1, max(MARKS) + 1):
            za, zb = C.candidate_sector_map(za, L, h, o), C.candidate_sector_map(zb, L, h, o)
            if t in MARKS:
                a4, rg = moments(zb.sum(axis=0) - za.sum(axis=0), co)
                out.append({'law': name, 'seed_index': i, 't': t, 'A4': a4, 'Rg': rg})
    return out


def engine_check():
    h, o = CAND
    eng = Engine(C.candidate_tensor(h, o))
    rng = np.random.default_rng(9_000_000)
    z = (rng.random((48, L**3)) < PBG).astype(np.int64)
    s = C.candidate_prepare(z, L, h, o)
    for _ in range(max(MARKS)):
        s, z = eng.step(s), C.candidate_sector_map(z, L, h, o)
        if not np.array_equal(np.asarray(s.b, dtype=np.int64) - 1, z):
            return False
    return True


def main():
    ev = Evidence('p6-candidate-long', task='Loop 4', command='python research/experiments/p6_candidate_long.py',
                  seeds={'seed_rule': '9_000_000 + i, i=0..15 (same as P3c)', 'candidate': CAND})
    ok = engine_check()
    rows = []
    with Pool(2) as pool:
        for res in pool.imap(seed_run, range(SEEDS)):
            for r in res:
                ev.row('series.csv', r)
                rows.append(r)
    tq = t_quantile_975(SEEDS - 1)

    def at(law, t):
        return np.array([r['A4'] for r in sorted(rows, key=lambda r: r['seed_index']) if r['law'] == law and r['t'] == t])
    d = np.abs(at('candidate', 28)) - np.abs(at('candidate', 7))
    m, se = float(d.mean()), float(d.std(ddof=1)) / sqrt(SEEDS)
    per_t = {}
    for t in MARKS:
        x = np.abs(at('candidate', t)) - np.abs(at('current', t))
        xm, xse = float(x.mean()), float(x.std(ddof=1)) / sqrt(SEEDS)
        per_t[t] = {'A4_candidate': float(at('candidate', t).mean()), 'A4_current': float(at('current', t).mean()),
                    'paired_abs_diff': xm, 'ci95': [xm - tq * xse, xm + tq * xse]}
    summary = {'candidate_oracle_matches_engine_L64': ok, 'primary': m, 'primary_ci95': [m - tq * se, m + tq * se],
               'effect_persists': m + tq * se <= 0, 'per_t': per_t}
    manifest = ev.finalize(summary)
    import json
    print(json.dumps(summary, indent=1))
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
