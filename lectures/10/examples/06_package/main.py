"""Import and use the local geometry package."""

import geometry
from geometry.shapes import Circle

print(__name__)  # __main__
print(geometry.__name__, geometry.__version__)
print(geometry.norm(3, 4))  # 5.0

c = Circle(2)
print(f"{c.area():.2f}", c.contains(1, 1))
print(Circle.__module__)  # geometry.shapes.circle
