"""T2.4 (interpretation): exact decoupling structure of the current law.

    python research/experiments/p2_structure.py

Turns the extra conserved charges found by p2_exact.py into explicit,
Engine-checked statements:

S1  The channels split into the two cosets of the binary tetrahedral group 2T
    (the unique index-2 subgroup of 2O). The edge root h and onsite turn o lie
    in 2T, so quartets {g h^j} and the relabelling g -> g o never cross a coset:
    the 48-channel law is two non-interacting 24-channel copies, on any L.
S2  The period-3 charges are the occupation counts per (coset, frame axis); the
    turn cycles x -> y -> z, the edge stage preserves the axis.
S3  With slot labels (channel, x mod 2, y mod 2, z mod 2) the slots split into
    8 invariant classes (6 channels per node in each). On even L the law is 8
    non-interacting subsystems. On odd L the labels are inconsistent only at
    the periodic seam, so the classes exchange occupation only across it.

Writes research/evidence/p2-structure/.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import sympy

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as c  # noqa: E402
from harness import Evidence  # noqa: E402
from p2_exact import (_two_t, build_pair_constraints, conserved_basis,  # noqa: E402
                      invariant_subspace, matrix_on_W)
from universe24.model import EDGE_ROOT, FRAMES, ONSITE, TAB, TURN  # noqa: E402

AXIS = [next(i for i, v in enumerate(FRAMES[g]) if v) for g in range(48)]


def slot_classes():
    """Exact class label (0..7) for each (channel, parity class) slot."""
    rows, n = build_pair_constraints(8)
    W, MW = invariant_subspace(rows, n)
    A = matrix_on_W(W, MW)
    V = np.array(sympy.Matrix.hstack(*conserved_basis(W, A, 1)).tolist(), dtype=object)
    assert V.shape == (384, 8) and set(V.sum(axis=1)) == {1} and set(V.sum(axis=0)) == {48}
    return np.array([int(np.flatnonzero(V[i])[0]) for i in range(384)]).reshape(48, 8)


def parity_class(L):
    co = c.coords(L)
    return (co[0] % 2) * 4 + (co[1] % 2) * 2 + (co[2] % 2)


def class_counts(bits, labels, L):
    pc = parity_class(L)
    lab = labels[:, pc]  # (48, N) class of each slot
    return np.array([int(bits[lab == k].sum()) for k in range(8)])


def main():
    ev = Evidence('p2-structure', task='T2.4', command='python research/experiments/p2_structure.py',
                  seeds={'even_lattice': {'default_rng': 5_300_000, 'L': 6, 'states': 20, 'updates': 30},
                         'odd_lattice_bulk': {'default_rng': 5_300_001, 'L': 9, 'states': 20},
                         'odd_lattice_seam': {'default_rng': 5_300_002, 'L': 7, 'states': 20, 'updates': 30}})
    eng = c.engine()
    two_t = _two_t()
    summary = {}

    # S1: cosets of 2T.
    coset = np.array([g in two_t for g in range(48)])
    s1 = {'two_t_order': len(two_t),
          'two_t_is_subgroup': all(TAB[a][b] in two_t for a in two_t for b in two_t),
          'edge_root_in_2T': EDGE_ROOT in two_t, 'onsite_in_2T': ONSITE in two_t, 'turn_in_2T': TURN in two_t,
          'quartets_stay_in_coset': all(all((TAB[g][p] in two_t) == (g in two_t) for p in range(48)
                                            if p in two_t) for g in range(48))}
    rng = np.random.default_rng(5_300_000)
    ok = True
    for _ in range(20):
        bits = (rng.random((48, 6**3)) < 0.5).astype(np.int64)
        s = c.prepare(bits, 6)
        a0, b0 = int(bits[coset].sum()), int(bits[~coset].sum())
        for _ in range(30):
            s = eng.step(s)
            z = c.occupation(s)
            ok &= int(z[coset].sum()) == a0 and int(z[~coset].sum()) == b0
    # Independence: changing one coset never changes the other coset's trajectory.
    bits = (np.random.default_rng(5_300_000).random((48, 7**3)) < 0.5).astype(np.int64)
    other = bits.copy()
    other[~coset] = 1 - other[~coset]
    s, t = c.prepare(bits, 7), c.prepare(other, 7)
    indep = True
    for _ in range(30):
        s, t = eng.step(s), eng.step(t)
        indep &= np.array_equal(c.occupation(s)[coset], c.occupation(t)[coset])
    s1['coset_totals_conserved_engine_L6'] = bool(ok)
    s1['coset_trajectory_independent_of_other_coset_L7'] = bool(indep)
    summary['S1_two_decoupled_sectors'] = s1

    # S2: period-3 charges are (coset, axis) counts, cycled by the turn.
    rng = np.random.default_rng(5_300_001)
    bits = (rng.random((48, 5**3)) < 0.5).astype(np.int64)
    s = c.prepare(bits, 5)
    counts = []
    for _ in range(7):
        z = c.occupation(s)
        counts.append([int(z[(coset == sec) & (np.array(AXIS) == a)].sum()) for sec in (True, False) for a in range(3)])
        s = eng.step(s)
    for t, row in enumerate(counts):
        ev.row('axis_counts.csv', {'update': t, **{f'{"2T" if i < 3 else "odd"}_{"xyz"[i % 3]}': v for i, v in enumerate(row)}})
    cyc = all(sorted(counts[t][:3]) == sorted(counts[0][:3]) and sorted(counts[t][3:]) == sorted(counts[0][3:])
              for t in range(7)) and counts[3] == counts[0] and counts[6] == counts[0]
    summary['S2_axis_counts_period_3'] = {'permuted_every_update_and_return_after_3': bool(cyc),
                                         'counts': counts}

    # S3: eight parity subsystems.
    labels = slot_classes()
    per_node = [[int((labels[:, pc] == k).sum()) for k in range(8)] for pc in range(8)]
    for pc in range(8):
        ev.row('slot_classes.csv', {'parity_class': pc, **{f'class_{k}': per_node[pc][k] for k in range(8)},
                                    'channels_by_class': ' '.join(str(int(labels[g, pc])) for g in range(48))})
    rng = np.random.default_rng(5_300_000)
    even_ok = True
    for _ in range(20):
        bits = (rng.random((48, 6**3)) < 0.5).astype(np.int64)
        s, k0 = c.prepare(bits, 6), class_counts(bits, labels, 6)
        for _ in range(30):
            s = eng.step(s)
            even_ok &= np.array_equal(class_counts(c.occupation(s), labels, 6), k0)
    # Odd L: away from the seam, class counts are conserved; across it they are not.
    rng = np.random.default_rng(5_300_001)
    bulk_ok = True
    L = 9
    co = c.coords(L)
    centre = np.all((co >= 3) & (co <= 5), axis=0)
    for _ in range(20):
        bits = np.zeros((48, L**3), dtype=np.int64)
        bits[:, centre] = (rng.random((48, int(centre.sum()))) < 0.5).astype(np.int64)
        s, k0 = c.prepare(bits, L), class_counts(bits, labels, L)
        for _ in range(2):  # occupation stays at coordinates 1..7: no seam crossing
            s = eng.step(s)
            bulk_ok &= np.array_equal(class_counts(c.occupation(s), labels, L), k0)
    rng = np.random.default_rng(5_300_002)
    seam_changes = 0
    for _ in range(20):
        bits = (rng.random((48, 7**3)) < 0.5).astype(np.int64)
        s, k0 = c.prepare(bits, 7), class_counts(bits, labels, 7)
        for _ in range(30):
            s = eng.step(s)
        seam_changes += not np.array_equal(class_counts(c.occupation(s), labels, 7), k0)
    summary['S3_eight_parity_subsystems'] = {
        'classes': 8, 'slots_per_class_per_parity_cell': per_node[0],
        'channels_per_node_per_class': sorted({v for row in per_node for v in row}),
        'class_counts_conserved_even_L6_engine': bool(even_ok),
        'class_counts_conserved_odd_L9_bulk_engine': bool(bulk_ok),
        'odd_L7_states_whose_class_counts_changed_via_seam': seam_changes,
        'odd_L7_states_tested': 20}
    summary['implication'] = ('the capacity gate couples only slots of the same class: on even L the law is 8 '
                              'non-interacting 6-channel-per-node subsystems; on odd L they meet only at the seam')
    manifest = ev.finalize(summary)
    import json
    print(json.dumps({k: v for k, v in summary.items() if k != 'S2_axis_counts_period_3'}, indent=1))
    print('S2', summary['S2_axis_counts_period_3']['permuted_every_update_and_return_after_3'])
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
