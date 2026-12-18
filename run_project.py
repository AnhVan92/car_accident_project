
from pathlib import Path
import subprocess
import sys

PROJECT = Path(__file__).resolve().parent

SCRIPTS = (
    "load_raw.py",
    "clean_file.py",
    "analyze_file.py",
    "clean_vmt.py",
    "make_yearly_graph.py",
    "make_fatal_crash_rate_graph.py",
    "make_map.py",
)


def main():
    completed = []

    for script in SCRIPTS:
        print(f"\n=== Running {script} ===", flush=True)

        result = subprocess.run(
            [sys.executable, str(PROJECT / script)],
            cwd=PROJECT,
        )

        if result.returncode != 0:
            raise SystemExit(
                f"{script} failed with exit code {result.returncode}. "
                "The pipeline stopped."
            )

        completed.append(script)

    print(f"\nPipeline completed successfully: {len(completed)} scripts.")


if __name__ == "__main__":
    main()
