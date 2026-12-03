import json
import subprocess
import sys
import tomllib
from pathlib import Path


def measurements(files):
    results = {}
    for package in ("backend", "database", "agent", "model"):
        entries = [
            data["summary"]
            for path, data in files.items()
            if path.replace(chr(92), "/").startswith(f"packages/{package}/src/")
        ]
        if not entries:
            raise ValueError(f"{package}: 測定値がありません。")
        results[package] = {
            name: (sum(row[covered] for row in entries), sum(row[total] for row in entries))
            for name, covered, total in (
                ("line", "covered_lines", "num_statements"),
                ("branch", "covered_branches", "num_branches"),
            )
        }
    return results


def coverage_report(path="build/coverage.json"):
    limits = tomllib.loads(Path("pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    files = json.loads(Path(path).read_text())["files"]
    rows = [
        "# パッケージ別カバレッジ",
        "",
        "| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |",
        "| --- | --- | ---: | ---: | ---: |",
    ]
    for package, counts in measurements(files).items():
        for metric, (covered, total) in counts.items():
            percent = 100 * covered / total if total else 100
            if percent < limits[metric]:
                raise ValueError(f"{package} {metric}: {covered}/{total} が {limits[metric]}％を下回っています。")
            label = {"line": "C0（行）", "branch": "C1（分岐）"}[metric]
            rows.append(f"| {package} | {label} | {covered} / {total} | {percent:.2f}％ | {limits[metric]}％ |")
    return rows


def main():
    if "--unit" in sys.argv:
        scope = tomllib.loads(Path("pyproject.toml").read_text())["tool"]["fumitsugi"]["unit"]
        path = "build/unit-coverage.json"
        subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                "-q",
                *scope["tests"],
                *["--cov=" + m for m in scope["modules"]],
                "--cov-branch",
                "--cov-report=json:" + path,
            ],
            check=True,
        )
        print("\n".join(coverage_report(path)))
    else:
        print("\n".join(coverage_report()))


if __name__ == "__main__":
    main()
