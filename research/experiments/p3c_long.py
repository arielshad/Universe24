"""Loop 3 / P3c: long-time isotropy of the response under the current law.

    python research/experiments/p3c_long.py

Protocol: research/loop3/preregistration.md. Writes research/evidence/p3c-long/.
Evolution uses the candidate sector-map oracle at the current (h, o), which is
checked against the Engine for all 28 updates of the first seed.
"""
from __future__ import annotations

import sys
from math import sqrt
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidates as C  # noqa: E402
import common  # noqa: E402
from harness import Evidence  # noqa: E402
from p3b_response import moments, t_quantile_975  # noqa: E402

L, R, PBG, MARKS, SEEDS = 64, 3, 0.5, (7, 14, 21, 28), 16
H, O = C.CURRENT


def seed_run(i):
    co = np.indices((L, L, L)).reshape(3, -1) - L // 2
    ball = (co * co).sum(axis=0) <= R * R
    rng = np.random.default_rng(9_000_000 + i)
    A = (rng.random((48, L**3)) < PBG).astype(np.int64)
    B = A.copy()
    B[:, ball] = 1
    za, zb, fa, fb = A, B, A.copy(), B.copy()
    out = []
    for t in range(1, max(MARKS) + 1):
        za, zb = C.candidate_sector_map(za, L, H, O), C.candidate_sector_map(zb, L, H, O)
        fa, fb = C.candidate_free_step(fa, L, H, O), C.candidate_free_step(fb, L, H, O)
        if int(za.sum()) != int(A.sum()) or int(zb.sum()) != int(B.sum()):
            raise AssertionError('not conserved')
        if t in MARKS:
            law = moments(zb.sum(axis=0) - za.sum(axis=0), co)
            free = moments(fb.sum(axis=0) - fa.sum(axis=0), co)
            out.append({'seed_index': i, 't': t, 'A4_law': law[0], 'A4_free': free[0],
                        'Rg_law': law[1], 'Rg_free': free[1]})
    return out


def engine_check():
    rng = np.random.default_rng(9_000_000)
    bits = (rng.random((48, L**3)) < PBG).astype(np.int64)
    eng = common.engine()
    s = common.prepare(bits, L)
    z = bits
    for _ in range(max(MARKS)):
        s = eng.step(s)
        z = C.candidate_sector_map(z, L, H, O)
        if not np.array_equal(common.occupation(s), z):
            return False
    return True


def main():
    ev = Evidence('p3c-long', task='Loop 3 P3c', command='python research/experiments/p3c_long.py',
                  seeds={'seed_rule': '9_000_000 + i, i=0..15', 'L': L, 'R': R, 'p_bg': PBG, 'marks': MARKS})
    ok = engine_check()
    rows = []
    with Pool(4) as pool:
        for res in pool.imap(seed_run, range(SEEDS)):
            for r in res:
                ev.row('series.csv', r)
                rows.append(r)
    tq = t_quantile_975(SEEDS - 1)

    def at(t, key):
        return np.array([r[key] for r in sorted(rows, key=lambda r: r['seed_index']) if r['t'] == t])
    diff = np.abs(at(28, 'A4_law')) - np.abs(at(7, 'A4_law'))
    m, se = float(diff.mean()), float(diff.std(ddof=1)) / sqrt(SEEDS)
    per_t = {}
    for t in MARKS:
        d = np.abs(at(t, 'A4_law')) - np.abs(at(t, 'A4_free'))
        dm, dse = float(d.mean()), float(d.std(ddof=1)) / sqrt(SEEDS)
        per_t[t] = {'A4_law': float(at(t, 'A4_law').mean()), 'A4_free': float(at(t, 'A4_free').mean()),
                    'delta': dm, 'delta_ci95': [dm - tq * dse, dm + tq * dse],
                    'Rg_ratio': float((at(t, 'Rg_law') / at(t, 'Rg_free')).mean())}
    summary = {'oracle_matches_engine_28_updates_L64': ok,
               'primary_abs_A4_law_28_minus_7': m, 'primary_ci95': [m - tq * se, m + tq * se],
               'anisotropy_keeps_falling': m + tq * se < 0, 'per_t': per_t,
               'prediction_A4_law_28_below_minus_0_1': per_t[28]['A4_law'] < -0.1}
    manifest = ev.finalize(summary)
    import json
    print(json.dumps(summary, indent=1))
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
