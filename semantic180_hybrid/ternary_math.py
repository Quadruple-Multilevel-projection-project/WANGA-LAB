"""Bounded math primitives for the Semantic 180 hybrid processor.

These functions do not validate semantic truth, infer source mappings, or generate
letter glyphs. They expose only explicit arithmetic and geometric operations.
"""
from __future__ import annotations

from itertools import product
from math import isclose
from typing import Iterable, Sequence


def ternary_quantize(value: float, theta: float) -> int:
    """Map a scalar to {-1, 0, +1}; theta must be calibrated by the caller."""
    if theta <= 0:
        raise ValueError("theta must be positive")
    if value > theta:
        return 1
    if value < -theta:
        return -1
    return 0


def ternary_dot(weights: Sequence[int], values: Sequence[int]) -> int:
    """Integer dot product for explicit ternary vectors."""
    if len(weights) != len(values):
        raise ValueError("weights and values must have equal length")
    if any(v not in (-1, 0, 1) for v in weights):
        raise ValueError("weights must contain only -1, 0, +1")
    if any(v not in (-1, 0, 1) for v in values):
        raise ValueError("values must contain only -1, 0, +1")
    return sum(w * x for w, x in zip(weights, values))


def bitmask_from_indices(indices: Iterable[int]) -> int:
    """Encode non-negative active indices as a Python integer bitset."""
    mask = 0
    for index in indices:
        if index < 0:
            raise ValueError("indices must be non-negative")
        mask |= 1 << index
    return mask


def bitwise_and(left: int, right: int) -> int:
    return left & right


def bitwise_xor(left: int, right: int) -> int:
    return left ^ right


def popcount(mask: int) -> int:
    if mask < 0:
        raise ValueError("mask must be non-negative")
    return mask.bit_count()


def cube_vertices() -> tuple[tuple[int, int, int], ...]:
    """Return the 8 extreme corners in {-1,+1}^3."""
    return tuple(product((-1, 1), repeat=3))


def ternary_lattice_points() -> tuple[tuple[int, int, int], ...]:
    """Return all 27 points in {-1,0,+1}^3, including the origin."""
    return tuple(product((-1, 0, 1), repeat=3))


def stereographic_plane_to_sphere(
    x: float, y: float, radius: float = 1.0
) -> tuple[float, float, float]:
    """Map a plane point to a sphere of radius R.

    This is a geometric map only. It does not infer a source glyph, Aleph,
    semantic relation, or language translation.
    """
    if radius <= 0:
        raise ValueError("radius must be positive")
    denominator = x * x + y * y + radius * radius
    X = 2.0 * radius * radius * x / denominator
    Y = 2.0 * radius * radius * y / denominator
    Z = radius * (x * x + y * y - radius * radius) / denominator
    return (X, Y, Z)


def point_is_on_sphere(
    point: Sequence[float], radius: float = 1.0, *, tolerance: float = 1e-9
) -> bool:
    if len(point) != 3 or radius <= 0:
        return False
    norm_sq = sum(component * component for component in point)
    return isclose(norm_sq, radius * radius, rel_tol=tolerance, abs_tol=tolerance)
