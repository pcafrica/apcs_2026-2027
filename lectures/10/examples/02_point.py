"""Addition, equality and string representations through special methods."""


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"Point({self.x}, {self.y})"


if __name__ == "__main__":
    p = Point(1, 2)
    q = Point(3, 4)

    print(p + q)  # (4, 6): addition followed by __str__.
    print(repr(p + q))  # Point(4, 6): __repr__.
    print([p, q])  # [Point(1, 2), Point(3, 4)]: containers use __repr__.
    print(p == Point(1, 2), p is Point(1, 2))  # True False
    print(p == "hello")  # False: neither type implements this equality comparison.
