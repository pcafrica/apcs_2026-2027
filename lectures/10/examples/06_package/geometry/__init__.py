"""Geometry utilities; run python3 test.py from the example directory."""

print(f"Initializing package {__name__}")

from .vectors import norm  # Re-export norm as geometry.norm.

__version__ = "1.0"
__all__ = ["norm", "shapes"]
