"""Loop 6: species-crossing gates (research/loop6/preregistration.md).

    python research/experiments/p8_crossing.py

One update: (1) onsite quartet gate `spec` on every onsite quartet
{c, c a2, c a2^2, c a2^3} (a2 = the 180-degree turn about the channel's own
face axis, order 4 in 2O), (2) shift every slot by a crossing element t
(value at (c, x) moves to (c t, x + n_c)), (3) onsite relabelling by o.

Screen per (spec, t, o): exact U and M, P (GF(p) bound; exact when U = 1 and
drifting), drift, gate-independent species certificate. Positive controls:
exact counts versus sampled-dynamics bounds on random candidates.
Writes research/evidence/p8-crossing/.
"""
from __future__ import annotations

import sys
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import sympy

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidates as C  # noqa: E402
from harness import Evidence  # noqa: E402
from p7_certificates import IDENT, K  # noqa: E402

TAB, INV, G = C.TAB, C.INV, C.G
A = next(k for k in K if C.G.power(k, 8) == IDENT and all(C.G.power(k, e) != IDENT for e in range(1, 8)))
A2 = TAB[A][A]
CROSS = sorted({TAB[C.CURRENT[0]][k] for k in K})          # H \ K: elements reversing the face direction
SPECS = [(a1, a2, b2, a3) for a1 in range(4) for a2 in range(4) for b2 in range(2) for a3 in range(4)]
A2POW = [C.G.power(A2, k) for k in range(4)]


@lru_cache(maxsize=1)
def onsite_quartets():
    seen, reps = set(), []
    for c in range(48):
        if c in seen:
            continue
        q = [TAB[c][p] for p in A2POW]
        assert len({C.FRAMES[x] for x in q}) == 1
        seen.update(q)
        reps.append(tuple(q))
    assert len(reps) == 12
    return tuple(reps)


def axis(c):
    return next(i for i, v in enumerate(C.FRAMES[c]) if v)


def rows(spec, t, o, classes):
    oi = INV[o]
    out = []
    for q in onsite_quartets():
        ax = axis(q[0])
        for base in range(classes):
            moved = base
            if classes == 8:
                b = [(base >> 2) & 1, (base >> 1) & 1, base & 1]
                b[ax] ^= 1
                moved = b[0] * 4 + b[1] * 2 + b[2]
            for w in C.WORDS:
                e = C.apply_gate(w, spec)
                row = [0] * (48 * classes)
                for k, ch in enumerate(q):
                    dest = TAB[TAB[ch][t]][oi]
                    row[dest * classes + moved] += e[k]
                    row[ch * classes + base] -= w[k]
                out.append(row)
    return out


@lru_cache(maxsize=1)
def triple_basis_int():
    B = C.vector_triple_basis()
    mats = []
    for b in B:
        den = sympy.ilcm(*[sympy.fraction(x)[1] for i in range(3) for x in b[i]])
        mats.append(np.array([[int(x * den) for x in b[i]] for i in range(3)], dtype=np.int64))
    return mats


def vector_charges_fast(urows):
    A_ = np.array(urows, dtype=np.int64)
    cols = []
    for Bm in triple_basis_int():
        cols.append(np.concatenate([A_ @ Bm[i] for i in range(3)]))
    M = sympy.Matrix(np.array(cols).T.tolist())
    return M.shape[1] - M.rank()


def drift(spec, t, o):
    s = TAB[TAB[C.G.power(A2, spec[0])][t]][INV[o]]
    Rs = C.R[s]
    m = next(k for k in range(1, 13) if np.array_equal(np.linalg.matrix_power(Rs, k), np.eye(3, dtype=np.int64)))
    tot = sum(np.linalg.matrix_power(Rs, k) @ np.array([1, 0, 0]) for k in range(m))
    return bool(np.any(tot != 0)), s


def certificate(t, o):
    """phi shared on onsite quartets; shift adds e_axis + v1; relabel adds v2."""
    for v1b in range(8):
        for v2b in range(8):
            v1 = np.array([(v1b >> 2) & 1, (v1b >> 1) & 1, v1b & 1])
            v2 = np.array([(v2b >> 2) & 1, (v2b >> 1) & 1, v2b & 1])
            phi, ok = {}, True
            for start in range(48):
                if start in phi or not ok:
                    continue
                phi[start] = np.zeros(3, dtype=int)
                stack = [start]
                while stack and ok:
                    c = stack.pop()
                    e = np.zeros(3, dtype=int)
                    e[axis(c)] = 1
                    nbrs = [(TAB[c][A2], phi[c]), (TAB[c][INV[A2]], phi[c]),
                            (TAB[c][t], (phi[c] + e + v1) % 2), (TAB[c][o], (phi[c] + v2) % 2),
                            (TAB[c][INV[o]], (phi[c] + v2) % 2)]
                    ct_inv = TAB[c][INV[t]]
                    e2 = np.zeros(3, dtype=int)
                    e2[axis(ct_inv)] = 1
                    nbrs.append((ct_inv, (phi[c] + e2 + v1) % 2))
                    for n, val in nbrs:
                        if n in phi:
                            ok &= bool(np.array_equal(phi[n], val))
                        else:
                            phi[n] = val
                            stack.append(n)
            if ok:
                return True
    return False


def step(z, L, spec, t, o):
    """Oracle for one update on a full lattice."""
    z = np.asarray(z, dtype=np.int64)
    F = z.copy()
    lut = C._lookup(spec, False)
    for q in onsite_quartets():
        code = z[q[0]] + 2 * z[q[1]] + 4 * z[q[2]] + 8 * z[q[3]]
        new = lut[code]
        for k, ch in enumerate(q):
            F[ch] = new[:, k]
    y = np.empty_like(F)
    for c in range(48):
        ax = axis(c)
        y[TAB[c][t]] = np.roll(F[c].reshape(L, L, L), C.FRAMES[c][ax], axis=ax).reshape(-1)
    return y[[TAB[d][o] for d in range(48)]]


def sampled_bounds(spec, t, o, seed, n=1000):
    rng = np.random.default_rng(seed)
    out = {}
    for classes in (1, 8):
        L = 6
        co = np.indices((L, L, L)).reshape(3, -1)
        label = (co[0] % 2) * 4 + (co[1] % 2) * 2 + (co[2] % 2) if classes == 8 else np.zeros(L**3, dtype=int)
        onehot = np.zeros((L**3, classes), dtype=np.int64)
        onehot[np.arange(L**3), label] = 1
        rws = []
        for _ in range(n):
            z = (rng.random((48, L**3)) < rng.choice([0.125, 0.25, 0.5, 0.75])).astype(np.int64)
            rws.append(((step(z, L, spec, t, o) @ onehot) - (z @ onehot)).reshape(-1))
        out[classes] = 48 * classes - C.rank_mod_p(rws)
    return out[1], out[8]


def screen(args):
    spec, t, o = args
    urows = rows(spec, t, o, 1)
    U = len(C.nullspace_exact(urows, 48))
    M = vector_charges_fast(urows) if U >= 4 else 0
    P = 384 - C.rank_mod_p(rows(spec, t, o, 8))
    d, s = drift(spec, t, o)
    S = U - 1 - 3 * M
    P_exact = len(C.nullspace_exact(rows(spec, t, o, 8), 384)) if (U == 1 and d) else ''
    passA = S == 0 and d and (P_exact == U if P_exact != '' else False)
    return {'spec': ''.join(map(str, spec)), 't': t, 'o': o, 's': s, 'U': U, 'M': M, 'S': S, 'P_upper': P,
            'P_exact': P_exact, 'drift': d, 'pass_A': passA}


def X_A2_IN_2T():
    return A2 in C.in_two_t()


def main():
    ev = Evidence('p8-crossing', task='Loop 6 Stage A', command='python research/experiments/p8_crossing.py',
                  seeds={'controls': 'default_rng(11_000_000) picks 12 candidates; sampled bounds 11_100_000+i',
                         'randomness_in_screen': 'none (exact algebra)'})
    # Positive controls: exact counts equal sampled-dynamics bounds; oracle bijective and count-preserving.
    rng = np.random.default_rng(11_000_000)
    ctrl_ok = True
    for i in range(12):
        spec = SPECS[int(rng.integers(len(SPECS)))]
        t, o = CROSS[int(rng.integers(8))], int(rng.integers(48))
        r = screen((spec, t, o))
        su, sp = sampled_bounds(spec, t, o, 11_100_000 + i)
        z = (rng.random((48, 5**3)) < 0.5).astype(np.int64)
        z2 = step(z, 5, spec, t, o)
        ok = su == r['U'] and sp == r['P_upper'] and int(z2.sum()) == int(z.sum())
        ctrl_ok &= ok
        ev.row('controls.csv', {**r, 'sampled_U': su, 'sampled_P': sp, 'match': ok})
    if not ctrl_ok:
        raise SystemExit('positive control failed')
    certs = {}
    for t in CROSS:
        for o in range(48):
            certs[(t, o)] = certificate(t, o)
            ev.row('certificates.csv', {'t': t, 'o': o, 'certificate': certs[(t, o)]})
    jobs = [(spec, t, o) for spec in SPECS for t in CROSS for o in range(48)]
    results = []
    # The full table (49,152 rows, ~2 MB) exceeds the committed-evidence limit (AGENTS.md rule 10):
    # it goes to ignored runs/, and its SHA256 is recorded in summary.json so a rerun can be checked.
    import csv as _csv
    import hashlib
    full = Path(__file__).resolve().parents[2] / 'runs' / 'p8-crossing' / 'screen.csv'
    full.parent.mkdir(parents=True, exist_ok=True)
    two_t = C.in_two_t()
    with Pool(4) as pool, open(full, 'w', newline='') as fh:
        writer = None
        for r in pool.imap(screen, jobs, chunksize=32):
            r['certificate'] = certs[(r['t'], r['o'])]
            if writer is None:
                writer = _csv.DictWriter(fh, fieldnames=list(r), lineterminator='\n')
                writer.writeheader()
            writer.writerow(r)
            results.append(r)
            if r['U'] <= 2 and r['drift']:
                ev.row('low_U_candidates.csv', r)
    agg = Counter((r['U'], r['M'], r['S'], r['P_upper'], r['drift'], r['t'] in two_t, r['o'] in two_t) for r in results)
    for (U, M, S, P, d, t2, o2), n in sorted(agg.items()):
        ev.row('aggregate.csv', {'U': U, 'M': M, 'S': S, 'P_upper': P, 'drift': d, 't_in_2T': t2, 'o_in_2T': o2,
                                 'count': n})
    passing = [r for r in results if r['pass_A']]
    summary = {'full_table': 'runs/p8-crossing/screen.csv (regenerate with command.txt)',
               'full_table_sha256': hashlib.sha256(full.read_bytes()).hexdigest(),
               'a2_in_2T': X_A2_IN_2T(), 'min_U': min(r['U'] for r in results),
               'candidates': len(results), 'controls_ok': ctrl_ok,
               'certificates': sum(certs.values()), 'pass_A': len(passing),
               'pass_A_list': [[r['spec'], r['t'], r['o']] for r in passing][:500],
               'U1_drifting': sum(1 for r in results if r['U'] == 1 and r['drift']),
               'P_exact_distribution_U1_drifting': dict(Counter(r['P_exact'] for r in results if r['P_exact'] != '')),
               'M_ge_1': sum(r['M'] >= 1 for r in results),
               'M_ge_1_with_S0': sum(r['M'] >= 1 and r['S'] == 0 for r in results),
               'U_distribution': dict(Counter(r['U'] for r in results))}
    manifest = ev.finalize(summary)
    import json
    print(json.dumps({k: v for k, v in summary.items() if k != 'pass_A_list'}, indent=1))
    print('pass sample', summary['pass_A_list'][:12])
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
