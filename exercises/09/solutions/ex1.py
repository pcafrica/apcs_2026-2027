#!/usr/bin/env python3

from functools import wraps
from math import sin


def step_counter(generator_func):
    @wraps(generator_func)
    def wrapper(*args, **kwargs):
        for step, value in enumerate(generator_func(*args, **kwargs), start=1):
            print(f"Step number: {step}")
            yield value

    return wrapper


@step_counter
def explicit_euler(u0, h):
    u = u0
    while True:
        u = u - h * sin(u)
        yield u


if __name__ == "__main__":
    gen = explicit_euler(u0=1.0, h=0.1)
    for _ in range(10):
        print(f"    u = {next(gen)}")
