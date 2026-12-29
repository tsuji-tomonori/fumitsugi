import ast
import hashlib
import json
import operator
import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

from packages.tools.ci.suite_layout import in_tests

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
    selected = set() if is_unit else coverage_inventory(True)
    normalized = {path.replace(chr(92), "/"): data["summary"] for path, data in files.items()}
    for package, prefix in UNIT_PACKAGES.items():
        entries = [
            row
            for path, row in normalized.items()
            if path.startswith(prefix) and (is_unit or package != "frontend" or path in selected)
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
    points: set[int | tuple[int, int]] = set()
    point: int | tuple[int, int]
    if isinstance(rows, list):
        for row in rows:
            if key.endswith("_branches"):
                if not isinstance(row, list) or len(row) != 2 or any(type(line) is not int for line in row):
                    break
                point = (row[0], row[1])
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
NUMERIC_OPERATIONS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
}


def literal_value(expr):
    """繰り返しや巨大なべき乗を避け、数値リテラルの四則演算と剰余だけを計算する。"""
    if isinstance(expr, ast.BinOp) and (op := NUMERIC_OPERATIONS.get(type(expr.op))):
        left, right = literal_value(expr.left), literal_value(expr.right)
        if type(left) not in (int, float, complex) or type(right) not in (int, float, complex):
            raise ValueError("数値以外の演算は静的に判定できません。")
        return op(left, right)
    return ast.literal_eval(expr)


def literal_comparison(expr):
    """実行しなくても比較できるリテラルだけを判定する。"""
    try:
        terms = [literal_value(term) for term in (expr.left, *expr.comparators)]
    except ValueError, TypeError, ArithmeticError:
        return None
    for op, left, right in zip(expr.ops, terms[:-1], terms[1:], strict=True):
        try:
            if isinstance(op, (ast.In, ast.NotIn)):
                matches = (left in right) != isinstance(op, ast.NotIn)
            elif (
                isinstance(op, (ast.Is, ast.IsNot))
                and type(left) in (type(None), bool)
                and type(right) in (type(None), bool)
            ):
                matches = (left is right) != isinstance(op, ast.IsNot)
            elif compare := LITERAL_COMPARISONS.get(type(op)):
                matches = compare(left, right)
            else:
                return None
            if not matches:
                return False
        except TypeError:
            return None
    return True


def simple_operand(expr):
    forms = (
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
    )
    return all(isinstance(part, forms) for part in ast.walk(expr))


def static_truth(expr):
    """評価が必要な式に達する前に確定する場合だけ、真偽を返す。"""
    if isinstance(expr, ast.Constant):
        return bool(expr.value)
    if isinstance(expr, ast.IfExp):
        selected = static_truth(expr.test)
        return None if selected is None else static_truth(expr.body if selected else expr.orelse)
    if isinstance(expr, ast.JoinedStr):
        values = [n.value for n in expr.values if isinstance(n, ast.Constant)]
        return any(values) if len(values) == len(expr.values) else None
    if isinstance(expr, (ast.Tuple, ast.List)) and simple_operand(expr):
        return bool(expr.elts)
    if isinstance(expr, (ast.List, ast.Tuple, ast.Set, ast.Dict, ast.BinOp)) or (
        isinstance(expr, ast.UnaryOp) and isinstance(expr.op, (ast.UAdd, ast.USub))
    ):
        try:
            return bool(literal_value(expr))
        except ValueError, TypeError, ArithmeticError:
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
                if not simple_operand(operand):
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
        if isinstance(node, ast.For) and (
            isinstance(node.iter, (ast.List, ast.Tuple, ast.Dict))
            or isinstance(node.iter, ast.Constant)
            and isinstance(node.iter.value, (str, bytes))
        ):
            if static_truth(node.iter) is False:
                condition = False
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


def self_comparison(expr, *, negated=False):
    if isinstance(expr, ast.UnaryOp) and isinstance(expr.op, ast.Not):
        return self_comparison(expr.operand, negated=not negated)
    if isinstance(expr, ast.IfExp):
        selected = static_truth(expr.test)
        return selected is not None and self_comparison(expr.body if selected else expr.orelse, negated=negated)
    if isinstance(expr, ast.BoolOp):
        neutral = isinstance(expr.op, ast.And)
        checks = [term for term in expr.values if static_truth(term) is not neutral]
        return bool(checks) and all(self_comparison(term, negated=negated) for term in checks)
    operators = (ast.NotEq, ast.IsNot) if negated else (ast.Eq, ast.Is)
    return (
        isinstance(expr, ast.Compare)
        and all(isinstance(op, operators) for op in expr.ops)
        and not any(isinstance(n, ast.Call) for n in ast.walk(expr))
        and all(ast.dump(expr.left) == ast.dump(term) for term in expr.comparators)
    )


def check_assertions(source):
    tree = ast.parse(source)
    check_reachable_assertions(tree)
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assert):
            continue
        expr = node.test
        if static_truth(expr) is True:
            raise ValueError(f"定数の検査: {node.lineno}")
        if self_comparison(expr):
            raise ValueError(f"自己比較: {node.lineno}")


def source_files(root):
    return {
        path.as_posix()
        for path in root.rglob("*.py")
        if not in_tests(path.as_posix())
        and not any(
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
    if path in DEDICATED_COVERAGE:
        _, artifact, reason = DEDICATED_COVERAGE[path]
        return f"専用計測・{reason}（{artifact}）"
    if path.startswith(tuple(REQUIRED_PACKAGES.values())):
        return "製品パッケージの全体下限の対象・独立単体未登録"
    if path.startswith("packages/tools/"):
        return "検査・生成処理の全体下限の対象・独立単体未登録"
    raise ValueError(f"単体・専用計測の未分類ソース: {path}")


ENCODER_TOOLS = tuple(
    f"packages/tools/testing/{name}.py" for name in ("encoder_probe", "encoder_journey", "encoder_unit")
)
ENCODER_TOOLS_RUNNER = "tests/encoder_tools_runner.py"
ENCODER_TOOLS_REPORT = Path("build/evidence/encoder-tools-coverage.json")


def verify_encoder_tools(checkout, evidence_dir, report, source):
    """実encoder・単体の原本と独立した検査器位置を、同一checkoutで照合する。"""

    def digest(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    paths = [
        *(checkout / name for name in (*ENCODER_TOOLS, ENCODER_TOOLS_RUNNER)),
        *(evidence_dir / name for name in ("encoder.json", "encoder-unit-coverage.json")),
    ]
    if any(not path.is_file() or path.is_symlink() for path in paths):
        raise ValueError("encoder検査器の配布正本または実測記録が不足しています。")
    hashes = {name: digest(checkout / name) for name in ENCODER_TOOLS}
    receipts = {name: digest(evidence_dir / name) for name in ("encoder.json", "encoder-unit-coverage.json")}
    if (
        set(report) != {"source", "source_hashes", "runner_sha256", "existing_receipts", "coverage"}
        or report.get("source") != source
        or report.get("source_hashes") != hashes
        or report.get("runner_sha256") != digest(checkout / ENCODER_TOOLS_RUNNER)
        or report.get("existing_receipts") != receipts
    ):
        raise ValueError("encoder検査器の配布元・実行・既存実測記録が一致しません。")
    return dedicated_tool_positions(checkout, report.get("coverage", {}), ENCODER_TOOLS, "encoder検査器")


def dedicated_tool_positions(checkout, measured, names, label):
    from coverage.parser import PythonParser

    if measured.get("meta", {}).get("branch_coverage") is not True:
        raise ValueError(f"{label}の分岐測定がありません。")
    files = measured.get("files", {})
    inventory(files, set(names), exact=True)
    limits = tomllib.loads((checkout / "pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    result = {}
    for name, row in files.items():
        verify_file_details(name, row)
        parser = PythonParser(text=(checkout / name).read_text(), filename=name)
        parser.parse_source()
        branch_starts = {line for line, count in parser.exit_counts().items() if count > 1}
        expected_arcs = {arc for arc in parser.arcs() if arc[0] in branch_starts}
        lines = (
            coverage_points(row, "executed_lines", name) - coverage_points(row, "excluded_lines", name)
        ) | coverage_points(row, "missing_lines", name)
        arcs = coverage_points(row, "executed_branches", name) | coverage_points(row, "missing_branches", name)
        if lines != parser.statements or arcs != expected_arcs or parser.excluded != set(row["excluded_lines"]):
            raise ValueError(f"{label}の実ソース分母が不一致です: {name}")
        counts = {
            metric: (row["summary"][covered], row["summary"][total])
            for metric, (covered, total) in METRICS.items()
        }
        require_floors(name, counts, limits)
        result[name] = counts
    return result


COMPATIBILITY_TOOLS = (
    "packages/tools/testing/native_spreadsheet_compatibility.py",
    "packages/tools/testing/approval_graph_compatibility.py",
)
COMPATIBILITY_TOOLS_RUNNER = "tests/compatibility_tools_runner.py"
COMPATIBILITY_TOOLS_REPORT = Path("build/compatibility-tools-coverage.json")
COMPATIBILITY_RECEIPTS = ("native-spreadsheet-compatibility.json", "approval-graph-compatibility.json")


def floor_configs(checkout, sha, *, current=False):
    """床の変更は作業ツリーや証跡の自己申告ではなく、指定Git版の設定原本で判定する。"""
    from packages.infra.approval_graph_floor import FEATURES

    paths = {feature: "deploy/" + feature.replace("_", "-") + ".json" for feature in FEATURES}
    if not isinstance(sha, str) or not re.fullmatch(r"[a-f0-9]{40}", sha):
        raise ValueError("共同床の設定元SHAが不正です。")
    try:
        raw = subprocess.check_output(["git", "ls-tree", "-r", "-z", sha, "--", *paths.values()], cwd=checkout)
        entries = {
            name.decode(): meta.split()
            for entry in raw.split(b"\0")
            if entry
            for meta, name in (entry.split(b"\t", 1),)
        }
        config = {}
        for feature, filename in paths.items():
            if filename not in entries and not current:
                # 導入前のGit版に設定自体がない場合だけ、未登録・OFFとして扱う。
                config[feature] = {"enabled": False, "floor": None, "activation_run": None}
                continue
            entry = entries.get(filename)
            if entry is None or entry[:2] not in ([b"100644", b"blob"], [b"100755", b"blob"]):
                raise ValueError("共同床の設定原本が不足または不正です。")
            body = subprocess.check_output(["git", "show", sha + ":" + filename], cwd=checkout)
            path = checkout / filename
            if current and (path.is_symlink() or not path.is_file() or path.read_bytes() != body):
                raise ValueError("共同床の設定原本と検査対象SHAが一致しません。")
            config[feature] = json.loads(body)
        return config
    except (subprocess.CalledProcessError, OSError) as exc:
        raise ValueError("共同床の設定元Git版を取得できません。") from exc


def require_floor_transition(checkout, source, base, reader, matched):
    """初登録または機能をONにする時だけ、実前版との別Git完全互換証跡を必須にする。"""
    from packages.infra.approval_graph_floor import FEATURES, coordinated_configuration

    sha = source["sha"]
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=checkout, text=True).strip()
    if head != sha:
        raise ValueError("共同床の検査対象SHAが一致しません。")
    # 登録判定より前に実baseを照合する。偽のbase=HEADで設定遷移を隠せない。
    if event_file := os.getenv("GITHUB_EVENT_PATH"):
        event = json.loads(Path(event_file).read_text())
        if source.get("event") == "pull_request":
            pull = event.get("pull_request", {})
            actual = pull.get("base", {}).get("sha"), pull.get("head", {}).get("sha")
        elif source.get("event") == "push":
            actual = event.get("before"), event.get("after")
        elif source.get("event") == "schedule":
            actual = (
                subprocess.check_output(["git", "rev-parse", "HEAD^1"], cwd=checkout, text=True).strip(),
                head,
            )
        else:
            raise ValueError("共同床の実イベント種別が未登録です。")
        if actual != (base, sha):
            raise ValueError("共同床の実イベントの前版・候補SHAが一致しません。")
    elif os.getenv("GITHUB_ACTIONS") == "true":
        raise ValueError("共同床の実イベントが不足しています。")
    previous = floor_configs(checkout, base)
    current = floor_configs(checkout, sha, current=True)
    previous_floor = coordinated_configuration(previous, {})
    floor = coordinated_configuration(current, {})
    initial = previous_floor is None and floor is not None
    activation = any(current[feature]["enabled"] and not previous[feature]["enabled"] for feature in FEATURES)
    if not initial and not activation:
        return
    if (
        not matched
        or base == sha
        or (
            subprocess.run(["git", "merge-base", "--is-ancestor", base, sha], cwd=checkout, check=False).returncode
        )
    ):
        raise ValueError("共同床の登録・有効化には実前版との同一読取り契約・別Git互換検査が必要です。")
    from packages.tools.testing.native_spreadsheet_compatibility import archived_reader_contract

    if floor["reader_contract"] != reader or archived_reader_contract(checkout, sha) != reader:
        raise ValueError("共同床の登録・有効化に使う読取り契約と候補Git原本が一致しません。")
    if initial and (activation or floor["source_sha"] != base):
        raise ValueError("共同床を有効化せず、実前版を床として先に登録してください。")
    if activation and previous_floor != floor:
        raise ValueError("共同床の登録済み前版を確認してください。")


def verify_compatibility_tools(checkout, evidence_dir, report, source, attempt, base):
    """同じ旧版・OFF・新版で実行した互換性証跡の原本と、検査器の位置別下限を再照合する。"""
    from packages.infra.approval_graph_floor import NATIVE_READER_FORMAT, reader_contract
    from packages.tools.testing.native_spreadsheet_compatibility import (
        JOINT_STEPS,
        LEGACY,
        LEGACY_READER,
        archived_reader_contract,
    )

    def digest(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    paths = [
        *(checkout / name for name in (*COMPATIBILITY_TOOLS, COMPATIBILITY_TOOLS_RUNNER)),
        *(evidence_dir / name for name in COMPATIBILITY_RECEIPTS),
    ]
    if any(not path.is_file() or path.is_symlink() for path in paths):
        raise ValueError("互換検査器の正本または実行記録が不足しています。")
    if (
        set(report)
        != {"source", "attempt", "base", "source_hashes", "runner_sha256", "existing_receipts", "coverage"}
        or report["source"] != source
        or type(report["attempt"]) is not int
        or report["attempt"] != attempt
        or type(attempt) is not int
        or attempt < 1
        or report["base"] != base
        or report["source_hashes"] != {name: digest(checkout / name) for name in COMPATIBILITY_TOOLS}
        or report["runner_sha256"] != digest(checkout / COMPATIBILITY_TOOLS_RUNNER)
        or report["existing_receipts"] != {name: digest(evidence_dir / name) for name in COMPATIBILITY_RECEIPTS}
    ):
        raise ValueError("互換検査器の実行元・試行・旧版・実測原本が一致しません。")
    native, graph = [json.loads((evidence_dir / name).read_text()) for name in COMPATIBILITY_RECEIPTS]
    if (
        native.get("candidate") != source["sha"]
        or native.get("legacy") != LEGACY
        or native.get("legacy_reader") != LEGACY_READER
        or native.get("reader_contract") != reader_contract(checkout)
        or native.get("native_reader_format") != NATIVE_READER_FORMAT
        or native.get("production_activation") is not False
        or native.get("scope") != "synthetic-only"
        or native.get("legacy_reader_http_statuses") != [409, 409, 409]
        or native.get("cases") != ["legacy", "off", "on", "old-client", "pending", "rollback-off", "restore-on"]
        or type(native.get("verified_immutable_versions")) is not int
        or native["verified_immutable_versions"] < 3
    ):
        raise ValueError("表計算互換の旧版・OFF・原本保全の実測が一致しません。")
    # 互換床を同一とするのは過去Gitの実読取り資材と現正本が一致し、別SHAの実再生が完了した場合だけ。
    previous_contract = archived_reader_contract(checkout, base)
    current_contract = reader_contract(checkout)
    joint = native.get("joint")
    matched = base != source["sha"] and previous_contract == current_contract
    expected_joint = {
        "previous": base,
        "candidate": source["sha"],
        "replay_previous": base if matched else source["sha"],
        "replay_kind": "cross-source" if matched else "self-replay",
        "previous_reader_contract": previous_contract,
        "reader_contract": current_contract,
        "scope": "synthetic-only",
        "production_activation": False,
        "status": "verified"
        if matched
        else "same-source"
        if base == source["sha"]
        else "reader-contract-mismatch",
        "cases": list(JOINT_STEPS),
        "immutable_versions": 2,
        "audited_reads": 3,
        "rejected_operations": 7,
    }
    if (
        joint != expected_joint
        or joint["production_activation"] is not False
        or any(
            type(joint.get(key)) is not int
            for key in ("immutable_versions", "audited_reads", "rejected_operations")
            if key in expected_joint
        )
    ):
        raise ValueError("共同床の前後Git版・停止時の原本・監査索引の実測が一致しません。")
    require_floor_transition(checkout, source, base, current_contract, matched)
    required = {
        "feature": "OFF",
        "pending_routes": "preserved",
        "delete": "refused",
        "legacy_vote": "refused",
        "settings": "refused",
        "publication": "joined",
        "access": "joined",
        "storage": "verified",
    }
    old, floor = graph.get("old", {}), graph.get("floor", {})
    if (
        graph.get("current") != source["sha"]
        or graph.get("previous") != base
        or any(floor.get(key) != value for key, value in required.items())
        or old.get("rejected_operations_unchanged") is not True
        or type(old.get("legacy_vote")) is not int
        or old["legacy_vote"] < 400
        or type(old.get("graph_aware")) is not bool
        or old["graph_aware"]
        and (old.get("workspace") != 200 or old.get("delete_references", 0) < 1)
    ):
        raise ValueError("並列承認互換の旧版・OFF・拒否・合流実測が一致しません。")
    for row, status in ((old, old.get("workspace")), (floor, 200)):
        if type(row.get("audit_index")) is not bool or row.get("read_audit") != (
            (2 if row["audit_index"] else 1) if status == 200 else 0
        ):
            raise ValueError("互換検査の監査原本と索引の確定行が一致しません。")
    return dedicated_tool_positions(checkout, report["coverage"], COMPATIBILITY_TOOLS, "互換検査器")


SYNTHETIC_TOOL = "packages/tools/testing/synthetic_lifecycle.py"
SYNTHETIC_TOOL_RUNNER = "tests/synthetic_tools_runner.py"
SYNTHETIC_TOOL_REPORT = Path("build/synthetic-lifecycle-coverage.json")


def verify_synthetic_tools(checkout, evidence_dir, report, source, attempt):
    """同じ実行の合成構成と実Moto経路の証跡、検査器のロック・位置・下限を再照合する。"""
    from packages.tools.testing.synthetic_lifecycle import REPORT, TEMPLATE, verify

    sources = (SYNTHETIC_TOOL, SYNTHETIC_TOOL + ".lock", SYNTHETIC_TOOL_RUNNER)
    receipts = (REPORT, TEMPLATE)
    paths = [*(checkout / name for name in sources), *(evidence_dir / name for name in receipts)]
    if any(not path.is_file() or path.is_symlink() for path in paths):
        raise ValueError("合成検査器のソース・ロックまたは実測原本が不足しています。")
    if (
        set(report) != {"source", "attempt", "sources", "receipts", "coverage"}
        or report["source"] != source
        or type(report["attempt"]) is not int
        or report["attempt"] != attempt
        or type(attempt) is not int
        or attempt < 1
        or report["sources"]
        != {name: hashlib.sha256((checkout / name).read_bytes()).hexdigest() for name in sources}
        or report["receipts"]
        != {name: hashlib.sha256((evidence_dir / name).read_bytes()).hexdigest() for name in receipts}
    ):
        raise ValueError("合成検査器の版・試行・原本が一致しません。")
    verify(json.loads((evidence_dir / REPORT).read_text()), evidence_dir / TEMPLATE, source, attempt)
    return dedicated_tool_positions(checkout, report["coverage"], (SYNTHETIC_TOOL,), "合成検査器")


FAILURE_TOOL = "packages/tools/testing/failure_delivery.py"
FAILURE_TOOL_RUNNER = "tests/failure_tools_runner.py"
FAILURE_TOOL_REPORT = Path("build/failure-delivery-coverage.json")


def verify_failure_tools(checkout, evidence_dir, report, source, attempt):
    """実Moto障害配信記録と同版ロック・構成・位置・下限を照合する。実メールやAWS実測とは区別する。"""
    from packages.tools.testing.failure_delivery import REPORT, verify_delivery
    from packages.tools.testing.synthetic_lifecycle import TEMPLATE

    sources = (FAILURE_TOOL, FAILURE_TOOL + ".lock", FAILURE_TOOL_RUNNER, SYNTHETIC_TOOL_RUNNER)
    receipts = (REPORT, TEMPLATE)
    paths = [*(checkout / name for name in sources), *(evidence_dir / name for name in receipts)]
    if any(not path.is_file() or path.is_symlink() for path in paths):
        raise ValueError("障害配信検査器のソース・ロックまたは実測原本が不足しています。")
    if (
        set(report) != {"source", "attempt", "sources", "receipts", "coverage"}
        or report["source"] != source
        or type(report["attempt"]) is not int
        or report["attempt"] != attempt
        or type(attempt) is not int
        or attempt < 1
        or report["sources"]
        != {name: hashlib.sha256((checkout / name).read_bytes()).hexdigest() for name in sources}
        or report["receipts"]
        != {name: hashlib.sha256((evidence_dir / name).read_bytes()).hexdigest() for name in receipts}
    ):
        raise ValueError("障害配信検査器の版・試行・実測原本が一致しません。")
    verify_delivery(json.loads((evidence_dir / REPORT).read_text()), evidence_dir / TEMPLATE, source, attempt)
    return dedicated_tool_positions(checkout, report["coverage"], (FAILURE_TOOL,), "障害配信検査器")


# These entries describe required producers, not claims that a run passed.
DEDICATED_COVERAGE = {
    FAILURE_TOOL: (
        "architecture",
        "build/failure-delivery-coverage.json",
        "既存ロック済み実Moto障害配信と独立フィルター境界検査の位置別測定（実AWSではない）",
    ),
    SYNTHETIC_TOOL: (
        "architecture",
        "build/synthetic-lifecycle-coverage.json",
        "既存の実Moto経路と合成構成の正負検査を同一ソースで位置別に測定",
    ),
    **{
        name: (
            "replay",
            "build/evidence/compatibility-tools-coverage.json",
            "旧・新版の同一DB実CLI/子処理を独立位置別に測定",
        )
        for name in COMPATIBILITY_TOOLS
    },
    **{
        name: (
            "distribution",
            ENCODER_TOOLS_REPORT.as_posix(),
            "同一実encoder実行に連動した独立検査器の位置別下限",
        )
        for name in ENCODER_TOOLS
    },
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


def scope_rows(files, *, require_registered=False):
    """全体報告の正本を独立検査と照合する。正式ゲートは未登録を拒否し、診断表示は残す。"""
    selected = coverage_inventory(True)
    classified = scope_inventory(files)
    if require_registered and classified["counts"]["unregistered"]:
        missing = sorted(
            path for path, row in classified["files"].items() if row["classification"] == "unregistered"
        )
        raise ValueError(f"独立単体または専用計測に未登録の正本: {missing}")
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


def coverage_report(path="build/coverage.json", *, require_registered=False):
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
        rows.extend(
            [
                "",
                "全体の下限は7パッケージそれぞれで判定します。toolsは子プロセス専用の正本を含む全件です。",
                "frontendはCPythonで単体を実行する正本の全体実測です。ブラウザー専用分は分けて示します。",
                "",
                "## ブラウザー専用ファイルのCPython観測（全体下限の対象外）",
                "",
            ]
        )
        selected = coverage_inventory(True)
        browser = [
            data["summary"]
            for name, data in files.items()
            if (source := name.replace(chr(92), "/")).startswith(UNIT_PACKAGES["frontend"])
            and source not in selected
        ]
        for key, total in METRICS.values():
            denominator = sum(c[total] for c in browser)
            value = f"{sum(c[key] for c in browser)} / {denominator}" if denominator else "未計測"
            rows.append(f"- frontend/ {key} {value} （ブラウザー実測は専用証跡に記録）")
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
        rows.extend(scope_rows(files, require_registered=require_registered))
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
        print("\n".join(coverage_report(require_registered=True)))


if __name__ == "__main__":
    main()
