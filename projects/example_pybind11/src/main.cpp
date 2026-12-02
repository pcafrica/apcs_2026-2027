#include "signal_model/signals.hpp"

#include <iostream>
#include <vector>

int main() {
  using namespace signal_model;

  const std::vector<double> times{0.0, 1.0, 2.0};
  const ConstantSignal constant(2.0);
  const ExponentialDecay decay(4.0, 0.5);
  const Signal *signals[]{&constant, &decay};

  for (const Signal *signal : signals) {
    std::cout << "Samples: ";
    for (double value : sample(*signal, times))
      std::cout << value << ' ';
    std::cout << '\n';
  }

  std::cout << "Integer scaling: ";
  for (int value : scale<int>({1, 2, 3}, 2))
    std::cout << value << ' ';
  std::cout << '\n';

  std::cout << "Floating-point scaling: ";
  for (double value : scale<double>({1.0, 2.0, 3.0}, 0.5))
    std::cout << value << ' ';
  std::cout << '\n';
}
