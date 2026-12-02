cmake_minimum_required(VERSION 3.18)
project(signal_model LANGUAGES CXX)

add_library(signal_core STATIC src/signals.cpp)
target_include_directories(signal_core PUBLIC include)
target_compile_features(signal_core PUBLIC cxx_std_17)
set_target_properties(signal_core PROPERTIES
  CXX_EXTENSIONS OFF
  POSITION_INDEPENDENT_CODE ON
)

add_executable(signal_demo src/main.cpp)
target_link_libraries(signal_demo PRIVATE signal_core)
set_target_properties(signal_demo PROPERTIES CXX_EXTENSIONS OFF)

set(PYBIND11_FINDPYTHON ON)
find_package(pybind11 CONFIG REQUIRED)

pybind11_add_module(_core bindings/module.cpp)
target_link_libraries(_core PRIVATE signal_core)
set_target_properties(_core PROPERTIES CXX_EXTENSIONS OFF)
install(TARGETS _core DESTINATION signal_model)
