"""既存の画面配布と再生成のCLIに、配布物の不正を拒否する局面を加えて独立計測する。"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import tomllib
from pathlib import Path

from packages.tools.ci.provenance import identity
from packages.tools.testing.tools_cli_coverage import aggregate, coverage_command, hashes, stage_details

TARGET = "packages/tools/build_frontend.py"
REPORT = Path("build/evidence/frontend-build-coverage.json")
INPUTS = (
    TARGET,
    "packages/tools/testing/frontend_build_coverage.py",
    "packages/tools/testing/tools_cli_coverage.py",
    "pyproject.toml",
    "uv.lock",
)
POSITIVE = ("frontend-build", "frontend-reproduce", "frontend-replace")
NEGATIVE = {
    "frontend-bundle": "配布物のハッシュが一致しません。",
    "frontend-public": "未参照の公開資材または不足があります。",
    "frontend-incomplete": "画面Pythonの正本が不足しています。",
    "frontend-reserved": "画面Pythonの正本が生成物または依存資材と重複しています。",
    "frontend-link": "画面Pythonの正本にリンクを含められません。",
    "frontend-empty": "配布元が空かリンクが含まれています。",
    "frontend-difference": "配布物の差異:",
}
TARGETS = dict.fromkeys((*POSITIVE, *NEGATIVE), TARGET)


def invoke(context, folder, checkout, directory, source, attempt, *, reproduce=False, fixture=False):
    env = {**os.environ, "PYTHONPATH": str(checkout)}
    command = [
        *coverage_command(checkout, directory, context, TARGETS),
        *([str(checkout / TARGET)] if fixture else ["-m", "packages.tools.build_frontend"]),
        *(["--reproduce", source["sha"]] if reproduce else []),
    ]
    result = subprocess.run(command, cwd=folder, env=env, capture_output=True, text=True, timeout=90)
    reason = NEGATIVE.get(context)
    expected = 1 if reason else 0
    diagnostic = (result.stderr.rstrip().splitlines() or [""])[-1]
    if result.returncode != expected or (reason and not diagnostic.startswith("ValueError: " + reason)):
        raise ValueError(f"{context}: 配布生成CLIの判定が異なります。{result.returncode} {result.stderr}")
    if not (directory / context).is_file():
        raise ValueError(f"画面配布CLIの計測がありません: {context}")
    (directory / (context + ".receipt.json")).write_text(
        json.dumps({"source": source, "attempt": attempt, "status": result.returncode, "reason": reason})
    )


def fixture_cases(checkout, directory, source, attempt):
    # 正常配布で使った固定ダイジェストの資材を読み取り専用の入力として再利用する。
    from packages.tools.build_frontend import BUNDLES, DIST, SOURCE

    for context in ("frontend-replace", *NEGATIVE):
        with tempfile.TemporaryDirectory(dir=directory) as temp:
            root = Path(temp)
            vendor = root / "build/vendor"
            vendor.mkdir(parents=True)
            for name in BUNDLES:
                shutil.copyfile(checkout / "build/vendor" / (name + ".tgz"), vendor / (name + ".tgz"))
            public = root / "packages/frontend/public"
            public.mkdir(parents=True)
            (public / "index.html").write_text('<link rel="stylesheet" href="/ui.css">')
            (public / "ui.css").write_text("body {}")
            python = root / SOURCE
            python.mkdir(parents=True)
            (python / "app.py").write_text("pass\n")
            (python / "helper.py").write_text("pass\n")
            dist = root / DIST
            reproduce = context in {"frontend-empty", "frontend-difference"}
            if reproduce:
                shutil.copytree(
                    checkout / "build/evidence/screenshots/guide-images",
                    root / "build/evidence/screenshots/guide-images",
                )
                dist.mkdir(parents=True)
                shutil.copytree(checkout / "build/guide-scenes", root / "build/guide-scenes")
            if context == "frontend-bundle":
                (vendor / "pyscript.tgz").write_bytes("破損".encode())
            elif context == "frontend-public":
                (public / "ui.css").unlink()
            elif context == "frontend-incomplete":
                (python / "helper.py").unlink()
            elif context == "frontend-reserved":
                (python / "editor_contract.py").write_text("pass\n")
            elif context == "frontend-link":
                (python / "link.py").symlink_to(python / "helper.py")
            elif context in {"frontend-difference", "frontend-replace"}:
                dist.mkdir(parents=True, exist_ok=True)
                (dist / "old.txt").write_text("古い資材")
            invoke(context, root, checkout, directory, source, attempt, reproduce=reproduce, fixture=True)
            if context == "frontend-replace" and ((dist / "old.txt").exists() or not (dist / "app.py").is_file()):
                raise ValueError("古い配布資材が再生成後にも残っています。")


def receipt(checkout, directory, source, attempt, frontend):
    stages = stage_details(checkout, directory, TARGETS)
    status = {context: json.loads((directory / (context + ".receipt.json")).read_text()) for context in TARGETS}
    limits = tomllib.loads((checkout / "pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    return {
        "source": source,
        "attempt": attempt,
        "hashes": hashes(checkout, source["sha"], INPUTS),
        "frontend_sha256": hashlib.sha256(frontend).hexdigest(),
        "status": status,
        "stages": stages,
        "coverage": aggregate(stages, limits, TARGETS),
    }


def verify_receipt(record, checkout, source, frontend=None):
    attempt = record.get("attempt")
    if (
        record.get("source") != source
        or type(attempt) is not int
        or attempt < 1
        or record["hashes"] != hashes(checkout, source["sha"], INPUTS)
    ):
        raise ValueError("画面配布CLIの検査元・入力・試行が異なります。")
    if not re.fullmatch(r"[a-f0-9]{64}", record.get("frontend_sha256", "")):
        raise ValueError("画面配布CLIの生成物のハッシュがありません。")
    if frontend is not None and (
        json.loads(frontend)["sha"] != source["sha"]
        or record["frontend_sha256"] != hashlib.sha256(frontend).hexdigest()
    ):
        raise ValueError("画面配布CLIの生成物が一致しません。")
    status = {
        context: {
            "source": source,
            "attempt": attempt,
            "status": 1 if context in NEGATIVE else 0,
            "reason": NEGATIVE.get(context),
        }
        for context in TARGETS
    }
    if json.dumps(record.get("status"), sort_keys=True) != json.dumps(status, sort_keys=True):
        raise ValueError("画面配布CLIの実行・拒否局面が不足または異なります。")
    limits = tomllib.loads((checkout / "pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    measured = aggregate(record["stages"], limits, TARGETS)
    if json.dumps(record.get("coverage"), sort_keys=True) != json.dumps(measured, sort_keys=True):
        raise ValueError("画面配布CLIの集計値と明細が一致しません。")
    return measured[TARGET]


def summary(measured):
    rows = [
        "## 画面配布・オフライン再生成CLIの専用計測",
        "",
        f"[同じ版の実CLI・拒否局面の明細]({REPORT.name})",
        "",
        "固定資材からの実配布ビルドとオフライン再生成、隔離された不正入力の拒否を観測します。",
        "画面の操作E2Eや各パッケージの単体・全体計測とは合算しません。",
        "",
        "| 指標 | 実行数 / 総数 | 実測 | 合格条件 |",
        "| --- | ---: | ---: | ---: |",
    ]
    for metric, label in (("line", "C0（行）"), ("branch", "C1（分岐）")):
        count, total, limit = (measured[metric][key] for key in ("covered", "total", "minimum"))
        rows.append(f"| {label} | {count} / {total} | {count * 100 / total:.2f}％ | {limit}％ |")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["build", "reproduce", "finalize"])
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    checkout, directory, source, attempt = (
        Path.cwd(),
        args.directory.resolve(),
        identity(),
        int(os.environ["GITHUB_RUN_ATTEMPT"]),
    )
    if args.stage == "build":
        directory.mkdir()
        (directory / "coverage.ini").write_text("[run]\nbranch = True\n")
        invoke("frontend-build", checkout, checkout, directory, source, attempt)
    elif args.stage == "reproduce":
        invoke("frontend-reproduce", checkout, checkout, directory, source, attempt, reproduce=True)
    else:
        fixture_cases(checkout, directory, source, attempt)
        frontend = Path("build/frontend.json").read_bytes()
        record = receipt(checkout, directory, source, attempt, frontend)
        measured = verify_receipt(record, checkout, source, frontend)
        REPORT.parent.mkdir(parents=True, exist_ok=True)
        REPORT.write_text(json.dumps(record, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
        print("\n".join(summary(measured)))


if __name__ == "__main__":
    main()
