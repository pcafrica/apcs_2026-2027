cmake_minimum_required(VERSION 3.15)
project(example LANGUAGES CXX)

set(PYBIND11_FINDPYTHON ON)
find_package(pybind11 CONFIG REQUIRED)

pybind11_add_module(example example.cpp)
target_compile_features(example PRIVATE cxx_std_17)
