"""Loop 8 (pre-registered, research/loop8/preregistration.md): onsite blocks that mix frames.

    python research/experiments/p10_onsite_blocks.py [--workers 4]

For each order-8 subgroup J of 2O other than K and other than the Q8 inside 2T (excluded a priori: its
coarse index is >= 2 for every (t, o)): enumerate every J-equivariant, count-preserving, injective,
degree-<= 3 gate on one block with CP-SAT; check the positive controls; screen every interacting
admissible gate at every (t, o) with coarse index [2O : <J, t o^-1>] = 1.

Update template: gate on every block c.J at every node; each channel c then moves one cell along its own
frame to channel c.t; relabel by o. With mixed frames the 8-class parity flip and the lone-carrier
displacement are per channel (FRAMES[c]), unlike loop 7 where a block shared one frame.

Controls inside the run (any failure: no evidence):
  * K as a control block: for 40 seeded loop-7 rows, the general rows and drift reproduce the committed
    loop-7 table (runs/p9-onsite-face-cpsat/screen.csv, hash-checked) in U, M and drift.
  * Positive controls per J: the 8 plain relabellings and every admissible Fredkin-type gate are found.
  * Amendment 1 (research/loop8/preregistration.md): uniform and 8-class conservation rows depend on
    s = t o^-1 only, so U, M, S and P are solved once per (gate, s) and every (t, o) screen takes them
    from its key (drift is per screen). Checked on 200 seeded screens against the attempt-1 rows.
  * Every 100th (gate, s) key recomputed with the loop-5/6 linear algebra; every S = 0 key's U recomputed
    with candidates.nullspace_exact; every exact P above U certified (integer kernel vectors checked by
    exact multiplication meet the GF(p) bound) or decided by candidates.nullspace_exact.
  * Independent lattice oracle (p9_controls.onsite_step) on 40 seeded screens per J: sampled U equals U,
    lone-carrier displacement is non-zero iff drift; sampled P equals P_upper where P was computed.
Writes research/evidence/p10-onsite-blocks/; full table in ignored runs/p10-onsite-blocks/screen.csv.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import shutil
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '1')

import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidates as C  # noqa: E402
from harness import EVIDENCE, Evidence  # noqa: E402
from p7_certificates import K  # noqa: E402
from p7_fredkin import CENTRAL, fredkin_table  # noqa: E402
from p8_crossing import CROSS  # noqa: E402
from p8_index import generate  # noqa: E402
from p9_octet_cpsat import (P_FAST, _dedup, admissible_row, enumerate_block, nullity_qq,  # noqa: E402
                            rank_mod_p_fast, table_from_f, translate_tables, vector_charge_matrix)

TAB, INV = C.TAB, C.INV
IDENT = next(g for g in range(48) if all(TAB[g][x] == x for x in range(48)))
ROOT = Path(__file__).resolve().parents[2]


def axis(c):
    return next(i for i, v in enumerate(C.FRAMES[c]) if v)


def subgroups():
    """Order-8 subgroups of 2O in a fixed order, with names; K and the Q8 inside 2T are marked."""
    subs = sorted({frozenset(generate([a, b])) for a in range(48) for b in range(48)
                   if len(generate([a, b])) == 8}, key=lambda S: sorted(S))
    two_t = C.in_two_t()
    out, n = [], Counter()
    for S in subs:
        kind = 'C8' if any(len(generate([g])) == 8 for g in S) else 'Q8'
        n[kind] += 1
        name = 'K' if S == frozenset(K) else f'{kind}_{n[kind]}'
        status = 'done_loop7' if name == 'K' else 'excluded_index' if S <= two_t else 'screen'
        out.append((name, sorted(S, key=lambda g: (g != IDENT, g)), status))
    return out


def coarse_index(J, t, o):
    return 48 // len(generate(list(J) + [TAB[t][INV[o]]]))


def block_roots(J):
    seen, roots = set(), []
    for c in range(48):
        if c in seen:
            continue
        seen.update(TAB[c][k] for k in J)
        roots.append(c)
    return roots


def rows_to(J, tab, t, o, classes):
    """Conservation rows as first written (attempt 1): gate on blocks c.J, each channel ch moves along
    FRAMES[ch] to ch.t, relabel by o. For 8 classes a carrier leaving channel ch flips the parity of
    axis(ch). Kept only to check, on a seeded sample, that rows_s gives the same rows (Amendment 1)."""
    oi = INV[o]
    rows = []
    for c in block_roots(J):
        chans = [TAB[c][k] for k in J]
        for base in range(classes):
            moved = []
            for ch in chans:
                if classes == 1:
                    moved.append(0)
                else:
                    b = [(base >> 2) & 1, (base >> 1) & 1, base & 1]
                    b[axis(ch)] ^= 1
                    moved.append(b[0] * 4 + b[1] * 2 + b[2])
            for w in range(1 << len(J)):
                img = int(tab[w])
                row = [0] * (48 * classes)
                for i, ch in enumerate(chans):
                    row[TAB[TAB[ch][t]][oi] * classes + moved[i]] += (img >> i) & 1
                    row[ch * classes + base] -= (w >> i) & 1
                rows.append(row)
    return rows


def rows_s(J, tab, s, classes):
    """The same rows written through s = t o^-1 only (ch.t.o^-1 = ch.s; the parity flip depends on axis(ch),
    not on t). Uniform and 8-class conservation therefore depend on (gate, s), not on (t, o) separately,
    so each (gate, s) is solved once (Amendment 1); drift is still computed for every (t, o)."""
    rows = []
    for c in block_roots(J):
        chans = [TAB[c][k] for k in J]
        dest = [TAB[ch][s] for ch in chans]
        for base in range(classes):
            moved = []
            for ch in chans:
                if classes == 1:
                    moved.append(0)
                else:
                    b = [(base >> 2) & 1, (base >> 1) & 1, base & 1]
                    b[axis(ch)] ^= 1
                    moved.append(b[0] * 4 + b[1] * 2 + b[2])
            for w in range(1 << len(J)):
                img = int(tab[w])
                row = [0] * (48 * classes)
                for i, ch in enumerate(chans):
                    row[dest[i] * classes + moved[i]] += (img >> i) & 1
                    row[ch * classes + base] -= (w >> i) & 1
                rows.append(row)
    return rows


def rows_general(J, tab, t, o, classes):
    return rows_s(J, tab, TAB[t][INV[o]], classes)


def lone_target(J, tab):
    return J[int(np.flatnonzero([int(tab[1]) >> k & 1 for k in range(len(J))])[0])]


def drift_general(k, t, o):
    """A lone carrier at channel e moves (gate) to slot k, crosses along FRAMES of that channel, relabels:
    channel c -> c.s with s = k t o^-1, displacement FRAMES[c.k]. Drift iff the sum over one period of s
    is non-zero."""
    s = TAB[TAB[k][t]][INV[o]]
    period = len(generate([s]))
    c, tot = IDENT, np.zeros(3, dtype=np.int64)
    for _ in range(period):
        tot += np.array(C.FRAMES[TAB[c][k]])
        c = TAB[c][s]
    return bool(np.any(tot != 0)), s


def certified_nullity(A, upper):
    """Exact rational nullity of the integer matrix A with a certificate (Amendment 1). Lower bound: a
    rational nullspace basis (sparse QQ elimination), scaled to integer vectors, checked by exact integer
    multiplication (A V^T = 0) and independent (rank mod P_FAST = its size). Upper bound: `upper`, a GF(p)
    nullity (never below the rational nullity). Returns (nullity, how): 'certified' when the bounds meet;
    otherwise the loop-5/6 routine candidates.nullspace_exact decides ('fallback')."""
    from math import lcm

    from sympy import QQ
    from sympy.polys.matrices import DomainMatrix
    from sympy.polys.matrices.sdm import SDM
    A = np.asarray(A, dtype=np.int64)
    d = {}
    for i, j in zip(*np.nonzero(A)):
        d.setdefault(int(i), {})[int(j)] = QQ(int(A[i, j]))
    N = DomainMatrix.from_rep(SDM(d, A.shape, QQ)).nullspace().to_Matrix()
    V = []
    for k in range(N.rows):
        row = [N[k, j] for j in range(N.cols)]
        m = lcm(*[int(x.q) for x in row])
        V.append([int(x * m) for x in row])
    if V:
        vmax = max(abs(x) for r in V for x in r)
        amax = int(np.abs(A).max())
        if amax * vmax * A.shape[1] < 2**62:                  # exact in int64
            bad = np.any(A @ np.array(V, dtype=np.int64).T)
        else:
            bad = np.any(A.astype(object).dot(np.array(V, dtype=object).T))
        if bad:
            raise SystemExit('certificate: a nullspace vector is not in the kernel')
        if rank_mod_p_fast(np.array(V, dtype=object) % P_FAST) != len(V):
            return len(C.nullspace_exact(A.tolist(), A.shape[1])), 'fallback'
    if len(V) > upper:
        raise SystemExit(f'certificate: {len(V)} independent kernel vectors exceed the GF(p) bound {upper}')
    if len(V) == upper:
        return upper, 'certified'
    return len(C.nullspace_exact(A.tolist(), A.shape[1])), 'fallback'


def linalg(J, tab, s, slow=False):
    """Pre-registered screen rule for one (gate, s): exact U; M when U >= 4; S = U - 1 - 3M; P only where it
    decides (S = 0): GF(p) bound, then exact P if the bound exceeds U. slow=True: loop-5/6 routines."""
    from p8_crossing import vector_charges_fast
    ur = np.array(rows_s(J, tab, s, 1), dtype=np.int64)
    if slow:
        U = len(C.nullspace_exact(ur.tolist(), 48))
        M = vector_charges_fast(ur) if U >= 4 else 0
    else:
        U = nullity_qq(_dedup(ur))
        M = nullity_qq(_dedup(vector_charge_matrix(ur))) if U >= 4 else 0
    S = U - 1 - 3 * M
    P_up, P_exact, how = '', '', ''
    if S == 0:
        pr = _dedup(np.array(rows_s(J, tab, s, 8), dtype=np.int64))
        P_up = 384 - (C.rank_mod_p(pr) if slow else rank_mod_p_fast(pr))
        if P_up == U:
            P_exact, how = U, 'bound_equals_U'
        elif slow:
            P_exact, how = len(C.nullspace_exact(pr.tolist(), 384)), 'slow'
        else:
            P_exact, how = certified_nullity(pr, P_up)
    return {'U': U, 'M': M, 'S': S, 'P_upper': P_up, 'P_exact': P_exact, 'P_how': how}


def judge8(J, tab, t, o, slow=False):
    lin = linalg(J, tab, TAB[t][INV[o]], slow)
    d, s = drift_general(lone_target(J, tab), t, o)
    return {'s': s, **{k: v for k, v in lin.items() if k != 'P_how'}, 'drift': d,
            'pass_A': lin['S'] == 0 and lin['P_exact'] == lin['U'] and d}


def key_job(job):
    name, i, J, tab, s = job
    return (name, i, s), linalg(J, tab, s)


def key_job_slow(job):
    name, i, J, tab, s = job
    return (name, i, s), linalg(J, tab, s, slow=True)


def key_job_slow_u(job):
    name, i, J, tab, s = job
    return (name, i, s), len(C.nullspace_exact(rows_s(J, tab, s, 1), 48))


def keep_swap(J, tab):
    """For each index-2 subgroup N of J: 'keep' if the gate preserves the count on N, 'swap' if it maps the
    count on J minus N to N, else None. Returns {N as tuple: kind}."""
    idx = {g: i for i, g in enumerate(J)}
    subs = {frozenset(generate([a, b])) for a in J for b in J}
    out = {}
    pop = [bin(w).count('1') for w in range(256)]
    for N in subs:
        if len(N) * 2 != len(J):
            continue
        mN = sum(1 << idx[g] for g in N)
        keep = all(pop[int(tab[w]) & mN] == pop[w & mN] for w in range(256))
        swap = all(pop[int(tab[w]) & mN] == pop[w & ~mN & 255] for w in range(256))
        out[tuple(sorted(N))] = 'keep' if keep else 'swap' if swap else None
    return out


def refined_bound(J, ks, t, o):
    s = TAB[t][INV[o]]
    best = 1
    for N, kind in ks.items():
        if kind is None:
            continue
        m = IDENT if kind == 'keep' else next(g for g in J if g not in N)
        best = max(best, 48 // len(generate(list(N) + [TAB[m][s]])))
    return best


def oracle_job(job):
    from p9_controls import lone_displacement, onsite_step, sampled
    r, J, tab, seed = job
    t, o = int(r['t']), int(r['o'])
    stepper = lambda z, L: onsite_step(z, L, J, tab, t, o)  # noqa: E731
    su, sp = sampled(stepper, seed)
    d = lone_displacement(stepper, int(r['s']))
    moved = d is not None and any(d)
    ok = su == r['U'] and d is not None and moved == r['drift'] and (r['P_upper'] == '' or sp == r['P_upper'])
    return {'block': r['block'], 'solution': r['solution'], 't': t, 'o': o, 'U': r['U'], 'sampled_U': su,
            'P_upper': r['P_upper'], 'sampled_P': sp, 'drift': r['drift'],
            'lone_displacement': '' if d is None else ' '.join(map(str, d)), 'match': ok}


def k_control(rng):
    """General rows and drift on J = K must reproduce the committed loop-7 onsite table."""
    path = ROOT / 'runs' / 'p9-onsite-face-cpsat' / 'screen.csv'
    summ = json.loads((EVIDENCE / 'p9-onsite-face-cpsat' / 'summary.json').read_text())
    if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest() != summ['screen']['full_table_sha256']:
        raise SystemExit(f'{path} missing or not the committed loop-7 table')
    rows = list(csv.DictReader(open(path)))
    gates = [ln.strip() for ln in open(EVIDENCE / 'p9-controls' / 'gates_K_onsite.txt')]
    J = sorted(K, key=lambda g: (g != IDENT, g))
    lt = translate_tables(J)
    out = []
    for i in rng.choice(len(rows), 40, replace=False):
        r = rows[int(i)]
        f = np.array([(int(gates[int(r['solution'])], 16) >> w) & 1 for w in range(256)], dtype=np.int64)
        tab = table_from_f(f, lt)
        got = judge8(J, tab, int(r['t']), int(r['o']))
        same = (got['U'], got['M'], got['drift'], got['s']) == (int(r['U']), int(r['M']), r['drift'] == 'True', int(r['s']))
        out.append({'solution': r['solution'], 't': r['t'], 'o': r['o'], 'U': r['U'], 'U_general': got['U'],
                    'M': r['M'], 'M_general': got['M'], 'drift': r['drift'], 'drift_general': got['drift'],
                    'match': same})
    return out


def _enum(args):
    name, J = args
    return enumerate_block(J, 100_000, require_crossing=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--workers', type=int, default=4)
    args = ap.parse_args()
    rng = np.random.default_rng(8800)
    kc = k_control(rng)
    if not all(r['match'] for r in kc):
        raise SystemExit('K control failed: general rows/drift do not reproduce loop 7; nothing written')
    plan = subgroups()
    todo = [(name, J) for name, J, status in plan if status == 'screen']
    with Pool(min(args.workers, len(todo))) as pool:
        enum = pool.map(_enum, todo, chunksize=1)
    blocks = []
    for (name, J), (sols, lt, st, complete) in zip(todo, enum):
        print(name, st, len(sols), 'solutions', flush=True)
        if not complete:
            raise SystemExit(f'{name}: enumeration incomplete ({st}, {len(sols)}); nothing written')
        found = {sol.tobytes() for sol in sols}
        idx = {g: i for i, g in enumerate(J)}
        plain = set()
        for j in J:                                         # W(w)_s = w_{s.j}: slot-0 output is w at slot j
            plain.add(np.array([(w >> idx[j]) & 1 for w in range(256)], dtype=np.int64).tobytes())
        fred = set()
        for mm in J:
            if mm in (IDENT, CENTRAL) or CENTRAL not in J:
                continue
            for cond in ('eq', 'ne'):
                for t in J:
                    tab = fredkin_table(J, mm, cond, t)
                    v, ok, _ = admissible_row(J, tab)
                    if ok:
                        fred.add((tab & 1).astype(np.int64).tobytes())
        if not plain <= found or not fred <= found:
            raise SystemExit(f'{name}: positive control failed (plain {len(plain & found)}/{len(plain)}, '
                             f'Fredkin {len(fred & found)}/{len(fred)}); nothing written')
        blocks.append((name, J, sols, lt, st, len(plain), len(fred)))
    ev = Evidence('p10-onsite-blocks', task='Loop 8: mixed-frame onsite blocks',
                  command='python research/experiments/p10_onsite_blocks.py',
                  seeds={'solver': 'ortools CP-SAT, enumerate_all_solutions, single worker (deterministic)',
                         'K_control_and_oracle_sample': 'numpy default_rng(8800)', 'P_FAST': P_FAST})
    for r in kc:
        ev.row('k_control.csv', r)
    for name, J, status in plan:
        ev.row('subgroups.csv', {'name': name, 'elements': ' '.join(map(str, J)), 'status': status,
                                 'coarse_index_1_pairs': sum(coarse_index(J, t, o) == 1 for t in CROSS for o in range(48))})
    jobs, per_block, gates = [], {}, {}
    for name, J, sols, lt, st, nplain, nfred in blocks:
        adm = inter = 0
        lines = []
        for i, f in enumerate(sols):
            lines.append(format(int(''.join(str(int(b)) for b in f[::-1]), 2), '064x'))
            tab = table_from_f(f, lt)
            v, ok, linear = admissible_row(J, tab)
            ks = keep_swap(J, tab) if ok and not linear else {}
            kinds = ';'.join(f'{"-".join(map(str, N))}:{k}' for N, k in sorted(ks.items()) if k)
            ev.row('solutions.csv', {'block': name, 'solution': i, **v, 'admissible': ok, 'plain_relabel': linear,
                                     'keep_swap': kinds})
            adm += ok
            if ok and not linear:
                inter += 1
                gates[(name, i)] = (J, tab, ks)
                jobs += [(name, i, t, o) for t in CROSS for o in range(48) if coarse_index(J, t, o) == 1]
        (ev.dir / f'gates_{name}.txt').write_text('\n'.join(lines) + '\n')
        per_block[name] = {'solver_status': st, 'enumeration_complete': True, 'solutions': len(sols),
                           'plain_relabellings_found': nplain, 'fredkin_found': nfred, 'admissible': adm,
                           'interacting_admissible': inter}
        print(name, per_block[name], flush=True)
    # Amendment 1: rows depend on s = t o^-1 only. Check rows_s against the attempt-1 rows on a seeded sample.
    same_rows = 0
    for n in rng.choice(len(jobs), 200, replace=False):
        name, i, t, o = jobs[int(n)]
        J, tab, _ = gates[(name, i)]
        same_rows += all(rows_to(J, tab, t, o, c) == rows_s(J, tab, TAB[t][INV[o]], c) for c in (1, 8))
    if same_rows != 200:
        raise SystemExit(f'rows_s differs from the attempt-1 rows on {200 - same_rows} of 200 samples')
    keys = sorted({(name, i, TAB[t][INV[o]]) for name, i, t, o in jobs})
    run_dir = ROOT / 'runs' / 'p10-onsite-blocks'
    run_dir.mkdir(parents=True, exist_ok=True)
    ckpt = run_dir / 'keys.jsonl'                          # checkpoint (container restarts), tied to this script
    tag = {'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           'git_head': json.loads((ev.dir / 'env.json').read_text())['git_head']}
    lin, resumed = {}, 0
    if ckpt.exists():
        lines_ = ckpt.read_text().splitlines()
        if lines_ and json.loads(lines_[0]) == tag:
            for ln in lines_[1:]:
                try:
                    k, v = json.loads(ln)
                except json.JSONDecodeError:
                    break                                  # a torn last line
                lin[tuple(k)] = v
            resumed = len(lin)
    with open(ckpt, 'w') as fh:                            # rewrite cleanly (drops a torn line)
        fh.write(json.dumps(tag) + '\n')
        for k, v in lin.items():
            fh.write(json.dumps([list(k), v]) + '\n')
    todo_keys = [(n_, i, gates[(n_, i)][0], gates[(n_, i)][1], s) for n_, i, s in keys if (n_, i, s) not in lin]
    print('keys', len(keys), 'resumed', resumed, 'to do', len(todo_keys), 'screens', len(jobs), flush=True)
    with Pool(args.workers) as pool:
        with open(ckpt, 'a') as fh:
            for n, (k, v) in enumerate(pool.imap_unordered(key_job, todo_keys, chunksize=4)):
                lin[k] = v
                fh.write(json.dumps([list(k), v]) + '\n')
                fh.flush()
                if n % 2000 == 0:
                    print('key', n, '/', len(todo_keys), flush=True)
        S0_keys = [k for k in keys if lin[k]['S'] == 0]
        sample = keys[::100]
        slow = pool.map(key_job_slow, [(n_, i, gates[(n_, i)][0], gates[(n_, i)][1], s) for n_, i, s in sample],
                        chunksize=1)
        slowU = pool.map(key_job_slow_u, [(n_, i, gates[(n_, i)][0], gates[(n_, i)][1], s) for n_, i, s in S0_keys],
                         chunksize=8)
        full = run_dir / 'screen.csv'
        results, dcache, bcache = [], {}, {}
        with open(full, 'w', newline='') as fh:
            writer = None
            for name, i, t, o in jobs:
                J, tab, ks = gates[(name, i)]
                s_key = TAB[t][INV[o]]
                k = lone_target(J, tab)
                if (k, t, o) not in dcache:
                    dcache[(k, t, o)] = drift_general(k, t, o)
                d, s = dcache[(k, t, o)]
                if (name, i, s_key) not in bcache:
                    bcache[(name, i, s_key)] = refined_bound(J, ks, t, o)
                L = lin[(name, i, s_key)]
                r = {'block': name, 'solution': i, 't': t, 'o': o, 's': s, 'U': L['U'], 'M': L['M'], 'S': L['S'],
                     'P_upper': L['P_upper'], 'P_exact': L['P_exact'], 'drift': d,
                     'pass_A': L['S'] == 0 and L['P_exact'] == L['U'] and d,
                     'refined_bound': bcache[(name, i, s_key)]}
                if writer is None:
                    writer = csv.DictWriter(fh, fieldnames=list(r), lineterminator='\n')
                    writer.writeheader()
                writer.writerow(r)
                results.append(r)
        orc_rows = []
        for name in per_block:
            idxs = [n for n, r in enumerate(results) if r['block'] == name]
            for n in rng.choice(idxs, min(40, len(idxs)), replace=False):
                r = results[int(n)]
                J, tab, _ = gates[(r['block'], r['solution'])]
                orc_rows.append((r, J, tab, 8801 + len(orc_rows)))
        orc = pool.map(oracle_job, orc_rows, chunksize=1)
    s0_path = run_dir / 'S0_keys.csv'                     # about 22k rows: kept in runs/, hash in summary
    with open(s0_path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['block', 'solution', 'key_s', 'U', 'M', 'S', 'P_upper', 'P_exact',
                                           'P_how'], lineterminator='\n')
        w.writeheader()
        for k in S0_keys:
            w.writerow({'block': k[0], 'solution': k[1], 'key_s': k[2], **lin[k]})
    s0_agg = Counter((k[0], lin[k]['U'], lin[k]['P_upper'], lin[k]['P_exact'], lin[k]['P_how']) for k in S0_keys)
    for (b, U, pu, pe, how), cnt in sorted(s0_agg.items()):
        ev.row('S0_keys_aggregate.csv', {'block': b, 'U': U, 'P_upper': pu, 'P_exact': pe, 'P_how': how,
                                         'keys': cnt})
    s0d = Counter((r['block'], r['U'], r['P_exact'], r['drift']) for r in results if r['S'] == 0)
    for (b, U, pe, d), cnt in sorted(s0d.items()):
        ev.row('S0_screens_aggregate.csv', {'block': b, 'U': U, 'P_exact': pe, 'drift': d, 'screens': cnt})
    mism = 0
    for k, rs in slow:
        fast = {x: lin[k][x] for x in ('U', 'M', 'S', 'P_upper', 'P_exact')}
        same = {x: rs[x] for x in fast} == fast
        mism += not same
        ev.row('fast_vs_slow_control.csv', {'block': k[0], 'solution': k[1], 'key_s': k[2], 'match': same,
                                            **fast, **{f'slow_{x}': rs[x] for x in fast}})
    mism_u = sum(lin[k]['U'] != u for k, u in slowU)
    uncertified = sum(1 for k in S0_keys if lin[k]['P_how'] == 'fallback')
    for r in orc:
        ev.row('oracle_control.csv', r)
    bad_bound = sum(r['U'] < r['refined_bound'] for r in results)
    if mism or mism_u or not all(r['match'] for r in orc) or bad_bound:
        shutil.rmtree(ev.dir)
        raise SystemExit(f'control failed: fast/slow {mism}, S0 slow U {mism_u}, '
                         f'oracle {sum(not r["match"] for r in orc)}, refined-bound violations {bad_bound}; '
                         'evidence deleted')
    agg = Counter((r['block'], r['U'], r['M'], r['S'], r['drift']) for r in results)
    for (b, U, M, S, d), cnt in sorted(agg.items()):
        ev.row('aggregate.csv', {'block': b, 'U': U, 'M': M, 'S': S, 'drift': d, 'count': cnt})
    passing = [r for r in results if r['pass_A']]
    for r in passing:
        ev.row('pass_A.csv', r)
    min_u = {}
    for r in results:
        key = (r['block'], r['t'], r['o'])
        mu, mb = min_u.get(key, (10**9, 10**9))
        min_u[key] = (min(mu, r['U']), min(mb, r['refined_bound']))
    summary = {'blocks': per_block, 'excluded_a_priori': [n for n, _, s in plan if s == 'excluded_index'],
               'screened': len(results), 'pass_A': len(passing),
               'S0': sum(r['S'] == 0 for r in results), 'S0_drifting': sum(r['S'] == 0 and r['drift'] for r in results),
               'min_U': {b: min(r['U'] for r in results if r['block'] == b) for b in per_block},
               'refined_bound': {'violations': bad_bound,
                                 'pairs_min_U_equals_min_bound': sum(mu == mb for mu, mb in min_u.values()),
                                 'pairs': len(min_u)},
               'gates_with_keep_or_swap': {b: sum(1 for (bb, _), (_, _, ks) in gates.items() if bb == b and any(ks.values()))
                                           for b in per_block},
               'keys': {'distinct_gate_s': len(keys), 'resumed_from_checkpoint': resumed, 'S0': len(S0_keys),
                        'P_how': dict(Counter(lin[k]['P_how'] for k in S0_keys)), 'P_fallback': uncertified},
               'controls': {'K_rows': len(kc), 'rows_s_equals_attempt1_rows': same_rows,
                            'fast_vs_slow': {'keys': len(sample), 'mismatches': mism},
                            'S0_keys_U_by_loop56_routine': {'keys': len(slowU), 'mismatches': mism_u},
                            'oracle': {'screens': len(orc), 'matches': sum(r['match'] for r in orc)}},
               'S0_keys_table_sha256': hashlib.sha256(s0_path.read_bytes()).hexdigest(),
               'full_table': 'runs/p10-onsite-blocks/screen.csv (regenerate with command.txt)',
               'full_table_sha256': hashlib.sha256(full.read_bytes()).hexdigest()}
    print(json.dumps(summary, indent=1), 'digest', ev.finalize(summary)['results_digest'])


if __name__ == '__main__':
    main()
