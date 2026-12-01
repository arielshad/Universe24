"""P3b: isotropy of the response to a signal in a uniform background gas.

    python research/experiments/p3b_response.py

Protocol: research/p3/p3b-preregistration.md. Writes research/evidence/p3b-response/.
"""
from __future__ import annotations

import sys
from fractions import Fraction
from math import sqrt
from pathlib import Path

import numpy as np
import sympy

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as c  # noqa: E402
from harness import Evidence  # noqa: E402
from p1_sweep import blocked  # noqa: E402

DENSITIES = (Fraction(1, 4), Fraction(1, 2))
SIZES = (31, 32)
SEEDS = 16
R = 3
T = 12
MARKS = (0, 6, 12)


def displacement(L):
    co = c.coords(L)
    return (co - L // 2 + L // 2) % L - L // 2  # minimal image about the centre L//2


def moments(d_weights, disp):
    w = np.asarray(d_weights, dtype=np.int64).astype(object)
    r2 = (disp * disp).sum(axis=0).astype(object)
    s4 = int((w * (disp[0].astype(object) ** 4 + disp[1].astype(object) ** 4 + disp[2].astype(object) ** 4)).sum())
    r4 = int((w * r2 * r2).sum())
    s2 = int((w * r2).sum())
    tot = int(w.sum())
    if r4 <= 0 or tot <= 0:
        return None, None
    return float(Fraction(s4, r4) - Fraction(3, 5)), sqrt(s2 / tot) if s2 > 0 else 0.0


def t_quantile_975(df):
    """Exact-enough 97.5% Student t quantile by bisection on the regularized incomplete beta."""

    def cdf(t):
        z = df / (df + t * t)
        tail = sympy.betainc_regularized(sympy.Rational(df, 2), sympy.Rational(1, 2), 0, z)
        return 1 - float(tail) / 2

    lo, hi = 0.0, 20.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if cdf(mid) < 0.975 else (lo, mid)
    return (lo + hi) / 2


def t_pvalue_two_sided(t, df):
    z = df / (df + t * t)
    return float(sympy.betainc_regularized(sympy.Rational(df, 2), sympy.Rational(1, 2), 0, z))


def holm(p):
    order = sorted(p, key=p.get)
    out, running = {}, 0.0
    for i, k in enumerate(order):
        running = max(running, min(1.0, (len(order) - i) * p[k]))
        out[k] = running
    return out


def run_cell(cell, pbg, L, ev):
    disp = displacement(L)
    ball = (disp * disp).sum(axis=0) <= R * R
    eng = c.engine()
    deltas, ratios = [], []
    for i in range(SEEDS):
        seed = 6_000_000 + 1000 * cell + i
        rng = np.random.default_rng(seed)
        A = (rng.random((48, L**3)) < float(pbg)).astype(np.int64)
        B = A.copy()
        B[:, ball] = 1
        added = int(B.sum() - A.sum())
        sa, sb = c.prepare(A, L), c.prepare(B, L)
        fa, fb = A.copy(), B.copy()
        tot = [int(A.sum()), int(B.sum())]
        final = {}
        for t in range(T + 1):
            za, zb = c.occupation(sa), c.occupation(sb)
            if [int(za.sum()), int(zb.sum())] != tot or [int(fa.sum()), int(fb.sum())] != tot:
                raise AssertionError('total occupation not conserved')
            gate = blocked(zb, L)
            row = {'cell': cell, 'p_bg': str(pbg), 'L': L, 'seed': seed, 't': t, 'added': added,
                   'blocked_quartets_law_B': gate}
            if t in MARKS:
                a4l, rgl = moments(c.node_load(zb) - c.node_load(za), disp)
                a4f, rgf = moments(c.node_load(fb) - c.node_load(fa), disp)
                row.update({'A4_law': a4l, 'A4_free': a4f, 'Rg_law': rgl, 'Rg_free': rgf})
                final = row
            ev.row('series.csv', {**{'A4_law': '', 'A4_free': '', 'Rg_law': '', 'Rg_free': ''}, **row})
            if t < T:
                sa, sb = eng.step(sa), eng.step(sb)
                fa, fb = c.free_step(fa, L), c.free_step(fb, L)
        deltas.append(abs(final['A4_law']) - abs(final['A4_free']))
        ratios.append(final['Rg_law'] / final['Rg_free'])
        print(cell, i, flush=True)
    return deltas, ratios


def regime_check(ev):
    """Gate activity per update in the original P3 design at L = 31 (ball into vacuum)."""
    L, Rb = 31, 31 // 8
    Tb = L // 2 - Rb - 1
    co = c.coords(L) - L // 2
    ball = (co * co).sum(axis=0) <= Rb * Rb
    eng = c.engine()
    for i in range(8):
        rng = np.random.default_rng(3_000_000 + 1000 * L + i)
        bits = np.zeros((48, L**3), dtype=np.int64)
        bits[:, ball] = (rng.random((48, int(ball.sum()))) < 0.5).astype(np.int64)
        s = c.prepare(bits, L)
        for t in range(Tb + 1):
            ev.row('p3_regime_check.csv', {'L': L, 'seed': 3_000_000 + 1000 * L + i, 't': t,
                                           'blocked_quartets': blocked(c.occupation(s), L)})
            if t < Tb:
                s = eng.step(s)


def main():
    ev = Evidence('p3b-response', task='S1.3 / P3b', command='python research/experiments/p3b_response.py',
                  seeds={'seed_rule': '6_000_000 + 1000*cell + i, i=0..15; cell = 2*density_index + size_index',
                         'densities': [str(d) for d in DENSITIES], 'sizes': SIZES, 'ball_radius': R, 'window': T,
                         'regime_check': '3_000_000 + 1000*31 + i, i=0..7 (P3 L=31 seeds)'})
    regime_check(ev)
    tq = t_quantile_975(SEEDS - 1)
    cells, pvals = {}, {}
    cell = 0
    for pbg in DENSITIES:
        for L in SIZES:
            deltas, ratios = run_cell(cell, pbg, L, ev)
            m, sd = float(np.mean(deltas)), float(np.std(deltas, ddof=1))
            se = sd / sqrt(SEEDS)
            tstat = m / se if se else 0.0
            key = f'p{pbg}_L{L}'
            pvals[key] = t_pvalue_two_sided(tstat, SEEDS - 1) if se else 1.0
            lo, hi = m - tq * se, m + tq * se
            cells[key] = {'p_bg': str(pbg), 'L': L, 'mean_delta_absA4': m, 'se': se, 'ci95': [lo, hi],
                          'decision': 'law isotropises' if hi < 0 else 'rejected' if lo >= 0 else 'inconclusive',
                          'mean_Rg_ratio_law_over_free': float(np.mean(ratios)),
                          'p_two_sided': pvals[key]}
            cell += 1
    adj = holm(pvals)
    for k in cells:
        cells[k]['p_holm4'] = adj[k]
        ev.row('cells.csv', {'cell': k, **{a: (round(b, 8) if isinstance(b, float) else b)
                                           for a, b in cells[k].items() if a != 'ci95'},
                             'ci_lo': round(cells[k]['ci95'][0], 8), 'ci_hi': round(cells[k]['ci95'][1], 8)})
    summary = {'t_quantile_975_df15': tq, 'cells': cells}
    manifest = ev.finalize(summary)
    for k, v in cells.items():
        print(k, round(v['mean_delta_absA4'], 5), [round(x, 5) for x in v['ci95']], v['decision'],
              'Rg ratio', round(v['mean_Rg_ratio_law_over_free'], 4), 'holm', round(v['p_holm4'], 4))
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
