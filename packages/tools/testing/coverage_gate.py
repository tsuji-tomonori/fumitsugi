import ast
import hashlib
import json
import operator
import subprocess
import sys
import tomllib
from pathlib import Path

METRICS = {
    "line": ("covered_lines", "num_statements"),
    "branch": ("covered_branches", "num_branches"),
}
REQUIRED_PACKAGES = {
    **{name: f"packages/{name}/src/" for name in ("backend", "database", "agent", "model")},
    "infra": "packages/infra/",
}
UNIT_PACKAGES = {**REQUIRED_PACKAGES, "frontend": "packages/frontend/src/web_app/", "tools": "packages/tools/"}


def measurements(files, *, is_unit=False):
    results = {}
    for package, prefix in (UNIT_PACKAGES if is_unit else REQUIRED_PACKAGES).items():
        entries = [
            data["summary"] for path, data in files.items() if path.replace(chr(92), "/").startswith(prefix)
        ]
        if not entries:
            raise ValueError(f"{package}: 測定値がありません。")
        results[package] = {
            name: (sum(row[covered] for row in entries), sum(row[total] for row in entries))
            for name, (covered, total) in METRICS.items()
        }
    return results


def inventory(files, expected, *, exact=False):
    observed = {key.replace(chr(92), "/") for key in files}
    missing = expected - observed
    if missing:
        raise ValueError(f"網羅率ファイル欠落: {sorted(missing)}")
    if exact and (extra := observed - expected):
        raise ValueError(f"網羅率の対象外ファイル: {sorted(extra)}")
    if exact and len(observed) != len(files):
        raise ValueError("網羅率のファイル名が重複しています。")
    for path, data in files.items():
        row = data.get("summary", {})
        for covered, total in METRICS.values():
            count, denominator = row.get(covered), row.get(total)
            if type(count) is not int or type(denominator) is not int or not 0 <= count <= denominator:
                raise ValueError(f"不正な計測値: {path} {covered}")


def coverage_points(data, key, path):
    """Coverage.pyの行番号または分岐の対を、重複なく読み取る。"""
    rows = data.get(key)
    points = set()
    if isinstance(rows, list):
        for row in rows:
            if key.endswith("_branches"):
                if not isinstance(row, list) or len(row) != 2 or any(type(line) is not int for line in row):
                    break
                point = tuple(row)
            elif type(row) is int and row > 0:
                point = row
            else:
                break
            if point in points:
                break
            points.add(point)
        else:
            return points
    raise ValueError(f"計測明細の欠落または重複: {path} {key}")


def verify_file_details(path, data):
    """集計値だけで合格せず、実行済み・未実行・除外の明細から件数を確かめる。"""
    summary = data["summary"]
    excluded = coverage_points(data, "excluded_lines", path)
    for metric, (covered, total) in METRICS.items():
        suffix = "lines" if metric == "line" else "branches"
        ran = coverage_points(data, "executed_" + suffix, path)
        missing = coverage_points(data, "missing_" + suffix, path)
        if metric == "line":
            if excluded & missing:
                raise ValueError(f"除外行が未実行明細と重複: {path} missing_lines")
            ran -= excluded
        if ran & missing or len(ran) != summary[covered] or len(ran | missing) != summary[total]:
            raise ValueError(f"計測明細と件数が不一致: {path} {covered} / {total}")


def floor_violations(name, counts, limits):
    """分母の欠落および丸めない行・分岐の下限未達をすべて列挙する。"""
    problems = []
    for metric, (covered, total) in counts.items():
        if not total:
            problems.append(f"{name} {metric}: 測定の分母がありません。")
        elif covered * 100 < limits[metric] * total:
            problems.append(f"{name} {metric}: {covered}/{total} が {limits[metric]}％を下回っています。")
    return problems


def require_floors(name, counts, limits):
    """計測値が存在し、丸めずに行と分岐の下限を満たすことを確認する。"""
    problems = floor_violations(name, counts, limits)
    if problems:
        raise ValueError("\n".join(problems))


def branchless_receipt(path, data, reason):
    """同版の実ソースを独立解析し、分岐なしの登録に0/0の明細が一致することを証明する。"""
    from coverage.parser import PythonParser

    if not isinstance(reason, str) or not reason.strip():
        raise ValueError(f"分岐なし登録の理由がありません: {path}")
    try:
        raw = Path(path).read_bytes()
        source = raw.decode("utf-8")
        tree = ast.parse(source, filename=path)
    except (OSError, UnicodeError, SyntaxError) as exc:
        raise ValueError(f"分岐なしの正本を解析できません: {path}") from exc
    conditional = (
        ast.If,
        ast.IfExp,
        ast.For,
        ast.AsyncFor,
        ast.While,
        ast.Match,
        ast.Try,
        ast.TryStar,
        ast.BoolOp,
        ast.Assert,
    )
    if any(
        isinstance(node, conditional) or isinstance(node, ast.comprehension) and (node.ifs or node.is_async)
        for node in ast.walk(tree)
    ):
        raise ValueError(f"分岐なし登録に条件・制御分岐があります: {path}")
    parser = PythonParser(text=source, filename=path)
    parser.parse_source()
    if parser.excluded or any(count > 1 for count in parser.exit_counts().values()):
        raise ValueError(f"分岐なし登録の静的分岐または除外が存在します: {path}")
    verify_file_details(path, data)
    summary = data["summary"]
    statements = coverage_points(data, "executed_lines", path) | coverage_points(data, "missing_lines", path)
    if (
        not parser.statements
        or statements != parser.statements
        or data["excluded_lines"]
        or summary["covered_branches"] != 0
        or summary["num_branches"] != 0
    ):
        raise ValueError(f"分岐なし登録と実行明細が不一致です: {path}")
    return {
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "reason": reason,
        "line": [summary["covered_lines"], summary["num_statements"]],
        "branch": [0, 0],
    }


def verify_measurements(report, limits, expected, *, independent=(), branchless=None, is_unit=False):
    branchless = {} if branchless is None else branchless
    if branchless and (not is_unit or not set(branchless) <= set(independent)):
        raise ValueError("分岐なしは独立単体の明示登録に限定します。")
    if report.get("meta", {}).get("branch_coverage") is not True:
        raise ValueError("行と分岐の測定結果が必要です。")
    files = report["files"]
    inventory(files, expected, exact=True)
    for path, data in files.items():
        normalized = path.replace(chr(92), "/")
        if is_unit and not normalized.startswith(tuple(UNIT_PACKAGES.values())):
            raise ValueError(f"単体パッケージの計測範囲外: {path}")
        unit_scope(normalized, ())
        verify_file_details(path, data)
    results = measurements(files, is_unit=is_unit)
    problems = []
    for package, counts in results.items():
        problems.extend(floor_violations(package, counts, limits))
    by_path = {path.replace(chr(92), "/"): data for path, data in files.items()}
    for path in sorted(independent):
        data = by_path.get(path)
        if data is None:
            raise ValueError(f"独立単体計測の対象がありません: {path}")
        row = data["summary"]
        if path in branchless:
            branchless_receipt(path, data, branchless[path])
            problems.extend(
                floor_violations(path, {"line": (row["covered_lines"], row["num_statements"])}, limits)
            )
        else:
            problems.extend(
                floor_violations(
                    path, {metric: (row[ran], row[total]) for metric, (ran, total) in METRICS.items()}, limits
                )
            )
    if problems:
        raise ValueError("\n".join(problems))
    return results


LITERAL_COMPARISONS = {
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne,
    ast.Lt: operator.lt,
    ast.LtE: operator.le,
    ast.Gt: operator.gt,
    ast.GtE: operator.ge,
}


def literal_comparison(expr):
    """実行しなくても比較できるリテラルだけを判定する。"""
    terms = (expr.left, *expr.comparators)
    if not all(isinstance(term, ast.Constant) for term in terms):
        return None
    for op, left, right in zip(expr.ops, terms[:-1], terms[1:], strict=True):
        compare = LITERAL_COMPARISONS.get(type(op))
        if compare is None:
            return None
        try:
            if not compare(left.value, right.value):
                return False
        except TypeError:
            return None
    return True


def static_truth(expr):
    """評価が必要な式に達する前に確定する場合だけ、真偽を返す。"""
    if isinstance(expr, ast.Constant):
        return bool(expr.value)
    if isinstance(expr, (ast.List, ast.Tuple, ast.Set, ast.Dict)):
        try:
            return bool(ast.literal_eval(expr))
        except ValueError, TypeError:
            return None
    if isinstance(expr, ast.Compare):
        return literal_comparison(expr)
    if isinstance(expr, ast.UnaryOp) and isinstance(expr.op, ast.Not):
        value = static_truth(expr.operand)
        return None if value is None else not value
    if isinstance(expr, ast.BoolOp):
        stop = isinstance(expr.op, ast.Or)
        unknown = False
        for operand in expr.values:
            value = static_truth(operand)
            if value is stop:
                return value
            if value is None:
                # 変数だけの検査を後段のTrue/Falseで無効にする式と、実呼出しの例外検査を区別する。
                if not all(
                    isinstance(
                        part,
                        (
                            ast.Name,
                            ast.Load,
                            ast.Constant,
                            ast.BoolOp,
                            ast.boolop,
                            ast.UnaryOp,
                            ast.Not,
                            ast.Compare,
                            ast.cmpop,
                            ast.List,
                            ast.Tuple,
                            ast.Set,
                            ast.Dict,
                        ),
                    )
                    for part in ast.walk(operand)
                ):
                    return None
                unknown = True
        return None if unknown else not stop
    return None


def exits_block(stmt):
    """条件分岐の全経路で制御が移る場合だけ、後続へ進まないと判定する。"""
    if isinstance(stmt, (ast.Return, ast.Raise, ast.Break, ast.Continue)):
        return True
    if not isinstance(stmt, ast.If):
        return False
    known = static_truth(stmt.test)
    if known is not None:
        return any(exits_block(part) for part in (stmt.body if known else stmt.orelse))
    return any(exits_block(part) for part in stmt.body) and any(exits_block(part) for part in stmt.orelse)


def check_reachable_assertions(tree):
    """真偽が確定する分岐と無条件の制御移動の後にある検査式を拒む。"""
    for node in ast.walk(tree):
        condition = static_truth(node.test) if isinstance(node, (ast.If, ast.While)) else None
        for field, statements in ast.iter_fields(node):
            if not isinstance(statements, list) or not all(isinstance(stmt, ast.stmt) for stmt in statements):
                continue
            unreachable = field == "body" and condition is False or field == "orelse" and condition is True
            for stmt in statements:
                if unreachable:
                    missed = next((part for part in ast.walk(stmt) if isinstance(part, ast.Assert)), None)
                    if missed is not None:
                        raise ValueError(f"到達しない検査式: {missed.lineno}")
                elif exits_block(stmt):
                    unreachable = True


def check_assertions(source):
    tree = ast.parse(source)
    check_reachable_assertions(tree)
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assert):
            continue
        expr = node.test
        if static_truth(expr) is True:
            raise ValueError(f"定数の検査: {node.lineno}")
        if (
            isinstance(expr, ast.Compare)
            and all(isinstance(op, (ast.Eq, ast.Is)) for op in expr.ops)
            and not any(isinstance(n, ast.Call) for n in ast.walk(expr))
            and all(ast.dump(expr.left) == ast.dump(term) for term in expr.comparators)
        ):
            raise ValueError(f"自己比較: {node.lineno}")


def source_files(root):
    return {
        path.as_posix()
        for path in root.rglob("*.py")
        if not any(
            part.startswith(".") or part in {"node_modules", "vendor", "dist", "cdk.out"} for part in path.parts
        )
    }


def source_directory(module):
    return Path(module.removesuffix(".*").replace(".", "/"))


def unit_modules():
    """単体測定の対象を設定から読む。"""
    return tomllib.loads(Path("pyproject.toml").read_text())["tool"]["fumitsugi"]["unit"]["modules"]


def independent_unit_files():
    """ファイル単位で指定した単体対象は、同じパッケージ内でも個別に判定する。"""
    return {name.replace(".", "/") + ".py" for name in unit_modules() if not name.endswith(".*")}


def branchless_unit_files():
    """根拠を持つ個別の正本だけ分岐なしとして登録し、パッケージ全体の分母ゼロは許さない。"""
    settings = tomllib.loads(Path("pyproject.toml").read_text())["tool"]["fumitsugi"]["unit"]
    values = settings.get("branchless", {})
    if not isinstance(values, dict) or any(
        not isinstance(reason, str) or not reason.strip() for reason in values.values()
    ):
        raise ValueError("分岐なし登録の理由がありません。")
    paths = {name.replace(".", "/") + ".py": reason for name, reason in values.items()}
    if not paths.keys() <= independent_unit_files():
        raise ValueError("分岐なしは独立単体の明示登録に限定します。")
    return paths


def branchless_receipts(report, registered):
    files = {path.replace(chr(92), "/"): data for path, data in report["files"].items()}
    return {path: branchless_receipt(path, files[path], reason) for path, reason in sorted(registered.items())}


def coverage_inventory(is_unit):
    if not is_unit:
        return source_files(Path("packages"))
    expected = set()
    for name in unit_modules():
        if name.endswith(".*"):
            expected.update(source_files(source_directory(name)))
        else:
            expected.add(name.replace(".", "/") + ".py")
    return expected


def unit_scope(path, selected):
    """単体と別の実行環境を区別し、未登録を専用計測済みと誤認させない。"""
    from packages.tools.build_frontend import SHARED_MODELS

    if Path(path) in SHARED_MODELS:
        return (
            "単体下限の対象・表計算の専用配布計測"
            if path in selected
            else "表計算の専用配布計測・CPython単体未登録"
        )
    if path.startswith("packages/frontend/src/web_app/"):
        return (
            "単体下限の対象・ブラウザー配布版の専用計測"
            if path in selected
            else "ブラウザー配布版の専用計測・CPython単体未登録"
        )
    if path in selected:
        return "単体下限の対象"
    if path.startswith("packages/model/encoder/"):
        return "専用ロックでビルドするエンコーダーの単体計測"
    if path == "packages/tools/build_frontend.py":
        return "画面配布・オフライン再生成CLIの専用計測"
    if path == "packages/tools/build_lambda.py":
        return "Lambda・DSQL Layerビルドの専用単体・実ビルド計測"
    if path == "packages/tools/ci/provenance.py":
        return "配布・公開証跡の専用計測（別プロセス含む）"
    if path in {"packages/tools/ci/check_text.py", "packages/tools/testing/version_compatibility.py"}:
        return "Git検査・版互換CLIの専用計測（子プロセス含む）"
    if path.startswith(tuple(REQUIRED_PACKAGES.values())):
        return "製品パッケージの全体下限の対象・独立単体未登録"
    if path.startswith("packages/tools/"):
        return "検査・生成処理の全体観測のみ・独立単体未登録"
    raise ValueError(f"単体・専用計測の未分類ソース: {path}")


# These entries describe required producers, not claims that a run passed.
DEDICATED_COVERAGE = {
    "packages/model/encoder/handler.py": (
        "distribution",
        "build/evidence/encoder-unit-coverage.json",
        "固定encoderロック・モデル資材と各処理を単体で照合",
    ),
    "packages/tools/build_frontend.py": (
        "distribution",
        "build/evidence/frontend-build-coverage.json",
        "実CLIの再生成・拒否を子プロセスで測定",
    ),
    "packages/tools/build_lambda.py": (
        "distribution",
        "build/evidence/lambda-build-coverage.json",
        "独立単体と実Layer再生成を別測定",
    ),
    "packages/tools/ci/provenance.py": (
        "architecture",
        "build/provenance-coverage.json",
        "別プロセスを含む証跡の実ソース明細",
    ),
    "packages/tools/ci/check_text.py": (
        "replay",
        "build/tools-cli-coverage.json",
        "実Git CLIの正常・拒否位置を測定",
    ),
    "packages/tools/testing/version_compatibility.py": (
        "replay",
        "build/tools-cli-coverage.json",
        "旧新版CLIの各局面を別プロセスで測定",
    ),
}


def scope_inventory(files):
    """全正本を互いに重ならない分類へ割り付け、専用証跡の入口と検証元ハッシュを明示する。"""
    from packages.tools.build_frontend import SHARED_MODELS, SOURCE
    from packages.tools.testing.frontend_pyodide_unit import PURE

    expected = coverage_inventory(False)
    inventory(files, expected, exact=True)
    selected, independent = coverage_inventory(True), independent_unit_files()
    distribution = {path.as_posix() for path in SHARED_MODELS}
    distribution.update(path for path in expected if Path(path).is_relative_to(SOURCE))
    pure = {path for path in distribution if Path(path).name in PURE}
    rows = {}
    counts = dict(independent=0, package_unit=0, dedicated=0, unregistered=0)
    for path in sorted(expected):
        evidence = []
        if path in selected:
            classification = "independent" if path in independent else "package_unit"
            evidence.append(
                (
                    "acceptance",
                    "build/unit-coverage.json",
                    "独立ファイル下限" if path in independent else "CDK単体パッケージ下限",
                )
            )
        elif path in DEDICATED_COVERAGE or path in distribution:
            classification = "dedicated"
        else:
            classification = "unregistered"
        if path in DEDICATED_COVERAGE:
            evidence.append(DEDICATED_COVERAGE[path])
        if path in distribution:
            evidence.append(
                (
                    "native-coverage",
                    "build/evidence/native-spreadsheet-coverage.json",
                    "実配布UIの位置別観測。独立単体と合算しない",
                )
            )
        if path in pure:
            evidence.append(
                (
                    "native-pyodide-unit",
                    "build/evidence/native-pyodide-unit.json",
                    "固定Wasmの純処理独立計測。実ブラウザーと合算しない",
                )
            )
        if path.startswith("packages/infra/"):
            evidence.append(
                (
                    "architecture",
                    "build/synthetic-lifecycle-template.json",
                    "CDK合成構成・用途の実証跡。単体計測の代用ではない",
                )
            )
        rows[path] = {
            "classification": classification,
            "source_sha256": hashlib.sha256(Path(path).read_bytes()).hexdigest(),
            "evidence": [
                dict(producer=job, artifact=artifact, reason=reason) for job, artifact, reason in evidence
            ],
        }
        counts[classification] += 1
    return {"counts": counts, "files": rows, "scope": "測定対象の分類。個別証跡を未照合のため合格を意味しない。"}


def scope_rows(files):
    """全体報告に含まれた正本を、単体設定および専用計測と行単位で照合する。"""
    selected = coverage_inventory(True)
    classified = scope_inventory(files)
    return [
        "",
        "## 単体と専用計測の対象照合",
        "",
        "全体報告の正本ごとに、単体の判定対象・専用計測・未登録を明示します。",
        "専用計測の結果は別の同版証跡で判定します。未登録を合格と扱いません。",
        "",
        "| ファイル | 計測の区分 |",
        "| --- | --- |",
        *(
            f"| `{path}` | {unit_scope(path, selected)} |"
            for path in sorted(key.replace(chr(92), "/") for key in files)
        ),
        "",
        "### 独立単体・専用計測・未登録の母集団",
        "",
        classified["scope"],
        *[f"- {name}: {number}ファイル" for name, number in classified["counts"].items()],
        "",
        "| 正本 | 区分 | SHA256 | 必要な証跡（producer / artifact / 判定範囲） |",
        "| --- | --- | --- | --- |",
        *[
            f"| `{path}` | {row['classification']} | `{row['source_sha256']}` | "
            + (
                "<br>".join(
                    f"`{entry['producer']}` / `{entry['artifact']}` / {entry['reason']}"
                    for entry in row["evidence"]
                )
                or "未登録・全体観測では完了しない"
            )
            + " |"
            for path, row in classified["files"].items()
        ],
    ]


def coverage_report(path="build/coverage.json"):
    limits = tomllib.loads(Path("pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    report = json.loads(Path(path).read_text())
    files = report["files"]
    is_unit = Path(path).name == "unit-coverage.json"
    independent = independent_unit_files() if is_unit else ()
    branchless = branchless_unit_files() if is_unit else {}
    results = verify_measurements(
        report,
        limits,
        coverage_inventory(is_unit),
        independent=independent,
        branchless=branchless,
        is_unit=is_unit,
    )
    rows = [
        "# パッケージ別カバレッジ",
        "",
        "| パッケージ | 指標 | 通過数 / 総数 | 実測 | 合格条件 |",
        "| --- | --- | ---: | ---: | ---: |",
    ]
    for package, counts in results.items():
        for metric, (covered, total) in counts.items():
            percent = 100 * covered / total
            label = {"line": "C0（行）", "branch": "C1（分岐）"}[metric]
            rows.append(f"| {package} | {label} | {covered} / {total} | {percent:.2f}％ | {limits[metric]}％ |")
    if not is_unit:
        rows.extend(["", "## CPython全体の追加観測（全体下限の対象外）", ""])
        for prefix, reason in [
            ("frontend/", "PyScriptの実画面はブラウザーで検証し、一部の純Pythonは単体下限を別に判定"),
            ("tools/", "別プロセスで動く検証器を含み、選択した単体・専用領域の下限を別に判定"),
        ]:
            counts = [
                d["summary"] for k, d in files.items() if k.replace(chr(92), "/").startswith("packages/" + prefix)
            ]
            for key, total in METRICS.values():
                denominator = sum(c[total] for c in counts)
                value = f"{sum(c[key] for c in counts)} / {denominator}" if denominator else "未計測"
                rows.append(f"- {prefix} {key} {value} （{reason}）")
    rows.extend(
        [
            "",
            "## ファイル別の観測値",
            "",
            "Pythonのテスト実行で観測した値。ブラウザー実測を含まない。別プロセスの専用計測とは区別する。",
            *(
                [f"「独立」は単体でC0 {limits['line']}％、C1 {limits['branch']}％を満たした対象。"]
                if independent
                else []
            ),
            "",
            "| ファイル | C0（行） | C1（分岐） |",
            "| --- | ---: | ---: |",
        ]
    )
    for key, data in sorted(files.items()):
        path = key.replace(chr(92), "/")
        measured = data["summary"]
        columns = []
        for metric, (covered, total) in METRICS.items():
            if measured[total]:
                columns.append(f"{measured[covered]} / {measured[total]}")
            else:
                columns.append("実行対象行なし" if metric == "line" else "分岐なし")
        badge = "（独立）" if path in independent else ""
        if path in branchless:
            badge = "（独立・分岐なし）"
        rows.append(f"| `{path}`{badge} | {columns[0]} | {columns[1]} |")
    if branchless:
        rows += [
            "",
            "## 独立単体・分岐なしの検証",
            "",
            "C0下限は必須です。C1は分岐がない実ソースと0/0の明細が一致したものだけ該当なしです。",
        ]
        for path, proof in branchless_receipts(report, branchless).items():
            rows.append(f"- `{path}`: {proof['reason']}（正本SHA256 `{proof['source_sha256']}`）")
    if not is_unit:
        rows.extend(scope_rows(files))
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
                *[f"--cov={source_directory(m) if m.endswith('.*') else m}" for m in scope["modules"]],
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
