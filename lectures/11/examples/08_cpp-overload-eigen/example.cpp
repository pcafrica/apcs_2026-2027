#include <pybind11/eigen.h>
#include <pybind11/pybind11.h>

#include <iostream>

#include <Eigen/LU>

// ----------------
// Regular C++ code
// ----------------

Eigen::MatrixXd multiply(const Eigen::MatrixXd &xs, double fac) {
  std::cout << "double" << std::endl;
  return fac * xs;
}

Eigen::MatrixXi multiply(const Eigen::MatrixXi &xs, int fac) {
  std::cout << "int" << std::endl;
  return fac * xs;
}

// ----------------
// Python interface
// ----------------

namespace py = pybind11;

PYBIND11_MODULE(example, m) {
  m.doc() = "pybind11 example plugin";

  // Exact matches are tried first. If conversion is needed, registration
  // order breaks ties between compatible overloads.
  m.def("multiply", py::overload_cast<const Eigen::MatrixXi &, int>(&multiply));
  m.def("multiply",
        py::overload_cast<const Eigen::MatrixXd &, double>(&multiply));
}
