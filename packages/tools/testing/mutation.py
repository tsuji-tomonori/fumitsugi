import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CASES = [
    (
        "packages/backend/src/event_log.py",
        "identifier(trace) or request_id",
        "request_id",
        "test_publication_log_chain",
    ),
    ("packages/backend/src/wiki.py", 'len(rev["votes"]) == len(steps)', "True", "test_model_publication_replay"),
    ("packages/backend/src/wiki.py", 'doc["draft"] == revision', "True", "test_revision_conflict"),
    ("packages/model/src/decision.py", "value is False", "value is True", "test_grounded_review"),
    ("packages/backend/src/wiki.py", 'self.me != rev["author"]', "True", "test_publication"),
]


def main():
    for filename, original, mutant, case in CASES:
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            for package in ("backend", "model", "agent", "database"):
                shutil.copytree(Path("packages") / package / "src", folder / "packages" / package / "src")
            shutil.copytree("tests", folder / "tests")
            path = folder / filename
            text = path.read_text(encoding="utf-8")
            assert text.count(original) == 1
            path.write_text(text.replace(original, mutant), encoding="utf-8")
            suite = "test_operations" if case == "test_publication_log_chain" else "test_publication"
            test = f"tests/{suite}.py::{case}"
            run = subprocess.run(
                [sys.executable, "-m", "pytest", "-q", test],
                cwd=folder,
                capture_output=True,
                text=True,
                timeout=90,
            )
            if (
                run.returncode != 1
                or "1 failed" not in run.stdout
                or "AssertionError" not in run.stdout
                and "DID NOT RAISE" not in run.stdout
            ):
                raise RuntimeError(f"変異が期待した失敗になりませんでした。{case}\n{run.stdout}")
            print(f"検出 {case}")


if __name__ == "__main__":
    main()
