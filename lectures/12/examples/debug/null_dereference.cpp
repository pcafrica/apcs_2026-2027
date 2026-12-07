#include <iostream>

double read_sample(const double *sample) { return *sample; }

int main(int argc, char **) {
  const double value = 2.5;
  const double *sample = argc > 1 ? &value : nullptr;
  std::cout << read_sample(sample) << '\n';
}
