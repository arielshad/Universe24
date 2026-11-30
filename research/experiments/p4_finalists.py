"""P4 Stages B and C on screened candidates.

    python research/experiments/p4_finalists.py

No candidate passed Stage A (research/evidence/p4-screen). As a labelled
post hoc extension (deviation 1 in research/p4/results.md), Stages B and C run
on the "best partial" candidates: U = 1 (only Q conserved) with every channel
drifting. Writes research/evidence/p4-finalists/.
"""
from __future__ import annotations

import csv
import sys
from math import sqrt
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import candidates as C  # noqa: E402
from harness import EVIDENCE, Evidence  # noqa: E402
from p2_charges import rank_mod_p  # noqa: E402
from p3b_response import moments, t_quantile_975  # noqa: E402
from universe24.core import Engine  # noqa: E402

SAMPLES = 2000
DENS = (0.125, 0.25, 0.5, 0.75)


def stage_b(h, o):
    tensor = C.candidate_tensor(h, o)  # raises unless 2O-equivariant, degree <= 3, strict support
    eng = Engine(tensor)
    rng = np.random.default_rng(7_000_000 + 100 * h + o)
    ok = {'oracle': True, 'inverse': True, 'conserved': True, 'domain': True}
    for L in (5, 6):
        for _ in range(10):
            bits = (rng.random((48, L**3)) < rng.choice(DENS)).astype(np.int64)
            s = C.candidate_prepare(bits, L, h, o)
            seed, z, tot = s, bits.copy(), int(bits.sum())
            for _ in range(30):
                s = eng.step(s)
                z = C.candidate_sector_map(z, L, h, o)
                ok['oracle'] &= np.array_equal(np.asarray(s.b, dtype=np.int64) - 1, z)
                ok['conserved'] &= int(z.sum()) == tot
                ok['domain'] &= bool(np.isin(np.asarray(s.a), (1, 2)).all() and np.isin(np.asarray(s.b), (1, 2)).all())
            back = s
            for _ in range(30):
                back = eng.inverse_step(back)
            ok['inverse'] &= back.same_as(seed)
    return {'monomials': len(tensor.monomials), 'tensor_sha256': tensor.fingerprint, **ok,
            'pass_B': all(ok.values())}


def sampled_bounds(h, o):
    """Upper bounds on conserved linear charges for T^k, k = 1..6 (uniform L=5, sublattice L=6)."""
    out = {}
    for fam, L, classes in (('uniform', 5, 1), ('sublattice', 6, 8)):
        rng = np.random.default_rng(7_100_000 + 100 * h + o + (0 if classes == 1 else 50))
        co = np.indices((L, L, L)).reshape(3, -1)
        label = (co[0] % 2) * 4 + (co[1] % 2) * 2 + (co[2] % 2) if classes == 8 else np.zeros(L**3, dtype=int)
        onehot = np.zeros((L**3, classes), dtype=np.int64)
        onehot[np.arange(L**3), label] = 1
        rows = {k: [] for k in range(1, 7)}
        for _ in range(SAMPLES):
            bits = (rng.random((48, L**3)) < DENS[int(rng.integers(4))]).astype(np.int64)
            base = (bits @ onehot).reshape(-1)
            z = bits
            for k in range(1, 7):
                z = C.candidate_sector_map(z, L, h, o)
                rows[k].append((z @ onehot).reshape(-1) - base)
        n = 48 * classes
        for k in range(1, 7):
            out[f'{fam}_k{k}'] = n - rank_mod_p(rows[k], n)
    return out


def response_seed(args):
    h, o, i = args
    L, R, T, pbg = 32, 3, 12, 0.5
    co = np.indices((L, L, L)).reshape(3, -1) - L // 2
    ball = (co * co).sum(axis=0) <= R * R
    rng = np.random.default_rng(7_200_000 + 1000 * o + 10_000 * h + i)
    A = (rng.random((48, L**3)) < pbg).astype(np.int64)
    B = A.copy()
    B[:, ball] = 1
    za, zb, fa, fb = A, B, A.copy(), B.copy()
    for _ in range(T):
        za, zb = C.candidate_sector_map(za, L, h, o), C.candidate_sector_map(zb, L, h, o)
        fa, fb = C.candidate_free_step(fa, L, h, o), C.candidate_free_step(fb, L, h, o)
    law = moments(zb.sum(axis=0) - za.sum(axis=0), co)
    free = moments(fb.sum(axis=0) - fa.sum(axis=0), co)
    return h, o, i, law, free


def main():
    screen = list(csv.DictReader(open(EVIDENCE / 'p4-screen' / 'candidates.csv')))
    passing = [r for r in screen if r['pass_A'] == 'True']
    post_hoc = not passing
    pool_rows = passing or [r for r in screen if r['U'] == '1' and r['all_channels_drift'] == 'True']
    cands = [(int(r['h']), int(r['o'])) for r in pool_rows]
    ev = Evidence('p4-finalists', task='P4 Stages B, C', command='python research/experiments/p4_finalists.py',
                  seeds={'stage_B': '7_000_000 + 100*h + o', 'stage_C_bounds': '7_100_000 + 100*h + o (+50 sublattice)',
                         'stage_C_response': '7_200_000 + 10_000*h + 1000*o + i, i=0..15',
                         'selection': 'pass_A' if passing else 'post hoc: U=1 and all channels drift'})
    b_results = {}
    for h, o in cands:
        b = stage_b(h, o)
        b_results[(h, o)] = b
        ev.row('stage_b.csv', {'h': h, 'o': o, **b})
    b_pass = [k for k in cands if b_results[k]['pass_B']]
    chosen = sorted(b_pass)[:8]  # all share velocity-set A4; ties broken by label (pre-registered)
    bounds = {}
    for h, o in chosen:
        bounds[(h, o)] = sampled_bounds(h, o)
        ev.row('stage_c_bounds.csv', {'h': h, 'o': o, **bounds[(h, o)]})
    jobs = [(h, o, i) for h, o in chosen for i in range(16)]
    per = {}
    with Pool(4) as pool:
        for h, o, i, law, free in pool.imap(response_seed, jobs):
            ev.row('stage_c_response.csv', {'h': h, 'o': o, 'seed_index': i, 'A4_law': law[0], 'A4_free': free[0],
                                            'Rg_law': law[1], 'Rg_free': free[1]})
            per.setdefault((h, o), []).append((law, free))
    tq = t_quantile_975(15)
    resp = {}
    for k, v in per.items():
        d = [abs(a[0]) - abs(b[0]) for a, b in v]
        m, se = float(np.mean(d)), float(np.std(d, ddof=1)) / sqrt(len(d))
        resp[f'{k[0]}_{k[1]}'] = {'mean_delta_absA4': m, 'ci95': [m - tq * se, m + tq * se],
                                 'A4_law_mean': float(np.mean([a[0] for a, _ in v])),
                                 'A4_free_mean': float(np.mean([b[0] for _, b in v])),
                                 'Rg_ratio': float(np.mean([a[1] / b[1] for a, b in v]))}
    summary = {'post_hoc_extension': post_hoc, 'stage_B_candidates': len(cands), 'stage_B_pass': len(b_pass),
               'stage_C_candidates': [list(k) for k in chosen],
               'sampled_bounds': {f'{k[0]}_{k[1]}': v for k, v in bounds.items()},
               'response': resp,
               'reference_current_law_p3b_L32_p05': {'A4_law': -0.1801, 'Rg_ratio': 0.6661}}
    manifest = ev.finalize(summary)
    import json
    print(json.dumps({k: v for k, v in summary.items() if k != 'sampled_bounds'}, indent=1))
    print(json.dumps(summary['sampled_bounds'], indent=0)[:1500])
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
