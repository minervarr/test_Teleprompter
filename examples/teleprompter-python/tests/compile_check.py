"""Original check from AGENTS.md: py_compile of the python files (in memory: nothing is written into src_).
usage: compile_check.py <src-teleprompter-python dir> <test tests dir>"""
import sys
from pathlib import Path

files = [Path(sys.argv[1]) / "teleprompter.py", Path(sys.argv[1]) / "tools" / "build_pyz.py",
         Path(sys.argv[2]) / "test_teleprompter.py"]
for f in files:
    compile(f.read_text(encoding="utf-8"), str(f), "exec")
    print("compiled", f.name)
