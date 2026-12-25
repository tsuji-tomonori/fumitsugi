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


def violations(source, path):
    tree = ast.parse(source)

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
