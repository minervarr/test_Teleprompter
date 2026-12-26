# SPDX-License-Identifier: AGPL-3.0-or-later
# test_Teleprompter: every test of Teleprompter_Vk. The program lives in a SIBLING repository
# (src_Teleprompter); the documentation in another (doc_Teleprompter). The engines the program needs
# (src_VkCanvasLbLaw with its bundled src_VulkanFontEngine) are the submodule third_party/ of src_Teleprompter. Nothing is
# nested; override the paths with the cache variables below.
#
#   cmake -S test_Teleprompter -B build -G Ninja -DCMAKE_BUILD_TYPE=Debug
#   cmake --build build && ctest --test-dir build --output-on-failure
cmake_minimum_required(VERSION 3.22)
project(teleprompter_vk_tests LANGUAGES C CXX)

set(TPVK_SRC_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../src_Teleprompter" CACHE PATH
    "Path of the program repository (src_Teleprompter)")
set(TPVK_DOC_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../doc_Teleprompter" CACHE PATH
    "Path of the documentation repository (doc_Teleprompter); informational only, no test reads it")
get_filename_component(TPVK_SRC_DIR "${TPVK_SRC_DIR}" ABSOLUTE BASE_DIR "${CMAKE_BINARY_DIR}")
if(NOT EXISTS "${TPVK_SRC_DIR}/CMakeLists.txt" OR NOT EXISTS "${TPVK_SRC_DIR}/include/teleprompter/script.hh")
  message(FATAL_ERROR
    "test_Teleprompter: the program (src_Teleprompter) was not found at '${TPVK_SRC_DIR}'.\n"
    "Place src_Teleprompter next to test_Teleprompter, or pass -DTPVK_SRC_DIR=/path/to/src_Teleprompter.")
endif()

# The original tests are Debug-only (the helper enforces it).
if(NOT CMAKE_BUILD_TYPE AND NOT CMAKE_CONFIGURATION_TYPES)
  set(CMAKE_BUILD_TYPE Debug CACHE STRING "Build type (tests need Debug)" FORCE)
endif()
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
include(CTest)

# What used to be the top-level option; the whole program (GUI included) is built, as in the original.
set(TP_BUILD_TESTS ON)
# The sample script lives here, not in the program repository; the core loads it by default.
set(TP_SAMPLE_PATH "${CMAKE_CURRENT_SOURCE_DIR}/samples/test-script.txt" CACHE FILEPATH "Default sample script")
add_subdirectory("${TPVK_SRC_DIR}" teleprompter_src)

list(APPEND CMAKE_MODULE_PATH "${CMAKE_CURRENT_SOURCE_DIR}/cmake")
include(TestHelpers)
add_subdirectory(tests)

# ---- Python tests of the original (not in CTest there; run by scripts/verify.sh and test_builder.sh) --------
find_package(Python3 COMPONENTS Interpreter)
if(Python3_FOUND)
  add_test(NAME builder_py_tests
           COMMAND ${CMAKE_COMMAND} -E env PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=${CMAKE_CURRENT_SOURCE_DIR}/scripts/src
                   ${Python3_EXECUTABLE} -m unittest discover -s ${CMAKE_CURRENT_SOURCE_DIR}/scripts/tests -p test_*.py
           WORKING_DIRECTORY "${TPVK_SRC_DIR}")  # these tests look for the checkout root from the cwd
  add_subdirectory(examples/teleprompter-python)
  add_test(NAME prototype_py_tests
           COMMAND ${CMAKE_COMMAND} -E env PYTHONDONTWRITEBYTECODE=1
                   ${Python3_EXECUTABLE} -m unittest discover -s prototype/tests
           WORKING_DIRECTORY "${CMAKE_CURRENT_SOURCE_DIR}")
endif()
