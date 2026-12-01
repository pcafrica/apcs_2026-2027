"""Vector utilities for the geometry package."""

import math


def norm(x, y):
    return math.hypot(x, y)


def _helper():  # Private by convention.
    return "not part of the public interface"


if __name__ == "__main__":
    # Execute the demonstration when this module is run as a script.
    print("Self-test:", norm(3, 4))
