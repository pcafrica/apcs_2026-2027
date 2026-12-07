"""A wrong denominator, two correct means, and a repeatable workload."""

SAMPLES = [float(i % 100) for i in range(20_000)]


def mean_buggy(values):
    """Intentional logical error: the denominator is one too small."""
    return sum(values) / (len(values) - 1)


def mean_loop(values):
    """Compute the arithmetic mean with an explicit accumulation loop."""
    if not values:
        raise ValueError("mean requires at least one sample")
    total = 0.0
    for value in values:
        total += value
    return total / len(values)


def mean(values):
    """Compute the arithmetic mean with the built-in sum."""
    if not values:
        raise ValueError("mean requires at least one sample")
    return sum(values) / len(values)


def run_workload():
    result = 0.0
    for _ in range(100):
        result += mean_loop(SAMPLES)
    return result


if __name__ == "__main__":
    values = [1.0, 3.0]
    print("Buggy mean:", mean_buggy(values))  # 4.0; the expected mean is 2.0.
    print("Correct mean:", mean(values))     # 2.0.
    print("Workload result:", run_workload())
