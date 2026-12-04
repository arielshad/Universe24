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
every onsite element o without a Stage 0 certificate with the pre-registered
Pass A rule (`judge`: exact U, M, S, GF(p) bound and exact P where it decides,
drift), in parallel. Every block is enumerated and its control checked before
any evidence is written. Writes research/evidence/p9-octet-cpsat/ (full
screen table in ignored runs/, hash recorded).
"""
from __future__ import annotations

import argparse
import csv
import sys
from itertools import combinations
from pathlib import Path

import os

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '1')     # one BLAS thread per screening process (set before numpy is imported)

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


def _dedup(rows):
    """Distinct non-zero constraint rows (duplicates and zero rows change no rank or nullspace)."""
    a = np.unique(np.array(rows, dtype=np.int64), axis=0)
    return a[np.any(a != 0, axis=1)]


def drift_of(s):
    """Does a lone carrier whose per-step map is s (a channel) drift? (as p7_octets.drift_ok / p8_crossing.drift)"""
    Rs = C.R[s]
    m = next(k for k in range(1, 13) if np.array_equal(np.linalg.matrix_power(Rs, k), np.eye(3, dtype=np.int64)))
    tot = sum(np.linalg.matrix_power(Rs, k) @ np.array([1, 0, 0]) for k in range(m))
    return bool(np.any(tot != 0))


P_FAST = 2097143   # largest prime below 2^21: products of residues stay below 2^42 and sums of <= 2^11 of them
                     # below 2^53, so float64 BLAS arithmetic is exact


def _mulmod(X, Y, p):
    """X @ Y mod p, exact (residues < 2^21, inner dimension <= 2048: every partial sum < 2^53)."""
    assert X.shape[1] <= 2048
    return np.mod(X.astype(np.float64) @ Y.astype(np.float64), p).astype(np.int64)


def _gauss_jordan(X, p):
    """Reduced row-echelon rows (pivot column, row) of X over GF(p); vectorised over rows."""
    X = X.copy()
    rank, out = 0, []
    for col in range(X.shape[1]):
        nz = np.flatnonzero(X[rank:, col])
        if nz.size == 0:
            continue
        r = rank + int(nz[0])
        X[[rank, r]] = X[[r, rank]]
        X[rank] = np.mod(X[rank] * pow(int(X[rank, col]), p - 2, p), p)
        others = np.flatnonzero(X[:, col])
        others = others[others != rank]
        if others.size:
            X[others] = np.mod(X[others] - np.mod(np.outer(X[others, col], X[rank]), p), p)
        out.append(col)
        rank += 1
        if rank == X.shape[0]:
            break
    return out, X[:rank]


def rank_mod_p_fast(A, p=P_FAST, chunk=512):
    """Rank over GF(p) of an integer matrix, exact. Rows are taken in chunks; each chunk is reduced against
    the reduced row-echelon basis E found so far with one exact float64 product, the remainder is put in
    reduced echelon form, and E is reduced against the new pivots with a second product."""
    A = np.mod(np.asarray(A, dtype=np.int64), p)
    n = A.shape[1]
    E = np.zeros((0, n), dtype=np.int64)
    piv = []
    for start in range(0, A.shape[0], chunk):
        X = A[start:start + chunk]
        if piv:
            X = np.mod(X - _mulmod(X[:, piv], E, p), p)
        X = X[np.any(X != 0, axis=1)]
        if not len(X):
            continue
        new_piv, R = _gauss_jordan(X, p)
        if piv:
            E = np.mod(E - _mulmod(E[:, new_piv], R, p), p)
        E = np.vstack([E, R])
        piv += new_piv
        if len(piv) == n:
            break
    return len(piv)


def nullity_qq(A):
    """Exact rational nullity of an integer matrix: rank of the sparse matrix over QQ, built straight from
    Python integers (the slow path, candidates.nullspace_exact, sympifies every entry)."""
    from sympy import QQ
    from sympy.polys.matrices import DomainMatrix
    from sympy.polys.matrices.sdm import SDM
    A = np.asarray(A, dtype=np.int64)
    rows, n = A.shape
    nzr, nzc = np.nonzero(A)
    d = {}
    for i, j in zip(nzr.tolist(), nzc.tolist()):
        d.setdefault(i, {})[j] = QQ(int(A[i, j]))
    return n - DomainMatrix.from_rep(SDM(d, (rows, n), QQ)).rank()


def vector_charge_matrix(urows):
    """The matrix whose rational nullity is the number of conserved vector triples (as p8_crossing)."""
    from p8_crossing import triple_basis_int
    A_ = np.asarray(urows, dtype=np.int64)
    return np.array([np.concatenate([A_ @ Bm[i] for i in range(3)]) for Bm in triple_basis_int()]).T


def judge(urows, prows_fn, d, slow=False):
    """Pre-registered Pass A (loop7/preregistration.md): exact U; M when U >= 4; S = U - 1 - 3M;
    GF(p) upper bound on P (p = P_FAST; slow path: candidates.PRIME); exact P whenever S = 0 and the bound does not already equal U
    (U <= exact P <= bound, so bound == U gives exact P == U); Pass A <=> S = 0, exact P = U, drift.
    slow=True uses the loop-5/6 routines throughout (used as a built-in control)."""
    from p8_crossing import vector_charges_fast
    ur = np.array(urows, dtype=np.int64)
    pr = np.array(prows_fn(), dtype=np.int64)
    U = len(C.nullspace_exact(ur.tolist(), 48)) if slow else nullity_qq(_dedup(ur))
    if slow:
        M = vector_charges_fast(ur) if U >= 4 else 0
        P_up = 384 - C.rank_mod_p(pr)
    else:
        V = _dedup(vector_charge_matrix(ur)) if U >= 4 else None
        M = nullity_qq(V) if U >= 4 else 0
        P_up = 384 - rank_mod_p_fast(pr)
    S = U - 1 - 3 * M
    if S == 0 and P_up != U:
        P_exact = len(C.nullspace_exact(_dedup(pr).tolist(), 384)) if slow else nullity_qq(_dedup(pr))
    elif S == 0:
        P_exact = U
    else:
        P_exact = ''
    return {'U': U, 'M': M, 'S': S, 'P_upper': P_up, 'P_exact': P_exact, 'drift': d,
            'pass_A': S == 0 and P_exact == U and d}


def lone_target(J, tab):
    """The slot element a lone carrier at the identity slot moves to."""
    return J[int(np.flatnonzero([int(tab[1]) >> k & 1 for k in range(len(J))])[0])]


def screen_octet(job, slow=False):
    name, i, J, tab, o = job
    t = lone_target(J, tab)
    return {'block': name, 'solution': i, 't': t, 'o': o, 's': TAB[t][INV[o]],
            **judge(rows_for(J, tab, o, 1), lambda: rows_for(J, tab, o, 8), drift_of(TAB[t][INV[o]]), slow)}


def screen_onsite(job, slow=False):
    i, J, tab, t, o = job
    k = lone_target(J, tab)            # onsite gate moves the lone carrier to slot k, then shift t, relabel o
    s = TAB[TAB[k][t]][INV[o]]
    return {'solution': i, 't': t, 'o': o, 's': s,
            **judge(onsite_rows(J, tab, t, o, 1), lambda: onsite_rows(J, tab, t, o, 8), drift_of(s), slow)}


def _slow(args):
    fn, job = args
    return fn(job, slow=True)


def enumerate_block(J, limit, require_crossing=True):
    cp_model = _cp_model()
    model, y, lt = build_model(J, require_crossing=require_crossing)
    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    solver.parameters.num_workers = 1
    col = make_collector(y, limit)
    status = solver.Solve(model, col)
    complete = solver.StatusName(status) in ('OPTIMAL', 'INFEASIBLE') and len(col.solutions) < limit
    return col.solutions, lt, solver.StatusName(status), complete


def run_screen(ev, run_name, fn, jobs, workers):
    """Screen in parallel; full table to ignored runs/ (AGENTS.md rule 10) with its SHA256; aggregates committed."""
    import hashlib
    from collections import Counter
    from multiprocessing import Pool
    full = Path(__file__).resolve().parents[2] / 'runs' / run_name / 'screen.csv'
    full.parent.mkdir(parents=True, exist_ok=True)
    # Built-in control: every 100th job (and every job the fast path calls S = 0) is recomputed with the
    # loop-5/6 routines; any difference stops the run before evidence is finalised.
    sample = set(range(0, len(jobs), 100))
    results = []
    with Pool(workers) as pool, open(full, 'w', newline='') as fh:
        writer = None
        for n, r in enumerate(pool.imap(fn, jobs, chunksize=4)):
            if writer is None:
                writer = csv.DictWriter(fh, fieldnames=list(r), lineterminator='\n')
                writer.writeheader()
            writer.writerow(r)
            results.append(r)
            if r['U'] <= 2 or r['S'] == 0:
                ev.row('low_U_candidates.csv', r)
            if n % 2000 == 0:
                print(run_name, n, '/', len(jobs), flush=True)
        sample |= {n for n, r in enumerate(results) if r['S'] == 0}
        order = sorted(sample)
        slow = pool.map(_slow, [(fn, jobs[n]) for n in order], chunksize=1)
    mismatches = 0
    for n, r_slow in zip(order, slow):
        same = r_slow == results[n]
        mismatches += not same
        ev.row('fast_vs_slow_control.csv', {'job': n, 'match': same, **{f'fast_{k}': results[n][k] for k in
               ('U', 'M', 'S', 'P_upper', 'P_exact', 'pass_A')}, **{f'slow_{k}': r_slow[k] for k in
               ('U', 'M', 'S', 'P_upper', 'P_exact', 'pass_A')}})
    if mismatches:
        import shutil
        shutil.rmtree(ev.dir)
        raise SystemExit(f'fast/slow control failed on {mismatches} of {len(order)} jobs; evidence not finalised')
    agg = Counter((r['U'], r['M'], r['S'], r['P_upper'], r['drift']) for r in results)
    for (U, M, S, P, d), cnt in sorted(agg.items()):
        ev.row('aggregate.csv', {'U': U, 'M': M, 'S': S, 'P_upper': P, 'drift': d, 'count': cnt})
    passing = [r for r in results if r['pass_A']]
    for r in passing:
        ev.row('pass_A.csv', r)
    return results, {'full_table': f'runs/{run_name}/screen.csv (regenerate with command.txt)',
                     'full_table_sha256': hashlib.sha256(full.read_bytes()).hexdigest(),
                     'screened': len(results), 'pass_A': len(passing),
                     'fast_vs_slow_control': {'jobs': len(order), 'mismatches': mismatches},
                     'min_U': min((r['U'] for r in results), default=None),
                     'S0': sum(r['S'] == 0 for r in results),
                     'S0_drifting': sum(r['S'] == 0 and r['drift'] for r in results)}


def admissible_row(J, tab):
    v = verify_gate(J, tab)
    ok = v['bijective'] and v['count_preserving'] and v['equivariant'] and v['degree'] <= 3 and v['inverse_degree'] <= 3
    return v, ok, v['degree'] <= 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-solutions', type=int, default=100_000)
    ap.add_argument('--family', choices=['octets', 'onsite-face'], default='octets')
    ap.add_argument('--workers', type=int, default=4)
    args = ap.parse_args()
    _cp_model()
    if args.family == 'onsite-face':
        return main_onsite(args)      # before any Evidence(...) so no other evidence directory is touched
    cert = {(r['block'], int(r['o'])): r['certificate'] == 'True'
            for r in csv.DictReader(open(EVIDENCE / 'p7-certificates' / 'certificates.csv'))}
    # Enumerate and check every block before any evidence is written: an incomplete enumeration or a failed
    # control stops the run with nothing written (pre-registered integrity rule).
    from p7_fredkin import CENTRAL, fredkin_table
    blocks = []
    for name, J in octets():
        sols, lt, status, complete = enumerate_block(J, args.max_solutions)
        print(name, status, len(sols), 'solutions', flush=True)
        if not complete:
            raise SystemExit(f'{name}: enumeration incomplete (status {status}, {len(sols)} solutions, '
                             f'cap {args.max_solutions}); no evidence written')
        found = {sol.tobytes() for sol in sols}
        fred = {(fredkin_table(J, mm, cond, t) & 1).astype(np.int64).tobytes()
                for mm in J if mm not in (IDENT, CENTRAL) for cond in ('eq', 'ne') for t in J if t not in K}
        if not fred <= found:
            raise SystemExit(f'positive control failed for {name}: a Fredkin gate is missing from the enumeration')
        blocks.append((name, J, sols, lt, status, len(fred)))
    ev = Evidence('p9-octet-cpsat', task='Loop 7: exhaustive octet search',
                  command='python research/experiments/p9_octet_cpsat.py',
                  seeds={'solver': 'ortools CP-SAT, enumerate_all_solutions, single worker (deterministic)',
                         'max_solutions': args.max_solutions, 'screen_workers': args.workers})
    summary, jobs = {}, []
    for name, J, sols, lt, status, nfred in blocks:
        admissible, interacting = 0, 0
        for i, f in enumerate(sols):
            tab = table_from_f(f, lt)
            v, ok, linear = admissible_row(J, tab)
            ev.row('solutions.csv', {'block': name, 'solution': i, **v, 'admissible': ok, 'plain_transport': linear})
            admissible += ok
            if ok and not linear:
                interacting += 1
                jobs += [(name, i, J, tab, o) for o in range(48) if not cert[(name, o)]]
        summary[name] = {'solver_status': status, 'enumeration_complete': True, 'solutions': len(sols),
                         'fredkin_gates_in_control': nfred, 'fredkin_control_passed': True,
                         'admissible': admissible, 'interacting_admissible': interacting,
                         'open_o': sum(not cert[(name, o)] for o in range(48))}
        print(name, summary[name], flush=True)
    results, screen_summary = run_screen(ev, 'p9-octet-cpsat', screen_octet, jobs, args.workers)
    summary['screen'] = screen_summary
    summary['candidates_passing_A'] = screen_summary['pass_A']
    print('digest', ev.finalize(summary)['results_digest'])


def main_onsite(args):
    """Onsite face gates (K-equivariant, degree <= 3), each composed with every crossing t and onsite o."""
    from p8_crossing import A2, CROSS, SPECS
    (name, J), = onsite_face()
    sols, lt, status, complete = enumerate_block(J, args.max_solutions, require_crossing=False)
    print(name, status, len(sols), 'solutions', flush=True)
    if not complete:
        raise SystemExit(f'onsite face: enumeration incomplete (status {status}, '
                         f'{len(sols)} solutions, cap {args.max_solutions}); no evidence written')
    # Positive control: the 128 loop-6 onsite quartet gates are K-equivariant and must all be found.
    idx = {g: i for i, g in enumerate(J)}
    found = {sol.tobytes() for sol in sols}
    A2POW = [C.G.power(A2, k) for k in range(4)]
    ctrl = set()
    for spec in SPECS:
        f = np.zeros(1 << len(J), dtype=np.int64)
        for w in range(1 << len(J)):
            q = [(w >> idx[g]) & 1 for g in A2POW]          # the quartet through the identity slot
            f[w] = C.apply_gate(tuple(q), spec)[0]
        ctrl.add(f.tobytes())
    if not ctrl <= found:
        raise SystemExit('positive control failed: a loop-6 onsite gate is missing from the enumeration')
    ev = Evidence('p9-onsite-face-cpsat', task='Loop 7: exhaustive onsite face search',
                  command='python research/experiments/p9_octet_cpsat.py --family onsite-face',
                  seeds={'solver': 'ortools CP-SAT, enumerate_all_solutions, single worker (deterministic)',
                         'max_solutions': args.max_solutions, 'screen_workers': args.workers})
    admissible, interacting, jobs = 0, 0, []
    for i, f in enumerate(sols):
        tab = table_from_f(f, lt)
        v, ok, linear = admissible_row(J, tab)
        ev.row('solutions.csv', {'solution': i, **v, 'admissible': ok, 'plain_relabel': linear})
        admissible += ok
        if ok and not linear:
            interacting += 1
            jobs += [(i, J, tab, t, o) for t in CROSS for o in range(48)]
    results, screen_summary = run_screen(ev, 'p9-onsite-face-cpsat', screen_onsite, jobs, args.workers)
    summary = {'solver_status': status, 'enumeration_complete': True, 'solutions': len(sols),
               'loop6_gates_in_control': len(ctrl), 'loop6_control_passed': True,
               'admissible': admissible, 'interacting_admissible': interacting,
               'screen': screen_summary, 'candidates_passing_A': screen_summary['pass_A']}
    print(summary, 'digest', ev.finalize(summary)['results_digest'])


if __name__ == '__main__':
    main()
