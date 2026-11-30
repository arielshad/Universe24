"""Loop 5 Stage 1: fixed-seed sample of 16-slot right-multiplier gates (degree filter).

    python research/experiments/p7_h16_sample.py

The full family (8 x 16^14 gates) cannot be enumerated; this checks a seeded
sample plus the 8 uniform (free-transport) gates, which must be admissible as
a positive control. Writes research/evidence/p7-h16-sample/.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from harness import Evidence  # noqa: E402
from p7_certificates import K, block_groups  # noqa: E402
from p7_octets import admissible  # noqa: E402

N = 300


def main():
    H, straddle, names = block_groups()
    J = sorted([s for s in straddle if len(s) == 16][0], key=lambda g: (g not in K, g))
    cross = [t for t in J if t not in K]
    ev = Evidence('p7-h16-sample', task='Loop 5 Stage 1 (16-slot sample)',
                  command='python research/experiments/p7_h16_sample.py',
                  seeds={'default_rng': 10_000_016, 'samples': N})
    uniform_ok = all(admissible(J, [t] * 15)[0] for t in cross)
    rng = np.random.default_rng(10_000_016)
    ok = 0
    for i in range(N):
        ts = [cross[rng.integers(len(cross))]] + [J[rng.integers(16)] for _ in range(14)]
        a = admissible(J, ts)[0]
        ok += a
        ev.row('sample.csv', {'i': i, 'ts': '-'.join(map(str, ts)), 'admissible': a})
    summary = {'samples': N, 'admissible': ok, 'uniform_gates_admissible_control': uniform_ok}
    print(summary, 'digest', ev.finalize(summary)['results_digest'])


if __name__ == '__main__':
    main()
