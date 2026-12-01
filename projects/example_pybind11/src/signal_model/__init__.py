"""Simple C++ signals exposed to Python."""

from ._core import (
    ConstantSignal,
    ExponentialDecay,
    Signal,
    sample,
    scale_double,
    scale_int,
)

__all__ = [
    "Signal",
    "ConstantSignal",
    "ExponentialDecay",
    "sample",
    "scale_int",
    "scale_double",
]
