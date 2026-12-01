"""A circle centered at the origin."""

import math

from ..vectors import norm  # Relative import from the parent package.


class Circle:
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r**2

    def contains(self, x, y):
        return norm(x, y) <= self.r
