cmake_minimum_required(VERSION 3.16)

project(debug_examples LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

option(ENABLE_SANITIZERS "Enable AddressSanitizer and UBSan" OFF)

foreach(example IN ITEMS assert1 assert2 debug_macro defensive pause print
                         student1 student2 undefined_behaviour
                         out_of_bounds use_after_free null_dereference memory_leak)
  add_executable(${example} ${example}.cpp)
  target_compile_options(${example} PRIVATE -g -Wall -Wextra -Wpedantic)
  if(ENABLE_SANITIZERS)
    target_compile_options(${example} PRIVATE -O1 -fsanitize=address,undefined
                                             -fno-omit-frame-pointer)
    target_link_options(${example} PRIVATE -fsanitize=address,undefined)
  else()
    target_compile_options(${example} PRIVATE -O0)
  endif()
endforeach()
