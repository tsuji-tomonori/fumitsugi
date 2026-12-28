"""実際の配布入口からPythonの規模・命名・例外処理とHTTPの境界を検査する。"""

import ast
import hashlib
import math
import re
from pathlib import Path

from packages.infra.approval_graph_floor import reader_sources
from packages.tools.build_frontend import python_sources
from packages.tools.ci.suite_layout import in_tests
from packages.tools.design_docs import lambda_layout, layout_python, save

FUNCTION = (ast.FunctionDef, ast.AsyncFunctionDef)
BRANCHES = (
    ast.If,
    ast.IfExp,
    ast.For,
    ast.AsyncFor,
    ast.While,
    ast.ExceptHandler,
    ast.comprehension,
    ast.match_case,
)
LIMITS = {"module": 850, "function": 320, "branch": 65}
WEB = "packages/frontend/src/web_app/"
MODEL = "packages/model/src/"
LEGACY = {
    ("packages/backend/src/spreadsheet.py", "", "module"): (
        1125,
        "表計算の集約と正規化は配備済みの読取契約に固定されている。",
    ),
    (MODEL + "spreadsheet_import.py", "", "module"): (902, "取込形式の検証・変換境界が旧版読取契約に含まれる。"),
    ("packages/backend/src/wiki.py", "", "module"): (
        884,
        "文書の公開と読取りを同じトランザクション内で扱う。保存責務を移す際に解消する。",
    ),
    (WEB + "pages/workspace.py", "", "module"): (
        1575,
        "編集・添付・下書きで画面状態を共有する。配置変更は実ブラウザーと同時に行う。",
    ),
    (WEB + "app.py", "", "module"): (
        937,
        "ログイン復帰と画面の起動順序を保つ。役割ごとに画面を分割するまでの範囲。",
    ),
    (WEB + "native_grid.py", "", "module"): (1014, "セル範囲の編集と元に戻す操作で同じ境界・選択規則を使う。"),
    (WEB + "native_grid_ui.py", "", "module"): (
        2102,
        "セルのキーボード操作とフォーカス制御が同じ状態を参照する。",
    ),
    (WEB + "native_grid_ui.py", "controls", "function"): (
        464,
        "表固有の操作群を所有する。イベント登録を分ける際に実操作と復帰先を照合する。",
    ),
    (WEB + "components/ui.py", "", "module"): (
        1075,
        "画面遷移と通信結果の反映順を維持し、遷移を分離するまでに限る。",
    ),
    (WEB + "components/ui.py", "visit", "branch"): (
        95,
        "画面ごとの読込・失効時の復帰を担う。独立した入口に分けるまで増加を認めない。",
    ),
    ("packages/infra/app.py", "__init__", "function"): (
        422,
        "論理IDと構成生成順を保つため、既存のスタック構築だけに適用する。",
    ),
}
EMPTY = {
    (MODEL + "spreadsheet_formula.py", 601): (
        "FormulaProblem",
        "式の診断はセルごとに収集済みで、次のセルの診断を続ける。",
    ),
    (MODEL + "spreadsheet_pivot.py", 354): (
        "formula.FormulaProblem",
        "同一シートの参照探索で式の構文診断を再発行しない。",
    ),
    (MODEL + "spreadsheet_pivot.py", 375): (
        "formula.FormulaProblem",
        "他シートからの参照探索も元の式の診断を保持する。",
    ),
}
HTTP = {"urllib.request.urlopen": 2, "http.client.HTTPConnection": 2, "http.client.HTTPSConnection": 2}
METHODS = {"get", "post", "put", "delete", "patch", "head", "options", "request"}
LOCAL_IO = {
    "open",
    "builtins.open",
    "io.open",
    "os.open",
    "os.read",
    "os.write",
    "os.listdir",
    "os.scandir",
    "os.remove",
    "os.unlink",
    "os.rename",
    "os.replace",
    "shutil.copy",
    "shutil.copyfile",
    "shutil.rmtree",
}


def inventory(root=Path(".")):
    sources = layout_python(root, "packages")
    runtime = lambda_layout(root)
    web = {p.relative_to(root) for p in python_sources(root).values()}
    files = {}
    for p in sources:
        if in_tests(p.as_posix()):
            continue
        kinds = []
        if any(p.is_relative_to(base) for base in runtime):
            kinds.append("業務Lambda")
        if p in web:
            kinds.append("画面")
        if p == Path("packages/model/encoder/handler.py"):
            kinds.append("独立推論")
        if p.is_relative_to("packages/tools/ci/cognito"):
            kinds.append("認証補助")
        if p.is_relative_to("packages/infra"):
            kinds.append("構成")
        if kinds:
            files[p.as_posix()] = kinds
        elif p.parts[1] != "tools":
            raise ValueError(f"配布範囲未確定 {p}")
    return files


def metrics(tree):
    yield "", "module", max((getattr(n, "end_lineno", 0) or 0 for n in ast.walk(tree)), default=0)
    for node in ast.walk(tree):
        if isinstance(node, FUNCTION):
            yield node.name, "function", node.end_lineno - node.lineno + 1
            yield node.name, "branch", sum(isinstance(v, BRANCHES) for v in ast.walk(node))


def imports(tree):
    names = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                if isinstance(node, ast.ImportFrom):
                    names[alias.asname or alias.name] = f"{node.module}.{alias.name}"
                elif alias.asname:
                    names[alias.asname] = alias.name
    return names


def resolve(node, names):
    if isinstance(node, ast.Name):
        return names.get(node.id, node.id)
    if isinstance(node, ast.Attribute):
        return resolve(node.value, names) + "." + node.attr
    if isinstance(node, ast.Call):
        return resolve(node.func, names) + "()"
    return ""


def finite(node, constants):
    if isinstance(node, ast.Name):
        node = constants.get(node.id)
    return isinstance(node, ast.Constant) and type(node.value) in (int, float) and 0 < node.value < math.inf


def external(call, target, constants):
    base, _, method = target.rpartition(".")
    if target not in HTTP and not (
        base in {"requests", "httpx", "requests.Session()", "httpx.Client()", "httpx.AsyncClient()"}
        and method in METHODS
    ):
        return False
    pos = HTTP.get(target, len(call.args))
    timeout = (
        call.args[pos]
        if pos < len(call.args)
        else next((kw.value for kw in call.keywords if kw.arg == "timeout"), None)
    )
    return not finite(timeout, constants)


def blocking(node, names, registered=False):
    if not registered and not any(
        resolve(decorator.func, names).split(".")[-1] in METHODS
        for decorator in node.decorator_list
        if isinstance(decorator, ast.Call)
    ):
        return
    for call in ast.walk(node):
        if not isinstance(call, ast.Call):
            continue
        target = resolve(call.func, names)
        method = target.split(".")[-1]
        if (
            target in LOCAL_IO
            or method in {"read_bytes", "write_bytes", "read_text", "write_text"}
            or target in {"pathlib.Path.open", "pathlib.Path().open"}
        ):
            yield call.lineno, "同期ファイル操作"


def blank(node):
    if isinstance(node, ast.Constant):
        return node.value in (None, "", b"")
    return (
        node is None
        or isinstance(node, (ast.Tuple, ast.List))
        and not node.elts
        or isinstance(node, ast.Dict)
        and not node.keys
    )


def exception(node, path, exempt):
    name = ast.unparse(node.type) if node.type else ""
    if all(
        isinstance(n, ast.Pass) or isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant) for n in node.body
    ):
        if exempt.get((path, node.lineno), ("",))[0] != name or not name:
            yield node.lineno, "空の例外処理"
    elif not name or any(
        s in ("Exception", "BaseException", "builtins.Exception", "builtins.BaseException")
        for s in (ast.unparse(v) for v in (node.type.elts if isinstance(node.type, ast.Tuple) else [node.type]))
    ):
        if any(
            isinstance(n, ast.Return)
            and blank(n.value)
            and (n.value is not None or n in node.body or not any(isinstance(v, ast.Raise) for v in node.body))
            for n in ast.walk(node)
        ) and not any(
            isinstance(n, ast.Call)
            and resolve(n.func, {}).split(".")[-1] in {"exception", "error", "emit", "notify"}
            for n in ast.walk(node)
        ):
            yield node.lineno, "例外を空の結果に変換"


def inspect_source(path, source, exempt=None):
    tree = ast.parse(source, filename=path)
    names = imports(tree)
    constants = {
        node.targets[0].id: node.value
        for node in tree.body
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
    }
    for node in ast.walk(tree):
        if isinstance(node, FUNCTION):
            if not re.fullmatch(r"_*[a-z][a-z0-9_]*", node.name):
                yield node.lineno, "関数名"
            yield from blocking(node, names, path.startswith("packages/backend/src/apis/"))
        elif isinstance(node, ast.ClassDef) and not re.fullmatch(r"[A-Z][A-Za-z0-9]*", node.name):
            yield node.lineno, "クラス名"
        elif isinstance(node, ast.Call) and external(node, resolve(node.func, names), constants):
            yield node.lineno, "外部HTTPの有限タイムアウト"
        elif isinstance(node, ast.ExceptHandler):
            yield from exception(node, path, exempt or {})
        elif isinstance(node, (ast.Assign, ast.AnnAssign, ast.NamedExpr)) and isinstance(node.value, ast.Lambda):
            yield node.lineno, "名前付きlambda"
        elif (
            isinstance(node, ast.Raise)
            and resolve(node.exc, names).removesuffix("()").split(".")[-1] == "NotImplementedError"
        ):
            yield node.lineno, "未実装例外"


def audit_limits(exceptions, empty):
    if LIMITS != {"module": 850, "function": 320, "branch": 65} or any(
        not why.strip() for _, why in [*exceptions.values(), *empty.values()]
    ):
        raise ValueError("配布規則の閾値または例外理由が不正です。")
    signature = hashlib.sha256(repr((LIMITS, exceptions, empty)).encode()).hexdigest()
    if signature != "a60e18e9866883813d6b80849cb3e776eb779a3f3a2252760c5f399eddc61340":
        raise ValueError("既存例外の追加または上限の無断変更です。")


def sizes(path, tree, ceilings):
    active = {}
    facts = list(metrics(tree))
    for name, kind, value in facts:
        if value <= LIMITS[kind]:
            continue
        key = (path, name, kind)
        if key not in ceilings or key in active or value != ceilings[key][0]:
            raise ValueError(f"規模の上限を超えています。{path} {name} {kind} {value}")
        active[key] = value
    return active, {
        label: max((count for _, kind, count in facts if kind == label), default=0) for label in LIMITS
    }


def descriptions(tests):
    for name, body in tests.items():
        line = body.split("\n", 1)[0]
        if not re.search("[ぁ-ん一-龯ァ-ン]", line) or not line.endswith("。"):
            raise ValueError(f"受入テストの冒頭に日本語の説明が必要です。{name}")


def inspect_all(paths, tests):
    audit_limits(LEGACY, EMPTY)
    descriptions(tests)
    files = inventory()
    locked = set(reader_sources(Path(".")))
    if files.keys() - set(paths) or not {p for p, line in EMPTY} <= locked:
        raise ValueError("配布ファイルに未追跡の実装または読取契約外の例外があります。")
    rows = {}
    found = set()
    waived = set()
    for path, kinds in files.items():
        source = Path(path).read_text()
        tree = ast.parse(source)
        actual, measured = sizes(path, tree, LEGACY)
        found.update(actual)
        problems = list(inspect_source(path, source, EMPTY))
        if problems:
            raise ValueError(f"配布の構文規則に違反しています。{path} {problems}")
        waived.update(
            (path, n.lineno)
            for n in ast.walk(tree)
            if isinstance(n, ast.ExceptHandler)
            and (path, n.lineno) in EMPTY
            and all(isinstance(stmt, ast.Pass) for stmt in n.body)
        )
        rows[path] = {"delivery": kinds, **measured, "reader": path in locked}
    if found != LEGACY.keys() or waived != EMPTY.keys():
        raise ValueError("不要になった規模または例外処理の登録が残っています。")
    return rows


def write(out, rows):
    lines = [
        "# 配布Pythonの適用範囲と実測",
        "",
        "[規模と責務](development-rules.md#dev-056) ・ [命名と説明](development-rules.md#dev-057) ・ [例外](development-rules.md#dev-058) ・ [通信](development-rules.md#dev-059)",
        "",
        "ビルドから得たHTTP・業務処理、推論、認証補助、ブラウザー、構成定義を対象とする。開発ツールと試験専用コードは配布規模の対象外。試験の説明と除外理由は全受入を検査する。",
        "モジュールはASTの最終行、関数は定義行から末尾まで。分岐は条件文・条件式・ループ・例外節・内包・パターンの件数で、内側の関数も含む。",
        "既存の超過箇所は個別に上限を固定し、対象が標準内に収まった後の例外残存も拒否する。読取契約は別に旧版との整合を確認する。",
        "",
        "| 配布先 | ファイル | 最終行 | 最大関数行数 | 最大分岐 | 読取契約 |",
        "|---|---|---:|---:|---:|---|",
    ]
    for path, row in rows.items():
        lines.append(
            f"| {'、'.join(row['delivery'])} | {path} | {row['module']} | {row['function']} | {row['branch']} | {'固定' if row['reader'] else '対象外'} |"
        )
    lines += ["", "## 個別の上限", ""]
    for (path, name, kind), (maximum, why) in LEGACY.items():
        lines.append(f"- {path} {name}　{kind} {maximum}　{why}")
    lines += ["", "## 旧版に固定した数式の診断継続", ""]
    for (path, line), (exc, why) in EMPTY.items():
        lines.append(f"- {path} L{line}　{exc}　{why}")
    save(out / "development-python.md", lines)
