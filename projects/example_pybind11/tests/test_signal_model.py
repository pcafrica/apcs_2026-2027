import math

import pytest

from signal_model import (
    ConstantSignal,
    ExponentialDecay,
    Signal,
    sample,
    scale_double,
    scale_int,
)


def test_base_is_abstract():
    with pytest.raises(TypeError):
        Signal()


def test_virtual_dispatch_and_registered_inheritance():
    times = [0.0, 1.0, 2.0]
    signals = [ConstantSignal(2.0), ExponentialDecay(4.0, 0.5)]
    expected = [[2.0, 2.0, 2.0], [4.0, 4.0 * math.exp(-0.5), 4.0 * math.exp(-1.0)]]
    for signal, values in zip(signals, expected):
        assert isinstance(signal, Signal)
        assert sample(signal, times) == pytest.approx(values)
        assert signal.value(1.0) == pytest.approx(values[1])


def test_zero_decay_rate_and_empty_sampling():
    signal = ExponentialDecay(3.0, 0.0)
    assert sample(signal, [0.0, 10.0]) == [3.0, 3.0]
    assert sample(signal, []) == []


def test_two_template_instantiations_preserve_input():
    values = [1, -2, 3]
    assert scale_int(values, 2) == [2, -4, 6]
    assert scale_double(values, 0.5) == [0.5, -1.0, 1.5]
    assert values == [1, -2, 3]
    assert scale_int(values, 0) == [0, 0, 0]
    assert scale_double([], 0.5) == []


def test_integer_instantiation_rejects_fractional_factor():
    with pytest.raises(TypeError):
        scale_int([1, 2], 0.5)
