#!/usr/bin/env python3

from abc import ABC, abstractmethod
from functools import wraps
from math import isclose
from statistics import median
from time import perf_counter


class Polynomial(ABC):
    def __init__(self, *coefficients):
        self.coefficients = list(coefficients)

    def __repr__(self):
        if not self.coefficients:
            return "0"

        terms = []
        for degree, coeff in enumerate(self.coefficients):
            if coeff == 0:
                continue

            if degree == 0:
                term = str(coeff)
            elif degree == 1:
                if coeff == 1:
                    term = "x"
                elif coeff == -1:
                    term = "-x"
                else:
                    term = f"{coeff}x"
            else:
                if coeff == 1:
                    term = f"x^{degree}"
                elif coeff == -1:
                    term = f"-x^{degree}"
                else:
                    term = f"{coeff}x^{degree}"

            terms.append(term)

        if not terms:
            return "0"

        result = terms[0]
        for term in terms[1:]:
            if term.startswith('-'):
                result += f" - {term[1:]}"
            else:
                result += f" + {term}"

        return result

    def __add__(self, other):
        max_len = max(len(self.coefficients), len(other.coefficients))

        result_coeffs = []
        for i in range(max_len):
            self_coeff = self.coefficients[i] if i < len(self.coefficients) else 0
            other_coeff = other.coefficients[i] if i < len(other.coefficients) else 0
            result_coeffs.append(self_coeff + other_coeff)

        return type(self)(*result_coeffs)

    @abstractmethod
    def evaluate(self, x):
        pass


def measure_time(func):
    """Report the median elapsed time of three calls with the same inputs."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        durations = []
        for _ in range(3):
            start = perf_counter()
            result = func(*args, **kwargs)
            durations.append(perf_counter() - start)

        print(f"{func.__name__}: median of 3 runs = {median(durations):.6f} s")
        return result

    return wrapper


class StandardPolynomialEvaluator(Polynomial):
    def evaluate(self, x):
        result = 0
        for degree, coeff in enumerate(self.coefficients):
            result += coeff * x ** degree
        return result


class HornerPolynomialEvaluator(Polynomial):
    def evaluate(self, x):
        result = 0
        for coeff in reversed(self.coefficients):
            result = result * x + coeff
        return result


@measure_time
def evaluate_polynomial(poly_evaluator, x_list):
    return [poly_evaluator.evaluate(x) for x in x_list]


if __name__ == "__main__":
    poly1 = StandardPolynomialEvaluator(1, 2, 3)
    print(poly1)               # 1 + 2x + 3x^2
    print(poly1.evaluate(2))   # 17

    poly2 = StandardPolynomialEvaluator(2, 3, -4)
    print(poly2)  # 2 + 3x - 4x^2

    left = StandardPolynomialEvaluator(1, 2)
    right = StandardPolynomialEvaluator(3, 4)
    print(left + right)  # 4 + 6x

    coefficients = list(range(1, 21))
    standard = StandardPolynomialEvaluator(*coefficients)
    horner = HornerPolynomialEvaluator(*coefficients)
    points = [10.0 * i / 9999 for i in range(10_000)]

    # Check every point before measuring the two batch evaluations.
    for x in points:
        if not isclose(standard.evaluate(x), horner.evaluate(x),
                       rel_tol=1e-12, abs_tol=1e-12):
            raise RuntimeError(f"Evaluation mismatch at x={x}")

    print(f"Checked {len(points)} points with rel_tol=abs_tol=1e-12.")
    print("Standard evaluation:")
    evaluate_polynomial(standard, points)
    print("Horner evaluation:")
    evaluate_polynomial(horner, points)
