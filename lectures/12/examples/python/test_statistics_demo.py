"""Check both correct implementations and their empty-input behavior."""

import pytest

from statistics_demo import SAMPLES, mean, mean_loop


def test_mean_values():
    for implementation in (mean, mean_loop):
        assert implementation([1.0, 3.0]) == 2.0
        assert implementation([0.1, 0.2]) == pytest.approx(
            0.15, rel=1e-10, abs=1e-12
        )
        assert implementation([-2.0, 2.0]) == 0.0
        assert implementation([5.0]) == 5.0
        assert implementation(SAMPLES) == 49.5


def test_empty_input():
    for implementation in (mean, mean_loop):
        with pytest.raises(ValueError, match="at least one sample"):
            implementation([])
