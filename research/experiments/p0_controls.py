"""Loop 3: positive controls for every statistic used in the ledger (critique S2.17).

    python research/experiments/p0_controls.py

Writes research/evidence/p0-controls/.
"""
from __future__ import annotations

import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidates as C  # noqa: E402
import common  # noqa: E402
from harness import Evidence  # noqa: E402
from p1_effects import sign_test_two_sided  # noqa: E402
from p1_sweep import decide  # noqa: E402
from p2_charges import rank_mod_p  # noqa: E402
from p3b_response import moments  # noqa: E402
from universe24.load import distribution_profile  # noqa: E402


def main():
    ev = Evidence('p0-controls', task='Loop 3 controls', command='python research/experiments/p0_controls.py',
                  seeds={'planted_rule': 'default_rng(9_900_000)'})
    results = {}

    def check(name, expected, got):
        ok = expected == got
        ev.row('controls.csv', {'control': name, 'expected': expected, 'got': got, 'pass': ok})
        results[name] = ok

    N = 27
    point = [0] * N
    point[5] = 9
    check('concentration single node = N', {'num': N, 'den': 1}, distribution_profile(point)['normalized_concentration'])
    check('concentration uniform = 1', {'num': 1, 'den': 1}, distribution_profile([3] * N)['normalized_concentration'])
    moved = [0] * N
    moved[17] = 9
    check('concentration translation invariant', distribution_profile(point)['normalized_concentration'],
          distribution_profile(moved)['normalized_concentration'])
    L = 9
    co = np.indices((L, L, L)).reshape(3, -1) - L // 2

    def a4_of(points):
        q = np.zeros(L**3, dtype=np.int64)
        for p in points:
            q[np.ravel_multi_index(tuple(np.array(p) + L // 2), (L, L, L))] += 1
        return Fraction(moments(q, co)[0]).limit_denominator(1000)
    axes = [(s * 3 if i == j else 0 for j in range(3)) for i in range(3) for s in (1, -1)]
    check('A4 axes = 2/5', Fraction(2, 5), a4_of([tuple(a) for a in axes]))
    diag = [(a, b, c) for a in (2, -2) for b in (2, -2) for c in (2, -2)]
    check('A4 body diagonals = -4/15', Fraction(-4, 15), a4_of(diag))
    face = [v for v in {(a, b, 0) for a in (2, -2) for b in (2, -2)} | {(a, 0, b) for a in (2, -2) for b in (2, -2)}
            | {(0, a, b) for a in (2, -2) for b in (2, -2)}]
    check('A4 face diagonals = -1/10', Fraction(-1, 10), a4_of(face))
    check('Wilson 50/100 inconclusive', 'inconclusive', decide(50, 100))
    check('Wilson 80/100 favours', 'favours dispersal', decide(80, 100))
    check('sign test 50/100 not significant', True, sign_test_two_sided(50, 100) > 0.5)
    check('sign test 80/100 significant', True, sign_test_two_sided(80, 100) < 1e-6)
    # Rank method: a random permutation rule that conserves exactly two planted channel-class totals.
    rng = np.random.default_rng(9_900_000)
    n = 12
    classes = [list(range(0, 5)), list(range(5, 12))]
    rows = []
    for _ in range(300):
        z = rng.integers(0, 2, n)
        z2 = z.copy()
        for cls in classes:
            z2[cls] = rng.permutation(z[cls])
        rows.append(z2 - z)
    check('rank method recovers planted dimension 2', 2, n - rank_mod_p(rows, n))
    check('vector-triple space of 48 channels has dimension 3', 3, len(C.vector_triple_basis()))
    check('no constraints -> 3 vector triples', 3, C.vector_charges([[0] * 48]))
    vec = common.carrier_vectors()
    check('proxy R_g(1,1,1) is a vector', True,
          all(np.array_equal(vec[C.TAB[m][g]], C.R[m] @ vec[g]) for m in range(48) for g in range(48)))
    # Planted-effect controls (critique L3.4): each pipeline must detect a known effect.
    from p1_effects import holm
    planted = {d: sign_test_two_sided(k, 400) for d, k in (('a', 200), ('b', 195), ('c', 205), ('d', 240))}
    adj = holm(planted)
    check('Holm sign-test pipeline detects a planted 60% band among nulls', True, adj['d'] < 0.05)
    nulls = [adj[k] >= 0.05 for k in ('a', 'b', 'c')]
    check('Holm sign-test pipeline keeps planted null bands non-significant', True, all(nulls))
    check('candidates.rank_mod_p recovers planted dimension 2', 2, n - C.rank_mod_p(rows))
    # Planted conserved charge in the screen's own constraint builder: the current law must give U = 2, M = 0.
    check('screen constraint builder: current law U = 2', 2, len(C.nullspace_exact(C.uniform_rows(*C.CURRENT), 48)))
    manifest = ev.finalize({'controls': results, 'all_pass': all(results.values())})
    print(results, 'all pass', all(results.values()), 'digest', manifest['results_digest'])
    return 0 if all(results.values()) else 1


if __name__ == '__main__':
    sys.exit(main())
