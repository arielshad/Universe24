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


def uniform_rows(h, o):
    """Exact local identities for conserved c in Q^48 (k = 1)."""
    oi = INV[o]
    rows = []
    for members in quartet_types(h):
        for w in WORDS:
            e = edge_gate(w)
            row = [0] * 48
            for j, g in enumerate(members):
                row[TAB[g][oi]] += e[j]
                row[g] -= w[j]
            rows.append(row)
    return rows


def sublattice_rows(h, o):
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
                e = edge_gate(w)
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


def drift(h, o):
    """Carrier velocity over its cycle for every channel; s = h o^-1."""
    s = TAB[h][INV[o]]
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

def candidate_tensor(h, o):
    """The current template's 672-term cubic tensor with edge root h and onsite o."""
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


def candidate_sector_map(bits, L, h, o, inverse=False):
    """Independent oracle for the candidate on Boolean occupation (no tensor)."""
    q = candidate_quartets(h, L)
    ch, nd = q[:, :, 0], q[:, :, 1]
    x = np.asarray(bits, dtype=np.int64)
    if inverse:
        x = x[[TAB[g][INV[o]] for g in range(48)]]
    words = x[ch, nd]
    held = words.sum(axis=1) == 3
    rolled = np.roll(words, -1 if inverse else 1, axis=1)
    new = np.where(held[:, None], words, rolled)
    out = x.copy()
    out[ch, nd] = new
    if not inverse:
        out = out[[TAB[g][o] for g in range(48)]]
    return out


def candidate_prepare(bits, L, h, o):
    values = np.asarray(bits, dtype=np.int64) + 1
    a = candidate_sector_map(bits, L, h, o, inverse=True) + 1
    return State(L, a, values, np.ones((48, L**3), dtype=np.int64))


def candidate_free_step(bits, L, h, o):
    """Free transport for the candidate: same hops and relabelling, no hold."""
    q = candidate_quartets(h, L)
    ch, nd = q[:, :, 0], q[:, :, 1]
    x = np.asarray(bits, dtype=np.int64)
    out = x.copy()
    out[ch, nd] = np.roll(x[ch, nd], 1, axis=1)
    return out[[TAB[g][o] for g in range(48)]]
