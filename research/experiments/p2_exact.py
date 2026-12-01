"""T2.4 (confirmation step): exact characterisation of linear charges.

    python research/experiments/p2_exact.py

The sampled ranks in p2_charges.py give an UPPER bound on the dimension of
conserved linear charges for T^k. This script gives an exact LOWER bound:

1. Solve the exact local identities F_c∘T = F_d (pairs c, d) quartet by
   quartet. Those c form S1, the charges whose one-update image is again
   linear, and d = M c.
2. Shrink S1 to the largest M-invariant subspace W. On W, T acts as the
   exact rational matrix M, so F_c∘T^k = F_{M^k c} and conservation under T^k
   is the exact linear condition (M^k - I) c = 0.
3. Compare dim ker(M^k - I) on W with the sampled upper bound. Equal
   dimensions characterise the conserved linear charges exactly.

It also decomposes the conserved charges of the uniform family under the
binary octahedral group to test for a vector (momentum-like) component, and
identifies the coset structure of the extra single-update charge.

Writes research/evidence/p2-exact/.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import sympy
from sympy.polys.matrices import DomainMatrix
from sympy import QQ

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as c  # noqa: E402
from harness import Evidence  # noqa: E402
from p2_charges import WORDS, quartet_types  # noqa: E402
from universe24.model import EDGE_ROOT, FRAMES, ONSITE, TAB, TURN, G as GROUP, edge_gate  # noqa: E402

OINV = GROUP.inverses[ONSITE]


def axis_of(g):
    return next(i for i, v in enumerate(FRAMES[g]) if v)


def build_pair_constraints(classes):
    """Rows over unknowns (c, d), each of size 48*classes, for F_c∘T = F_d."""
    n = 48 * classes
    rows = []
    for members in quartet_types():
        root = members[0]
        ax = axis_of(root)
        for base in range(classes):
            site_class = []
            for j in range(4):
                if classes == 1 or j % 2 == 0:
                    site_class.append(base)
                else:
                    bits = [(base >> 2) & 1, (base >> 1) & 1, base & 1]
                    bits[ax] ^= 1
                    site_class.append(bits[0] * 4 + bits[1] * 2 + bits[2])
            for w in WORDS:
                e = edge_gate(w)
                row = [0] * (2 * n)
                for j, g in enumerate(members):
                    row[TAB[g][OINV] * classes + site_class[j]] += e[j]
                    row[n + g * classes + site_class[j]] -= w[j]
                rows.append(row)
    return rows, n


def nullspace_qq(rows, ncols):
    dm = DomainMatrix([[QQ(v) for v in r] for r in rows], (len(rows), ncols), QQ)
    ns = dm.nullspace().to_Matrix()  # rows are basis vectors
    return [ns.row(i).T for i in range(ns.rows)]


def invariant_subspace(rows, n):
    basis = nullspace_qq(rows, 2 * n)
    if not basis:
        return sympy.zeros(n, 0), sympy.zeros(n, 0)
    C = sympy.Matrix.hstack(*[b[:n, 0] for b in basis])
    D = sympy.Matrix.hstack(*[b[n:, 0] for b in basis])
    # c determines d uniquely (c = 0 forces d = 0), so M is well defined on col(C).
    W = C.columnspace()
    W = sympy.Matrix.hstack(*W) if W else sympy.zeros(n, 0)
    while True:
        if W.shape[1] == 0:
            return W, W
        # Coordinates of each W column in the (C, D) solution basis.
        coeff = C.solve_least_squares(W) if C.shape[1] > W.shape[1] else C.pinv() * W
        MW = D * coeff
        if not (C * coeff - W).is_zero_matrix:
            raise AssertionError('W left the solution span')
        stacked = sympy.Matrix.hstack(W, MW)
        if stacked.rank() == W.rank():
            return W, MW
        # Keep vectors v in W with M v in W: solve for the preimage subspace.
        aug = sympy.Matrix.hstack(MW, -W)
        ker = aug.nullspace()
        new = [W * k[:W.shape[1], 0] for k in ker]
        new = sympy.Matrix.hstack(*new).columnspace() if new else []
        W = sympy.Matrix.hstack(*new) if new else sympy.zeros(n, 0)


def matrix_on_W(W, MW):
    """Exact matrix A with M W = W A."""
    return (W.T * W).inv() * W.T * MW


def conserved_basis(W, A, k):
    ker = (A ** k - sympy.eye(A.shape[0])).nullspace()
    return [W * v for v in ker]


def vector_multiplicity(vectors):
    """Multiplicity of the 3-d rotation representation in span(vectors) under left 2O action."""
    if not vectors:
        return 0
    V = sympy.Matrix.hstack(*vectors)
    P = V * (V.T * V).inv() * V.T  # orthogonal projector onto the span
    total = sympy.Integer(0)
    for k in range(48):
        perm = sympy.zeros(48, 48)
        for g in range(48):
            perm[TAB[k][g], g] = 1
        chi_v = (P * perm).trace()
        chi_vec = sum(GROUP.rotations[k][i][i] for i in range(3))
        total += chi_v * chi_vec
    return total / 48


def verify_on_lattice(vectors, k, classes, L, samples, seed):
    if not vectors:
        return True
    eng = c.engine()
    rng = np.random.default_rng(seed)
    co = c.coords(L)
    label = (co[0] % 2) * 4 + (co[1] % 2) * 2 + (co[2] % 2) if classes == 8 else np.zeros(L**3, dtype=int)
    onehot = np.zeros((L**3, classes), dtype=np.int64)
    onehot[np.arange(L**3), label] = 1
    cs = [np.array([int(sympy.fraction(x)[0]) * (1 if sympy.fraction(x)[1] == 1 else 0) or 0 for x in v])
          for v in vectors]
    # Scale every vector to integers exactly.
    ints = []
    for v in vectors:
        den = sympy.ilcm(*[sympy.fraction(x)[1] for x in v]) if v.shape[0] else 1
        ints.append(np.array([int(x * den) for x in v], dtype=object))
    for _ in range(samples):
        bits = (rng.random((48, L**3)) < rng.choice([0.125, 0.25, 0.5, 0.75])).astype(np.int64)
        before = (bits @ onehot).reshape(-1).astype(object)
        state = c.prepare(bits, L)
        for _ in range(k):
            state = eng.step(state)
        after = (c.occupation(state) @ onehot).reshape(-1).astype(object)
        if any(int((iv * (after - before)).sum()) != 0 for iv in ints):
            return False
    return True


def main():
    ev = Evidence('p2-exact', task='T2.4', command='python research/experiments/p2_exact.py',
                  seeds={'verification_uniform': {'default_rng': 5_100_000, 'L': 7, 'samples': 200},
                         'verification_sublattice': {'default_rng': 5_200_000, 'L': 6, 'samples': 100}})
    sampled = json.loads((c.Path(__file__).resolve().parents[1] / 'evidence' / 'p2-charges' / 'summary.json').read_text()) \
        if hasattr(c, 'Path') else None
    from pathlib import Path as _P
    sampled = json.loads((_P(__file__).resolve().parents[1] / 'evidence' / 'p2-charges' / 'summary.json').read_text())
    summary = {}

    # Coset structure of the extra single-update charge.
    sub = sorted({0} | {TAB[a][b] for a in range(48) for b in range(48)
                        if a in _two_t() and b in _two_t()})
    two_t = _two_t()
    summary['binary_tetrahedral'] = {
        'order': len(two_t), 'is_subgroup': all(TAB[a][b] in two_t for a in two_t for b in two_t),
        'edge_root_in_2T': EDGE_ROOT in two_t, 'onsite_in_2T': ONSITE in two_t, 'turn_in_2T': TURN in two_t,
        'channels_2T': sorted(two_t)}

    for family, classes, L, samples, seed in (('uniform', 1, 7, 200, 5_100_000),
                                              ('sublattice', 8, 6, 100, 5_200_000)):
        rows, n = build_pair_constraints(classes)
        W, MW = invariant_subspace(rows, n)
        A = matrix_on_W(W, MW) if W.shape[1] else sympy.zeros(0, 0)
        order = next((k for k in range(1, 13) if W.shape[1] and A ** k == sympy.eye(A.shape[0])), None)
        fam = {'unknowns': n, 'linear_invariant_subspace_dim': W.shape[1], 'order_of_T_on_W': order, 'k': {}}
        key = 'k_update_uniform' if classes == 1 else 'k_update_sublattice'
        for k in range(1, 7):
            basis = conserved_basis(W, A, k) if W.shape[1] else []
            upper = n - sampled[key][str(k)]['rank_mod_p']
            exact = len(basis) == upper
            ok = verify_on_lattice(basis, k, classes, L, samples if k in (1, 3, 6) else 20, seed + k)
            vec = vector_multiplicity(basis) if classes == 1 else None
            fam['k'][k] = {'lower_bound_dim': len(basis), 'sampled_upper_bound_dim': upper,
                           'exactly_characterised': exact, 'lattice_verification_passed': ok,
                           'vector_rep_multiplicity': None if vec is None else str(vec)}
            ev.row('charges.csv', {'family': family, 'k': k, 'lower_bound_dim': len(basis),
                                   'sampled_upper_bound_dim': upper, 'exact': exact,
                                   'verified_on_lattice': ok,
                                   'vector_rep_multiplicity': '' if vec is None else str(vec)})
            if classes == 1:
                ev.write_json(f'basis_uniform_k{k}.json', [[str(x) for x in v] for v in basis])
            print(family, k, len(basis), upper, ok, vec, flush=True)
        summary[family] = fam
    manifest = ev.finalize(summary)
    print('digest', manifest['results_digest'])


def _two_t():
    """The unique index-2 subgroup of 2O, generated by all squares."""
    squares = {TAB[g][g] for g in range(48)}
    group = set(squares)
    while True:
        more = {TAB[a][b] for a in group for b in group} | group
        if more == group:
            return group
        group = more


if __name__ == '__main__':
    main()
