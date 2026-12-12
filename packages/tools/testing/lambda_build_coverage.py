"""Lambda/DSQL Layerの生成コードを、単体と実ビルドで別々に測る。"""

import argparse
import ast
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

from packages.tools.testing.coverage_gate import METRICS, inventory

ENTRY = "packages/tools/build_lambda.py"
RUNTIME = tuple(f"packages/{name}/src" for name in ("agent", "backend", "database", "model"))
CONFIG = ("pyproject.toml", "uv.lock")
CASES = ("test_lambda_sources", "test_dsql_layer")
SUITE = "tests/architecture/test_distribution.py"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def inputs(root, stage=None):
    git(root, "diff", "--quiet", "HEAD", "--")
    revision = git(root, "rev-parse", "HEAD").decode().strip()
    source = {}
    for row in git(root, "ls-tree", "-rz", "HEAD", "--", ENTRY, *RUNTIME, *CONFIG).decode().split("\0"):
        if not row:
            continue
        header, name = row.split("\t", 1)
        mode, kind, oid = header.split()
        path = Path(name)
        if kind != "blob" or mode not in ("100644", "100755") or "__pycache__" in path.parts:
            raise ValueError(f"配布元の形式が未分類です: {name}")
        data = git(root, "cat-file", "blob", oid)
        if data != (root / path).read_bytes():
            raise ValueError(f"実行するソースがGitと一致しません: {name}")
        if stage is not None:
            copy = stage / path
            copy.parent.mkdir(parents=True, exist_ok=True)
            copy.write_bytes(data)
        role = "測定" if name == ENTRY else "ビルド設定・依存ロック" if name in CONFIG else "別計測の業務配布物"
        source[name] = {"extension": path.suffix or "(拡張子なし)", "role": role, "sha256": sha(data)}
    if not {ENTRY, *CONFIG} <= source.keys() or not all(
        any(k.startswith(r + "/") for k in source) for r in RUNTIME
    ):
        raise ValueError("ビルド入力のGit在庫が不足しています。")
    for node in ast.walk(ast.parse((root / ENTRY).read_bytes())):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            modules = [a.name for a in node.names] if isinstance(node, ast.Import) else [node.module or ""]
            if getattr(node, "level", 0) or any(m.split(".")[0] not in sys.stdlib_module_names for m in modules):
                raise ValueError("生成コードの境界を見直してください。")
    return revision, source


def classify(report, limits):
    if report.get("meta", {}).get("branch_coverage") is not True:
        raise ValueError("配布生成の分岐測定がありません。")
    files = report["files"]
    inventory(files, {ENTRY}, exact=True)
    data = files[ENTRY]
    counts = {}
    for metric, (covered, total) in METRICS.items():
        ran = data["executed_lines" if metric == "line" else "executed_branches"]
        missed = data["missing_lines" if metric == "line" else "missing_branches"]
        n, denominator = data["summary"][covered], data["summary"][total]

        def normalize(rows):
            return {tuple(i) if isinstance(i, list) else i for i in rows}

        reached, unreachable = normalize(ran), normalize(missed)
        if (
            not denominator
            or len(reached) != len(ran)
            or len(unreachable) != len(missed)
            or reached & unreachable
            or len(ran) != n
            or len(ran) + len(missed) != denominator
        ):
            raise ValueError(f"{metric}: 実行箇所が測定値と一致しません。")
        counts[metric] = {
            "covered": n,
            "total": denominator,
            "minimum": limits[metric],
            "passed": n * 100 >= limits[metric] * denominator,
            "missing": missed,
        }
    return counts


def unit(root, work):
    data, junit = work / "unit.json", work / "unit.xml"
    with tempfile.TemporaryDirectory(dir=work) as temp:
        subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                "-q",
                *[f"{SUITE}::{case}" for case in CASES],
                "--cov=packages.tools.build_lambda",
                "--cov-branch",
                f"--cov-report=json:{data}",
                f"--junitxml={junit}",
            ],
            cwd=root,
            env={**os.environ, "COVERAGE_FILE": str(Path(temp) / "coverage")},
            check=True,
        )
    observed = list(ElementTree.parse(junit).iter("testcase"))
    if sorted(row.get("name") for row in observed) != sorted(CASES) or any(
        any(row.find(tag) is not None for tag in ("failure", "error", "skipped")) for row in observed
    ):
        raise ValueError("配布生成の単体実行が不足しています。")
    return json.loads(data.read_text())


def actual(stage, work, source):
    receipt = work / "local-coverage"
    config = work / "coverage.rc"
    config.write_text("[run]\nrelative_files = True\n", encoding="utf-8")
    command = [sys.executable, "-m", "coverage"]
    start = [
        *command,
        "run",
        f"--rcfile={config}",
        f"--data-file={receipt}",
        "--branch",
        "--include=*/" + ENTRY,
    ]
    expected = {
        name: row["sha256"]
        for name, row in source.items()
        if name.startswith(tuple(root + "/" for root in RUNTIME))
    }
    payload = stage / "build/lambda"
    layer = stage / "build/dsql-layer.zip"

    def verify_outputs():
        deployed = {
            path.relative_to(payload).as_posix(): sha(path.read_bytes())
            for path in (payload / "packages").rglob("*")
            if path.is_file()
        }
        if deployed != expected:
            raise ValueError("Lambda業務ソースの配布在庫とGitが一致しません。")
        with ZipFile(layer) as archive:
            names = archive.namelist()
            if len(set(names)) != len(names) or "python/certifi/cacert.pem" not in names or archive.testzip():
                raise ValueError("再生成したLayerの内容が不正です。")
        return {"layer_sha256": sha(layer.read_bytes()), "layer_members": len(names), "modules": len(deployed)}

    module = ["-m", "packages.tools.build_lambda"]
    regular = subprocess.run([*start, *module], cwd=stage, check=True, text=True, capture_output=True)
    initial = verify_outputs()
    if "DSQL Layer SHA-256:" in regular.stdout:
        raise ValueError("通常ビルドが再構築の成功を報告しました。")
    rebuilt = subprocess.run(
        [*start, "--append", *module, "--check-rebuild"], cwd=stage, check=True, text=True, capture_output=True
    )
    outputs = verify_outputs()
    if outputs != initial or f"DSQL Layer SHA-256: {initial['layer_sha256']}" not in rebuilt.stdout.splitlines():
        raise ValueError("通常と再構築のDSQL Layerが一致しません。")
    summary = work / "build.json"
    subprocess.run(
        [*command, "json", f"--rcfile={config}", f"--data-file={receipt}", "-o", str(summary)],
        cwd=stage,
        check=True,
        capture_output=True,
    )
    return json.loads(summary.read_text()), outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    root = Path.cwd()
    output = args.output.resolve()
    limits = tomllib.loads((root / "pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        stage = work / "source"
        revision, source = inputs(root, stage)
        unit_counts = classify(unit(root, work), limits)
        build_report, outputs = actual(stage, work, source)
        build_counts = classify(build_report, limits)
    report = {
        "source": revision,
        "inputs": source,
        "exclusions": {
            "runtime": "同梱する業務コードは各パッケージの測定範囲。生成コードの分母に混ぜない。",
            "config": "TOMLとロックはGit・配布版を照合する入力。実行されるPython行ではない。",
            "dependency": "外部wheel・ネイティブライブラリ・CAは固定ロックで取得する依存物。Gitの自筆Pythonではない。",
            "other": "別のCDK、エンコーダー、ブラウザー、AWS本番はこの配布生成と別の測定範囲。",
        },
        "unit": {"cases": CASES, "coverage": unit_counts},
        "build": {
            "entries": [
                "python -m packages.tools.build_lambda",
                "python -m packages.tools.build_lambda --check-rebuild",
            ],
            "coverage": build_counts,
        },
        "outputs": outputs,
    }
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for role, metrics in [("unit", unit_counts), ("build", build_counts)]:
        for metric, data in metrics.items():
            print(
                f"{role} {metric}: {data['covered']}/{data['total']} / {data['minimum']}％ （{'達成' if data['passed'] else '未達'}）"
            )
    return not all(row["passed"] for stage in (unit_counts, build_counts) for row in stage.values())


if __name__ == "__main__":
    sys.exit(main())
