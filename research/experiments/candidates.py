"""Candidate laws for the P4 design screen (research/p4/preregistration.md).

A candidate is the current template (`universe24/model.py`: quartet gate with
the three-occupation hold, then an onsite relabelling) with a different edge
root h and onsite element o. These functions only build and measure
candidates for the screen. They are not installed, add no CLI option and
never replace the one built-in law; a passing candidate is a proposal.
"""
from __future__ import annotations

import itertools
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
import sympy
from sympy import QQ
from sympy.polys.matrices import DomainMatrix

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from universe24.algebra.group_2o import group  # noqa: E402
from universe24.core import GearType, State, Tensor  # noqa: E402
from universe24.core.symmetry import require_equivariant  # noqa: E402
from universe24.model import EDGE_ROOT, FORWARD, INVERSE, ONSITE, ZERO, edge_gate  # noqa: E402

G = group()
TAB = G.multiplication
INV = G.inverses
FRAMES = tuple(tuple(r[i][0] for i in range(3)) for r in G.rotations)
R = [np.array(G.rotations[k], dtype=np.int64) for k in range(48)]
WORDS = [tuple((w >> k) & 1 for k in range(4)) for w in range(16)]
PRIME = 2_147_483_647
CURRENT = (EDGE_ROOT, ONSITE)


# ------------------------------------------------------------ edge gates ---
# A gate is a spec (a1, a2adj, a2opp, a3): the sigma-power applied on each
# sigma-orbit of words (P5). sigma^k moves the value at slot j to slot j+k,
# so the current gate (hold three-occupied, rotate the rest) is (1, 1, 1, 0).
BASE_GATE = (1, 1, 1, 0)


def shift(w, k):
    k %= 4
    return tuple(w[(j - k) % 4] for j in range(4))


def orbit_kind(w):
    n = sum(w)
    if n in (0, 4):
        return None
    if n == 1:
        return 0
    if n == 3:
        return 3
    return 2 if w in ((1, 0, 1, 0), (0, 1, 0, 1)) else 1


@lru_cache(maxsize=None)
def gate_table(spec):
    table = {}
    for w in WORDS:
        kind = orbit_kind(w)
        table[w] = w if kind is None else shift(w, spec[kind])
    assert sorted(table.values()) == sorted(WORDS), 'gate is not a permutation'
    return table


@lru_cache(maxsize=None)
def inverse_table(spec):
    return {v: k for k, v in gate_table(spec).items()}


def apply_gate(w, spec=BASE_GATE, inverse=False):
    return (inverse_table(spec) if inverse else gate_table(spec))[tuple(w)]


def multilinear(spec, inverse=False):
    """Integer multilinear coefficients of output slot 0 (Moebius transform)."""
    tab = inverse_table(spec) if inverse else gate_table(spec)
    f = {}
    for w in WORDS:
        f[w] = tab[w][0]
    coeff = {}
    for S in range(16):
        subset = tuple(k for k in range(4) if (S >> k) & 1)
        total = 0
        for T in range(16):
            if T & ~S:
                continue
            sub = tuple((T >> k) & 1 for k in range(4))
            total += (-1) ** (len(subset) - bin(T).count('1')) * f[sub]
        if total:
            coeff[subset] = total
    return coeff


def gate_degree(spec):
    return max(max((len(k) for k in multilinear(spec, inv)), default=0) for inv in (False, True))


def gate_commutes_with_shift(spec):
    tab = gate_table(spec)
    return all(tab[shift(w, 1)] == shift(tab[w], 1) for w in WORDS)


def gate_family():
    return [(a1, a2, b2, a3) for a1 in (1, 3) for a2 in range(4) for b2 in range(2) for a3 in range(4)]


def edge_roots():
    return tuple(g for g in range(48) if G.power(g, 2) == G.central and FRAMES[g] == (-1, 0, 0))


def powers(h):
    return tuple(G.power(h, k) for k in range(4))


def quartet_types(h):
    seen, types = set(), []
    for g in range(48):
        if g in seen:
            continue
        members = tuple(TAB[g][p] for p in powers(h))
        seen.update(members)
        types.append(members)
    assert len(types) == 12 and len(seen) == 48
    return types


def uniform_rows(h, o, spec=BASE_GATE):
    """Exact local identities for conserved c in Q^48 (k = 1)."""
    oi = INV[o]
    rows = []
    for members in quartet_types(h):
        for w in WORDS:
            e = apply_gate(w, spec)
            row = [0] * 48
            for j, g in enumerate(members):
                row[TAB[g][oi]] += e[j]
                row[g] -= w[j]
            rows.append(row)
    return rows


def sublattice_rows(h, o, spec=BASE_GATE):
    """Exact local identities for conserved c in Q^(48*8), parity classes x,y,z mod 2."""
    oi = INV[o]
    rows = []
    for members in quartet_types(h):
        ax = next(i for i, v in enumerate(FRAMES[members[0]]) if v)
        for base in range(8):
            cls = []
            for j in range(4):
                if j % 2 == 0:
                    cls.append(base)
                else:
                    b = [(base >> 2) & 1, (base >> 1) & 1, base & 1]
                    b[ax] ^= 1
                    cls.append(b[0] * 4 + b[1] * 2 + b[2])
            for w in WORDS:
                e = apply_gate(w, spec)
                row = [0] * 384
                for j, g in enumerate(members):
                    row[TAB[g][oi] * 8 + cls[j]] += e[j]
                    row[g * 8 + cls[j]] -= w[j]
                rows.append(row)
    return rows


def nullspace_exact(rows, n):
    dm = DomainMatrix([[QQ.from_sympy(sympy.sympify(v)) for v in r] for r in rows], (len(rows), n), QQ)
    ns = dm.nullspace().to_Matrix()
    return [ns.row(i).T for i in range(ns.rows)]


def rank_mod_p(rows):
    """Dense Gaussian elimination over GF(p)."""
    M = np.mod(np.array(rows, dtype=np.int64), PRIME)
    rank, nrows, ncols = 0, M.shape[0], M.shape[1]
    for col in range(ncols):
        piv = np.flatnonzero(M[rank:, col])
        if piv.size == 0:
            continue
        p = rank + int(piv[0])
        M[[rank, p]] = M[[p, rank]]
        inv = pow(int(M[rank, col]), PRIME - 2, PRIME)
        M[rank] = np.mod(M[rank] * inv, PRIME)
        others = np.flatnonzero(M[:, col])
        others = others[others != rank]
        if others.size:
            M[others] = np.mod(M[others] - np.outer(M[others, col], M[rank]) % PRIME, PRIME)
        rank += 1
        if rank == nrows:
            break
    return rank


@lru_cache(maxsize=1)
def vector_triple_basis():
    """Basis of all triples (c^1,c^2,c^3) on 48 channels with c^i[k g] = sum_j R_k[i][j] c^j[g]."""
    rows = []
    for k in range(48):
        for i in range(3):
            for g in range(48):
                row = [0] * 144
                row[i * 48 + TAB[k][g]] += 1
                for j in range(3):
                    row[j * 48 + g] -= int(R[k][i][j])
                rows.append(row)
    basis = nullspace_exact(rows, 144)
    return [[b[i * 48:(i + 1) * 48, 0] for i in range(3)] for b in basis]


def vector_charges(urows):
    """Number of independent conserved vector triples (exact)."""
    B = vector_triple_basis()
    A = sympy.Matrix(urows)
    rows = []
    for i in range(3):
        cols = [A * B[a][i] for a in range(len(B))]
        M = sympy.Matrix.hstack(*cols)
        rows.extend(M.tolist())
    return len(nullspace_exact(rows, len(B)))


def drift(h, o, spec=BASE_GATE):
    """Carrier velocity over its cycle for every channel; s = h^a o^-1 with a the lone-carrier power."""
    s = TAB[G.power(h, spec[0])][INV[o]]
    m = next(k for k in range(1, 13) if np.array_equal(np.linalg.matrix_power(R[s], k), np.eye(3, dtype=np.int64)))
    v = []
    for g in range(48):
        total = np.zeros(3, dtype=np.int64)
        Rs = np.eye(3, dtype=np.int64)
        for _ in range(m):
            total += R[g] @ Rs @ np.array([1, 0, 0])
            Rs = Rs @ R[s]
        v.append(total)
    v = np.array(v)  # displacement over m updates
    speed2 = (v * v).sum(axis=1)
    a4 = None
    if speed2.sum():
        a4 = float(((v ** 4).sum() / (speed2 ** 2).sum()) - 0.6)
    return {'s': s, 'cycle': m, 'drift_per_update': float(np.sqrt(speed2.mean())) / m,
            'velocity_set_A4': a4, 'all_channels_drift': bool(np.all(speed2 > 0))}


def in_two_t():
    squares = {TAB[g][g] for g in range(48)}
    grp = set(squares)
    while True:
        more = {TAB[a][b] for a in grp for b in grp} | grp
        if more == grp:
            return grp
        grp = more


# ---------------------------------------------------------------- Stage B ---

def prototypes(spec):
    fwd = tuple((c, k) for k, c in sorted(multilinear(spec).items()))
    inv = tuple((c, k) for k, c in sorted(multilinear(spec, inverse=True).items()))
    return fwd, inv


def candidate_tensor(h, o, spec=BASE_GATE):
    """The current template's cubic tensor with edge root h, onsite o and edge gate spec."""
    FORWARD, INVERSE = prototypes(spec)
    if max(len(m) for _, m in FORWARD + INVERSE) > 3:
        raise ValueError('gate needs degree > 3')
    eps = powers(h)
    terms = []
    for target in range(48):
        forward_root = TAB[target][o]
        forward_vars = [(TAB[forward_root][p], ZERO if k % 2 == 0 else FRAMES[forward_root], 'b')
                        for k, p in enumerate(eps)]
        inverse_vars = [(TAB[TAB[target][p]][INV[o]], ZERO if k % 2 == 0 else FRAMES[target], 'b')
                        for k, p in enumerate(eps)]
        for prototype, variables in ((FORWARD, forward_vars), (INVERSE, inverse_vars)):
            for coefficient, monomial in prototype:
                factors = [variables[k] for k in monomial]
                for keep in itertools.product((False, True), repeat=len(factors)):
                    terms.append((target, 3 * coefficient * (-1) ** (len(factors) - sum(keep)),
                                  [v for v, use in zip(factors, keep) if use]))
        terms.append((target, 6, []))
    tensor = Tensor([GearType(f'cand_g{g:02d}', 'official') for g in range(48)], terms, strict_support=True)
    require_equivariant(tensor)
    return tensor


@lru_cache(maxsize=32)
def candidate_quartets(h, L):
    out, seen = [], set()
    eps = powers(h)
    for g in range(48):
        for site in range(L**3):
            if (g, site) in seen:
                continue
            xyz = np.unravel_index(site, (L, L, L))
            nb = int(np.ravel_multi_index(tuple((xyz[k] + FRAMES[g][k]) % L for k in range(3)), (L, L, L)))
            q = tuple((TAB[g][p], site if j % 2 == 0 else nb) for j, p in enumerate(eps))
            seen.update(q)
            out.append(q)
    arr = np.array(out, dtype=np.int64)
    arr.setflags(write=False)
    return arr


@lru_cache(maxsize=None)
def _lookup(spec, inverse):
    tab = inverse_table(spec) if inverse else gate_table(spec)
    arr = np.zeros((16, 4), dtype=np.int64)
    for w, v in tab.items():
        arr[w[0] + 2 * w[1] + 4 * w[2] + 8 * w[3]] = v
    return arr


def candidate_sector_map(bits, L, h, o, inverse=False, spec=BASE_GATE):
    """Independent oracle for the candidate on Boolean occupation (no tensor)."""
    q = candidate_quartets(h, L)
    ch, nd = q[:, :, 0], q[:, :, 1]
    x = np.asarray(bits, dtype=np.int64)
    if inverse:
        x = x[[TAB[g][INV[o]] for g in range(48)]]
    words = x[ch, nd]
    code = words[:, 0] + 2 * words[:, 1] + 4 * words[:, 2] + 8 * words[:, 3]
    new = _lookup(spec, inverse)[code]
    out = x.copy()
    out[ch, nd] = new
    if not inverse:
        out = out[[TAB[g][o] for g in range(48)]]
    return out


def candidate_prepare(bits, L, h, o, spec=BASE_GATE):
    values = np.asarray(bits, dtype=np.int64) + 1
    a = candidate_sector_map(bits, L, h, o, inverse=True, spec=spec) + 1
    return State(L, a, values, np.ones((48, L**3), dtype=np.int64))


def candidate_free_step(bits, L, h, o, spec=BASE_GATE):
    """Free transport: every word moves like a lone carrier (sigma^a1); same relabelling."""
    q = candidate_quartets(h, L)
    ch, nd = q[:, :, 0], q[:, :, 1]
    x = np.asarray(bits, dtype=np.int64)
    out = x.copy()
    out[ch, nd] = np.roll(x[ch, nd], spec[0], axis=1)
    return out[[TAB[g][o] for g in range(48)]]
