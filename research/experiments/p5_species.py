"""Critique L1.1 / L2.1: gate-independent twisted-parity species for every (h, o).

    python research/experiments/p5_species.py

For an edge root h and onsite element o, look for phi: channels -> Z2^3 and a
constant v in Z2^3 such that, with lambda(g, x) = (x mod 2) + phi(g) over GF(2):

  (Q) all four slots of every quartet share one lambda:
      phi(g h^j) + [j odd] e_axis(n_g) = phi(g)   for every g and j;
  (R) the onsite relabelling (new channel c receives old channel c.o) shifts
      lambda by v:  phi(c) + phi(c.o) = v  for every c.

If (Q) and (R) hold, no edge gate in the P5 family can move a carrier to a
slot with a different lambda (gates only permute slots inside a quartet), so
the 8 values of lambda + t v are 8 non-interacting species on even lattices,
whatever the gate. The system is linear over GF(2) in (phi, v); it is solved
exactly by Gaussian elimination. The script then checks the consequence on
the Engine-equivalent oracle for the current law and the best P4 candidate.

Writes research/evidence/p5-species/.
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidates as C  # noqa: E402
from harness import Evidence  # noqa: E402

NVAR = 48 * 3 + 3  # phi(g)_bit for 48 channels x 3 bits, then v


def var(g, bit):
    return 3 * g + bit


def solve_gf2(rows, rhs):
    """Return (consistent, rank) for A x = b over GF(2)."""
    A = np.array(rows, dtype=np.uint8)
    b = np.array(rhs, dtype=np.uint8)
    M = np.concatenate([A, b[:, None]], axis=1)
    r = 0
    for col in range(A.shape[1]):
        piv = np.flatnonzero(M[r:, col])
        if piv.size == 0:
            continue
        p = r + piv[0]
        M[[r, p]] = M[[p, r]]
        others = np.flatnonzero(M[:, col])
        others = others[others != r]
        M[others] ^= M[r]
        r += 1
        if r == M.shape[0]:
            break
    inconsistent = np.any((M[:, :-1].sum(axis=1) == 0) & (M[:, -1] == 1))
    return not inconsistent, r


def system(h, o):
    rows, rhs = [], []
    for g in range(48):
        ax = next(i for i, v in enumerate(C.FRAMES[g]) if v)
        for j in range(1, 4):
            gj = C.TAB[g][C.G.power(h, j)]
            for bit in range(3):
                row = [0] * NVAR
                row[var(gj, bit)] ^= 1
                row[var(g, bit)] ^= 1
                rows.append(row)
                rhs.append(1 if (j % 2 == 1 and bit == ax) else 0)
    for cch in range(48):
        co = C.TAB[cch][o]
        for bit in range(3):
            row = [0] * NVAR
            row[var(cch, bit)] ^= 1
            row[var(co, bit)] ^= 1
            row[144 + bit] ^= 1
            rows.append(row)
            rhs.append(0)
    return rows, rhs


def solve_phi(h, o):
    """Return one solution (phi, v) by brute force over v and back-substitution via BFS on channels."""
    for vbits in range(8):
        v = np.array([(vbits >> 2) & 1, (vbits >> 1) & 1, vbits & 1])
        phi, ok = {}, True
        for start in range(48):
            if start in phi or not ok:
                continue
            phi[start] = np.zeros(3, dtype=int)  # each connected component is fixed up to a constant
            stack = [start]
            while stack and ok:
                g = stack.pop()
                ax = next(i for i, x in enumerate(C.FRAMES[g]) if x)
                nbrs = []
                for j in range(1, 4):
                    e = np.zeros(3, dtype=int)
                    if j % 2:
                        e[ax] = 1
                    nbrs.append((C.TAB[g][C.G.power(h, j)], (phi[g] + e) % 2))
                nbrs.append((C.TAB[g][o], (phi[g] + v) % 2))
                nbrs.append((C.TAB[g][C.INV[o]], (phi[g] + v) % 2))
                for n, val in nbrs:
                    if n in phi:
                        ok &= bool(np.array_equal(phi[n], val))
                    else:
                        phi[n] = val
                        stack.append(n)
        if ok and len(phi) == 48:
            return phi, v
    return None, None


def check_species(h, o, spec, L=6, steps=12, seed=5_500_000):
    """Oracle check: species counts sum_x,g [lambda + t v == s] z are conserved for every s."""
    phi, v = solve_phi(h, o)
    co = np.indices((L, L, L)).reshape(3, -1) % 2
    lam = np.array([[int(((co[:, x] + phi[g]) % 2) @ np.array([4, 2, 1])) for x in range(L**3)] for g in range(48)])
    vint = int(v @ np.array([4, 2, 1]))
    rng = np.random.default_rng(seed + 100 * h + o)
    z = (rng.random((48, L**3)) < 0.5).astype(np.int64)
    counts0 = [int(z[lam == s].sum()) for s in range(8)]
    ok = True
    for t in range(1, steps + 1):
        z = C.candidate_sector_map(z, L, h, o, spec=spec)
        shifted = [int(z[lam == (s ^ (vint if t % 2 else 0))].sum()) for s in range(8)]
        ok &= shifted == counts0
    return ok


def main():
    ev = Evidence('p5-species', task='Critique L1.1/L2.1', command='python research/experiments/p5_species.py',
                  seeds={'oracle_check': '5_500_000 + 100*h + o; L = 6; 12 updates; density 1/2'})
    stats = Counter()
    for h in C.edge_roots():
        for o in range(48):
            rows, rhs = system(h, o)
            consistent, rank = solve_gf2(rows, rhs)
            phi, v = solve_phi(h, o) if consistent else (None, None)
            vv = '' if v is None else ''.join(map(str, v))
            ev.row('species.csv', {'h': h, 'o': o, 'species_exist': consistent, 'v': vv,
                                   'is_current_law': (h, o) == C.CURRENT})
            stats[(consistent, vv)] += 1
    import csv
    from harness import EVIDENCE
    species = {(h, o) for h in C.edge_roots() for o in range(48) if solve_gf2(*system(h, o))[0]}
    passers = {(int(r['h']), int(r['o'])) for r in csv.DictReader(open(EVIDENCE / 'p5-screen' / 'candidates.csv'))
               if r['U'] == '1' and r['drift'] == '1'}
    checks = {}
    for (h, o), spec in (((10, 13), C.BASE_GATE), ((10, 13), (3, 2, 1, 2)), ((10, 13), (1, 0, 0, 3))):
        ok = check_species(h, o, spec)
        checks[f'{h}_{o}_{"".join(map(str, spec))}'] = ok
        ev.row('oracle_checks.csv', {'h': h, 'o': o, 'gate': ''.join(map(str, spec)), 'species_conserved': ok})
    summary = {'candidates': 384, 'with_species': len(species),
               'current_law_has_this_form': C.CURRENT in species,
               'by_v': {f'{k[0]}_{k[1]}': n for k, n in stats.items()},
               'possible_passer_pairs': len(passers),
               'all_possible_passer_pairs_have_species': passers <= species,
               'oracle_checks': checks,
               'consequence': ('for every (h, o) with species and every P5 gate, the 8 values of lambda + t v are '
                               '8 non-interacting species of 6 channels per node on even lattices')}
    manifest = ev.finalize(summary)
    print(summary, 'digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
