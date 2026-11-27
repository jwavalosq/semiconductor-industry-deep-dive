"""Execute every notebook in notebooks/ from a clean state.

Run from the project root:
    python scripts/run_notebooks.py

Each notebook is executed in place with its outputs saved. If any
notebook raises an error, this script stops and reports which one.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOKS = sorted((ROOT / "notebooks").glob("*.ipynb"))


def main():
    if not NOTEBOOKS:
        print("no notebooks found")
        sys.exit(1)
    for nb in NOTEBOOKS:
        print("executing", nb.name)
        result = subprocess.run(
            [sys.executable, "-m", "nbconvert", "--to", "notebook", "--execute",
             "--inplace", "--ExecutePreprocessor.timeout=300",
             "--ExecutePreprocessor.kernel_name=python3", str(nb)],
            capture_output=True, text=True)
        if result.returncode != 0:
            print("FAILED:", nb.name)
            print(result.stdout[-4000:])
            print(result.stderr[-4000:])
            sys.exit(1)
        print("ok:", nb.name)
    print("all notebooks executed with zero errors")


if __name__ == "__main__":
    main()
