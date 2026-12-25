"""配布するソースのSQL・依存・画面への出力を検査する。"""

import ast
import re
from html.parser import HTMLParser
from pathlib import Path


class Entry(HTMLParser):
    def __init__(self):
        super().__init__()
        self.errors = []

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "script" and (
            not fields.get("src") or fields["src"] not in {"/app.py", "/vendor/pyscript/core.js"}
        ):
            self.errors.append("未登録のスクリプト")
        for name, value in attrs:
            if (
                name.startswith("on")
                or name == "srcdoc"
                or (value or "").strip().lower().startswith("javascript:")
            ):
                self.errors.append("実行可能な属性")


def fixed(node, constants):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return not re.search(r"\bSELECT\s+(?:\w+\.)?\*", node.value, re.I)
    if isinstance(node, ast.Name):
        return node.id in constants
    if isinstance(node, ast.IfExp):
        return fixed(node.body, constants) and fixed(node.orelse, constants)
    return False


LAMBDA_SOURCE_AREAS = (
    "packages/backend/src/",
    "packages/agent/src/",
    "packages/database/src/",
    "packages/model/src/",
    "packages/model/encoder/",
)
TYPED_LOG_SOURCE = "packages/backend/src/event_log.py"
TYPED_LOG_CALL = (
    "logging.getLogger(__name__).log(logging.ERROR if status >= 500 else logging.INFO, record.model_dump_json())"
)
OUTPUT_MODULES = {"logging", "structlog", "loguru"}
OUTPUT_BUILTINS = {"print", "builtins.print"}
OUTPUT_STREAMS = {
    "sys.stdout",
    "sys.stderr",
    "sys.__stdout__",
    "sys.__stderr__",
    "os.write",
    "os.writev",
    "traceback.TracebackException",
    "warnings.warn",
    "warnings.warn_explicit",
    "warnings.showwarning",
}


def direct_log_outputs(tree, path):
    """Lambdaの生コードから業務Event以外の明示的な出力経路を拒否する。"""
    normalized_path = "packages/" + Path(path).as_posix().rsplit("packages/", 1)[-1]
    if not any(normalized_path.startswith(area) for area in LAMBDA_SOURCE_AREAS):
        return
    typed = normalized_path == TYPED_LOG_SOURCE
    approved = set()
    if typed:
        # 許可するのはEvent.emit内部の唯一の型付きJSON出力だけ。追加や別関数への移動は許さない。
        expression = ast.dump(ast.parse(TYPED_LOG_CALL, mode="eval").body)
        matches = [
            node
            for function in tree.body
            if isinstance(function, ast.FunctionDef) and function.name == "emit"
            for node in ast.walk(function)
            if isinstance(node, ast.Call) and ast.dump(node) == expression
        ]
        if len(matches) == 1:
            approved = set(ast.walk(matches[0]))

    aliases = {}

    def output(value):
        return (
            value in OUTPUT_BUILTINS
            or value.split(".")[0] in OUTPUT_MODULES
            or any(value == name or value.startswith(name + ".") for name in OUTPUT_STREAMS)
            or value.startswith("traceback.print_")
        )

    def resolve(node):
        if isinstance(node, ast.Name):
            return aliases.get(node.id, node.id)
        if isinstance(node, ast.Attribute):
            return resolve(node.value) + "." + node.attr
        return ""

    bad = set()
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Import, ast.ImportFrom)):
            continue
        for entry in node.names:
            full = (node.module + "." if isinstance(node, ast.ImportFrom) and node.module else "") + entry.name
            local = entry.asname or (entry.name if isinstance(node, ast.ImportFrom) else entry.name.split(".")[0])
            aliases[local] = full if entry.asname or isinstance(node, ast.ImportFrom) else local
            if typed and isinstance(node, ast.Import) and full == local == "logging":
                continue
            if output(full) or (
                entry.name == "*"
                and isinstance(node, ast.ImportFrom)
                and node.module in {"sys", "os", "builtins", "traceback", "warnings"}
            ):
                bad.add(node.lineno)
    for node in ast.walk(tree):
        if node in approved:
            continue
        if (
            isinstance(node, (ast.Name, ast.Attribute))
            and isinstance(node.ctx, ast.Load)
            and output(resolve(node))
        ):
            bad.add(node.lineno)
        if not isinstance(node, ast.Call):
            continue
        target = resolve(node.func)
        # ロガーを依存先から受け取った場合も、明示的なロガー呼出しは中央へ集約する。
        if isinstance(node.func, ast.Attribute):
            receiver = resolve(node.func.value).split(".")[-1]
            if node.func.attr == "print" or (
                receiver in {"log", "logger"}
                and node.func.attr
                in {"debug", "info", "warning", "warn", "error", "exception", "critical", "fatal", "log"}
            ):
                bad.add(node.lineno)
        if (
            target in {"getattr", "builtins.getattr"}
            and len(node.args) >= 2
            and isinstance(node.args[1], ast.Constant)
            and isinstance(node.args[1].value, str)
            and output(resolve(node.args[0]) + "." + node.args[1].value)
        ):
            bad.add(node.lineno)
        if target in {"open", "builtins.open", "os.fdopen", "pathlib.Path"} and node.args:
            argument = node.args[0]
            if isinstance(argument, ast.Constant) and argument.value in (1, 2, "/dev/stdout", "/dev/stderr"):
                bad.add(node.lineno)
    for line in sorted(bad):
        yield line, "型付きEvent以外のLambda直接ログ出力"


def violations(source, path):
    tree = ast.parse(source)
    yield from direct_log_outputs(tree, path)

    def same(node, expression):
        return node is not None and ast.dump(node) == ast.dump(ast.parse(expression, mode="eval").body)

    def contains(code):
        expected = ast.dump(ast.parse(code).body[0])
        return any(ast.dump(n) == expected for n in ast.walk(tree) if isinstance(n, ast.stmt))

    parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}

    def bound_batch(node):
        # Only the immediately preceding statement in the same block may create placeholders.
        statement = node
        while not isinstance(statement, ast.stmt):
            statement = parents[statement]
        parent = parents.get(statement)
        if parent is None:
            return False
        expected = ast.dump(ast.parse("params=','.join('?' for _ in batch)").body[0])
        for _, value in ast.iter_fields(parent):
            if isinstance(value, list) and statement in value:
                pos = value.index(statement)
                return bool(pos and ast.dump(value[pos - 1]) == expected)
        return False

    constants = {
        n.targets[0].id
        for n in tree.body
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and fixed(n.value, set())
    }
    aliases = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for entry in node.names:
                name = (node.module + "." if isinstance(node, ast.ImportFrom) and node.module else "") + entry.name
                aliases[entry.asname or entry.name.split(".")[0]] = (
                    name if entry.asname or isinstance(node, ast.ImportFrom) else entry.name.split(".")[0]
                )
                if name.split(".")[0] in {"mock", "faker", "pytest", "unittest", "tests"}:
                    yield node.lineno, "テスト依存"
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and node.attr in {
            "innerHTML",
            "outerHTML",
            "insertAdjacentHTML",
            "srcdoc",
        }:
            yield node.lineno, "HTML直接操作"
        if not isinstance(node, ast.Call):
            continue
        target = ast.unparse(node.func)
        head, _, tail = target.partition(".")
        full = aliases.get(head, head) + ("." + tail if tail else "")
        name = full.split(".")[-1]
        if name in {"eval", "exec", "exec_script"} or full in {
            "Function",
            "js.Function",
            "window.Function",
            "compile",
            "builtins.compile",
            "document.write",
            "document.writeln",
        }:
            yield node.lineno, "動的コード"
        if (
            name == "setattr"
            and len(node.args) > 1
            and getattr(node.args[1], "value", None) in {"innerHTML", "outerHTML", "srcdoc"}
        ):
            yield node.lineno, "HTML直接操作"
        if name not in {"execute", "executemany", "executescript", "sql"}:
            continue
        query = node.args[0] if node.args else None
        if (
            path == "packages/backend/src/worker.py"
            and same(query, "SCHEMA")
            and aliases.get("SCHEMA") == "packages.database.src.store.SCHEMA"
        ):
            continue
        if fixed(query, constants):
            continue
        if path == "packages/database/src/store.py":
            if same(query, "query if self.sqlite else query.replace('?', '%s')") and target == "self.conn.execute":
                continue
            if (
                target == "self.sql"
                and len(node.args) == 2
                and not node.keywords
                and any(
                    same(query, expression)
                    for expression in (
                        "f'SELECT id,version,payload FROM entries WHERE kind=? AND id IN ({params})'",
                        "f'SELECT id,version FROM entries WHERE kind=? AND id IN ({params})'",
                    )
                )
                and any(same(node.args[1], args) for args in ("(kind,*batch)", "('audit',*batch)"))
                and bound_batch(node)
            ):
                continue
        if path == "packages/backend/src/worker.py" and same(
            query, """f"AWS IAM GRANT fumitsugi_app TO '{role}'" """
        ):
            if contains("""if not all(re.fullmatch(r"arn:[a-z-]+:iam::[0-9]{12}:role/[A-Za-z0-9/+=,.@_-]+", arn) for arn in roles):
    raise ValueError("IAMロールARNが不正です。")"""):
                continue
        yield node.lineno, "SQLの組み立て"


def inspect_sources(root=Path("packages")):
    errors = []
    for name in (
        "agent/src",
        "model/src",
        "model/encoder",
        "backend/src",
        "database/src",
        "frontend/src",
        "infra",
    ):
        for path in (root / name).rglob("*.py"):
            if any(part.startswith(".") or part in {"cdk.out", "dist", "build"} for part in path.parts):
                continue
            errors.extend(
                (str(path), line, rule)
                for line, rule in violations(path.read_text(encoding="utf-8"), path.as_posix())
            )
    html = Entry()
    html.feed((root / "frontend/public/index.html").read_text(encoding="utf-8"))
    html.close()
    return errors + html.errors
