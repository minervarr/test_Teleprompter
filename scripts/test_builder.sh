#!/bin/sh
# Run the build tool's own tests; no C++ toolchain or display needed.
set -eu
cd "$(dirname "$0")/.."
HERE="$(pwd)"
SRC="${TP_SRC_DIR:-$HERE/../src_TeleprompterVk}"
# the tests find the checkout root from the cwd: run them inside src_TeleprompterVk
cd "$SRC"
PYTHONPATH="$SRC/scripts/src" exec python3 -m unittest discover -s "$HERE/scripts/tests" -p 'test_*.py' -v
