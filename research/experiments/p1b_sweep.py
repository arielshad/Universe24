"""Loop 3 / P1b: confirm or drop "hinders at p = 1/4" on even lattices.

    python research/experiments/p1b_sweep.py

Protocol: research/loop3/preregistration.md. Writes research/evidence/p1b-sweep/.
"""
from __future__ import annotations

import sys
from fractions import Fraction
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from harness import Evidence  # noqa: E402
from p1_effects import holm, sign_test_two_sided  # noqa: E402
from p1_sweep import DENSITIES, SIDES, run_case  # noqa: E402

LS = (6, 8)


def main():
    cells = []
    for L in LS:
        for s in SIDES:
            for p in DENSITIES:
                cells.append((len(cells), L, s, p))
    jobs = [(cl, L, s, p, 8_000_000 + 1000 * cl + i) for cl, L, s, p in cells for i in range(100)]
    ev = Evidence('p1b-sweep', task='Loop 3 P1b', command='python research/experiments/p1b_sweep.py',
                  seeds={'seed_rule': '8_000_000 + 1000*cell + i, i=0..99', 'L': LS,
                         'cells': [{'cell': c, 'L': L, 'side': s, 'density': str(p)} for c, L, s, p in cells]})
    bands = {}
    with Pool(4) as pool:
        for row in pool.imap(run_case, jobs, chunksize=4):
            ev.row('cases.csv', row)
            b = bands.setdefault(row['density'], {'better': 0, 'worse': 0, 'ties': 0})
            b['better' if row['D_integrated'] < 0 else 'worse' if row['D_integrated'] > 0 else 'ties'] += 1
    pv = {d: sign_test_two_sided(b['better'], b['better'] + b['worse']) for d, b in bands.items()}
    adj = holm(pv)
    for d, b in bands.items():
        b['p'] = pv[d]
        b['p_holm4'] = adj[d]
        b['decision'] = ('no effect detected' if adj[d] >= 0.05 else
                         'hinders' if b['worse'] > b['better'] else 'favours')
        ev.row('bands.csv', {'density': d, **b})
    summary = {'bands': bands, 'hinders_at_quarter_confirmed': bands['1/4']['decision'] == 'hinders',
               'prediction_no_band_significant': all(b['decision'] == 'no effect detected' for b in bands.values())}
    manifest = ev.finalize(summary)
    for d in sorted(bands, key=Fraction):
        b = bands[d]
        print(d, b['better'], b['worse'], b['ties'], round(b['p'], 4), round(b['p_holm4'], 4), b['decision'])
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
