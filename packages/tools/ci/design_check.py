"""実測入力だけを空の出力先に渡し、再生成した全ファイルをバイト比較する。"""

import shutil
import sys
import tempfile
from pathlib import Path

from packages.tools.ci.provenance import digest
from packages.tools.testing.evidence import report
from packages.tools.verify import generate

INPUTS = (
    "test-plan.json",
    "tests.xml",
    "condition-results.json",
    "mutations.json",
    "audit-scale.json",
    "scale.json",
    "screenshots",
    "demo-review",
    "demo-intake",
    "recovery.json",
    "browser.jsonl",
    "encoder.json",
    "encoder-unit-coverage.json",
)


def contents(root):
    return {str(p.relative_to(root)): digest(p) for p in root.rglob("*") if p.is_file()}


def compare(actual, rebuilt):
    left, right = contents(actual), contents(rebuilt)
    changed = [p for p in sorted(left.keys() | right.keys()) if left.get(p) != right.get(p)]
    if changed:
        raise ValueError(f"生成物の差分: {changed}")


def check(out):
    from packages.tools.ci.requirements import main as requirements
    from packages.tools.ci.rollout import handoff

    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)
        for name in INPUTS:
            path = out / name
            if path.is_dir():
                shutil.copytree(path, dest / name)
            else:
                shutil.copyfile(path, dest / name)
        requirements(dest)
        report(dest)
        handoff(dest)
        generate(True, dest)
        compare(out, dest)


if __name__ == "__main__":
    if sys.argv[1:] == ["--design"]:
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            for dest in (first, second):
                generate(False, Path(dest))
            compare(Path(first), Path(second))
    else:
        check(Path("build/evidence"))
