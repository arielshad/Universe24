"""Critique L1.3: exact parity dimension for all 384 P4 candidates (current gate).

    python research/experiments/p4_exact.py

Writes research/evidence/p4-exact/.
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
from p5_exact import exact_P  # noqa: E402


def main():
    upper = {(int(r['h']), int(r['o'])): int(r['P_upper'])
             for r in csv.DictReader(open(EVIDENCE / 'p4-screen' / 'candidates.csv'))}
    ev = Evidence('p4-exact', task='Critique L1.3', command='python research/experiments/p4_exact.py',
                  seeds={'randomness': 'none (exact rational algebra)'})
    out = {}
    with Pool(4) as pool:
        for gate, h, o, P in pool.imap(exact_P, [('1110', h, o) for h, o in upper], chunksize=8):
            out[(h, o)] = P
            ev.row('exact_P.csv', {'h': h, 'o': o, 'P_exact': P, 'P_upper': upper[(h, o)], 'equal': P == upper[(h, o)]})
    summary = {'candidates': len(out), 'min_P_exact': min(out.values()),
               'all_equal_upper_bound': all(out[k] == upper[k] for k in out),
               'P_exact_distribution': dict(Counter(out.values()))}
    print(summary, 'digest', ev.finalize(summary)['results_digest'])


if __name__ == '__main__':
    main()
