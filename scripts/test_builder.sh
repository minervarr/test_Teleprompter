#!/bin/sh
# Run the build tool's own tests; no C++ toolchain or display needed.
set -eu
cd "$(dirname "$0")/.."
HERE="$(pwd)"
SRC="${TP_SRC_DIR:-$HERE/../src_Teleprompter}"
# the tests find the checkout root from the cwd: run them inside src_Teleprompter
cd "$SRC"
PYTHONPATH="$HERE/scripts/src" exec python3 -m unittest discover -s "$HERE/scripts/tests" -p 'test_*.py' -v
