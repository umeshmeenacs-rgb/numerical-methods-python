"""Run every program of the book and report any that fail.  Usage: python run_all.py [ch03 ...]"""
import subprocess, sys, os
from pathlib import Path
root = Path(__file__).parent / "code"
folders = sys.argv[1:] or sorted(p.name for p in root.iterdir() if p.is_dir() and p.name != "figscripts")
env = dict(os.environ, MPLBACKEND="Agg")
bad = 0; n = 0
for f in folders:
    for prog in sorted((root / f).glob("*.py")):
        n += 1
        r = subprocess.run([sys.executable, prog.name], cwd=prog.parent, env=env, capture_output=True, text=True)
        if r.returncode:
            bad += 1; print("FAILED:", f, prog.name); print(r.stderr[-800:])
print(f"{n} programs run, {bad} failed")
