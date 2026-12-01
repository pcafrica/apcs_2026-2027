"""Timing decorators, preserved metadata and cached recursive calls."""

import functools
import time


def timer(func):
    @functools.wraps(func)  # Preserve the function's name and docstring.
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} ran in {elapsed:.3f} s")
        return result

    return wrapper


@timer  # Equivalent to slow_sum = timer(slow_sum).
def slow_sum(n):
    """Sum integers from 0 to n - 1 with a loop."""
    total = 0
    for i in range(n):
        total += i
    return total


@functools.cache  # Cache previously computed results.
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


if __name__ == "__main__":
    print(slow_sum(10_000_000))
    print(slow_sum.__name__, "-", slow_sum.__doc__)

    print(fib(100))
