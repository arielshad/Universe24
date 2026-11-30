"""Loop 5 Stage 1: octet gates W(w) = w * t_|w| on Q8 face-edge blocks.

    python research/experiments/p7_octets.py

Family: one right multiplier t_k in J per occupation weight k = 1..7 (weights
0 and 8 fixed), t_1 outside K so a lone carrier crosses the edge. Every such
map is J-equivariant, count-preserving and bijective; the P5 quartet gates are
the same construction for J = <h>. Gates are filtered by degree <= 3 (forward
and inverse slot polynomials), then screened for every onsite o without a
Stage 0 certificate: U, M, S (exact), P (upper bound over GF(p)), drift.
Pre-registered budget: at most 10,000 gates per (J, o); a fixed-seed sample is
used if more pass the degree filter. Writes research/evidence/p7-octets/.
"""
from __future__ import annotations

import csv
import itertools
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidates as C  # noqa: E402
from harness import EVIDENCE, Evidence  # noqa: E402
from p7_certificates import IDENT, K, block_groups  # noqa: E402

TAB, INV = C.TAB, C.INV
BUDGET = 10_000


def setup():
    H, straddle, names = block_groups()
    octets = [(names[J], sorted(J, key=lambda g: (g not in K, g))) for J in straddle if len(J) == 8]
    for name, J in octets:
        assert J[0] == IDENT
    return octets


def gate_map(J, ts):
    """Return table[word] -> image word (bitmask over J order) for W(w) = w * t_|w|."""
    idx = {g: i for i, g in enumerate(J)}
    n = len(J)
    table = np.zeros(1 << n, dtype=np.int64)
    for w in range(1 << n):
        k = bin(w).count('1')
        if k in (0, n):
            table[w] = w
            continue
        t = ts[k - 1]
        img = 0
        for i in range(n):
            if w >> i & 1:
                img |= 1 << idx[TAB[J[i]][t]]
        table[w] = img
    return table


def degree_slot0(table, n):
    """Max degree of the multilinear polynomial of output slot 0 (Moebius transform)."""
    f = (table & 1).astype(np.int64)
    for i in range(n):
        step = 1 << i
        for start in range(0, 1 << n, step << 1):
            f[start + step:start + 2 * step] -= f[start:start + step]
    nz = np.flatnonzero(f)
    return max((bin(int(m)).count('1') for m in nz), default=0)


def admissible(J, ts):
    tab = gate_map(J, ts)
    inv = np.empty_like(tab)
    inv[tab] = np.arange(len(tab))
    n = len(J)
    return degree_slot0(tab, n) <= 3 and degree_slot0(inv, n) <= 3, tab


def rows_for(J, tab, o, classes):
    """Conservation rows for one octet gate and onsite o (uniform: classes=1; sublattice: 8)."""
    n = len(J)
    oi = INV[o]
    seen, roots = set(), []
    for g in range(48):
        if g in seen:
            continue
        blk = [TAB[g][j] for j in J]
        seen.update(blk)
        roots.append(g)
    rows = []
    for g in roots:
        ax = next(i for i, v in enumerate(C.FRAMES[g]) if v)
        for base in range(classes):
            cls = []
            for j in J:
                if classes == 1 or j in K:
                    cls.append(base)
                else:
                    b = [(base >> 2) & 1, (base >> 1) & 1, base & 1]
                    b[ax] ^= 1
                    cls.append(b[0] * 4 + b[1] * 2 + b[2])
            for w in range(1 << n):
                img = int(tab[w])
                row = [0] * (48 * classes)
                for i, j in enumerate(J):
                    ch = TAB[g][j]
                    row[TAB[ch][oi] * classes + cls[i]] += (img >> i) & 1
                    row[ch * classes + cls[i]] -= (w >> i) & 1
                rows.append(row)
    return rows


def drift_ok(J, ts, o):
    s = TAB[ts[0]][INV[o]]
    Rs = C.R[s]
    m = next(k for k in range(1, 13) if np.array_equal(np.linalg.matrix_power(Rs, k), np.eye(3, dtype=np.int64)))
    tot = sum(np.linalg.matrix_power(Rs, t) @ np.array([1, 0, 0]) for t in range(m))
    return bool(np.any(tot != 0)), s


def screen(args):
    name, J, ts, o = args
    _, tab = admissible(J, ts)
    urows = rows_for(J, tab, o, 1)
    U = len(C.nullspace_exact(urows, 48))
    M = C.vector_charges(urows) if U >= 4 else 0
    P = 384 - C.rank_mod_p(rows_for(J, tab, o, 8))
    drifts, s = drift_ok(J, ts, o)
    S = U - 1 - 3 * M
    return {'block': name, 'ts': '-'.join(map(str, ts)), 'o': o, 's': s, 'U': U, 'M': M, 'S': S, 'P_upper': P,
            'drift': drifts, 'pass_A': S == 0 and P == U and drifts}


def main():
    octets = setup()
    cert = {(r['block'], int(r['o'])): r['certificate'] == 'True'
            for r in csv.DictReader(open(EVIDENCE / 'p7-certificates' / 'certificates.csv'))}
    ev = Evidence('p7-octets', task='Loop 5 Stage 1 (octets)', command='python research/experiments/p7_octets.py',
                  seeds={'sample_rule': 'default_rng(10_000_000) if more than BUDGET admissible gates', 'budget': BUDGET})
    jobs, summary = [], {}
    # Positive control: the same construction on quartet blocks J = <h> must find admissible gates (P5: all 64).
    from p7_certificates import generate
    hq = C.CURRENT[0]
    Jq = sorted(generate([hq]), key=lambda g: (g not in K, g))
    qcross = [t for t in Jq if t not in K]
    qadm = sum(admissible(Jq, ts)[0] for ts in itertools.product(qcross, Jq, Jq))
    summary['positive_control_quartet_admissible'] = f'{qadm}/{len(qcross) * 16}'
    print('control', summary['positive_control_quartet_admissible'], flush=True)
    for name, J in octets:
        crossing = [t for t in J if t not in K]
        admiss = []
        for ts in itertools.product(crossing, J, J, J, J, J, J):
            ok, _ = admissible(J, ts)
            if ok:
                admiss.append(ts)
        rng = np.random.default_rng(10_000_000)
        chosen = admiss if len(admiss) <= BUDGET else [admiss[i] for i in sorted(rng.choice(len(admiss), BUDGET, replace=False))]
        open_o = [o for o in range(48) if not cert[(name, o)]]
        summary[name] = {'family_size': len(crossing) * 8 ** 6, 'degree_admissible': len(admiss),
                         'screened_gates': len(chosen), 'open_o': len(open_o)}
        print(name, summary[name], flush=True)
        jobs += [(name, J, ts, o) for ts in chosen for o in open_o]
    results = []
    with Pool(4) as pool:
        for r in pool.imap(screen, jobs, chunksize=8):
            ev.row('screen.csv', r)
            results.append(r)
    for name in [n for n, _ in octets]:
        rs = [r for r in results if r['block'] == name]
        summary[name].update({'screened_candidates': len(rs), 'pass_A': sum(r['pass_A'] for r in rs),
                              'min_P_upper': min((r['P_upper'] for r in rs), default=None),
                              'U_distribution': dict(Counter(r['U'] for r in rs)),
                              'P_distribution': dict(Counter(r['P_upper'] for r in rs))})
    summary['pass_A_list'] = [[r['block'], r['ts'], r['o']] for r in results if r['pass_A']][:200]
    manifest = ev.finalize(summary)
    import json
    print(json.dumps(summary, indent=1)[:3000])
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
