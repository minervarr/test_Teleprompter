# Python/GTK4 teleprompter, kept as an example (not a product): the former repository src-teleprompter-python.
# Standard library unittest, no display needed (73 tests). Included from the root CMakeLists of test-teleprompter.
set(TELEPROMPTER_SRC_DIR "${CMAKE_CURRENT_SOURCE_DIR}")


# 1. Original check: py_compile of the python files (in memory; nothing is written into src_).
add_test(NAME teleprompter_compile
         COMMAND ${Python3_EXECUTABLE} -B ${CMAKE_CURRENT_SOURCE_DIR}/tests/compile_check.py
                 "${TELEPROMPTER_SRC_DIR}" "${CMAKE_CURRENT_SOURCE_DIR}/tests")

# 2. Original unit tests (stdlib unittest, 73 tests, pure logic).
add_test(NAME teleprompter_unittest
         COMMAND ${Python3_EXECUTABLE} -B -m unittest discover -s ${CMAKE_CURRENT_SOURCE_DIR}/tests -p "test_*.py" -v)
set_tests_properties(teleprompter_unittest PROPERTIES
  ENVIRONMENT "TELEPROMPTER_SRC_DIR=${TELEPROMPTER_SRC_DIR};PYTHONDONTWRITEBYTECODE=1")

# 3. Command line smoke tests (--help, --print-timing; new, declared in PRUEBA_Teleprompter.txt).
add_test(NAME teleprompter_smoke
         COMMAND ${Python3_EXECUTABLE} -B ${CMAKE_CURRENT_SOURCE_DIR}/tests/smoke.py
                 "${TELEPROMPTER_SRC_DIR}" "${CMAKE_CURRENT_SOURCE_DIR}/data")
