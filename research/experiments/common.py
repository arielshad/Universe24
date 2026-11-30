"""Shared measurement helpers for research experiments.

These helpers only prepare complete initial data and measure the one built-in
law (`universe24/capacity-scatter48`). They add no alternate law, runtime
switch or CLI option (AGENTS.md rules 5 and 10). The free-transport control is
imported from the repository's own contract tests so that there is exactly
one definition of it.
"""
from __future__ import annotations

import sys
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # always measure the checked-out source

import numpy as np

from universe24.algebra.group_2o import group, rotate
from universe24.core import Engine
from universe24.model import coupling_tensor, prepare_occupation, frames
from universe24.tests.test_model_contract import unconditional_transport

G = group()
ROTATIONS = G.rotations
FRAMES = frames()


@lru_cache(maxsize=1)
def engine() -> Engine:
    return Engine(coupling_tensor())


def occupation(state) -> np.ndarray:
    """Boolean occupation z = b - 1 as a (48, N) integer array."""
    return np.asarray(state.b - 1, dtype=np.int64)


def node_load(bits) -> np.ndarray:
    return np.asarray(bits, dtype=np.int64).sum(axis=0)


def sum_squares(q) -> int:
    q = np.asarray(q, dtype=np.int64)
    return int((q * q).sum())


def free_step(bits, L):
    """Same hops and turns with the capacity hold removed (control)."""
    return unconditional_transport(np.asarray(bits, dtype=np.int64), L)


def prepare(bits, L):
    return prepare_occupation(L=L, occupation=np.asarray(bits, dtype=object))


def carrier_vectors():
    """R_g (1,1,1) for each channel: the isolated-carrier 3-update displacement."""
    return np.array([rotate(ROTATIONS[g], (1, 1, 1)) for g in range(48)], dtype=np.int64)


def momentum_proxy(bits) -> tuple:
    """Natural coarse momentum candidate P = sum_x,g R_g(1,1,1) z_g(x)."""
    vec = carrier_vectors()
    return tuple(int(v) for v in (np.asarray(bits, dtype=np.int64).sum(axis=1) @ vec))


def coords(L):
    return np.indices((L, L, L)).reshape(3, -1)


def sparse_cases():
    """MODEL.md sparse protocol: 16 Bernoulli-1/4 side-3 cubes in a 7-cube."""
    L = 7
    rng = np.random.default_rng(73613)
    for _ in range(4):
        rng.integers(0, 2, (48, 125))
    c = coords(L)
    mask = np.all((c >= 2) & (c <= 4), axis=0)
    for case in range(16):
        field = (rng.random((48, L**3)) < 0.25).astype(np.int64)
        field[:, ~mask] = 0
        yield case, field


def dense_case(seed, L=5):
    """MODEL.md dense protocol: Bernoulli-1/2 side-2 cube in a 5-cube."""
    c = coords(L)
    patch = np.all((c >= 1) & (c <= 2), axis=0)
    rng = np.random.default_rng(seed)
    bits = np.zeros((48, L**3), dtype=np.int64)
    bits[:, patch] = rng.integers(0, 2, (48, int(patch.sum())))
    return bits


def run_pair(bits, L, steps):
    """Evolve the law and the free control from the same occupation.

    Returns per-update node loads for both, and asserts exact conservation of
    total occupation and exact rewind of the law back to its prepared seed.
    """
    eng = engine()
    seed = prepare(bits, L)
    state = seed
    control = np.asarray(bits, dtype=np.int64)
    total = int(control.sum())
    law_q, free_q = [node_load(bits)], [node_load(bits)]
    for _ in range(steps):
        state = eng.step(state)
        control = free_step(control, L)
        q, q0 = node_load(occupation(state)), node_load(control)
        if int(q.sum()) != total or int(q0.sum()) != total:
            raise AssertionError('total occupation not conserved')
        law_q.append(q)
        free_q.append(q0)
    back = state
    for _ in range(steps):
        back = eng.inverse_step(back)
    if not back.same_as(seed):
        raise AssertionError('law did not rewind exactly to its prepared seed')
    return law_q, free_q, state
