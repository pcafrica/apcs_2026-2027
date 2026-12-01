"""
Demo 5: writing decorators.
"""
import functools
import time


def timer(func):
    @functools.wraps(func)            # Keep func's name and docstring.
    def wrapper(*args, **kwargs):     # Accept any arguments.
        t1 = time.perf_counter()
        result = func(*args, **kwargs)
        t2 = time.perf_counter()
        print(f"{func.__name__} ran in {t2 - t1:.3f} s")
        return result
    return wrapper


@timer                                # Same as: slow_sum = timer(slow_sum)
def slow_sum(n):
    """
    Sum the first n integers with a loop.
    """
    total = 0
    for i in range(n):
        total += i
    return total


print(slow_sum(10_000_000))
print(slow_sum.__name__, "-", slow_sum.__doc__)


@functools.cache                      # A standard-library decorator: memoization.
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(100))
