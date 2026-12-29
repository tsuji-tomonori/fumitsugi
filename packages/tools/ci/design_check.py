"""実測入力だけを空の出力先に渡し、再生成した全ファイルをバイト比較する。"""

import shutil
import sys
import tempfile
from pathlib import Path

import yaml

from packages.tools.ci.browser_coverage import REPORT as BROWSER_COVERAGE
from packages.tools.ci.browser_runs import RUN_RECEIPT
from packages.tools.ci.browser_trace import REPORT as BROWSER_TRACE
from packages.tools.ci.evidence_inputs import check_actual, check_declared, check_distribution
from packages.tools.ci.native_spreadsheet_browser import REPORT as NATIVE_BROWSER
from packages.tools.ci.provenance import digest
from packages.tools.testing.evidence import report
from packages.tools.testing.frontend_build_coverage import REPORT as FRONTEND_BUILD_REPORT
from packages.tools.testing.lambda_build_coverage import REPORT as LAMBDA_REPORT
from packages.tools.testing.tools_cli_coverage import REPORT as TOOLS_CLI_REPORT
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
    RUN_RECEIPT.name,
    BROWSER_TRACE.name,
    "guide-node-ranges.json",
    BROWSER_COVERAGE.name,
    NATIVE_BROWSER.name,
    "native-browser-inputs.json",
    "distribution-producers.json",
    "native-spreadsheet-coverage.json",
    "native-pyodide-unit.json",
    "native-guides",
    "native-print",
    "reachability.json",
    "pr-impact.json",
    "encoder.json",
    "capacity.json",
    "encoder-unit-coverage.json",
    "encoder-tools-coverage.json",
    LAMBDA_REPORT.name,
    "provenance-coverage-raw.json",
    "architecture-matrix.json",
    "provenance-coverage.json",
    TOOLS_CLI_REPORT.name,
    "compatibility-tools-coverage.json",
    "native-spreadsheet-compatibility.json",
    "approval-graph-compatibility.json",
    "finite-models.json",
    "lean-proofs.json",
    "sql-meaning.json",
    "tutorial-proof.json",
    "static-analysis.json",
    FRONTEND_BUILD_REPORT.name,
    "synthetic-lifecycle-template.json",
    "synthetic-lifecycle.json",
    "synthetic-lifecycle-coverage.json",
    "failure-delivery.json",
    "failure-delivery-coverage.json",
)


def validate_raw(root, artifact):
    """正式workflowの成果物一覧と生成直前のraw配置を照合する。"""
    workflow = Path(__file__).resolve().parents[3] / ".github/workflows/check.yml"
    jobs = yaml.safe_load(workflow.read_text())["jobs"]
    expected = check_declared(INPUTS, jobs)
    check_actual(root, expected)
    check_distribution(root, artifact, jobs)


def contents(root):
    return {str(p.relative_to(root)): digest(p) for p in root.rglob("*") if p.is_file()}


def compare(actual, rebuilt):
    left, right = contents(actual), contents(rebuilt)
    changed = [p for p in sorted(left.keys() | right.keys()) if left.get(p) != right.get(p)]
    if changed:
        raise ValueError(f"生成物の差分: {changed}")


def copy_inputs(out, dest):
    """配布証跡の実測入力を、再生成前に変更せず複製する。"""
    for name in INPUTS:
        path = out / name
        if path.is_dir():
            shutil.copytree(path, dest / name)
        else:
            shutil.copyfile(path, dest / name)


def check(out):
    from packages.tools.ci.requirements import main as requirements
    from packages.tools.ci.rollout import handoff

    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)
        copy_inputs(out, dest)
        requirements(dest)
        report(dest)
        handoff(dest)
        generate(True, dest)
        compare(out, dest)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--inputs":
        validate_raw(Path("build/evidence"), Path(sys.argv[2]))
    elif sys.argv[1:] == ["--design"]:
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            for dest in (first, second):
                generate(False, Path(dest))
            compare(Path(first), Path(second))
    else:
        check(Path("build/evidence"))
