"""Demo extras: @dataclass, composition, and your own exception hierarchy."""
from dataclasses import dataclass, field


@dataclass
class Particle:
    x: float
    y: float
    mass: float = 1.0                             # Default value.
    history: list = field(default_factory=list)  # Safe mutable default.

    def kinetic_energy(self, vx, vy):
        return 0.5 * self.mass * (vx**2 + vy**2)


p = Particle(1.0, 2.0)
print(p)                         # Particle(x=1.0, y=2.0, mass=1.0, history=[])
print(p == Particle(1.0, 2.0))   # True
print(p.kinetic_energy(3.0, 4.0))  # 12.5


class SolverError(Exception):         # Base for this library's errors.
    pass


class ConvergenceError(SolverError):  # A more specific error.
    def __init__(self, iterations):
        super().__init__(f"no convergence after {iterations} iterations")
        self.iterations = iterations


class Solver:
    def __init__(self, max_iter=100):
        self.max_iter = max_iter

    def solve(self, mesh):
        raise ConvergenceError(self.max_iter)


class Simulation:                      # Composition: a simulation *has* a mesh and a solver.
    def __init__(self, mesh, solver):
        self.mesh = mesh
        self.solver = solver

    def run(self):
        return self.solver.solve(self.mesh)  # Delegate.


try:
    Simulation(mesh=[0.0, 0.5, 1.0], solver=Solver()).run()
except SolverError as err:             # Also catches ConvergenceError: it *is a* SolverError.
    print(type(err).__name__, "-", err, "-", err.iterations)
