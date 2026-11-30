"""P5 Stage A: exact screen of 64 edge gates x 8 edge roots x 48 onsite elements.

    python research/experiments/p5_screen.py

Protocol: research/p5/preregistration.md. Writes research/evidence/p5-screen/.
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


def screen(args):
    spec, h, o = args
    urows = C.uniform_rows(h, o, spec)
    U = len(C.nullspace_exact(urows, 48))
    M = C.vector_charges(urows) if U >= 4 else 0
    P = 384 - C.rank_mod_p(C.sublattice_rows(h, o, spec))
    d = C.drift(h, o, spec)
    S = U - 1 - 3 * M
    return {'gate': ''.join(map(str, spec)), 'h': h, 'o': o, 'U': U, 'M': M, 'S': S, 'P': P,
            'drift': int(d['all_channels_drift']), 'A4v': '' if d['velocity_set_A4'] is None else round(d['velocity_set_A4'], 4),
            'pass_A': int(S == 0 and P == U and d['all_channels_drift'] and C.gate_degree(spec) <= 3)}


def main():
    ev = Evidence('p5-screen', task='P5 Stage A', command='python research/experiments/p5_screen.py',
                  seeds={'randomness': 'none (exact algebra)', 'prime_for_P': C.PRIME})
    gates = C.gate_family()
    for g in gates:
        ev.row('gates.csv', {'gate': ''.join(map(str, g)), 'degree': C.gate_degree(g),
                             'commutes_with_shift': C.gate_commutes_with_shift(g),
                             'is_current_gate': g == C.BASE_GATE})
    jobs = [(g, h, o) for g in gates for h in C.edge_roots() for o in range(48)]
    rows = []
    with Pool(4) as pool:
        for r in pool.imap(screen, jobs, chunksize=16):
            ev.row('candidates.csv', r)
            rows.append(r)
    # Positive control: the current gate reproduces the P4 screen for every (h, o).
    p4 = {(int(r['h']), int(r['o'])): r for r in csv.DictReader(open(EVIDENCE / 'p4-screen' / 'candidates.csv'))}
    base = [r for r in rows if r['gate'] == ''.join(map(str, C.BASE_GATE))]
    control_ok = len(base) == 384 and all(
        (r['U'], r['M'], r['P']) == (int(p4[(r['h'], r['o'])]['U']), int(p4[(r['h'], r['o'])]['M']),
                                     int(p4[(r['h'], r['o'])]['P_upper'])) for r in base)
    if not control_ok:
        raise SystemExit('positive control failed: base gate does not reproduce P4')
    passing = [r for r in rows if r['pass_A']]
    by_gate = {}
    for r in rows:
        b = by_gate.setdefault(r['gate'], {'min_P': 10**9, 'min_U': 10**9, 'pass_A': 0, 'max_M': 0})
        b['min_P'] = min(b['min_P'], r['P'])
        b['min_U'] = min(b['min_U'], r['U'])
        b['pass_A'] += r['pass_A']
        b['max_M'] = max(b['max_M'], r['M'])
    for g, b in sorted(by_gate.items()):
        ev.row('by_gate.csv', {'gate': g, **b})
    summary = {'candidates': len(rows), 'positive_control_ok': control_ok, 'pass_A': len(passing),
               'pass_A_list': [[r['gate'], r['h'], r['o']] for r in passing],
               'min_P_overall': min(r['P'] for r in rows),
               'min_P_among_U1_drifting': min((r['P'] for r in rows if r['U'] == 1 and r['drift']), default=None),
               'M_ge_1_count': sum(r['M'] >= 1 for r in rows),
               'M_ge_1_with_S0': sum(r['M'] >= 1 and r['S'] == 0 for r in rows),
               'U_distribution': dict(Counter(r['U'] for r in rows)),
               'P_distribution': dict(Counter(r['P'] for r in rows))}
    manifest = ev.finalize(summary)
    import json
    print(json.dumps({k: v for k, v in summary.items() if k != 'pass_A_list'}, indent=1))
    print('pass_A sample', summary['pass_A_list'][:20])
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
