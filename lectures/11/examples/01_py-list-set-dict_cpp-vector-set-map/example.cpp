#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

#include <algorithm>
#include <iterator>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

// ----------------
// Regular C++ code
// ----------------

// Multiply all entries by 2.0.
std::vector<double> modify(const std::vector<double> &input) {
  std::vector<double> output;

  std::transform(input.begin(), input.end(), std::back_inserter(output),
                 [](double x) -> double { return 2. * x; });

  return output;
}

// Create a map from equally sized lists of keys and values.
// Repeated keys retain their last supplied value.
// Keys and value types are specified as template parameters.
template <class KeyType, class ValueType>
std::map<KeyType, ValueType> create_map(const std::vector<KeyType> &keys,
                                        const std::vector<ValueType> &values) {
  if (keys.size() != values.size())
    throw std::invalid_argument("Keys and values must have the same length");

  std::map<KeyType, ValueType> output;

  size_t i = 0;
  for (const auto &key : keys) {
    output[key] = values[i];
    ++i;
  }

  return output;
}

// ----------------
// Python interface
// ----------------

namespace py = pybind11;

PYBIND11_MODULE(example, m) {
  // Print doc by calling
  // help(example)
  // from Python.
  m.doc() = "pybind11 example plugin";

  // Print help by calling
  // help(example.modify)
  // from Python.
  m.def("modify", &modify, "Multiply all entries of a list by 2.0");

  // Binding templates requires explicit instantiation!
  // A std::map is bound into a Python dictionary.
  m.def("create_map", &create_map<int, double>,
        "Create a map from paired integer keys and double values; last "
        "duplicate wins");
  m.def("create_map", &create_map<std::string, int>,
        "Create a map from paired string keys and integer values; last "
        "duplicate wins");
}
