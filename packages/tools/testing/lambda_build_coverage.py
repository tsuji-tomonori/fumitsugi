"""Lambda/DSQL Layerの生成コードを、単体と実ビルドで別々に測る。"""

import argparse
import ast
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

from packages.tools.testing.coverage_gate import METRICS, inventory, verify_file_details

REPORT = Path("build/evidence/lambda-build-coverage.json")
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
    verify_file_details(ENTRY, data)
    counts = {}
    for metric, (covered, total) in METRICS.items():
        n, denominator = data["summary"][covered], data["summary"][total]
        if denominator == 0:
            raise ValueError(f"配布生成 {metric}: 測定の分母がありません。")
        counts[metric] = {
            "covered": n,
            "total": denominator,
            "minimum": limits[metric],
            "passed": n * 100 >= limits[metric] * denominator,
            "missing": data["missing_lines" if metric == "line" else "missing_branches"],
        }
    return counts


def verify_receipt(report, source, revision, limits):
    """配布生成の同一版・単体・実ビルドの二つの明細を検証する。"""
    if report.get("source") != revision or report.get("inputs") != source:
        raise ValueError("配布生成の測定が別のソースまたは依存ロックです。")
    if report["unit"]["cases"] != list(CASES) or report["build"]["entries"] != [
        "python -m packages.tools.build_lambda",
        "python -m packages.tools.build_lambda --check-rebuild",
    ]:
        raise ValueError("配布生成の測定手順が不足しています。")
    for stage in ("unit", "build"):
        measured = classify(report[stage]["details"], limits)
        if measured != report[stage]["coverage"] or not all(row["passed"] for row in measured.values()):
            raise ValueError(f"配布生成 {stage}: 測定明細が不一致または閾値に未達です。")
    outputs = report["outputs"]
    if (
        not re.fullmatch(r"[a-f0-9]{64}", outputs.get("layer_sha256", ""))
        or type(outputs.get("layer_members")) is not int
        or outputs["layer_members"] < 1
        or outputs.get("boot") != BOOT
        or outputs.get("modules") != sum(name.startswith(tuple(root + "/" for root in RUNTIME)) for name in source)
    ):
        raise ValueError("配布生成の出力識別子が不足しています。")


def verify_checkout_receipt(checkout, report, expected_sha):
    """展開された証跡を同じソースと現在の既存閾値に照合する。"""
    revision, source = inputs(checkout)
    if revision != expected_sha:
        raise ValueError("配布生成の検証対象が同じSHAではありません。")
    limits = tomllib.loads((checkout / "pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    verify_receipt(report, source, revision, limits)


def summary(report):
    """専用の二つの測定を、他のパッケージと合算せず掲載する。"""
    rows = [
        "## Lambda・DSQL Layer生成の専用計測",
        "",
        f"[同じ版の実行明細]({REPORT.name})",
        "",
        "配布物を作るPythonだけを対象にし、単体テストと固定ロックからの実ビルドを別に判定します。",
        "他のパッケージやAWS上の実行とは合算しません。",
        "通常と再ビルドの各回で空の展開先から実ハンドラーを起動し、経路数、未認証と配信元不一致の拒否を確認します。",
        "",
        "| 領域 | 指標 | 実行数 / 総数 | 実測 | 合格条件 |",
        "| --- | --- | ---: | ---: | ---: |",
    ]
    for stage, stage_name in (("unit", "単体"), ("build", "実ビルド")):
        for metric, label in (("line", "C0（行）"), ("branch", "C1（分岐）")):
            measured = report[stage]["coverage"][metric]
            count, total, limit = (measured[key] for key in ("covered", "total", "minimum"))
            rows.append(
                f"| {stage_name} | {label} | {count} / {total} | {count * 100 / total:.2f}％ | {limit}％ |"
            )
    return rows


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


START_API = """
import json
import os
import sys
from pathlib import Path

root = Path.cwd()
sys.path[:0] = [str(root / "task"), str(root / "python")]
import psycopg
from packages.backend.src import api

os.environ["ORIGIN_SECRET"] = "local"
event = {
    "version": "2.0",
    "requestContext": {"http": {"method": "GET", "path": "/api/me", "sourceIp": "127.0.0.1"}},
    "rawPath": "/api/me", "rawQueryString": "", "isBase64Encoded": False,
    "headers": {"x-fumitsugi-origin": "local"},
}
paths = api.app.openapi()["paths"]
print(json.dumps({
    "module": Path(api.__file__).relative_to(root).as_posix(),
    "driver": Path(psycopg.__file__).relative_to(root).as_posix(),
    "origin": api.handler({}, None)["statusCode"],
    "anonymous": api.handler(event, None)["statusCode"],
    "routes": sum(len(ops) for ops in paths.values()),
    "office": sorted(paths.get("/api/documents/{key}/office", {})),
}))
"""
BOOT = {
    "module": "task/packages/backend/src/api.py",
    "driver": "python/psycopg/__init__.py",
    "origin": 403,
    "anonymous": 401,
    "routes": 59,
    "office": ["post"],
}


def start_api(payload, layer):
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        shutil.copytree(payload, root / "task")
        with ZipFile(layer) as archive:
            archive.extractall(root)
        run = subprocess.run(
            [sys.executable, "-I", "-S", "-B", "-c", START_API],
            cwd=root,
            timeout=90,
            env={"AWS_EC2_METADATA_DISABLED": "true"},
            capture_output=True,
            text=True,
        )
        if run.returncode or not run.stdout.strip():
            raise ValueError(f"Lambda配布物の起動失敗。{run.stderr[-500:]}")
        result = json.loads(run.stdout.splitlines()[-1])
        if result != BOOT:
            raise ValueError(f"Lambda配布物の起動経路が異なります。{result}")
        return result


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
        return {
            "layer_sha256": sha(layer.read_bytes()),
            "layer_members": len(names),
            "modules": len(deployed),
            "boot": start_api(payload, layer),
        }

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


def install_build(stage, root, outputs):
    """単体と実ビルドの基準を満たした成果物だけをCDK合成へ渡す。"""
    target = root / "build"
    target.mkdir(exist_ok=True)
    paths = ("lambda", "dsql-layer.zip")
    if any((target / name).exists() or (target / name).is_symlink() for name in paths):
        raise ValueError("配布検証済みの既存ビルドを上書きしません。")
    shutil.copytree(stage / "build/lambda", target / "lambda")
    layer = target / "dsql-layer.zip"
    shutil.copyfile(stage / "build/dsql-layer.zip", layer)
    if sha(layer.read_bytes()) != outputs["layer_sha256"]:
        raise ValueError("CDKの入力Layerと計測済みのLayerが一致しません。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, default=REPORT)
    parser.add_argument("--install-build", action="store_true")
    args = parser.parse_args()
    root = Path.cwd()
    output = args.output.resolve()
    limits = tomllib.loads((root / "pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        stage = work / "source"
        revision, source = inputs(root, stage)
        unit_report = unit(root, work)
        unit_counts = classify(unit_report, limits)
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
            "unit": {"cases": list(CASES), "coverage": unit_counts, "details": unit_report},
            "build": {
                "entries": [
                    "python -m packages.tools.build_lambda",
                    "python -m packages.tools.build_lambda --check-rebuild",
                ],
                "coverage": build_counts,
                "details": build_report,
            },
            "outputs": outputs,
        }
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        for role, metrics in [("unit", unit_counts), ("build", build_counts)]:
            for metric, data in metrics.items():
                print(
                    f"{role} {metric}: {data['covered']}/{data['total']} / {data['minimum']}％ （{'達成' if data['passed'] else '未達'}）"
                )
        verify_receipt(report, source, revision, limits)
        if args.install_build:
            install_build(stage, root, outputs)
    return 0


if __name__ == "__main__":
    sys.exit(main())
