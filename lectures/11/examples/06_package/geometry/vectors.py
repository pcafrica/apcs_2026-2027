"""Module geometry.vectors."""
import math


def norm(x, y):
    return math.hypot(x, y)


def _helper():  # Leading underscore: private by convention.
    return "not part of the public interface"


if __name__ == "__main__":
    # Runs with 'python -m geometry.vectors', not on import.
    print("Self-test:", norm(3, 4))
