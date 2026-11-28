import ast
import json
import os
import subprocess
from pathlib import Path


def acceptance(source, path):
    entries = {}
    for node in ast.parse(source).body:
        if not isinstance(node, ast.FunctionDef) or not node.name.startswith("test_"):
            continue
        claim = ast.get_docstring(node)
        if not claim:
            raise ValueError(f"{path}::{node.name} に受入条件が必要です。")
        entries[f"{path}::{node.name}"] = claim
    return entries


def main():
    current = {}
    for path in sorted(Path("tests").rglob("test_*.py")):
        current.update(acceptance(path.read_text(encoding="utf-8"), path.as_posix()))
    base = os.environ.get("PR_BASE")
    if base and (
        os.environ.get("PR_BRANCH", "").startswith(("feat/", "feature/"))
        or os.environ.get("PR_TITLE", "").startswith(("feat:", "feat("))
    ):
        previous = {}
        paths = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", base, "--", "tests"], text=True)
        for path in paths.splitlines():
            if Path(path).match("test_*.py"):
                source = subprocess.check_output(["git", "show", f"{base}:{path}"], encoding="utf-8")
                previous.update(acceptance(source, path))
        if not (set(current.values()) - set(previous.values())):
            raise ValueError("機能追加には新しい受入条件が必要です。")
    out = Path("build/evidence")
    out.mkdir(parents=True, exist_ok=True)
    (out / "requirements.json").write_text(json.dumps(current, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
