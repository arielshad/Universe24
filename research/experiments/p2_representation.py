"""S1.1 / S2.2: exact 2O representation content of every conserved charge space.

    python research/experiments/p2_representation.py

The joint action is (A_k v)[k*g, R_k x] = v[g, x] (`universe24/core/symmetry.py`).
A charge triple (c^1, c^2, c^3) is a *vector* charge iff
F^i(A_m z) = sum_j R_m[i][j] F^j(z) for every m in 2O. Writing F_c(A_m z) as
F_{c∘π_m}(z), this is the exact linear system c^i∘π_m = sum_j R_m[i][j] c^j,
solved here with sympy. The solution dimension is the multiplicity of the
vector representation T1. A positive control (the natural momentum proxy,
which is a vector by construction) must give multiplicity 1.

Also reported: the full decomposition into irreducibles of the rotation group
O (A1, A2, E, T1, T2) from exact characters, translation behaviour of every
vector charge, and an Engine check that the staggered vector charge is
conserved at L = 6 and L = 8.

Writes research/evidence/p2-representation/.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import sympy

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as c  # noqa: E402
from harness import EVIDENCE, Evidence  # noqa: E402
from p2_exact import (_two_t, build_pair_constraints, conserved_basis,  # noqa: E402
                      invariant_subspace, matrix_on_W)
from universe24.model import FRAMES, TAB, G as GROUP  # noqa: E402

R = [np.array(GROUP.rotations[k], dtype=int) for k in range(48)]
CENTRAL = GROUP.central


def rotation_class(m):
    t = int(np.trace(m))
    if t == 3:
        return 'I'
    if t == 0:
        return 'C3'
    if t == 1:
        return 'C4'
    return 'C2' if np.count_nonzero(m - np.diag(np.diag(m))) == 0 else "C2'"


CHAR = {  # character table of O on its five classes
    'A1': {'I': 1, 'C3': 1, 'C2': 1, 'C4': 1, "C2'": 1},
    'A2': {'I': 1, 'C3': 1, 'C2': 1, 'C4': -1, "C2'": -1},
    'E': {'I': 2, 'C3': -1, 'C2': 2, 'C4': 0, "C2'": 0},
    'T1': {'I': 3, 'C3': 0, 'C2': -1, 'C4': 1, "C2'": -1},
    'T2': {'I': 3, 'C3': 0, 'C2': -1, 'C4': -1, "C2'": 1},
}
DIM = {'A1': 1, 'A2': 1, 'E': 2, 'T1': 3, 'T2': 3}


def parity_perm(k):
    """sigma -> |R_k| sigma (mod 2) on the 8 parity classes x,y,z mod 2."""
    P = np.abs(R[k])
    out = []
    for s in range(8):
        v = np.array([(s >> 2) & 1, (s >> 1) & 1, s & 1])
        w = P @ v % 2
        out.append(int(w[0] * 4 + w[1] * 2 + w[2]))
    return out


def class_permutation(labels):
    """labels[(g, sigma)] -> class; returns pi_k on classes, checking well-definedness."""
    n = int(labels.max()) + 1
    perms = []
    for k in range(48):
        pp = parity_perm(k)
        pi = {}
        for g in range(48):
            for s in range(labels.shape[1]):
                src = int(labels[g, s])
                dst = int(labels[TAB[k][g], pp[s] if labels.shape[1] == 8 else s])
                if pi.setdefault(src, dst) != dst:
                    raise AssertionError('2O action does not permute the conserved classes')
        perms.append([pi[i] for i in range(n)])
    return perms


def decompose(perms):
    """Decompose the permutation representation on classes (character = fixed points)."""
    chi = [sum(1 for i, j in enumerate(p) if i == j) for p in perms]
    mult = {}
    for name, table in CHAR.items():
        mult[name] = sympy.Rational(sum(chi[k] * table[rotation_class(R[k])] for k in range(48)), 48)
    spinor = len(perms[0]) - sum(mult[n] * DIM[n] for n in mult)
    return {k: str(v) for k, v in mult.items()}, str(spinor), chi


def vector_triples(perms):
    """Exact solutions of c^i∘π_m = Σ_j R_m[i][j] c^j over class functions."""
    n = len(perms[0])
    rows = []
    for m in range(48):
        for i in range(3):
            for cl in range(n):
                row = [0] * (3 * n)
                row[i * n + perms[m][cl]] += 1
                for j in range(3):
                    row[j * n + cl] -= int(R[m][i][j])
                rows.append(row)
    return sympy.Matrix(rows).nullspace()


def labels_from_basis(basis, n_slots_per_channel):
    V = np.array(sympy.Matrix.hstack(*basis).tolist(), dtype=object)
    assert set(V.sum(axis=1)) == {1}, 'conserved basis is not a partition'
    lab = np.array([int(np.flatnonzero(V[i])[0]) for i in range(V.shape[0])])
    return lab.reshape(48, n_slots_per_channel)


def translate(bits, L, axis):
    return np.roll(bits.reshape(48, L, L, L), 1, axis=axis + 1).reshape(48, -1)


def charge(bits, L, labels, weights):
    co = c.coords(L)
    pc = (co[0] % 2) * 4 + (co[1] % 2) * 2 + (co[2] % 2)
    cls = labels[:, pc]
    return int(sum(int(weights[k]) * int(bits[cls == k].sum()) for k in range(len(weights))))


def main():
    ev = Evidence('p2-representation', task='S1.1, S2.2', command='python research/experiments/p2_representation.py',
                  seeds={'engine_check': {'default_rng': 5_400_000, 'L': [6, 8], 'states': 3, 'updates': 12}})
    two_t = _two_t()
    axis = [next(i for i, v in enumerate(FRAMES[g]) if v) for g in range(48)]
    summary = {}

    # Positive control: the natural proxy c_g = R_g(1,1,1) is a vector by construction.
    vec = c.carrier_vectors()
    ok = all(np.array_equal(vec[TAB[m][g]], R[m] @ vec[g]) for m in range(48) for g in range(48))
    summary['positive_control_proxy_is_vector'] = bool(ok)

    # Uniform family: k=1 classes = cosets of 2T; k=3 classes = (coset, axis).
    uni = {'k1': np.array([[0 if g in two_t else 1] for g in range(48)]),
           'k3': np.array([[(0 if g in two_t else 3) + axis[g]] for g in range(48)])}
    for name, lab in uni.items():
        perms = class_permutation(lab)
        mult, spin, chi = decompose(perms)
        trip = vector_triples(perms)
        summary[f'uniform_{name}'] = {'dim': int(lab.max()) + 1, 'decomposition': mult,
                                      'spinor_dim': spin, 'vector_triples': len(trip)}
        ev.row('decompositions.csv', {'family': 'uniform', 'space': name, 'dim': int(lab.max()) + 1, **mult,
                                      'spinor_dim': spin, 'vector_triples': len(trip)})

    # Sublattice family (even L): exact conserved classes for k = 1 and k = 3.
    rows, n = build_pair_constraints(8)
    W, MW = invariant_subspace(rows, n)
    A = matrix_on_W(W, MW)
    for k in (1, 3):
        lab = labels_from_basis(conserved_basis(W, A, k), 8)
        perms = class_permutation(lab)
        mult, spin, chi = decompose(perms)
        trip = vector_triples(perms)
        ncls = int(lab.max()) + 1
        # Translation-invariant class functions: constant on orbits of the three unit translations.
        tperm = []
        for ax in range(3):
            pi = {}
            for g in range(48):
                for s in range(8):
                    bits = [(s >> 2) & 1, (s >> 1) & 1, s & 1]
                    bits[ax] ^= 1
                    pi[int(lab[g, s])] = int(lab[g, bits[0] * 4 + bits[1] * 2 + bits[2]])
            tperm.append([pi[i] for i in range(ncls)])
        inv_rows = []
        for t in tperm:
            for cl in range(ncls):
                row = [0] * ncls
                row[cl] += 1
                row[t[cl]] -= 1
                inv_rows.append(row)
        inv = sympy.Matrix(inv_rows).nullspace()
        # T1 content of the translation-invariant subspace: vector triples whose components are invariant.
        trip_inv = 0
        if trip:
            rows_t = []
            for m in range(48):
                for i in range(3):
                    for cl in range(ncls):
                        row = [0] * (3 * ncls)
                        row[i * ncls + perms[m][cl]] += 1
                        for j in range(3):
                            row[j * ncls + cl] -= int(R[m][i][j])
                        rows_t.append(row)
            for i in range(3):
                for t in tperm:
                    for cl in range(ncls):
                        row = [0] * (3 * ncls)
                        row[i * ncls + cl] += 1
                        row[i * ncls + t[cl]] -= 1
                        rows_t.append(row)
            trip_inv = len(sympy.Matrix(rows_t).nullspace())
        entry = {'classes': ncls, 'decomposition': mult, 'spinor_dim': spin,
                 'vector_triples': len(trip), 'translation_invariant_dim': len(inv),
                 'vector_triples_translation_invariant': trip_inv}
        ev.row('decompositions.csv', {'family': 'sublattice', 'space': f'k{k}', 'dim': ncls, **mult,
                                      'spinor_dim': spin, 'vector_triples': len(trip)})
        if k == 1 and trip:
            t0 = trip[0]
            den = sympy.ilcm(*[sympy.fraction(x)[1] for x in t0])
            Cmat = np.array([[int(t0[i * ncls + cl] * den) for cl in range(ncls)] for i in range(3)])
            g = int(np.gcd.reduce(np.abs(Cmat).ravel()))
            Cmat //= g
            entry['staggered_vector_weights'] = Cmat.tolist()
            # Engine check: conserved at L = 6 and L = 8; sign flips under unit translations.
            rng = np.random.default_rng(5_400_000)
            eng = c.engine()
            conserved, flips = True, {}
            for L in (6, 8):
                for _ in range(3):
                    bits = (rng.random((48, L**3)) < 0.5).astype(np.int64)
                    P0 = [charge(bits, L, lab, Cmat[i]) for i in range(3)]
                    s = c.prepare(bits, L)
                    for t in range(12):
                        s = eng.step(s)
                        P = [charge(c.occupation(s), L, lab, Cmat[i]) for i in range(3)]
                        conserved &= P == P0
                    ev.row('staggered_vector_check.csv', {'L': L, 'P0': P0, 'P_after_12': P,
                                                         'conserved': P == P0})
                    for ax in range(3):
                        Pt = [charge(translate(bits, L, ax), L, lab, Cmat[i]) for i in range(3)]
                        flips.setdefault(ax, []).append([Pt[i] == -P0[i] for i in range(3)])
            entry['staggered_vector_conserved_engine'] = bool(conserved)
            entry['component_sign_flip_under_unit_translation'] = {
                'xyz'[ax]: [all(r[i] for r in v) for i in range(3)] for ax, v in flips.items()}
        summary[f'sublattice_k{k}'] = entry
        print(k, entry, flush=True)
    summary['answer'] = ('no translation-invariant vector charge; a staggered (sublattice) vector charge exists on even L'
                         if summary['sublattice_k1']['vector_triples'] and
                         not summary['sublattice_k1']['vector_triples_translation_invariant']
                         else 'see entries')
    manifest = ev.finalize(summary)
    print(json.dumps({k: v for k, v in summary.items() if not k.startswith('sublattice')}, indent=1))
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
