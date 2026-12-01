"""S1.2 (post hoc, labelled): effect sizes and family-wise correction for P1.

    python research/experiments/p1_effects.py

Reads research/evidence/p1-sweep/cases.csv (the confirmatory data) and writes
research/evidence/p1-effects/. Nothing here was pre-registered: it exists to
test whether the pre-registered "hinders at p = 1/4" decision survives
multiplicity correction and has a meaningful effect size.
"""
from __future__ import annotations

import csv
import sys
from fractions import Fraction
from math import comb, sqrt
from pathlib import Path
from statistics import mean, median, stdev

sys.path.insert(0, str(Path(__file__).resolve().parent))
from harness import EVIDENCE, Evidence  # noqa: E402
from p1_sweep import wilson  # noqa: E402


def sign_test_two_sided(k, n):
    """Exact two-sided binomial test of k successes in n at p = 1/2."""
    if n == 0:
        return 1.0
    tail = sum(comb(n, j) for j in range(0, min(k, n - k) + 1)) / 2**n
    return min(1.0, 2 * tail)


def holm(pvalues: dict) -> dict:
    order = sorted(pvalues, key=pvalues.get)
    m, running, out = len(order), 0.0, {}
    for i, key in enumerate(order):
        running = max(running, min(1.0, (m - i) * pvalues[key]))
        out[key] = running
    return out


def median_ci(values, z=1.959963984540054):
    """Distribution-free order-statistic CI for the median (normal approximation to ranks)."""
    v = sorted(values)
    n = len(v)
    lo = max(0, int((n - z * sqrt(n)) / 2))
    hi = min(n - 1, int((n + z * sqrt(n)) / 2))
    return v[lo], v[hi]


def main():
    source = EVIDENCE / 'p1-sweep' / 'cases.csv'
    rows = list(csv.DictReader(open(source)))
    ev = Evidence('p1-effects', task='S1.2 (post hoc)', command='python research/experiments/p1_effects.py',
                  seeds={'input': 'research/evidence/p1-sweep/cases.csv (no new randomness)'})
    bands = {}
    for r in rows:
        bands.setdefault(r['density'], []).append(r)
    pvals, out = {}, {}
    for d in sorted(bands, key=Fraction):
        rs = bands[d]
        D = [int(r['D_integrated']) for r in rs]
        k = sum(x < 0 for x in D)
        w = sum(x > 0 for x in D)
        ties = sum(x == 0 for x in D)
        se = stdev(D) / sqrt(len(D))
        pvals[d] = sign_test_two_sided(k, k + w)
        mlo, mhi = median_ci(D)
        out[d] = {'n': len(D), 'improved': k, 'worse': w, 'ties': ties,
                  'mean_D': mean(D), 'sd_D': stdev(D), 'se_D': se,
                  'mean_D_ci95': [mean(D) - 1.96 * se, mean(D) + 1.96 * se],
                  'median_D': median(D), 'median_D_ci95': [mlo, mhi],
                  'wilson95_ties_as_nonimprovement': list(wilson(k, len(D))),
                  'wilson_bonferroni8_ties_as_nonimprovement': list(wilson(k, len(D), z=2.4977054246946)),
                  'sign_test_p_ties_dropped': pvals[d]}
    adj = holm(pvals)
    for d in out:
        out[d]['sign_test_p_holm4'] = adj[d]
        out[d]['significant_after_holm'] = adj[d] < 0.05
        ev.row('bands.csv', {'density': d, **{k: (round(v, 6) if isinstance(v, float) else v)
                                              for k, v in out[d].items() if not isinstance(v, list)},
                             'mean_D_ci_lo': round(out[d]['mean_D_ci95'][0], 3),
                             'mean_D_ci_hi': round(out[d]['mean_D_ci95'][1], 3),
                             'median_D_ci_lo': out[d]['median_D_ci95'][0],
                             'median_D_ci_hi': out[d]['median_D_ci95'][1]})
    cells = {}
    for r in rows:
        cells.setdefault((r['L'], r['side'], r['density']), []).append(int(r['D_integrated']))
    for (L, s, d), D in sorted(cells.items()):
        k, w = sum(x < 0 for x in D), sum(x > 0 for x in D)
        lo, hi = wilson(k, k + w)
        ev.row('cells_ties_dropped.csv', {'L': L, 'side': s, 'density': d, 'improved': k, 'worse': w,
                                          'ties': len(D) - k - w, 'wilson_lo': round(lo, 4), 'wilson_hi': round(hi, 4),
                                          'decision': 'favours' if lo > 0.5 else 'hinders' if hi < 0.5 else 'inconclusive'})
    summary = {'post_hoc': True, 'bands': out,
               'any_band_significant_after_holm': any(v['significant_after_holm'] for v in out.values())}
    manifest = ev.finalize(summary)
    for d, v in out.items():
        print(d, v['improved'], v['worse'], v['ties'], 'mean', round(v['mean_D'], 1), '±', round(v['se_D'], 1),
              'median', v['median_D'], v['median_D_ci95'], 'p', round(v['sign_test_p_ties_dropped'], 4),
              'holm', round(v['sign_test_p_holm4'], 4))
    print('digest', manifest['results_digest'])


if __name__ == '__main__':
    main()
