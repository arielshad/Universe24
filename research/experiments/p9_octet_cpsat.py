"""Exhaustive search for degree-<=3 octet gates with a CP-SAT solver (loop 5 follow-up).

    python research/experiments/p9_octet_cpsat.py [--max-solutions N]

Requires `ortools` (pip install ortools). If it is missing, the script exits
with code 2 and writes nothing, so no evidence is ever faked.

Model, for each straddling octet group J (Q8) of the face-edge group H:
  * 256 Boolean variables y[w] = slot-0 output f(w) for every word w over J.
    The gate is W(w)_s = f(s^-1 . w) (left translation), so it is
    J-equivariant by construction.
  * Degree <= 3: every Moebius coefficient of f over a set S with |S| >= 4 is
    zero (163 linear equalities in y).
  * Count preservation: sum_s f(s^-1 . w) = |w| for every w (linear).
  * Injectivity: for every pair of words of equal weight, the images differ
    in at least one slot (clauses over reified equalities).
  * A lone carrier crosses the edge: W({e}) is a single slot outside K.
Every solution is then checked in Python for bijectivity, count
preservation, equivariance and inverse degree <= 3, and screened against
every onsite element o without a Stage 0 certificate (exact U, GF(p) P) with
the loop-5 machinery. Writes research/evidence/p9-octet-cpsat/.
"""
from __future__ import annotations

import argparse
import csv
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

def _cp_model():
    try:
        from ortools.sat.python import cp_model
    except ImportError:  # pragma: no cover - depends on the environment
        print('ortools is not installed: run `pip install ortools` (blocked in this session by permission policy).')
        sys.exit(2)
    return cp_model

import candidates as C  # noqa: E402
from harness import EVIDENCE, Evidence  # noqa: E402
from p7_certificates import IDENT, K, block_groups  # noqa: E402
from p7_octets import degree_slot0, drift_ok, rows_for  # noqa: E402
from p7_fredkin import verify_gate  # noqa: E402

TAB, INV = C.TAB, C.INV


def octets():
    H, straddle, names = block_groups()
    return [(names[J], sorted(J, key=lambda g: (g not in K, g))) for J in straddle if len(J) == 8]


def onsite_face():
    """The 8 channels of one face at one node: the cyclic frame stabiliser K (contains a, outside 2T)."""
    return [('K_onsite', sorted(K, key=lambda g: (g != IDENT, g)))]


def onsite_rows(J, tab, t, o, classes):
    """Conservation rows for: onsite K-block gate, then crossing shift by t, then relabelling by o."""
    oi = INV[o]
    seen, roots = set(), []
    for c in range(48):
        if c in seen:
            continue
        seen.update(TAB[c][k] for k in J)
        roots.append(c)
    rows = []
    for c in roots:
        ax = next(i for i, v in enumerate(C.FRAMES[c]) if v)
        for base in range(classes):
            moved = base
            if classes == 8:
                b = [(base >> 2) & 1, (base >> 1) & 1, base & 1]
                b[ax] ^= 1
                moved = b[0] * 4 + b[1] * 2 + b[2]
            for w in range(1 << len(J)):
                img = int(tab[w])
                row = [0] * (48 * classes)
                for i, k in enumerate(J):
                    ch = TAB[c][k]
                    row[TAB[TAB[ch][t]][oi] * classes + moved] += (img >> i) & 1
                    row[ch * classes + base] -= (w >> i) & 1
                rows.append(row)
    return rows


def translate_tables(J):
    """lt[s][w] = s^-1 . w as a word index, for every slot s."""
    idx = {g: i for i, g in enumerate(J)}
    n = len(J)
    lt = np.zeros((n, 1 << n), dtype=np.int64)
    for si, s in enumerate(J):
        sinv = INV[s]
        perm = [idx[TAB[sinv][j]] for j in J]
        for w in range(1 << n):
            img = 0
            for i in range(n):
                if w >> i & 1:
                    img |= 1 << perm[i]
            lt[si, w] = img
    return lt


def build_model(J, require_crossing=True):
    cp_model = _cp_model()
    n = len(J)
    lt = translate_tables(J)
    m = cp_model.CpModel()
    y = [m.NewBoolVar(f'y{w}') for w in range(1 << n)]
    for S in range(1 << n):
        if bin(S).count('1') >= 4:
            m.Add(sum((-1) ** (bin(S ^ T).count('1')) * y[T] for T in range(1 << n) if T & ~S == 0) == 0)
    for w in range(1 << n):
        m.Add(sum(y[lt[s, w]] for s in range(n)) == bin(w).count('1'))
    m.Add(y[0] == 0)
    by_weight = {}
    for w in range(1 << n):
        by_weight.setdefault(bin(w).count('1'), []).append(w)
    for k, ws in by_weight.items():
        if k in (0, n):
            continue
        for w1, w2 in combinations(ws, 2):
            diffs = []
            for s in range(n):
                d = m.NewBoolVar('')
                m.Add(y[lt[s, w1]] != y[lt[s, w2]]).OnlyEnforceIf(d)
                m.Add(y[lt[s, w1]] == y[lt[s, w2]]).OnlyEnforceIf(d.Not())
                diffs.append(d)
            m.AddBoolOr(diffs)
    if require_crossing:
        crossing = [si for si, s in enumerate(J) if s not in K]
        m.AddBoolOr([y[lt[si, 1]] for si in crossing])
    return m, y, lt


def make_collector(y, limit):
    cp_model = _cp_model()

    class Collector(cp_model.CpSolverSolutionCallback):
        def __init__(self):
            super().__init__()
            self.solutions = []

        def on_solution_callback(self):
            self.solutions.append(np.array([self.Value(v) for v in y], dtype=np.int64))
            if len(self.solutions) >= limit:
                self.StopSearch()
    return Collector()


def table_from_f(f, lt):
    n = lt.shape[0]
    out = np.zeros(lt.shape[1], dtype=np.int64)
    for s in range(n):
        out |= f[lt[s]] << s
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-solutions', type=int, default=100_000)
    ap.add_argument('--family', choices=['octets', 'onsite-face'], default='octets')
    args = ap.parse_args()
    cp_model = _cp_model()
    if args.family == 'onsite-face':
        return main_onsite(args)      # before any Evidence(...) so no other evidence directory is touched
    cert = {(r['block'], int(r['o'])): r['certificate'] == 'True'
            for r in csv.DictReader(open(EVIDENCE / 'p7-certificates' / 'certificates.csv'))}
    ev = Evidence('p9-octet-cpsat', task='Loop 5 follow-up: exhaustive octet search',
                  command='python research/experiments/p9_octet_cpsat.py',
                  seeds={'solver': 'ortools CP-SAT, enumerate_all_solutions, single worker (deterministic)',
                         'max_solutions': args.max_solutions})
    summary = {}
    for name, J in octets():
        model, y, lt = build_model(J)
        solver = cp_model.CpSolver()
        solver.parameters.enumerate_all_solutions = True
        solver.parameters.num_workers = 1
        col = make_collector(y, args.max_solutions)
        status = solver.Solve(model, col)
        complete = solver.StatusName(status) in ('OPTIMAL', 'INFEASIBLE') and len(col.solutions) < args.max_solutions
        admissible, interacting, passing = 0, 0, 0
        for i, f in enumerate(col.solutions):
            tab = table_from_f(f, lt)
            v = verify_gate(J, tab)
            ok = v['bijective'] and v['count_preserving'] and v['equivariant'] and v['inverse_degree'] <= 3
            linear = v['degree'] <= 1
            admissible += ok
            row = {'block': name, 'solution': i, **v, 'admissible': ok, 'plain_transport': linear}
            if ok and not linear:
                interacting += 1
                t = J[int(np.flatnonzero([tab[1] >> s & 1 for s in range(len(J))])[0])]
                for o in range(48):
                    if cert[(name, o)]:
                        continue
                    urows = rows_for(J, tab, o, 1)
                    U = len(C.nullspace_exact(urows, 48))
                    P = 384 - C.rank_mod_p(rows_for(J, tab, o, 8))
                    d, _ = drift_ok(J, [t], o)
                    passing += int(U == 1 and P == 1 and d)
            ev.row('solutions.csv', row)
        # Positive control: every Fredkin gate (p7_fredkin) must be among the solutions.
        from p7_fredkin import CENTRAL, fredkin_table
        found = {sol.tobytes() for sol in col.solutions}
        fred = {(fredkin_table(J, mm, cond, t) & 1).astype(np.int64).tobytes()
                for mm in J if mm not in (IDENT, CENTRAL) for cond in ('eq', 'ne') for t in J if t not in K}
        if not complete:
            raise SystemExit(f'{name}: enumeration incomplete (status {solver.StatusName(status)}, '
                             f'{len(col.solutions)} solutions, cap {args.max_solutions}); no evidence written')
        control = fred <= found
        if not control:
            raise SystemExit(f'positive control failed for {name}: a Fredkin gate is missing from the enumeration')
        summary[name] = {'fredkin_gates_found_control': control, 'solver_status': solver.StatusName(status), 'enumeration_complete': complete,
                         'solutions': len(col.solutions), 'admissible': admissible,
                         'interacting_admissible': interacting, 'candidates_passing_A': passing}
        print(name, summary[name], flush=True)
    print('digest', ev.finalize(summary)['results_digest'])


def main_onsite(args):
    """Onsite face gates (K-equivariant, degree <= 3), each composed with every crossing t and onsite o."""
    cp_model = _cp_model()
    from p8_crossing import CROSS, SPECS, onsite_quartets  # noqa: F401
    ev = Evidence('p9-onsite-face-cpsat', task='Loop 6 follow-up: exhaustive onsite face search',
                  command='python research/experiments/p9_octet_cpsat.py --family onsite-face',
                  seeds={'solver': 'ortools CP-SAT, enumerate_all_solutions, single worker', 'max_solutions': args.max_solutions})
    (name, J), = onsite_face()
    model, y, lt = build_model(J, require_crossing=False)
    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    solver.parameters.num_workers = 1
    col = make_collector(y, args.max_solutions)
    status = solver.Solve(model, col)
    complete = solver.StatusName(status) in ('OPTIMAL', 'INFEASIBLE') and len(col.solutions) < args.max_solutions
    # Positive control: the 128 loop-6 onsite quartet gates are K-equivariant and must all be found.
    idx = {g: i for i, g in enumerate(J)}
    found = {sol.tobytes() for sol in col.solutions}
    if not complete:
        raise SystemExit(f'onsite face: enumeration incomplete (status {solver.StatusName(status)}, '
                         f'{len(col.solutions)} solutions, cap {args.max_solutions}); no evidence written')
    if True:
        from p8_crossing import A2
        A2POW = [C.G.power(A2, k) for k in range(4)]
        ctrl = set()
        for spec in SPECS:
            f = np.zeros(1 << len(J), dtype=np.int64)
            for w in range(1 << len(J)):
                q = [(w >> idx[g]) & 1 for g in A2POW]          # the quartet through the identity slot
                f[w] = C.apply_gate(tuple(q), spec)[0]
            ctrl.add(f.tobytes())
        control = ctrl <= found
        if not control:
            raise SystemExit('positive control failed: a loop-6 onsite gate is missing from the enumeration')
    interacting, passing = 0, 0
    for i, f in enumerate(col.solutions):
        tab = table_from_f(f, lt)
        v = verify_gate(J, tab)
        ok = v['bijective'] and v['count_preserving'] and v['equivariant'] and v['inverse_degree'] <= 3
        linear = v['degree'] <= 1
        ev.row('solutions.csv', {'solution': i, **v, 'admissible': ok, 'plain_relabel': linear})
        if not ok or linear:
            continue
        interacting += 1
        for t in CROSS:
            for o in range(48):
                urows = onsite_rows(J, tab, t, o, 1)
                U = len(C.nullspace_exact(urows, 48))
                if U != 1:
                    continue
                P = 384 - C.rank_mod_p(onsite_rows(J, tab, t, o, 8))
                passing += int(P == 1)
                ev.row('U1_candidates.csv', {'solution': i, 't': t, 'o': o, 'U': U, 'P_upper': P})
    summary = {'solver_status': solver.StatusName(status), 'enumeration_complete': complete,
               'solutions': len(col.solutions), 'loop6_gates_found_control': control,
               'interacting_admissible': interacting, 'candidates_with_U1_and_P1': passing}
    print(summary, 'digest', ev.finalize(summary)['results_digest'])


if __name__ == '__main__':
    main()
