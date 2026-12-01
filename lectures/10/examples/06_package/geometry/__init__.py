"""A tiny package: run 'python main.py' from the 06_package folder."""
print(f"Initializing package {__name__}")

from .vectors import norm          # Re-export: 'geometry.norm' works directly.

__version__ = "1.0"
__all__ = ["norm", "shapes"]
