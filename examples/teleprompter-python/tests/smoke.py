"""Smoke tests of the teleprompter command line (no display, no camera needed).
usage: smoke.py <src-teleprompter-python dir> <data dir with script.txt>"""
import subprocess, sys
from pathlib import Path

src, data = Path(sys.argv[1]), Path(sys.argv[2])
prog = src / "teleprompter.py"


def run(*args):
    return subprocess.run([sys.executable, "-B", str(prog), *args], capture_output=True, text=True, timeout=60)


def check(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        sys.exit(1)


r = run("--help")
check(r.returncode == 0 and "usage:" in r.stdout, "--help rc 0 and prints usage")
r = run("--print-timing", str(src / "samples" / "test-script.txt"))
check(r.returncode == 0 and "total" in r.stdout, "--print-timing on the bundled timed sample")
r = run("--print-timing", str(data / "script.txt"))
check("timing is incomplete" in (r.stdout + r.stderr), "legacy untimed script.txt is refused (as in the original)")
