"""P5: exact parity-invariant dimension for every candidate that could pass Stage A.

    python research/experiments/p5_exact.py

Stage A's P is an upper bound (rank over GF(p) never exceeds rank over Q). A
candidate can only pass if S = 0 and it drifts, i.e. U = 1 (every M >= 1
candidate has S >= 2). This computes the exact rational null space dimension
of the sublattice constraints for all of them, so "0 pass" and "min P = 4"
become exact. Covers the 32 P4 candidates (current gate 1110).
Writes research/evidence/p5-exact/.
"""
from __future__ import annotations

import csv
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidates as C  # noqa: E402
from harness import EVIDENCE, Evidence  # noqa: E402


def exact_P(args):
    gate, h, o = args
    spec = tuple(int(ch) for ch in gate)
    return gate, h, o, len(C.nullspace_exact(C.sublattice_rows(h, o, spec), 384))


def main():
    rows = list(csv.DictReader(open(EVIDENCE / 'p5-screen' / 'candidates.csv')))
    pool_rows = [r for r in rows if r['U'] == '1' and r['drift'] == '1']
    upper = {(r['gate'], int(r['h']), int(r['o'])): int(r['P']) for r in pool_rows}
    ev = Evidence('p5-exact', task='P5 exact P', command='python research/experiments/p5_exact.py',
                  seeds={'randomness': 'none (exact rational algebra)'})
    out = []
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 2) as pool:
        for gate, h, o, P in pool.imap(exact_P, list(upper), chunksize=8):
            ev.row('exact_P.csv', {'gate': gate, 'h': h, 'o': o, 'P_exact': P, 'P_upper_mod_p': upper[(gate, h, o)],
                                   'equal': P == upper[(gate, h, o)]})
            out.append(P)
    summary = {'candidates_checked': len(out), 'P_exact_distribution': dict(Counter(out)),
               'min_P_exact': min(out), 'any_pass_A': any(P == 1 for P in out),
               'all_equal_upper_bound': all(r == upper[k] for r, k in zip(out, upper))}
    manifest = ev.finalize(summary)
    print(summary, 'digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
