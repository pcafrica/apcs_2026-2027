cmake_minimum_required(VERSION 3.16)

project(debug_examples LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

option(ENABLE_SANITIZERS "Enable AddressSanitizer and UBSan" OFF)

file(GLOB example_sources CONFIGURE_DEPENDS
     "${CMAKE_CURRENT_SOURCE_DIR}/*.cpp")

foreach(source IN LISTS example_sources)
  get_filename_component(example "${source}" NAME_WE)
  add_executable(${example} "${source}")
  target_compile_options(${example} PRIVATE -g -Wall -Wextra -Wpedantic)
  if(ENABLE_SANITIZERS)
    target_compile_options(${example} PRIVATE -O1 -fsanitize=address,undefined
                                             -fno-omit-frame-pointer)
    target_link_options(${example} PRIVATE -fsanitize=address,undefined)
  else()
    target_compile_options(${example} PRIVATE -O0)
  endif()
endforeach()
