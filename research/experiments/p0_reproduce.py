"""T0.6: reproduce every quantitative claim the current docs make about the law.

Run from the repository root:

    python research/experiments/p0_reproduce.py

Writes research/evidence/p0-reproduction/. Each claim row records the value
stated in README/docs, the value recomputed here, and whether they match.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as c  # noqa: E402
from harness import Evidence  # noqa: E402
from universe24.load import transition_load_profile  # noqa: E402
from universe24.model import (EDGE_POWERS, FRAMES, TAB, coupling_tensor,  # noqa: E402
                              edge_gate, make_model_bundle)

COMMAND = 'python research/experiments/p0_reproduce.py'


def main():
    ev = Evidence('p0-reproduction', task='T0.6', command=COMMAND, seeds={
        'sparse': {'default_rng': 73613, 'burn_in_draws': '4 x integers(0,2,(48,125))',
                   'cases': '16 x random((48,343)) < 0.25, kept on [2:5]^3 of a 7-cube'},
        'dense': {'default_rng_per_case': list(range(9200, 9216)),
                  'cases': 'integers(0,2,(48,8)) on the side-2 cube {1,2}^3 of a 5-cube'},
        'four_run_contrast': 'deterministic (tests/test_model_contract.py)',
        'default_burst': {'L': 7, 'radius': 1, 'halo': True, 'root': 0},
    })
    claims = {}

    def claim(cid, statement, stated, measured, source):
        ok = stated == measured
        ev.row('claims.csv', {'claim': cid, 'statement': statement, 'stated': stated,
                              'measured': measured, 'match': ok, 'doc_source': source})
        claims[cid] = {'statement': statement, 'stated': stated, 'measured': measured, 'match': ok}

    tensor = coupling_tensor()
    claim('R1', 'monomials in the fixed tensor', 672, len(tensor.monomials), 'README.md')
    claim('R2', 'maximum monomial degree', 3, max(len(t.factors) for t in tensor.monomials), 'AGENTS.md rule 4')

    # Edge gate: a conservative permutation of all 16 words with exact inverse.
    words = [tuple((w >> k) & 1 for k in range(4)) for w in range(16)]
    images = [edge_gate(w) for w in words]
    claim('R3', 'edge gate is a permutation of the 16 quartet words', True, sorted(images) == sorted(words), 'MODEL.md')
    claim('R4', 'edge gate conserves occupation on every word', True,
          all(sum(a) == sum(b) for a, b in zip(words, images)), 'MODEL.md')
    claim('R5', 'inverse gate undoes the gate on every word', True,
          all(edge_gate(edge_gate(w), inverse=True) == w for w in words), 'MODEL.md')

    # Default burst: totals, support trajectory, exact rewind.
    L = 7
    bundle = make_model_bundle(L=L, pattern='burst', radius=1)
    bits0 = c.occupation(bundle.seed)
    claim('R6', 'radius-1 burst total occupation', 366, int(bits0.sum()), 'README.md')
    claim('R7', 'radius-1 burst halo occupants', 30, bundle.model['preparation']['halo_occupation'], 'MODEL.md')
    eng = c.engine()
    state, support, continuity_ok, totals_ok = bundle.seed, [], True, True
    for t in range(25):
        q = c.node_load(c.occupation(state))
        support.append(int((q > 0).sum()))
        ev.row('default_burst_trajectory.csv', {'update': t, 'total_occupation': int(q.sum()),
                                                'support_nodes': support[-1], 'sum_q_squared': c.sum_squares(q),
                                                'max_node_load': int(q.max())})
        totals_ok &= int(q.sum()) == 366
        if t < 24:
            nxt = eng.step(state)
            continuity_ok &= transition_load_profile(state, nxt)['node_continuity_passed']
            state = nxt
    for _ in range(24):
        state = eng.inverse_step(state)
    claim('R8', 'support at updates 0, 5, 12', [25, 137, 32], [support[0], support[5], support[12]], 'README.md')
    claim('R9', 'total occupation conserved over 24 updates', True, totals_ok, 'README.md')
    claim('R10', 'node change equals signed edge currents at every update', True, continuity_ok, 'PHYSICS.md')
    claim('R11', '24-update run rewinds exactly to the sealed seed', True, state.same_as(bundle.seed), 'README.md')

    # Symmetric control: without the halo the law equals free transport.
    sym = make_model_bundle(L=L, pattern='burst', radius=1, halo=False)
    state, control, same = sym.seed, c.occupation(sym.seed), True
    for _ in range(24):
        state = eng.step(state)
        control = c.free_step(control, L)
        same &= np.array_equal(c.occupation(state), control)
    claim('R12', 'symmetric burst equals free transport for 24 updates (gate never fires)', True, bool(same), 'README.md')

    # Sparse comparison: lower vs higher concentration than free transport at update 8.
    lower = higher = 0
    for case, bits in c.sparse_cases():
        law_q, free_q, _ = c.run_pair(bits, 7, 8)
        d = c.sum_squares(law_q[8]) - c.sum_squares(free_q[8])
        lower += d < 0
        higher += d > 0
        ev.row('sparse_cases.csv', {'case': case, 'total_occupation': int(bits.sum()),
                                    'law_sum_q2_u8': c.sum_squares(law_q[8]),
                                    'free_sum_q2_u8': c.sum_squares(free_q[8]), 'difference': d,
                                    'outcome': 'lower' if d < 0 else 'higher' if d > 0 else 'tie'})
    claim('R13', 'sparse comparison lower/higher concentration (update 8)', [13, 3], [int(lower), int(higher)], 'README.md, MODEL.md')

    # Dense comparison: integrated over updates 1..30.
    lower = higher = 0
    for seed in range(9200, 9216):
        bits = c.dense_case(seed)
        law_q, free_q, _ = c.run_pair(bits, 5, 30)
        d = sum(c.sum_squares(a) - c.sum_squares(b) for a, b in zip(law_q[1:], free_q[1:]))
        lower += d < 0
        higher += d > 0
        ev.row('dense_cases.csv', {'seed': seed, 'total_occupation': int(bits.sum()),
                                   'integrated_difference_u1_30': d,
                                   'outcome': 'lower' if d < 0 else 'higher' if d > 0 else 'tie'})
    claim('R14', 'dense comparison lower/higher integrated concentration (updates 1..30)', [5, 11],
          [int(lower), int(higher)], 'README.md, MODEL.md')

    # Four-run causal contrast (aggregate node load), as in the contract test.
    L5 = 5
    N = L5**3
    from universe24.tests.test_model_contract import EDGE, GROUP
    src = np.ravel_multi_index((2, 2, 2), (L5,) * 3)
    dwn = np.ravel_multi_index((3, 2, 2), (L5,) * 3)
    empty = np.zeros((48, N), dtype=np.int64)
    probe, bg = empty.copy(), empty.copy()
    probe[0, src] = 1
    bg[EDGE, dwn] = 1
    bg[GROUP.power(EDGE, 3), dwn] = 1
    runs = [eng.step(c.prepare(b, L5)) for b in (empty, probe, bg, probe + bg)]
    inter = c.node_load(c.occupation(runs[3])) - c.node_load(c.occupation(runs[2])) \
        - c.node_load(c.occupation(runs[1])) + c.node_load(c.occupation(runs[0]))
    free = [c.free_step(b, L5) for b in (empty, probe, bg, probe + bg)]
    free_inter = c.node_load(free[3]) - c.node_load(free[2]) - c.node_load(free[1]) + c.node_load(free[0])
    claim('R15', 'four-run interaction contrast after one update: |sum| over nodes', 2, int(np.abs(inter).sum()), 'MODEL.md')
    claim('R16', 'free-transport interaction contrast is zero', 0, int(np.abs(free_inter).sum()), 'MODEL.md')

    # Isolated carriers: one hop per update, 3-update displacement R_g(1,1,1).
    vec = c.carrier_vectors()
    hop_ok = disp_ok = True
    center = (3, 3, 3)
    for g in range(48):
        bits = np.zeros((48, 7**3), dtype=np.int64)
        bits[g, np.ravel_multi_index(center, (7,) * 3)] = 1
        state = c.prepare(bits, 7)
        pos = np.array(center)
        for _ in range(3):
            state = eng.step(state)
            node = int(np.flatnonzero(c.node_load(c.occupation(state)))[0])
            new = np.array(np.unravel_index(node, (7,) * 3))
            hop_ok &= int(np.abs(new - pos).sum()) == 1
            pos = new
        disp_ok &= np.array_equal(pos - np.array(center), vec[g])
    claim('R17', 'isolated carrier moves one graph edge per update (all 48 channels)', True, bool(hop_ok), 'MODEL.md')
    claim('R18', 'isolated carrier 3-update displacement equals R_g(1,1,1) (all 48)', True, bool(disp_ok), 'MODEL.md')

    # Momentum-proxy counterexample at a capacity collision.
    Lm = 5
    site = np.ravel_multi_index((2, 2, 2), (Lm,) * 3)
    n = FRAMES[0]
    nb = np.ravel_multi_index(tuple((2 + n[k]) % Lm for k in range(3)), (Lm,) * 3)
    bits = np.zeros((48, Lm**3), dtype=np.int64)
    for j, (p, w) in enumerate(zip(EDGE_POWERS, (1, 1, 1, 0))):
        bits[TAB[0][p], site if j % 2 == 0 else nb] = w
    after = c.occupation(eng.step(c.prepare(bits, Lm)))
    claim('R19', 'momentum proxy before/after the (1,1,1,0) collision at channel 0',
          [[1, 3, 1], [-1, 3, -1]], [list(c.momentum_proxy(bits)), list(c.momentum_proxy(after))], 'PHYSICS.md')
    claim('R20', 'total occupation at that collision', 3, int(after.sum()), 'PHYSICS.md')

    # R21-R26: statements the RQ0 audit (research/p0/rq0-audit.md) found uncovered.
    sums = []
    state = bundle.seed
    for t in range(13):
        sums.append(c.sum_squares(c.node_load(c.occupation(state))))
        state = eng.step(state)
    t_min = int(np.argmin(sums))
    claim('R21', 'radius-1 burst concentration falls then rises (sum Q^2 at 0 > minimum < at 12)', True,
          bool(sums[0] > sums[t_min] < sums[12] and 0 < t_min < 12), 'README.md')
    from universe24.load import integer_work_profile
    sched = integer_work_profile(bundle.seed, tensor)['canonical_scalar_schedule_per_node']
    claim('R22', 'per-node schedule: monomials, factor reads, Rule3 divmods', [672, 1440, 48],
          [sched['monomial_evaluations'], sched['factor_reads'], sched['rule3_divmod_calls']], 'README.md')
    preps = [make_model_bundle(L=L, pattern='burst', radius=0), make_model_bundle(L=L, pattern='burst', radius=1),
             make_model_bundle(L=L, pattern='burst', radius=1, halo=False), make_model_bundle(L=L, pattern='pulse'),
             make_model_bundle(L=L, pattern='vacuum')]
    claim('R23', 'every preparation uses the same tensor', 1, len({b.tensor.fingerprint for b in preps}), 'README.md')
    claim('R24', 'default L=7 burst total 54; pulse 1; vacuum 0', [54, 1, 0],
          [int(c.occupation(preps[0].seed).sum()), int(c.occupation(preps[3].seed).sum()),
           int(c.occupation(preps[4].seed).sum())], 'README.md')
    beyond = sum(len({f.offset for f in m.factors} - {(0, 0, 0)}) > 1 for m in tensor.monomials)
    banks = sorted({f.field for m in tensor.monomials for f in m.factors})
    claim('R25', 'monomials beyond target plus one face edge; banks read', [0, ['b']], [beyond, banks], 'AGENTS.md rule 4, MODEL.md')
    state, ok = bundle.seed, True
    for _ in range(24):
        state = eng.inverse_step(state)
        ok &= bool(np.isin(np.asarray(state.a), (1, 2)).all() and np.isin(np.asarray(state.b), (1, 2)).all()
                   and ((np.asarray(state.r) >= 1) & (np.asarray(state.r) <= 5)).all())
    claim('R26', 'running 24 updates backwards from the seed keeps a,b in {1,2} and carries in 1..5', True, bool(ok),
          'README.md')

    summary = {'law': 'universe24/capacity-scatter48', 'claims': claims,
               'all_match': all(v['match'] for v in claims.values()),
               'mismatches': [k for k, v in claims.items() if not v['match']]}
    manifest = ev.finalize(summary)
    print(f"{sum(v['match'] for v in claims.values())}/{len(claims)} claims reproduced; "
          f"digest {manifest['results_digest']}")
    for k, v in claims.items():
        if not v['match']:
            print('MISMATCH', k, v)
    return 0 if summary['all_match'] else 1


if __name__ == '__main__':
    sys.exit(main())
