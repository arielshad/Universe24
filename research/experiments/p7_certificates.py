"""Loop 5 Stage 0: gate-independent twisted-parity certificates for larger face-edge blocks.

    python research/experiments/p7_certificates.py

Protocol: research/loop5/preregistration.md. Writes research/evidence/p7-certificates/.
Positive control: J = <h> (quartets) must reproduce p5-species (224 of 384).
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidates as C  # noqa: E402
from harness import Evidence  # noqa: E402

TAB, INV, G = C.TAB, C.INV, C.G
IDENT = next(i for i in range(48) if all(TAB[i][g] == g for g in range(48)))
K = frozenset(k for k in range(48) if C.FRAMES[k] == (1, 0, 0))


def generate(gens):
    grp = {IDENT} | set(gens)
    while True:
        new = {TAB[a][b] for a in grp for b in grp} | grp
        if new == grp:
            return frozenset(grp)
        grp = new


def block_groups():
    h0 = C.CURRENT[0]
    H = generate(list(K) + [h0])
    subs = {generate([a, b]) for a in H for b in H}
    straddle = sorted((s for s in subs if not s <= K), key=lambda s: (len(s), sorted(s)))
    names = {}
    for s in straddle:
        if len(s) == 4:
            names[s] = 'quartet<' + str(min(g for g in s if g not in K)) + '>'
        elif len(s) == 8:
            names[s] = 'Q8_' + str(sum(1 for t in names if len(t) == 8))
        else:
            names[s] = 'H16'
    return H, straddle, names


def certificate(J, o):
    """Return (exists, v) for phi(g j) = phi(g) + [j not in K] e_ax(n_g), phi(c) + phi(c o) = v."""
    gens = list(J)
    for vbits in range(8):
        v = np.array([(vbits >> 2) & 1, (vbits >> 1) & 1, vbits & 1])
        phi, ok = {}, True
        for start in range(48):
            if start in phi or not ok:
                continue
            phi[start] = np.zeros(3, dtype=int)
            stack = [start]
            while stack and ok:
                g = stack.pop()
                ax = next(i for i, x in enumerate(C.FRAMES[g]) if x)
                nbrs = []
                for j in gens:
                    e = np.zeros(3, dtype=int)
                    if j not in K:
                        e[ax] = 1
                    nbrs.append((TAB[g][j], (phi[g] + e) % 2))
                nbrs.append((TAB[g][o], (phi[g] + v) % 2))
                nbrs.append((TAB[g][INV[o]], (phi[g] + v) % 2))
                for n, val in nbrs:
                    if n in phi:
                        ok &= bool(np.array_equal(phi[n], val))
                    else:
                        phi[n] = val
                        stack.append(n)
        if ok:
            return True, ''.join(map(str, v))
    return False, ''


def main():
    ev = Evidence('p7-certificates', task='Loop 5 Stage 0', command='python research/experiments/p7_certificates.py',
                  seeds={'randomness': 'none (exact GF(2) search over v, constraint propagation)'})
    H, straddle, names = block_groups()
    summary = {'H_order': len(H), 'blocks': {}}
    for J in straddle:
        stats = Counter()
        for o in range(48):
            ok, v = certificate(J, o)
            stats[ok] += 1
            ev.row('certificates.csv', {'block': names[J], 'block_size': len(J), 'o': o,
                                        'certificate': ok, 'v': v})
        summary['blocks'][names[J]] = {'size': len(J), 'with_certificate': stats[True], 'without': stats[False]}
    # Positive control: quartets with every edge root reproduce p5-species (224 of 384 (h, o)).
    total = 0
    for h in C.edge_roots():
        J = generate([h])
        total += sum(certificate(J, o)[0] for o in range(48))
    summary['positive_control_quartets_with_certificate'] = total
    summary['positive_control_ok'] = total == 224
    manifest = ev.finalize(summary)
    import json
    print(json.dumps(summary, indent=1), 'digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
