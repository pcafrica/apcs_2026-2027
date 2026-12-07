#include <iostream>

double first_sample(bool fixed) {
  double *sample = new double(2.5);
  if (fixed) {
    const double result = *sample;
    delete sample;
    return result;
  }

  delete sample;
  return *sample; // Undefined behavior: its lifetime has ended.
}

int main(int argc, char **) { std::cout << first_sample(argc > 1) << '\n'; }
