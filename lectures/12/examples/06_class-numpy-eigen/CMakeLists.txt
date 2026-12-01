cmake_minimum_required(VERSION 3.15)
project(example LANGUAGES CXX)

set(PYBIND11_FINDPYTHON ON)
find_package(pybind11 CONFIG REQUIRED)
find_package(Eigen3 REQUIRED)

pybind11_add_module(example_06_class_numpy_eigen example.cpp)
target_compile_features(example_06_class_numpy_eigen PRIVATE cxx_std_17)
target_link_libraries(example_06_class_numpy_eigen PRIVATE Eigen3::Eigen)

# Example that shows how to pass a value from Python to C++.
target_compile_definitions(example_06_class_numpy_eigen PRIVATE VERSION_INFO=${EXAMPLE_VERSION_INFO})
