#include <pybind11/numpy.h>
#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

#include <cstddef>
#include <stdexcept>
#include <vector>

std::vector<std::vector<double>>
matrix_multiply(const std::vector<std::vector<double>> &mat1,
                const std::vector<std::vector<double>> &mat2) {
  if (mat1.empty() || mat2.empty() || mat1[0].empty() || mat2[0].empty())
    throw std::invalid_argument("Matrices must be non-empty");

  const size_t rows = mat1.size();
  const size_t cols = mat2[0].size();
  const size_t inner_dim = mat2.size();
  for (const auto &row : mat1)
    if (row.size() != inner_dim)
      throw std::invalid_argument(
          "First matrix rows must match second matrix height");
  for (const auto &row : mat2)
    if (row.size() != cols)
      throw std::invalid_argument("Second matrix must be rectangular");

  std::vector<std::vector<double>> result(rows, std::vector<double>(cols, 0));
  for (size_t i = 0; i < rows; ++i) {
    for (size_t j = 0; j < cols; ++j) {
      for (size_t k = 0; k < inner_dim; ++k) {
        result[i][j] += mat1[i][k] * mat2[k][j];
      }
    }
  }

  return result;
}

namespace py = pybind11;

PYBIND11_MODULE(matrix_ops, m) {
  m.def("matrix_multiply", &matrix_multiply,
        "Multiply non-empty compatible rectangular matrices; inputs are copied "
        "to C++.");
}
