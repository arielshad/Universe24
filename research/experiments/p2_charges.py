"""T2.2-T2.4: exact search for conserved linear charges (research/p2/formulation.md).

    python research/experiments/p2_charges.py

Writes research/evidence/p2-charges/.

Rank argument used for sampled families. Every conserved charge c satisfies
every sampled row r·c = 0, so the null space of the sampled matrix contains
all conserved charges. Q (all ones) is conserved, so rank_Q(M) <= n - 1.
Rank over a prime field never exceeds rank over Q. If rank mod p = n - 1,
then rank_Q(M) = n - 1 and the null space is exactly span{Q}: a proof that no
other linear charge of that family is conserved. No floating point is used.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import sympy

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as c  # noqa: E402
from harness import Evidence  # noqa: E402
from universe24.model import EDGE_POWERS, ONSITE, TAB, G as GROUP, edge_gate  # noqa: E402

PRIME = 2_147_483_647  # 2^31 - 1; products stay below 2^63
SAMPLES = 2000
DENSITIES = (0.125, 0.25, 0.5, 0.75)
OINV = GROUP.inverses[ONSITE]
WORDS = [tuple((w >> k) & 1 for k in range(4)) for w in range(16)]


def quartet_types():
    seen, types = set(), []
    for g in range(48):
        if g in seen:
            continue
        members = tuple(TAB[g][p] for p in EDGE_POWERS)
        seen.update(members)
        types.append(members)
    assert len(types) == 12 and len(seen) == 48
    return types


def derived_constraints():
    """12 x 16 local identities, sum_j c'_{g_j} E(w)_j - c_{g_j} w_j = 0, c'_h = c_{h o^-1}."""
    rows = []
    for members in quartet_types():
        for w in WORDS:
            e = edge_gate(w)
            row = [0] * 48
            for j, g in enumerate(members):
                row[TAB[g][OINV]] += e[j]
                row[g] -= w[j]
            rows.append(row)
    return sympy.Matrix(rows)


def brute_force_constraints():
    """Independent route: Engine updates on single-quartet configurations at L = 3."""
    from universe24.model import edge_quartets
    L = 3
    eng = c.engine()
    rows = []
    for quartet in edge_quartets(L):
        if quartet[0][1] != 0:
            continue  # one representative quartet per channel type, rooted at node 0
        for w in WORDS:
            bits = np.zeros((48, L**3), dtype=np.int64)
            for (g, node), v in zip(quartet, w):
                bits[g, node] = v
            after = c.occupation(eng.step(c.prepare(bits, L)))
            rows.append([int(x) for x in after.sum(axis=1) - bits.sum(axis=1)])
    return sympy.Matrix(rows)


def rank_mod_p(rows, n):
    """Incremental Gaussian elimination over GF(p); returns rank."""
    pivots = {}  # column -> reduced row (numpy int64, pivot normalised to 1)
    for raw in rows:
        r = np.mod(np.asarray(raw, dtype=np.int64), PRIME)
        for col in sorted(pivots):
            if r[col]:
                r = np.mod(r - r[col] * pivots[col], PRIME)
        nz = np.flatnonzero(r)
        if nz.size:
            col = int(nz[0])
            inv = pow(int(r[col]), PRIME - 2, PRIME)
            pivots[col] = np.mod(r * inv, PRIME)
            if len(pivots) == n - 1:
                break
    return len(pivots)


def sampled_rows(L, ks, classes, rng):
    """Rows N_class,g(T^k z) - N_class,g(z) for random Boolean z, for every k in ks."""
    eng = c.engine()
    co = c.coords(L)
    label = (co[0] % 2) * 4 + (co[1] % 2) * 2 + (co[2] % 2) if classes == 8 else np.zeros(L**3, dtype=int)
    onehot = np.zeros((L**3, classes), dtype=np.int64)
    onehot[np.arange(L**3), label] = 1
    out = {k: [] for k in ks}
    for _ in range(SAMPLES):
        p = DENSITIES[int(rng.integers(len(DENSITIES)))]
        bits = (rng.random((48, L**3)) < p).astype(np.int64)
        base = (bits @ onehot).reshape(-1)
        state = c.prepare(bits, L)
        for k in range(1, max(ks) + 1):
            state = eng.step(state)
            if k in out:
                out[k].append((c.occupation(state) @ onehot).reshape(-1) - base)
    return out


def main():
    ev = Evidence('p2-charges', task='T2.2-T2.4', command='python research/experiments/p2_charges.py',
                  seeds={'family_uniform': {'default_rng': 5_000_001, 'L': 5, 'samples': SAMPLES,
                                            'densities': DENSITIES},
                         'family_sublattice': {'default_rng': 5_000_002, 'L': 6, 'samples': SAMPLES,
                                               'densities': DENSITIES},
                         'prime': PRIME})
    summary = {}

    # A. Exact single-update null space from the derived local identities.
    A = derived_constraints()
    null_a = A.nullspace()
    ones = sympy.Matrix([1] * 48)
    q_in = A * ones == sympy.zeros(A.rows, 1)
    summary['single_update_derived'] = {'equations': A.rows, 'unknowns': 48, 'rank': A.rank(),
                                        'nullspace_dim': len(null_a), 'Q_in_nullspace': bool(q_in),
                                        'nullspace_basis': [[str(x) for x in v] for v in null_a]}

    # B. Independent brute-force route through the Engine; compare row spaces exactly.
    B = brute_force_constraints()
    null_b = B.nullspace()
    same = A.rank() == B.rank() == sympy.Matrix.vstack(A, B).rank()
    summary['single_update_bruteforce'] = {'equations': B.rows, 'rank': B.rank(),
                                           'nullspace_dim': len(null_b),
                                           'row_spaces_identical_to_derived': bool(same)}

    # Vector-charge check on the natural proxy, for the record.
    vec = c.carrier_vectors()
    proxy_residual = [list(map(int, A * sympy.Matrix(vec[:, i].tolist()))) for i in range(3)]
    summary['natural_proxy_violates'] = any(any(x != 0 for x in r) for r in proxy_residual)

    # C. k-update maps (k = 1..6), uniform weights, L = 5: 48 unknowns.
    rng = np.random.default_rng(5_000_001)
    rows = sampled_rows(5, range(1, 7), 1, rng)
    fam = {}
    for k, rk in rows.items():
        r = rank_mod_p(rk, 48)
        fam[k] = {'unknowns': 48, 'sampled_rows': len(rk), 'rank_mod_p': r,
                  'nullspace_is_Q_only': r == 47}
        ev.row('rank_table.csv', {'family': 'uniform', 'L': 5, 'k': k, 'unknowns': 48,
                                  'rows': len(rk), 'rank_mod_p': r, 'nullspace_is_Q_only': r == 47})
    summary['k_update_uniform'] = fam

    # D. Sublattice-dependent weights (x,y,z mod 2), L = 6: 384 unknowns.
    rng = np.random.default_rng(5_000_002)
    rows = sampled_rows(6, range(1, 7), 8, rng)
    fam = {}
    for k, rk in rows.items():
        r = rank_mod_p(rk, 384)
        fam[k] = {'unknowns': 384, 'sampled_rows': len(rk), 'rank_mod_p': r,
                  'nullspace_is_Q_only': r == 383}
        ev.row('rank_table.csv', {'family': 'sublattice', 'L': 6, 'k': k, 'unknowns': 384,
                                  'rows': len(rk), 'rank_mod_p': r, 'nullspace_is_Q_only': r == 383})
    summary['k_update_sublattice'] = fam

    summary['answer_RQ2_linear_charges'] = (
        'no' if summary['single_update_derived']['nullspace_dim'] == 1
        and all(v['nullspace_is_Q_only'] for v in summary['k_update_uniform'].values())
        and all(v['nullspace_is_Q_only'] for v in summary['k_update_sublattice'].values())
        else 'see families')
    manifest = ev.finalize(summary)
    import json
    print(json.dumps({k: v for k, v in summary.items() if k != 'single_update_derived'} |
                     {'single_update_derived': {k: v for k, v in summary['single_update_derived'].items()
                                                if k != 'nullspace_basis'}}, indent=1))
    print('basis', summary['single_update_derived']['nullspace_basis'][:3])
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
