import ast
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


def inventory(files, expected):
    observed = {key.replace(chr(92), "/") for key in files}
    missing = expected - observed
    if missing:
        raise ValueError(f"網羅率ファイル欠落: {sorted(missing)}")
    for path, data in files.items():
        row = data["summary"]
        for key, total in (("covered_lines", "num_statements"), ("covered_branches", "num_branches")):
            if not 0 <= row[key] <= row[total]:
                raise ValueError(f"不正な計測値: {path}")


def check_assertions(source):
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.Assert):
            continue
        expr = node.test
        if isinstance(expr, ast.Constant) and bool(expr.value):
            raise ValueError(f"定数の検査: {node.lineno}")
        if (
            isinstance(expr, ast.Compare)
            and len(expr.ops) == 1
            and isinstance(expr.ops[0], (ast.Eq, ast.Is))
            and not any(isinstance(n, ast.Call) for n in ast.walk(expr))
            and ast.dump(expr.left) == ast.dump(expr.comparators[0])
        ):
            raise ValueError(f"自己比較: {node.lineno}")


def coverage_report(path="build/coverage.json"):
    limits = tomllib.loads(Path("pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    files = json.loads(Path(path).read_text())["files"]
    is_unit = Path(path).name == "unit-coverage.json"
    if is_unit:
        modules = tomllib.loads(Path("pyproject.toml").read_text())["tool"]["fumitsugi"]["unit"]["modules"]
        expected = {name.replace(".", "/") + ".py" for name in modules}
    else:
        expected = {
            p.as_posix()
            for p in Path("packages").rglob("*.py")
            if not any(
                part.startswith(".") or part in {"node_modules", "vendor", "dist", "cdk.out"} for part in p.parts
            )
        }
    inventory(files, expected)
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
    if not is_unit:
        rows.extend(["", "## 追加計測（単体判定の対象外）", ""])
        for prefix, reason in [
            ("frontend/", "PyScriptの実画面はブラウザーで検証"),
            ("model/encoder/", "ネイティブ依存は専用ビルドで検証"),
            ("infra/", "CDKの合成で検証"),
            ("tools/", "別プロセスで動く検証器を含む"),
        ]:
            counts = [
                d["summary"] for k, d in files.items() if k.replace(chr(92), "/").startswith("packages/" + prefix)
            ]
            for key, total in (("covered_lines", "num_statements"), ("covered_branches", "num_branches")):
                rows.append(
                    f"- {prefix} {key} {sum(c[key] for c in counts)} / {sum(c[total] for c in counts)} （{reason}）"
                )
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
