#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstddef>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <vector>

double multiply(const std::vector<double> &data) {
  double result = 1.0;
  for (const double value : data)
    result *= value;
  return result;
}

double multiply_with_unrolling(const std::vector<double> &data) {
  double result = 1.0;
  std::size_t i = 0;
  for (; data.size() - i >= 4; i += 4) {
    const double a0 = data[i];
    const double a1 = data[i + 1];
    const double a2 = data[i + 2];
    const double a3 = data[i + 3];
    result *= a0 * a1 * a2 * a3;
  }
  for (; i < data.size(); ++i)
    result *= data[i];
  return result;
}

double median(std::vector<double> times) {
  std::sort(times.begin(), times.end());
  return times[times.size() / 2];
}

int main() {
  using Clock = std::chrono::steady_clock;
  using Product = double (*)(const std::vector<double> &);
  const std::array<Product, 2> methods{multiply, multiply_with_unrolling};
  for (const auto method : methods) {
    if (method({}) != 1.0 || method({2.0}) != 2.0 ||
        method({1.0, 2.0, 3.0, 4.0, 5.0}) != 120.0)
      return 1;
  }

  constexpr std::size_t size = 1'000'003;
  constexpr int repetitions = 9;
  constexpr double value = 1.00001;
  std::vector<double> data(size, value);
  std::array<std::vector<double>, 2> timings;
  std::array<double, 2> results{};

  // The mathematical product for these inputs; computed outside the timer.
  const long double tail_product =
      std::pow(static_cast<long double>(value), size - 1);
  for (const auto method : methods) {
    if (!std::isfinite(method(data)))
      throw std::runtime_error("Non-finite warm-up result");
  }

  for (int repeat = 0; repeat < repetitions; ++repeat) {
    data.front() += 1e-9;
    const long double expected = data.front() * tail_product;
    for (std::size_t offset = 0; offset < methods.size(); ++offset) {
      const std::size_t which = (static_cast<std::size_t>(repeat) + offset) % 2;
      const auto start = Clock::now();
      results[which] = methods[which](data);
      const auto stop = Clock::now();
      timings[which].push_back(
          std::chrono::duration<double, std::micro>(stop - start).count());

      const long double error = std::abs(results[which] - expected);
      if (!std::isfinite(results[which]) || error > 1e-10L * std::abs(expected))
        throw std::runtime_error("Product verification failed");
    }
  }

  const double sequential_us = median(timings[0]);
  const double unrolled_us = median(timings[1]);
  std::cout << "Elements: " << size << "; median of " << repetitions
            << " runs\n"
            << std::fixed << std::setprecision(3)
            << "Sequential: " << sequential_us << " us\n"
            << "Unrolled and regrouped: " << unrolled_us << " us\n"
            << "Speedup: " << sequential_us / unrolled_us << "x\n"
            << std::setprecision(12) << "Results: " << results[0] << " and "
            << results[1] << '\n'
            << "Both products passed the relative tolerance of 1e-10.\n";

  const double a = 1e16, b = 1.0, c = -1e16;
  std::cout << "\nCancellation example (exact mathematical result: 1):\n"
            << "(a + b) + c = " << (a + b) + c << '\n'
            << "(a + c) + b = " << (a + c) + b << '\n';
  return 0;
}
