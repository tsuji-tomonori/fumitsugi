"""Git検査と版互換検査の実CLIを、別プロセスの位置まで独立して測定する。"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

from packages.tools.ci.provenance import identity
from packages.tools.testing.coverage_gate import (
    METRICS,
    coverage_points,
    inventory,
    require_floors,
    verify_file_details,
)
from packages.tools.testing.version_compatibility import STAGES, stage_id

TEXT = "packages/tools/ci/check_text.py"
VERSION = "packages/tools/testing/version_compatibility.py"
REPORT = Path("build/tools-cli-coverage.json")
TEXT_CASES = {
    "text-checkout": (0, ()),
    "text-main": (1, ("作業ブランチを作成してからコミットしてください。",)),
    "text-invalid": (
        1,
        (
            "bom.txt: UTF-8 BOMを削除",
            "crlf.txt: 改行をLFに統一",
            "invalid.txt: UTF-8で保存",
            "nul.txt: テキストにNUL文字を含めない",
            "noeol.txt: 末尾改行を1つに統一",
            "double.txt: 末尾改行を1つに統一",
        ),
    ),
    "text-staged": (0, ()),
    "text-full": (0, ()),
    "text-base": (1, ("edited.txt: 改行をLFに統一",)),
}
TARGETS = {
    **dict.fromkeys(TEXT_CASES, TEXT),
    "version-main": VERSION,
    **{stage_id(index, version, action): VERSION for index, (version, action) in enumerate(STAGES, 1)},
}
INPUTS = (TEXT, VERSION, "packages/tools/testing/tools_cli_coverage.py", "pyproject.toml", "uv.lock")


def hashes(checkout, revision, names=INPUTS):
    if git(checkout, "rev-parse", "HEAD") != revision:
        raise ValueError("実CLIの照合先SHAが異なります。")
    result = {}
    for name in names:
        data = subprocess.check_output(["git", "-C", str(checkout), "cat-file", "blob", revision + ":" + name])
        if (checkout / name).read_bytes() != data:
            raise ValueError(f"確定コミットと実CLI入力が異なります: {name}")
        result[name] = hashlib.sha256(data).hexdigest()
    return result


def git(folder, *args):
    return subprocess.check_output(["git", "-C", str(folder), *args], text=True).strip()


def coverage_command(checkout, directory, context, targets=TARGETS):
    return [
        sys.executable,
        "-m",
        "coverage",
        "run",
        "--branch",
        f"--rcfile={directory / 'coverage.ini'}",
        f"--include={checkout / targets[context]}",
        f"--data-file={directory / context}",
        f"--context={context}",
    ]


def text_cases(checkout, directory):
    """実際のindexと隔離Gitから検査する。合格・拒否の両方をCLIの応答から得る。"""
    results = {}
    # 外部の認証・Git設定に依存せず、隔離repoで全てのモードを検証する。
    repo = directory / "text-fixture"
    repo.mkdir()
    env = {
        **{
            key: os.environ[key] for key in ("PATH", "LANG", "LC_ALL", "SYSTEMROOT", "TMPDIR") if key in os.environ
        },
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_ALLOW_PROTOCOL": "file",
        "GIT_TERMINAL_PROMPT": "0",
    }

    def fixture_git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args], env=env, text=True).strip()

    def invoke(context, folder, *args):
        run = subprocess.run(
            [*coverage_command(checkout, directory, context), str(checkout / TEXT), *args],
            cwd=folder,
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
        )
        status, required = TEXT_CASES[context]
        diagnostics = tuple(run.stderr.splitlines())
        if (
            run.returncode != status
            or run.stdout
            or set(diagnostics) != set(required)
            or len(diagnostics) != len(required)
        ):
            raise ValueError(f"{context}: CLIの判定が一致しません。{run.returncode} {run.stderr}")
        results[context] = {"status": run.returncode, "diagnostics": sorted(diagnostics)}

    invoke("text-checkout", checkout)
    fixture_git("init", "-q", "-b", "main")
    fixture_git("config", "user.name", "検証者")
    fixture_git("config", "user.email", "fixture@example.invalid")
    fixture_git("config", "core.autocrlf", "false")
    (repo / ".gitattributes").write_text("*.txt text\nexempt.txt -text\n")
    (repo / "edited.txt").write_text("初版\n")
    (repo / "exempt.txt").write_bytes(b"\0\r")
    (repo / "binary.dat").write_bytes(b"\0\r")
    fixture_git("add", ".")
    fixture_git("commit", "-qm", "検証元")
    base = fixture_git("rev-parse", "HEAD")
    invoke("text-main", repo, "--staged")
    fixture_git("switch", "-qc", "work")
    bad = {
        "bom.txt": b"\xef\xbb\xbfhello\n",
        "crlf.txt": b"hello\r\n",
        "invalid.txt": b"\xff\n",
        "nul.txt": b"a\0\n",
        "noeol.txt": b"hello",
        "double.txt": b"hello\n\n",
    }
    for name, data in bad.items():
        (repo / name).write_bytes(data)
    # Gitの改行自動変換を経由せず、検査対象であるindexに実際の不正バイトを入れる。
    for name in bad:
        blob = fixture_git("hash-object", "--no-filters", "-w", name)
        fixture_git("update-index", "--add", "--cacheinfo", f"100644,{blob},{name}")
    invoke("text-invalid", repo, "--staged")
    for name in bad:
        (repo / name).unlink()
    (repo / "edited.txt").write_text("追加\n")
    fixture_git("add", "-A")
    (repo / "edited.txt").write_bytes(b"not staged\r\n")
    invoke("text-staged", repo, "--staged")
    fixture_git("commit", "-qm", "正常なindex")
    invoke("text-full", repo)
    (repo / "edited.txt").write_bytes(b"bad base diff\r\n")
    blob = fixture_git("hash-object", "--no-filters", "-w", "edited.txt")
    fixture_git("update-index", "--cacheinfo", f"100644,{blob},edited.txt")
    fixture_git("commit", "-qm", "不正な差分")
    invoke("text-base", repo, "--base", base)
    return results


def stage_details(checkout, directory, targets=TARGETS):
    from coverage import Coverage

    reports = {}
    for context, target in targets.items():
        path = directory / context
        if not path.is_file():
            raise ValueError(f"実CLIの計測ファイルがありません: {context}")
        cov = Coverage(config_file=False, data_file=str(path))
        cov.load()
        output = directory / (context + ".json")
        cov.json_report(outfile=str(output), show_contexts=True)
        report = json.loads(output.read_text())
        files = {}
        for name, row in report["files"].items():
            actual = (checkout / name).resolve()
            if actual != (checkout / target).resolve() or target in files:
                raise ValueError(f"実CLIが別ソースを計測しました: {context} {name}")
            files[target] = row
        reports[context] = {"meta": report["meta"], "files": files}
    return reports


def aggregate(reports, limits, targets=TARGETS):
    """各CLI・局面を別々に検証後、同じコード的位置の和集合だけを独立して判定する。"""
    if set(reports) != targets.keys():
        raise ValueError("実CLIの局面が不足または余剰です。")
    combined = {}
    for context, target in targets.items():
        raw = reports[context]
        if raw["meta"].get("branch_coverage") is not True:
            raise ValueError(f"実CLIの分岐計測がありません: {context}")
        inventory(raw["files"], {target}, exact=True)
        row = raw["files"][target]
        verify_file_details(target, row)
        contexts = row.get("contexts", {})
        if (
            not contexts
            or any(names != [context] for names in contexts.values())
            or not set(row["executed_lines"]) <= set(map(int, contexts))
            or set(row["missing_lines"]) & set(map(int, contexts))
        ):
            raise ValueError(f"実CLIの実行文脈が一致しません: {context}")
        excluded = coverage_points(row, "excluded_lines", target)
        for metric, suffix in (("line", "lines"), ("branch", "branches")):
            ran = coverage_points(row, "executed_" + suffix, target)
            if metric == "line":
                ran -= excluded
            universe = ran | coverage_points(row, "missing_" + suffix, target)
            old, omit, observed = combined.setdefault((target, metric), (universe, excluded, set()))
            if old != universe or omit != excluded:
                raise ValueError(f"実CLIの分母・除外が異なります: {target} {metric}")
            observed.update(ran)
    result = {}
    for target in set(targets.values()):
        counts = {
            metric: (len(combined[target, metric][2]), len(combined[target, metric][0])) for metric in METRICS
        }
        require_floors(target, counts, limits)
        result[target] = {
            metric: {"covered": covered, "total": total, "minimum": limits[metric]}
            for metric, (covered, total) in counts.items()
        }
    return result


def verify_receipt(record, checkout, source, attempt):
    if record.get("source") != source or type(record.get("attempt")) is not int or record["attempt"] != attempt:
        raise ValueError("実CLIの検査元または試行が異なります。")
    if type(attempt) is not int or attempt < 1 or record.get("hashes") != hashes(checkout, source["sha"]):
        raise ValueError("実CLIの入力ハッシュが一致しません。")
    base = record.get("base", "")
    if not re.fullmatch("[a-f0-9]{40}", base) or git(checkout, "rev-parse", base + "^{commit}") != base:
        raise ValueError("実CLIの比較元が不正です。")
    actual = record["version"]
    expected = {
        "previous": base,
        "current": source["sha"],
        "revisions": 3,
        "sequence": 7,
        "attachment": "verified",
    }
    if actual != expected:
        raise ValueError("版互換CLIの操作結果が一致しません。")
    if record.get("text") != {
        key: {"status": status, "diagnostics": sorted(reasons)} for key, (status, reasons) in TEXT_CASES.items()
    }:
        raise ValueError("Git検査CLIの判定記録が一致しません。")
    limits = tomllib.loads((checkout / "pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    result = aggregate(record["stages"], limits)
    if json.dumps(record.get("coverage"), sort_keys=True) != json.dumps(result, sort_keys=True):
        raise ValueError("実CLIの集計値と明細が一致しません。")
    return result


def measure(base, checkout, source, attempt):
    subprocess.run(["git", "diff", "--quiet", "HEAD", "--"], cwd=checkout, check=True)
    previous = git(checkout, "rev-parse", base + "^{commit}")
    with tempfile.TemporaryDirectory() as temp:
        directory = Path(temp).resolve()
        (directory / "coverage.ini").write_text("[run]\nbranch = True\n")
        text = text_cases(checkout, directory)
        run = subprocess.run(
            [
                *coverage_command(checkout, directory, "version-main"),
                "-m",
                "packages.tools.testing.version_compatibility",
                "--base",
                previous,
                "--coverage-dir",
                str(directory),
            ],
            cwd=checkout,
            check=True,
            capture_output=True,
            text=True,
            timeout=360,
        )
        version = json.loads(run.stdout)
        stages = stage_details(checkout, directory)
    limits = tomllib.loads((checkout / "pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    return {
        "source": source,
        "attempt": attempt,
        "base": previous,
        "hashes": hashes(checkout, source["sha"]),
        "text": text,
        "version": version,
        "stages": stages,
        "coverage": aggregate(stages, limits),
    }


def summary(coverage):
    rows = [
        "## Git検査・版互換CLIの専用計測",
        "",
        f"[同じ版のCLI・子プロセス実測明細]({REPORT.name})",
        "",
        "Gitの正本と隔離Git、旧版・新版の同じ隔離DBを用いた実CLIを測定します。",
        "旧版の業務コードや他領域の単体・全体計測とは合算しません。",
        "",
        "| ファイル | 指標 | 実行数 / 総数 | 実測 | 合格条件 |",
        "| --- | --- | ---: | ---: | ---: |",
    ]
    for target in sorted(coverage):
        for metric, label in (("line", "C0（行）"), ("branch", "C1（分岐）")):
            data = coverage[target][metric]
            count, total, limit = (data[key] for key in ("covered", "total", "minimum"))
            rows.append(f"| `{target}` | {label} | {count} / {total} | {count * 100 / total:.2f}％ | {limit}％ |")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base")
    parser.add_argument("--report", type=Path, default=REPORT)
    parser.add_argument("--check-attempt", type=int)
    args = parser.parse_args()
    source, checkout = identity(), Path.cwd()
    attempt = int(os.environ["GITHUB_RUN_ATTEMPT"])
    if args.check_attempt is None:
        record = measure(args.base, checkout, source, attempt)
        coverage = verify_receipt(record, checkout, source, attempt)
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(record, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
    else:
        if args.check_attempt > attempt:
            raise ValueError("実CLIの試行が不正です。")
        coverage = verify_receipt(json.loads(args.report.read_text()), checkout, source, args.check_attempt)
    print("\n".join(summary(coverage)))


if __name__ == "__main__":
    main()
