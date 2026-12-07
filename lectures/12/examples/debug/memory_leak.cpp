#include <iostream>

void process_chunk(bool fixed) {
  double *scratch = new double[1024]{};
  scratch[0] = 2.5;
  std::cout << "Scratch buffer " << scratch << ": " << scratch[0] << '\n';
  if (fixed) {
    delete[] scratch;
  }
  // Without deletion, returning loses the owning pointer.
}

int main(int argc, char **) {
  for (int chunk = 0; chunk < 3; ++chunk) {
    process_chunk(argc > 1);
  }
}
