"""Run with the verified interpreter. See docs/EXECUTION_STATE.md."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SPIKE = ROOT / "experiments/solver_spike"
VENV = SPIKE / ".venv"
PYTHON = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def run(args, cwd=ROOT):
    subprocess.run([str(PYTHON), *args], cwd=cwd, check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["setup","diagnose","install","download","offline","test-solver","test-foundation","serve"])
    parser.add_argument("--wheelhouse", type=Path, default=ROOT / "wheelhouse")
    args = parser.parse_args()
    if args.action == "setup":
        if not PYTHON.exists():
            subprocess.run([sys.executable, "-m", "venv", str(VENV)], check=True)
        run(["--version"])
    elif args.action == "diagnose":
        run(["--version"])
        run(["-m","pip","list"])
        run(["-m","pip","check"])
        run(["-m","pip","cache","list"])
    elif args.action in {"install","offline","download"}:
        wheelhouse = str(args.wheelhouse.resolve())
        command = ["-m","pip","download" if args.action == "download" else "install",
                   "--only-binary=:all:","--disable-pip-version-check","--timeout","15","--retries","1"]
        if args.action == "offline":
            command.extend(["--no-index","--find-links",wheelhouse])
        else:
            command.extend(["--index-url","https://pypi.org/simple"])
        if args.action == "download":
            command.extend(["--dest",wheelhouse])
        run(command + ["-r",str(SPIKE / "requirements.txt")])
    elif args.action == "test-solver":
        run(["-m","pytest","-q"],SPIKE)
        run(["spike.py"],SPIKE)
        run(["scenarios.py"],SPIKE)
    elif args.action == "test-foundation":
        run(["-m","unittest","discover","-s","backend","-p","test_*.py","-v"])
    else:
        run(["-m","backend.app"])


if __name__ == "__main__":
    main()

