"""Loop 5 Stage 1 (pre-registered family, run after critique L5.1/L5.2): Fredkin-type gates.

    python research/experiments/p7_fredkin.py

Gate on a J-block (J = Q8a, Q8b or H): F swaps the contents of slots u and -u
whenever the partner pair {u*m, -u*m} is equal (cond 'eq': both occupied or
both empty) or unequal (cond 'ne'); then every slot is shifted by a crossing
element t (W(w) = F(w) * t). F is an involution (swapping inside a pair never
changes another pair's equality), so W is bijective; it is count-preserving
and J-equivariant. Each property, plus degree <= 3 forward and inverse, is
verified exhaustively per gate.

Screen: every gate against every onsite o without a Stage 0 certificate.
Octets: exact uniform U and M, GF(p) parity bound P from exact constraint rows.
H (65,536 words): sampled-dynamics upper bounds (2,000 states, L = 6), as in
P4 Stage C. Exact P is then computed for any candidate with P == U.
Writes research/evidence/p7-fredkin/.
"""
from __future__ import annotations

import csv
import sys
from collections import Counter
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidates as C  # noqa: E402
from harness import EVIDENCE, Evidence  # noqa: E402
from p7_certificates import IDENT, K, block_groups  # noqa: E402
from p7_octets import degree_slot0, drift_ok, rows_for  # noqa: E402

TAB, INV = C.TAB, C.INV
CENTRAL = C.G.central
SAMPLES = 2000


def blocks():
    H, straddle, names = block_groups()
    out = []
    for J in straddle:
        if len(J) >= 8:
            out.append((names[J], sorted(J, key=lambda g: (g not in K, g))))
    return out


def fredkin_table(J, m, cond, t):
    n = len(J)
    idx = {g: i for i, g in enumerate(J)}
    neg = [idx[TAB[j][CENTRAL]] for j in J]
    partner = [idx[TAB[j][m]] for j in J]
    shift = [idx[TAB[j][t]] for j in J]
    words = np.arange(1 << n, dtype=np.int64)
    bits = (words[:, None] >> np.arange(n)) & 1
    a = bits[:, partner]
    b = bits[:, [neg[p] for p in partner]]
    c = (a == b) if cond == 'eq' else (a != b)
    swapped = np.where(c, bits[:, neg], bits)
    out = np.zeros_like(bits)
    out[:, shift] = swapped
    return (out << np.arange(n)).sum(axis=1)


def verify_gate(J, table):
    n = len(J)
    words = np.arange(1 << n)
    pop = np.array([bin(int(w)).count('1') for w in words])
    bij = len(np.unique(table)) == len(table)
    count = bool(np.all(pop[table] == pop))
    idx = {g: i for i, g in enumerate(J)}
    eq = True
    for k in J:  # every element of J (critique L6: a partial check let a planted non-equivariant gate pass)
        perm = [idx[TAB[k][j]] for j in J]
        def act(ws):
            b = (ws[:, None] >> np.arange(n)) & 1
            o = np.zeros_like(b)
            o[:, perm] = b
            return (o << np.arange(n)).sum(axis=1)
        eq &= bool(np.array_equal(table[act(words)], act(table)))
    inv = np.empty_like(table)
    inv[table] = words
    return {'bijective': bool(bij), 'count_preserving': count, 'equivariant': eq,
            'degree': degree_slot0(table, n), 'inverse_degree': degree_slot0(inv, n)}


@lru_cache(maxsize=8)
def block_index(Jt, L):
    J = list(Jt)
    seen, out = set(), []
    for g in range(48):
        if g in seen:
            continue
        seen.update(TAB[g][j] for j in J)
        for site in range(L**3):
            xyz = np.unravel_index(site, (L, L, L))
            nb = int(np.ravel_multi_index(tuple((xyz[k] + C.FRAMES[g][k]) % L for k in range(3)), (L, L, L)))
            out.append([(TAB[g][j], site if j in K else nb) for j in J])
    return np.array(out, dtype=np.int64)


def block_step(z, L, J, table, o):
    q = block_index(tuple(J), L)
    ch, nd = q[:, :, 0], q[:, :, 1]
    n = len(J)
    words = z[ch, nd]
    code = (words << np.arange(n)).sum(axis=1)
    new = (table[code][:, None] >> np.arange(n)) & 1
    out = z.copy()
    out[ch, nd] = new
    return out[[TAB[g][o] for g in range(48)]]


def sampled_bounds(J, table, o, seed):
    rng = np.random.default_rng(seed)
    out = {}
    for fam, L, classes in (('uniform', 6, 1), ('sublattice', 6, 8)):
        co = np.indices((L, L, L)).reshape(3, -1)
        label = (co[0] % 2) * 4 + (co[1] % 2) * 2 + (co[2] % 2) if classes == 8 else np.zeros(L**3, dtype=int)
        onehot = np.zeros((L**3, classes), dtype=np.int64)
        onehot[np.arange(L**3), label] = 1
        rows = []
        for _ in range(SAMPLES // 4):
            z = (rng.random((48, L**3)) < rng.choice([0.125, 0.25, 0.5, 0.75])).astype(np.int64)
            rows.append(((block_step(z, L, J, table, o) @ onehot) - (z @ onehot)).reshape(-1))
        out[fam] = 48 * classes - C.rank_mod_p(rows)
    return out['uniform'], out['sublattice']


def screen(args):
    name, J, m, cond, t, o, exact_rows = args
    table = fredkin_table(J, m, cond, t)
    drifts, s = drift_ok(J, [t], o)
    if exact_rows:
        urows = rows_for(J, table, o, 1)
        U = len(C.nullspace_exact(urows, 48))
        M = C.vector_charges(urows) if U >= 4 else 0
        P = 384 - C.rank_mod_p(rows_for(J, table, o, 8))
        method = 'exact U, GF(p) P'
    else:
        U, P = sampled_bounds(J, table, o, 10_100_000 + 1000 * o + m)
        M = -1
        method = 'sampled upper bounds'
    S = U - 1 - 3 * max(M, 0)
    return {'block': name, 'm': m, 'cond': cond, 't': t, 'o': o, 'U': U, 'M': M, 'S': S, 'P': P,
            'drift': drifts, 'method': method, 'pass_A': S == 0 and P == U and drifts}


def main():
    cert = {(r['block'], int(r['o'])): r['certificate'] == 'True'
            for r in csv.DictReader(open(EVIDENCE / 'p7-certificates' / 'certificates.csv'))}
    ev = Evidence('p7-fredkin', task='Loop 5 Stage 1 (Fredkin family)', command='python research/experiments/p7_fredkin.py',
                  seeds={'sampled_bounds': '10_100_000 + 1000*o + m; L = 6; 500 states per family'})
    jobs, gates_summary = [], {}
    for name, J in blocks():
        distinct = {}
        for m in J:
            if m in (IDENT, CENTRAL):
                continue
            for cond in ('eq', 'ne'):
                for t in [x for x in J if x not in K]:
                    tab = fredkin_table(J, m, cond, t)
                    key = tab.tobytes()
                    if key in distinct:
                        continue
                    v = verify_gate(J, tab)
                    ok = v['bijective'] and v['count_preserving'] and v['equivariant'] \
                        and v['degree'] <= 3 and v['inverse_degree'] <= 3
                    distinct[key] = (m, cond, t, ok)
                    ev.row('gates.csv', {'block': name, 'm': m, 'cond': cond, 't': t, **v, 'admissible': ok})
        adm = [(m, cond, t) for m, cond, t, ok in distinct.values() if ok]
        open_o = [o for o in range(48) if not cert[(name, o)]]
        gates_summary[name] = {'distinct_gates': len(distinct), 'admissible': len(adm), 'open_o': len(open_o)}
        print(name, gates_summary[name], flush=True)
        jobs += [(name, J, m, cond, t, o, len(J) == 8) for m, cond, t in adm for o in open_o]
    results = []
    with Pool(4) as pool:
        for r in pool.imap(screen, jobs, chunksize=2):
            ev.row('screen.csv', r)
            results.append(r)
    for name in gates_summary:
        rs = [r for r in results if r['block'] == name]
        gates_summary[name].update({'candidates': len(rs), 'pass_A': sum(r['pass_A'] for r in rs),
                                    'min_P': min((r['P'] for r in rs), default=None),
                                    'min_U': min((r['U'] for r in rs), default=None),
                                    'P_distribution': dict(Counter(r['P'] for r in rs)),
                                    'U_distribution': dict(Counter(r['U'] for r in rs))})
    summary = {'blocks': gates_summary,
               'pass_A_list': [[r['block'], r['m'], r['cond'], r['t'], r['o']] for r in results if r['pass_A']]}
    manifest = ev.finalize(summary)
    import json
    print(json.dumps(summary, indent=1)[:3000], 'digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
