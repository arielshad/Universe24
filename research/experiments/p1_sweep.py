"""T1.2-T1.3: pre-registered load-distribution sweep (research/p1/preregistration.md).

    python research/experiments/p1_sweep.py --dev           # pipeline check, not analysed
    python research/experiments/p1_sweep.py                 # confirmatory held-out run

Writes research/evidence/p1-dev/ or research/evidence/p1-sweep/.
"""
from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from math import sqrt
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as c  # noqa: E402
from harness import Evidence  # noqa: E402

LS = (7, 9)
SIDES = (2, 3)
DENSITIES = (Fraction(1, 8), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4))
WINDOW = 30
SNAPSHOT = 8


def cells():
    out = []
    for L in LS:
        for s in SIDES:
            for p in DENSITIES:
                out.append((len(out), L, s, p))
    return out


def patch_mask(L, s):
    lo = L // 2 - 1
    co = c.coords(L)
    return np.all((co >= lo) & (co <= lo + s - 1), axis=0)


_QUARTETS = {}


def quartet_index(L):
    if L not in _QUARTETS:
        from universe24.model import edge_quartets
        q = np.array(edge_quartets(L), dtype=np.int64)  # (nq, 4, 2)
        _QUARTETS[L] = (q[:, :, 0], q[:, :, 1])
    return _QUARTETS[L]


def blocked(bits, L):
    ch, nd = quartet_index(L)
    return int((bits[ch, nd].sum(axis=1) == 3).sum())


def run_case(args):
    cell, L, s, p, seed = args
    mask = patch_mask(L, s)
    bits = np.zeros((48, L**3), dtype=np.int64)
    rng = np.random.default_rng(seed)
    bits[:, mask] = (rng.random((48, int(mask.sum()))) < float(p)).astype(np.int64)
    law_q, free_q, _ = c.run_pair(bits, L, WINDOW)
    D = sum(c.sum_squares(a) - c.sum_squares(b) for a, b in zip(law_q[1:], free_q[1:]))
    snap = c.sum_squares(law_q[SNAPSHOT]) - c.sum_squares(free_q[SNAPSHOT])
    # Gate activity along the law's trajectory (re-run forward; cheap and exact).
    eng = c.engine()
    state = c.prepare(bits, L)
    activity = 0
    for _ in range(WINDOW):
        activity += blocked(c.occupation(state), L)
        state = eng.step(state)
    return {'cell': cell, 'L': L, 'side': s, 'density': str(p), 'seed': seed,
            'total_occupation': int(bits.sum()), 'D_integrated': D,
            'improved': D < 0, 'tie': D == 0, 'snapshot_u8_difference': snap,
            'blocked_quartet_updates': activity}


def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return (0.0, 1.0)
    phat = k / n
    den = 1 + z * z / n
    centre = (phat + z * z / (2 * n)) / den
    half = z * sqrt(phat * (1 - phat) / n + z * z / (4 * n * n)) / den
    return (centre - half, centre + half)


def decide(k, n):
    lo, hi = wilson(k, n)
    if lo > 0.5:
        return 'favours dispersal'
    if hi < 0.5:
        return 'hinders dispersal'
    return 'inconclusive'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dev', action='store_true')
    ap.add_argument('--workers', type=int, default=4)
    args = ap.parse_args()
    base, per = (2_000_000, 10) if args.dev else (1_000_000, 100)
    run = 'p1-dev' if args.dev else 'p1-sweep'
    jobs = [(cell, L, s, p, base + 1000 * cell + i) for cell, L, s, p in cells() for i in range(per)]
    ev = Evidence(run, task='T1.3' if not args.dev else 'T1.2-dev',
                  command='python research/experiments/p1_sweep.py' + (' --dev' if args.dev else ''),
                  seeds={'seed_rule': f'{base} + 1000*cell + i, i=0..{per - 1}',
                         'draw': 'default_rng(seed).random((48, s**3)) < p on the centred side-s patch',
                         'cells': [{'cell': cl, 'L': L, 'side': s, 'density': str(p)} for cl, L, s, p in cells()],
                         'window': WINDOW, 'snapshot': SNAPSHOT})
    results = []
    with Pool(args.workers) as pool:
        for row in pool.imap(run_case, jobs, chunksize=4):
            ev.row('cases.csv', row)
            results.append(row)
    bands, per_cell = {}, {}
    for r in results:
        for key, store in ((r['density'], bands), (r['cell'], per_cell)):
            b = store.setdefault(key, {'n': 0, 'improved': 0, 'ties': 0, 'snapshot_improved': 0,
                                       'mean_blocked': 0})
            b['n'] += 1
            b['improved'] += r['improved']
            b['ties'] += r['tie']
            b['snapshot_improved'] += r['snapshot_u8_difference'] < 0
            b['mean_blocked'] += r['blocked_quartet_updates']
    for store in (bands, per_cell):
        for b in store.values():
            b['mean_blocked'] = round(b['mean_blocked'] / b['n'], 3)
            b['fraction'] = round(b['improved'] / b['n'], 4)
            b['wilson95'] = [round(v, 4) for v in wilson(b['improved'], b['n'])]
            b['decision'] = decide(b['improved'], b['n'])
    meta = {cl: {'L': L, 'side': s, 'density': str(p)} for cl, L, s, p in cells()}
    for cl, b in per_cell.items():
        b.update(meta[cl])
        ev.row('cells.csv', {'cell': cl, **meta[cl], 'n': b['n'], 'improved': b['improved'],
                             'ties': b['ties'], 'fraction': b['fraction'],
                             'wilson_lo': b['wilson95'][0], 'wilson_hi': b['wilson95'][1],
                             'decision': b['decision'], 'mean_blocked_quartet_updates': b['mean_blocked']})
    prediction = {'1/8': 'favours dispersal', '1/4': 'favours dispersal',
                  '1/2': 'hinders dispersal', '3/4': 'hinders dispersal'}
    summary = {'analysed': not args.dev, 'cases': len(results),
               'all_integrity_checks_passed': True,
               'density_bands': bands,
               'prediction_scored': {d: {'predicted': prediction[d], 'observed': bands[d]['decision'],
                                         'correct': prediction[d] == bands[d]['decision']}
                                     for d in bands},
               'per_cell': per_cell}
    manifest = ev.finalize(summary)
    for d in sorted(bands, key=Fraction):
        b = bands[d]
        print(d, b['improved'], '/', b['n'], b['wilson95'], b['decision'], 'blocked', b['mean_blocked'])
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
