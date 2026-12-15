"""Run all Task 2 (Birthday Problem) scripts."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TASK_DIR = ROOT / "task2_birthday"


def main():
    scripts = sorted(TASK_DIR.glob("*.py"))
    for script in scripts:
        print(f"\n{'=' * 55}")
        print(f"Running: task2_birthday/{script.name}")
        print(f"{'=' * 55}")
        subprocess.run([sys.executable, str(script)], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
