"""Critique L6.4/L6.5: loop 6 was structurally impossible; min U equals a group index.

    python research/experiments/p8_index.py

In the loop-6 dynamics a carrier's channel moves only by elements of <a2>
(onsite quartet gate), then by t (crossing), then by o^-1 (relabelling), and
the gate only exchanges contents inside onsite quartets c<a2>. Hence for
S = <a2, t o^-1> every left coset cS keeps its total occupation, so
U >= [2O : S] for every one of the 128 onsite gates. This script computes the
index and the exact minimum U over the 128 gates for all 384 (t, o).
Writes research/evidence/p8-index/.
"""
from __future__ import annotations

import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidates as C  # noqa: E402
import p8_crossing as X  # noqa: E402
from harness import Evidence  # noqa: E402

TAB, INV = C.TAB, C.INV
IDENT = next(i for i in range(48) if all(TAB[i][g] == g for g in range(48)))


def generate(gens):
    g = {IDENT} | set(gens)
    while True:
        n = {TAB[a][b] for a in g for b in g} | g
        if n == g:
            return g
        g = n


def per_pair(args):
    t, o = args
    S = generate([X.A2, TAB[t][INV[o]]])
    index = 48 // len(S)
    us = [len(C.nullspace_exact(X.rows(spec, t, o, 1), 48)) for spec in X.SPECS]
    return t, o, index, min(us), sum(u == min(us) for u in us)


def main():
    ev = Evidence('p8-index', task='Loop 6 critique L6.4/L6.5', command='python research/experiments/p8_index.py',
                  seeds={'randomness': 'none (exact algebra)'})
    rows = []
    with Pool(3) as pool:
        for t, o, index, mu, n_at_min in pool.imap(per_pair, [(t, o) for t in X.CROSS for o in range(48)]):
            ev.row('index.csv', {'t': t, 'o': o, 'index': index, 'min_U_over_128_gates': mu,
                                 'gates_attaining_min': n_at_min, 'equal': index == mu})
            rows.append((index, mu))
    summary = {'pairs': len(rows), 'min_U_equals_index_for_all': all(i == m for i, m in rows),
               'index_values': dict(Counter(i for i, _ in rows)), 'min_index': min(i for i, _ in rows),
               'consequence': 'U >= 2 for every loop-6 candidate: Pass A was impossible by construction'}
    print(summary, 'digest', ev.finalize(summary)['results_digest'])


if __name__ == '__main__':
    main()
