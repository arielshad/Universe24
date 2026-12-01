"""P4 Stage A: exact algebra screen of all 384 (h, o) candidates.

    python research/experiments/p4_screen.py

Protocol: research/p4/preregistration.md. Writes research/evidence/p4-screen/.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidates as C  # noqa: E402
from harness import Evidence  # noqa: E402


def screen(h, o):
    urows = C.uniform_rows(h, o)
    U = len(C.nullspace_exact(urows, 48))
    M = C.vector_charges(urows) if U >= 4 else 0
    P_upper = 384 - C.rank_mod_p(C.sublattice_rows(h, o))
    d = C.drift(h, o)
    S = U - 1 - 3 * M
    passed = S == 0 and P_upper == U and d['all_channels_drift']
    return {'h': h, 'o': o, 'h_in_2T': h in TWO_T, 'o_in_2T': o in TWO_T, 's': d['s'],
            'U': U, 'M': M, 'S': S, 'P_upper': P_upper, 'cycle': d['cycle'],
            'drift_per_update': round(d['drift_per_update'], 6),
            'velocity_set_A4': None if d['velocity_set_A4'] is None else round(d['velocity_set_A4'], 6),
            'all_channels_drift': d['all_channels_drift'], 'pass_A': passed,
            'is_current_law': (h, o) == C.CURRENT}


TWO_T = C.in_two_t()


def main():
    ev = Evidence('p4-screen', task='P4 Stage A', command='python research/experiments/p4_screen.py',
                  seeds={'randomness': 'none (exact algebra)', 'prime_for_P_upper': C.PRIME})
    rows = []
    for h in C.edge_roots():
        for o in range(48):
            r = screen(h, o)
            ev.row('candidates.csv', r)
            rows.append(r)
    control = next(r for r in rows if r['is_current_law'])
    control_ok = control['U'] == 2 and control['M'] == 0 and control['P_upper'] == 8
    if not control_ok:
        raise SystemExit(f'positive control failed: {control}')
    passing = [r for r in rows if r['pass_A']]
    from collections import Counter
    summary = {'candidates': len(rows), 'positive_control': control, 'positive_control_ok': control_ok,
               'pass_A': len(passing),
               'pass_A_list': [(r['h'], r['o']) for r in passing],
               'U_distribution': dict(Counter(r['U'] for r in rows)),
               'M_distribution': dict(Counter(r['M'] for r in rows)),
               'P_upper_distribution': dict(Counter(r['P_upper'] for r in rows)),
               'any_M_ge_1': any(r['M'] >= 1 for r in rows),
               'distinct_s_among_passing': sorted({r['s'] for r in passing})}
    manifest = ev.finalize(summary)
    import json
    print(json.dumps({k: v for k, v in summary.items() if k != 'pass_A_list'}, indent=1))
    for r in passing[:40]:
        print(r['h'], r['o'], 's', r['s'], 'U', r['U'], 'M', r['M'], 'P', r['P_upper'], 'v', r['drift_per_update'],
              'A4', r['velocity_set_A4'])
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
