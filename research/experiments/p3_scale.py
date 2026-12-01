"""T3.2: scale series for cloud isotropy (research/p3/observables.md).

    python research/experiments/p3_scale.py [--sizes 15 31 63]

Writes research/evidence/p3-scale/. Each seed evolves under the law and under
free transport from the same ball preparation; rank-4 anisotropy A4 is
measured at t = 0, T//2 and T with T = L//2 - R - 1.
"""
from __future__ import annotations

import argparse
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as c  # noqa: E402
from harness import Evidence  # noqa: E402

SEEDS = 8
DENSITY = 0.5


def displacement(L):
    co = c.coords(L)
    d = co - (L // 2)
    return d  # centre is L//2 and no slot travels past L//2 - 1, so no wrap


def moments(q, d):
    q = np.asarray(q, dtype=np.int64)
    r2 = (d * d).sum(axis=0)
    w = q.astype(object)
    s4 = int((w * (d[0] ** 4 + d[1] ** 4 + d[2] ** 4)).sum())
    r4 = int((w * r2 * r2).sum())
    r2s = int((w * r2).sum())
    total = int(q.sum())
    a4 = Fraction(s4, r4) - Fraction(3, 5) if r4 else Fraction(0)
    return {'A4': float(a4), 'A4_exact': f'{a4.numerator}/{a4.denominator}',
            'Rg': (r2s / total) ** 0.5 if total else 0.0, 'total': total}


def run_seed(L, seed, ev):
    R = L // 8
    T = L // 2 - R - 1
    d = displacement(L)
    ball = (d * d).sum(axis=0) <= R * R
    rng = np.random.default_rng(seed)
    bits = np.zeros((48, L**3), dtype=np.int64)
    bits[:, ball] = (rng.random((48, int(ball.sum()))) < DENSITY).astype(np.int64)
    eng = c.engine()
    t0 = time.time()
    state = c.prepare(bits, L)
    prep_s = time.time() - t0
    control = bits.copy()
    total = int(bits.sum())
    marks = sorted({0, T // 2, T})
    step_times, max_bits = [], 2
    for t in range(T + 1):
        if t in marks:
            law, free = moments(c.node_load(c.occupation(state)), d), moments(c.node_load(control), d)
            if law['total'] != total or free['total'] != total:
                raise AssertionError('total occupation not conserved')
            inside_law = int(c.node_load(c.occupation(state))[ball].sum())
            ev.row('series.csv', {'L': L, 'R': R, 'T': T, 'seed': seed, 't': t,
                                  'A4_law': round(law['A4'], 8), 'A4_free': round(free['A4'], 8),
                                  'A4_law_exact': law['A4_exact'], 'A4_free_exact': free['A4_exact'],
                                  'Rg_law': round(law['Rg'], 6), 'Rg_free': round(free['Rg'], 6),
                                  'fraction_inside_ball_law': round(inside_law / total, 6),
                                  'total_occupation': total})
        if t < T:
            t1 = time.time()
            state = eng.step(state)
            step_times.append(time.time() - t1)
            control = c.free_step(control, L)
            max_bits = max(max_bits, int(max(abs(int(v)) for v in (state.a.max(), state.a.min(),
                                                                state.b.max(), state.b.min()))).bit_length())
    return {'prepare_s': prep_s, 'mean_step_s': float(np.mean(step_times)), 'max_ab_bits': max_bits,
            'T': T, 'R': R}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--sizes', type=int, nargs='+', default=[15, 31, 63])
    args = ap.parse_args()
    ev = Evidence('p3-scale', task='T3.2', command='python research/experiments/p3_scale.py',
                  seeds={'seed_rule': '3_000_000 + 1000*L + i, i=0..7', 'density': DENSITY,
                         'ball_radius': 'L//8', 'final_time': 'L//2 - R - 1', 'sizes': args.sizes})
    costs = {}
    start = time.time()
    for L in args.sizes:
        costs[L] = []
        for i in range(SEEDS):
            costs[L].append(run_seed(L, 3_000_000 + 1000 * L + i, ev))
            print(L, i, round(time.time() - start, 1), flush=True)
    import csv
    rows = list(csv.DictReader(open(ev.dir / 'series.csv')))
    per_L = {}
    for L in args.sizes:
        T = costs[L][0]['T']
        final = [r for r in rows if int(r['L']) == L and int(r['t']) == T]
        start_rows = [r for r in rows if int(r['L']) == L and int(r['t']) == 0]
        law = np.array([abs(float(r['A4_law'])) for r in final])
        free = np.array([abs(float(r['A4_free'])) for r in final])
        a0 = np.array([float(r['A4_law']) for r in start_rows])
        per_L[L] = {'T': T, 'R': costs[L][0]['R'], 'seeds': len(final),
                    'A4_initial_mean': float(a0.mean()),
                    'abs_A4_law_final_mean': float(law.mean()), 'abs_A4_law_final_se': float(law.std(ddof=1) / len(law) ** 0.5),
                    'abs_A4_free_final_mean': float(free.mean()), 'abs_A4_free_final_se': float(free.std(ddof=1) / len(free) ** 0.5),
                    'A4_law_final_signed_mean': float(np.mean([float(r['A4_law']) for r in final])),
                    'A4_free_final_signed_mean': float(np.mean([float(r['A4_free']) for r in final])),
                    'Rg_law_final_mean': float(np.mean([float(r['Rg_law']) for r in final])),
                    'Rg_free_final_mean': float(np.mean([float(r['Rg_free']) for r in final]))}
    f32 = all(per_L[L]['abs_A4_law_final_mean'] < per_L[L]['abs_A4_free_final_mean'] for L in args.sizes)
    seq = [per_L[L]['abs_A4_law_final_mean'] for L in args.sizes]
    f33 = all(a > b for a, b in zip(seq, seq[1:]))
    summary = {'per_L': per_L,
               'F3_2_law_more_isotropic_than_free_at_every_L': f32,
               'F3_3_abs_A4_law_decreases_with_L': f33,
               'max_ab_bits_observed': max(x['max_ab_bits'] for v in costs.values() for x in v)}
    # Wall time is machine dependent: runtime.json is manifested but excluded from the digest.
    ev.write_json('runtime.json', {str(L): {'mean_prepare_s': float(np.mean([x['prepare_s'] for x in v])),
                                            'mean_step_s': float(np.mean([x['mean_step_s'] for x in v]))}
                                   for L, v in costs.items()})
    manifest = ev.finalize(summary)
    import json
    print(json.dumps(summary, indent=2))
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
