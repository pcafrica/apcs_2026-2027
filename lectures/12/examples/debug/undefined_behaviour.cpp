#include <iostream>
#include <limits>

int main(int argc, char **) {
  const int largest = std::numeric_limits<int>::max();
  for (int i = 1; i <= 10; ++i) {
    // An argument enables the signed-overflow demonstration.
    // Otherwise conversion happens before the addition.
    const double y = argc > 1 ? (i + largest) / 1.0e10
                              : (static_cast<double>(i) + largest) / 1.0e10;
    std::cout << y << '\n';
  }
  return 0;
}
