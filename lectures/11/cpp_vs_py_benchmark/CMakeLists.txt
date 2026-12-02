cmake_minimum_required(VERSION 3.15)
project(cpp_vs_py_benchmark LANGUAGES CXX)

set(PYBIND11_FINDPYTHON ON)
find_package(pybind11 CONFIG REQUIRED)

pybind11_add_module(matrix_ops matrix_multiplication.cpp)
target_compile_features(matrix_ops PRIVATE cxx_std_17)
