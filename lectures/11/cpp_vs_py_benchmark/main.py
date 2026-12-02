from statistics import median
from time import perf_counter

import matrix_ops
import numpy as np


def matrix_multiply_python(mat1, mat2):
    rows = len(mat1)
    cols = len(mat2[0])
    inner_dim = len(mat2)
    result = [[0.0 for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            for k in range(inner_dim):
                result[i][j] += mat1[i][k] * mat2[k][j]
    return result


def median_seconds(operation, repetitions=3):
    durations = []
    for _ in range(repetitions):
        start = perf_counter()
        operation()
        durations.append(perf_counter() - start)
    return median(durations)


# Reproducible values; both loop implementations receive the same nested lists.
rng = np.random.default_rng(42)
n = 300
array1 = rng.random((n, n))
array2 = rng.random((n, n))
mat1 = array1.tolist()
mat2 = array2.tolist()

expected = array1 @ array2
result_cpp = matrix_ops.matrix_multiply(mat1, mat2)
result_python = matrix_multiply_python(mat1, mat2)
if not np.allclose(result_cpp, expected) or not np.allclose(result_python, expected):
    raise RuntimeError("Matrix product validation failed")

cpp_seconds = median_seconds(lambda: matrix_ops.matrix_multiply(mat1, mat2))
print(f"C++ call, including list/vector conversions: {cpp_seconds:.6f} seconds")

python_seconds = median_seconds(lambda: matrix_multiply_python(mat1, mat2))
print(f"Python loops over nested lists: {python_seconds:.6f} seconds")
print(f"Python-loop time / C++ call time: {python_seconds / cpp_seconds:.2f}")

numpy_seconds = median_seconds(lambda: array1 @ array2)
print(f"\nNumPy @ on arrays with the same values: {numpy_seconds:.6f} seconds")
print(f"Python-loop time / NumPy call time: {python_seconds / numpy_seconds:.2f}")
print(f"C++-loop time / NumPy call time: {cpp_seconds / numpy_seconds:.2f}")
