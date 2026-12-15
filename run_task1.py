"""Run all Task 1 (Archery Monte Carlo) scripts."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TASK_DIR = ROOT / "task1_archery"


def main():
    scripts = sorted(TASK_DIR.glob("*.py"))
    for script in scripts:
        print(f"\n{'=' * 55}")
        print(f"Running: task1_archery/{script.name}")
        print(f"{'=' * 55}")
        subprocess.run([sys.executable, str(script)], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
