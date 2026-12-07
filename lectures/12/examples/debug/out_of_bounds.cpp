#include <cstddef>
#include <iostream>

double sample_at(std::size_t index) {
  double *values = new double[3]{1.0, 2.0, 3.0};
  const double result = values[index];
  delete[] values;
  return result;
}

int main(int argc, char **) {
  // No argument: index 3 is outside the three-element array.
  // An argument selects the last valid index.
  const std::size_t index = argc > 1 ? 2 : 3;
  std::cout << sample_at(index) << '\n';
}
