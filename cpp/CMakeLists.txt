cmake_minimum_required(VERSION 3.20)
project(pavrix_cpp_kernels LANGUAGES CXX)

add_library(pav_kernels INTERFACE)
target_include_directories(pav_kernels INTERFACE ${CMAKE_CURRENT_SOURCE_DIR}/kernels/common)
