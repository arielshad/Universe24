"""Loop 3 / P2-L: sampled charge upper bounds on other lattice sizes (critique S2.1).

    python research/experiments/p2_other_L.py

Writes research/evidence/p2-other-L/.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p2_charges as P  # noqa: E402
from harness import Evidence  # noqa: E402

EXACT = {'uniform': [2, 2, 6, 2, 2, 6], 'sublattice': [8, 8, 24, 8, 8, 24]}


def main():
    ev = Evidence('p2-other-L', task='Loop 3 P2-L', command='python research/experiments/p2_other_L.py',
                  seeds={'rule': 'default_rng(7_500_000 + 10*L + classes)', 'samples': P.SAMPLES})
    ok = True
    for fam, classes, sizes in (('uniform', 1, (3, 4, 7)), ('sublattice', 8, (4, 8))):
        n = 48 * classes
        for L in sizes:
            rows = P.sampled_rows(L, range(1, 7), classes, np.random.default_rng(7_500_000 + 10 * L + classes))
            for k in range(1, 7):
                upper = n - P.rank_mod_p(rows[k], n)
                match = upper == EXACT[fam][k - 1]
                ok &= match
                ev.row('bounds.csv', {'family': fam, 'L': L, 'k': k, 'upper_bound': upper,
                                      'exact_lower_bound': EXACT[fam][k - 1], 'equal': match})
                print(fam, L, k, upper, EXACT[fam][k - 1], flush=True)
    manifest = ev.finalize({'all_equal_to_exact_lower_bounds': ok})
    print('all equal', ok, 'digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
