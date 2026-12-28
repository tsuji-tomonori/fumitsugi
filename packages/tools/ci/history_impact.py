"""過去の参照先から要件への候補経路を復元する。過去コードの実行はしない。"""

import ast
import hashlib
import json
import re
from collections import defaultdict, deque
from functools import lru_cache
from importlib.util import resolve_name
from pathlib import PurePosixPath

from packages.tools.ci.registry import read_catalog
from packages.tools.ci.suite_layout import in_tests

BROWSER = "packages/frontend/src/web_app/"
DEFS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
ASSETS = {".json", ".cjs", ".js", ".html", ".css", ".yml", ".yaml", ".qnt", ".lean", ".cedar", ".toml", ".ini"}
METHODS = {"get", "post", "put", "patch", "delete", "head", "options"}


def module_name(path):
    return path[:-3].replace("/", ".")


def qualified(node):
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    return ".".join([node.id, *reversed(parts)]) if isinstance(node, ast.Name) else ""


def package_statements(nodes):
    """明示されたパッケージ用importを採り、同じ配布物の短名分岐と混同しない。"""
    for node in nodes:
        if isinstance(node, ast.If) and isinstance(node.test, ast.Name) and node.test.id == "__package__":
            yield from package_statements(node.body)
        else:
            yield node


def package_children(node):
    if isinstance(node, ast.If) and isinstance(node.test, ast.Name) and node.test.id == "__package__":
        yield from node.body
    else:
        yield from ast.iter_child_nodes(node)


def package_walk(node):
    yield node
    for child in package_children(node):
        yield from package_walk(child)


def import_bindings(nodes, package):
    values = {}
    for node in package_statements(nodes):
        if isinstance(node, ast.ImportFrom):
            prefix = resolve_name("." * node.level + (node.module or ""), package)
            values.update((item.asname or item.name, prefix + "." + item.name) for item in node.names)
        elif isinstance(node, ast.Import):
            values.update(
                (item.asname or item.name.split(".")[0], item.name if item.asname else item.name.split(".")[0])
                for item in node.names
            )
    return values


def bind(raw, bindings, owner):
    head, dot, tail = raw.partition(".")
    return bindings.get(head, owner + "." + head) + (dot + tail if dot else "")


def fixture(node):
    return any(
        qualified(decorator.func if isinstance(decorator, ast.Call) else decorator).split(".")[-1] == "fixture"
        for decorator in node.decorator_list
    )


def fingerprint(node):
    return hashlib.sha256(ast.dump(node, include_attributes=False).encode()).hexdigest()


def static_path(node, bindings, path=None):
    if isinstance(node, ast.Name):
        return bindings.get(node.id)
    if isinstance(node, ast.Call) and qualified(node.func).split(".")[-1] in {"Path", "PurePath"}:
        if len(node.args) == 1 and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
            return node.args[0].value
        if len(node.args) == 1 and isinstance(node.args[0], ast.Name) and node.args[0].id == "__file__":
            return path
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "resolve":
        if not node.args and not node.keywords:
            return static_path(node.func.value, bindings, path)
    if isinstance(node, ast.Attribute) and node.attr == "parent":
        if parent := static_path(node.value, bindings, path):
            return str(PurePosixPath(parent).parent)
    if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Attribute) and node.value.attr == "parents":
        if isinstance(node.slice, ast.Constant) and type(node.slice.value) is int and node.slice.value >= 0:
            if parent := static_path(node.value.value, bindings, path):
                parents = PurePosixPath(parent).parents
                if node.slice.value < len(parents):
                    return str(parents[node.slice.value])
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div) and isinstance(node.right, ast.Constant):
        if isinstance(node.right.value, str) and (parent := static_path(node.left, bindings, path)):
            return str(PurePosixPath(parent) / node.right.value)
    return None


def source_references(nodes, path_bindings, source_path):
    """解決できるPathの読取と、同じ読取値への比較だけを扱う。"""
    paths = set()
    fragments, names = defaultdict(set), defaultdict(set)
    bindings = dict(path_bindings)
    sources = {}
    parsed = set()

    def reading(node):
        if isinstance(node, ast.Name):
            return sources.get(node.id)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr in {"read_text", "read_bytes"}:
                return static_path(node.func.value, bindings, source_path)
        return None

    for node in nodes:
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                if not isinstance(target, ast.Name):
                    continue
                if source := static_path(node.value, bindings, source_path):
                    bindings[target.id] = source
                if read := reading(node.value):
                    sources[target.id] = read
        if isinstance(node, ast.Call):
            if path := reading(node):
                paths.add(path)
            if qualified(node.func) == "ast.parse" and node.args and (path := reading(node.args[0])):
                parsed.add(path)
    for node in nodes:
        if not isinstance(node, ast.Compare):
            continue
        left = node.left
        for op, right in zip(node.ops, node.comparators, strict=True):
            if (
                isinstance(op, (ast.In, ast.NotIn))
                and isinstance(left, ast.Constant)
                and isinstance(left.value, str)
            ):
                if left.value.strip() and len(left.value) >= 3 and (path := reading(right)):
                    fragments[path].add(left.value)
            if isinstance(op, ast.Eq) and len(parsed) == 1:
                for obj, literal in ((left, right), (right, left)):
                    if (
                        isinstance(obj, ast.Attribute)
                        and obj.attr in {"name", "id"}
                        and isinstance(literal, ast.Constant)
                        and isinstance(literal.value, str)
                    ):
                        names[next(iter(parsed))].add(literal.value)
            for item in (left, right):
                if (
                    isinstance(item, ast.Call)
                    and isinstance(item.func, ast.Attribute)
                    and item.func.attr == "index"
                    and len(item.args) == 1
                    and isinstance(item.args[0], ast.Constant)
                    and isinstance(item.args[0].value, str)
                    and len(item.args[0].value.strip()) >= 3
                    and (source := reading(item.func.value))
                ):
                    fragments[source].add(item.args[0].value)
            left = right
    return paths, fragments, names


def literal_values(node, bindings):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return {node.value}
    if isinstance(node, ast.Name):
        return bindings.get(node.id, set())
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        rows = [
            literal_values(item.value if isinstance(item, ast.Starred) else item, bindings) for item in node.elts
        ]
        return set().union(*rows) if all(rows) else set()
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left, right = literal_values(node.left, bindings), literal_values(node.right, bindings)
        return {a + b for a in left for b in right} if len(left) == len(right) == 1 else set()
    return set()


def literal_assignments(nodes, bindings=None):
    found = dict(bindings or {})
    assigned = set()
    for node in nodes:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            value = literal_values(node.value, found)
            found[name] = value if name not in assigned else set()
            assigned.add(name)
    return found


def digest_argument(node, bindings, owner):
    # SHA-256のhex値を実ファイルのread_bytesから生成する完全な形だけを認める。
    if not isinstance(node, ast.Call) or node.args or node.keywords or not isinstance(node.func, ast.Attribute):
        return None
    digest = node.func.value
    if node.func.attr != "hexdigest" or not isinstance(digest, ast.Call) or len(digest.args) != 1:
        return None
    if bind(qualified(digest.func), bindings, owner) != "hashlib.sha256":
        return None
    read = digest.args[0]
    if (
        isinstance(read, ast.Call)
        and isinstance(read.func, ast.Attribute)
        and read.func.attr == "read_bytes"
        and not read.args
    ):
        return read.func.value
    return None


def source_identity_paths(nodes, constants, bindings, owner):
    values = literal_assignments(nodes, constants)
    digest_helpers = set()
    for node in nodes:
        if (
            isinstance(node, ast.FunctionDef)
            and len(node.args.args) == len(node.body) == 1
            and isinstance(node.body[0], ast.Return)
        ):
            argument = digest_argument(node.body[0].value, bindings, owner)
            if isinstance(argument, ast.Name) and argument.id == node.args.args[0].arg:
                digest_helpers.add(node.name)

    def source_key(node):
        if isinstance(node, ast.Subscript):
            key = node.slice
        elif (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "get"
            and node.args
        ):
            key = node.args[0]
        else:
            return False
        return isinstance(key, ast.Constant) and key.value in {"sources", "source_hashes", "runner_sha256"}

    result = set()
    for node in nodes:
        if (
            not isinstance(node, ast.Compare)
            or len(node.comparators) != 1
            or not isinstance(node.ops[0], (ast.Eq, ast.NotEq))
        ):
            continue
        other = (
            node.comparators[0]
            if source_key(node.left)
            else node.left
            if source_key(node.comparators[0])
            else None
        )
        if other is None:
            continue
        scope = dict(values)
        if isinstance(other, ast.DictComp) and len(other.generators) == 1:
            loop = other.generators[0]
            if loop.ifs or not isinstance(loop.target, ast.Name):
                continue
            scope[loop.target.id] = literal_values(loop.iter, values)
            other = other.value
        argument = digest_argument(other, bindings, owner)
        if (
            argument is None
            and isinstance(other, ast.Call)
            and isinstance(other.func, ast.Name)
            and other.func.id in digest_helpers
            and len(other.args) == 1
        ):
            argument = other.args[0]
        if isinstance(argument, ast.BinOp) and isinstance(argument.op, ast.Div):
            # 明示されたcheckout配下の相対パス。任意の実行時パスや動的列挙は推測しない。
            if isinstance(argument.left, ast.Name) and argument.left.id == "checkout":
                result.update(literal_values(argument.right, scope))
    return result


def runpy_modules(nodes, bindings, owner):
    """runpyの固定モジュール/パスを __main__ として実行する明示呼出だけ。"""
    modules = set()
    for node in nodes:
        if not isinstance(node, ast.Call) or not node.args or not isinstance(node.args[0], ast.Constant):
            continue
        entry = node.args[0].value
        if not isinstance(entry, str) or not any(
            key.arg == "run_name" and isinstance(key.value, ast.Constant) and key.value.value == "__main__"
            for key in node.keywords
        ):
            continue
        method = bind(qualified(node.func), bindings, owner)
        if method == "runpy.run_module" and re.fullmatch(r"[a-zA-Z_]\w*(?:\.[a-zA-Z_]\w*)+", entry):
            modules.add(entry)
        elif method == "runpy.run_path" and re.fullmatch(
            r"(?:packages|tests)/(?:[a-zA-Z_]\w*/)*[a-zA-Z_]\w*\.py", entry
        ):
            modules.add(module_name(entry))
    return modules


def inline_python_refs(nodes, bindings, owner):
    refs = set()
    for node in nodes:
        if (
            not isinstance(node, ast.Call)
            or bind(qualified(node.func), bindings, owner)
            not in {"subprocess.run", "subprocess.check_call", "subprocess.check_output", "subprocess.Popen"}
            or not node.args
            or not isinstance(node.args[0], (ast.List, ast.Tuple))
        ):
            continue
        args = node.args[0].elts
        if not args or bind(qualified(args[0]), bindings, owner) != "sys.executable":
            continue
        for i, arg in enumerate(args[:-1]):
            if not isinstance(arg, ast.Constant) or arg.value != "-c":
                continue
            code = args[i + 1]
            if not isinstance(code, ast.Constant) or not isinstance(code.value, str):
                continue
            try:
                statements = ast.parse(code.value).body
            except SyntaxError:
                continue
            if any(
                not isinstance(row, (ast.Import, ast.ImportFrom, ast.Expr))
                or isinstance(row, ast.ImportFrom)
                and row.level
                for row in statements
            ):
                continue
            imports = import_bindings(statements, "")
            for row in statements:
                if isinstance(row, ast.Expr) and isinstance(row.value, ast.Call):
                    raw = qualified(row.value.func)
                    if raw and raw.partition(".")[0] in imports:
                        refs.add(bind(raw, imports, ""))
    return refs


def own_scope(node):
    """入れ子の関数・クラスの型候補を祖先の別関数へ持ち込まない。"""
    yield node
    for child in package_children(node):
        if not isinstance(child, (*DEFS, ast.Lambda)):
            yield from own_scope(child)


def tuple_flow(node, imported, owner):
    """単一代入された固定tupleの明示的な要素だけを、生成型・呼出位置へ結ぶ。"""
    if not isinstance(node, ast.FunctionDef) or node.decorator_list:
        return (), ()
    if any(item is not node and isinstance(item, (*DEFS, ast.Lambda)) for item in ast.walk(node)):
        return (), ()
    stores = defaultdict(int)
    for item in own_scope(node):
        if isinstance(item, ast.Name) and isinstance(item.ctx, (ast.Store, ast.Del)):
            stores[item.id] += 1
        elif isinstance(item, ast.arg):
            stores[item.arg] += 1
        elif isinstance(
            item,
            (
                ast.Global,
                ast.Nonlocal,
                ast.Import,
                ast.ImportFrom,
                ast.MatchAs,
                ast.MatchStar,
                ast.MatchMapping,
                ast.ExceptHandler,
                ast.Yield,
                ast.YieldFrom,
                ast.Starred,
            ),
        ):
            return (), ()
    producers, observed = {}, []

    def call(value):
        raw = qualified(value.func) if isinstance(value, ast.Call) else ""
        if not raw or stores[raw.partition(".")[0]]:
            return ""
        return bind(raw, imported, owner)

    for index, statement in enumerate(node.body):
        if not isinstance(statement, ast.Assign) or len(statement.targets) != 1:
            continue
        target = statement.targets[0]
        if not (factory := call(statement.value)):
            continue
        if isinstance(target, ast.Name) and stores[target.id] == 1:
            producers[target.id] = (factory, -1, 0)
        elif isinstance(target, (ast.Tuple, ast.List)) and all(isinstance(item, ast.Name) for item in target.elts):
            for position, item in enumerate(target.elts):
                if stores[item.id] != 1:
                    continue
                producers[item.id] = (factory, position, len(target.elts))
                for later in node.body[index + 1 :]:
                    if isinstance(later, DEFS):
                        continue
                    for use in own_scope(later):
                        if isinstance(use, ast.Call) and isinstance(use.func, ast.Attribute):
                            if isinstance(use.func.value, ast.Name) and use.func.value.id == item.id:
                                observed.append((factory, position, len(target.elts), use.func.attr))
    returns = [item for item in own_scope(node) if isinstance(item, ast.Return)]
    result = ()
    if len(returns) == 1 and returns[0] is node.body[-1] and isinstance(returns[0].value, (ast.Tuple, ast.List)):
        result = tuple(
            producers.get(item.id, ("", -1, 0)) if isinstance(item, ast.Name) else (call(item), -1, 0)
            for item in returns[0].value.elts
        )
    return result, tuple(observed)


def direct_function_bindings(tree, owner):
    """同じモジュールの関数と明示from importの単一名だけを候補にする。"""
    bindings, counts = {}, defaultdict(int)
    for statement in tree.body:
        if isinstance(statement, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            counts[statement.name] += 1
            if isinstance(statement, (ast.FunctionDef, ast.AsyncFunctionDef)):
                bindings[statement.name] = owner + "." + statement.name
            continue
        for item in own_scope(statement):
            if isinstance(item, ast.Name) and isinstance(item.ctx, (ast.Store, ast.Del)):
                counts[item.id] += 1
            elif isinstance(item, (ast.Import, ast.ImportFrom)):
                for name in item.names:
                    if name.name == "*":
                        return {}
                    counts[name.asname or name.name.split(".")[0]] += 1
        if isinstance(statement, ast.ImportFrom):
            bindings.update(import_bindings([statement], owner.rpartition(".")[0]))
        elif isinstance(statement, (ast.If, ast.Try, ast.With, ast.For, ast.While, ast.Match)):
            # 条件付きの名前束縛の可能性がある場合は新しい必須候補へ昇格しない。
            for item in ast.walk(statement):
                if isinstance(item, (*DEFS, ast.MatchAs, ast.MatchStar, ast.MatchMapping, ast.ExceptHandler)):
                    name = getattr(item, "name", None) or getattr(item, "rest", None)
                    if name:
                        counts[name] += 1
    return {name: target for name, target in bindings.items() if counts[name] == 1}


def direct_function_calls(node, bindings):
    """名前のshadowや反射・型推定を使わない明示呼出だけを取り出す。"""
    if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        return set()
    local = set()
    for item in ast.walk(node):
        if item is node:
            continue
        if isinstance(item, (*DEFS, ast.Lambda, ast.Import, ast.ImportFrom, ast.Global, ast.Nonlocal)):
            return set()
        if isinstance(item, ast.arg):
            local.add(item.arg)
        elif isinstance(item, ast.Name) and isinstance(item.ctx, (ast.Store, ast.Del)):
            local.add(item.id)
        elif isinstance(item, (ast.MatchAs, ast.MatchStar, ast.MatchMapping, ast.ExceptHandler)):
            local.add(getattr(item, "name", None) or getattr(item, "rest", None))
    return {
        bindings[item.func.id]
        for statement in node.body
        for item in own_scope(statement)
        if isinstance(item, ast.Call)
        and isinstance(item.func, ast.Name)
        and item.func.id in bindings
        and item.func.id not in local
    }


def scan(path, source):
    """ASTの定義単位の指紋と、実際に現れる参照・HTTP登録を取り出す。"""
    tree = ast.parse(source)
    owner = module_name(path)
    package = owner.rpartition(".")[0]
    outer = import_bindings(tree.body, package)
    direct_bindings = direct_function_bindings(tree, owner)
    path_bindings = {}
    lines = source.splitlines()
    for assignment in tree.body:
        if isinstance(assignment, (ast.Assign, ast.AnnAssign)):
            targets = assignment.targets if isinstance(assignment, ast.Assign) else [assignment.target]
            if value := static_path(assignment.value, path_bindings, path):
                for target in targets:
                    if isinstance(target, ast.Name):
                        path_bindings[target.id] = value
    constants = literal_assignments(tree.body)
    result = {}
    classes = {}
    routes = {}

    def register(name, node, cls=None):
        walked = list(package_walk(node))
        local_nodes = list(own_scope(node))
        imported = outer | import_bindings(walked, package)
        bindings = dict(imported)
        if cls:
            bindings["self"] = owner + "." + cls
            bindings["cls"] = owner + "." + cls
        args = []
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for arg in (*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs):
                args.append(arg.arg)
                if annotation := qualified(arg.annotation):
                    bindings[arg.arg] = bind(annotation, bindings, owner)
        for assignment in walked:
            if isinstance(assignment, (ast.Assign, ast.AnnAssign)):
                targets = assignment.targets if isinstance(assignment, ast.Assign) else [assignment.target]
                value = assignment.value
                raw = qualified(value.func) if isinstance(value, ast.Call) else qualified(value)
                # Class(...)やalias=Classの静的な結び付けだけを候補として用いる。
                if raw:
                    for target in targets:
                        if isinstance(target, ast.Name):
                            bindings[target.id] = bind(raw, bindings, owner)
        refs, literals, dom_ids, import_refs = set(), set(), set(), set()
        dom_params, dom_calls, call_arguments = set(), [], []
        # 文脈管理関数の明示的なyield型だけを使い、名前がdbという理由では型を推定しない。
        contexts = defaultdict(set)
        reassigned = set()
        for assignment in walked:
            if isinstance(assignment, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
                targets = assignment.targets if isinstance(assignment, ast.Assign) else [assignment.target]
                reassigned.update(target.id for target in targets if isinstance(target, ast.Name))
            if isinstance(assignment, (ast.With, ast.AsyncWith)):
                for item in assignment.items:
                    if isinstance(item.optional_vars, ast.Name) and isinstance(item.context_expr, ast.Call):
                        raw = qualified(item.context_expr.func)
                        contexts[item.optional_vars.id].add(bind(raw, bindings, owner) if raw else "")
        assignments, constructor_fields = defaultdict(set), {}
        returns, fixture_calls = set(), set()
        for item in local_nodes:
            if isinstance(item, ast.Call):
                target = qualified(item.func)
                if target:
                    target = bind(target, bindings, owner)
                    call_arguments.append(
                        (
                            target,
                            [
                                bind(raw, bindings, owner)
                                if (raw := qualified(arg.func) if isinstance(arg, ast.Call) else qualified(arg))
                                else ""
                                for arg in item.args
                            ],
                        )
                    )
                    dom_calls.append(
                        (
                            target,
                            [
                                arg.value if isinstance(arg, ast.Constant) and isinstance(arg.value, str) else None
                                for arg in item.args
                            ],
                        )
                    )
            if isinstance(item, ast.Return):
                raw = qualified(item.value.func) if isinstance(item.value, ast.Call) else qualified(item.value)
                returns.add(bind(raw, bindings, owner) if raw else "")
            if isinstance(item, (ast.Return, ast.Yield, ast.YieldFrom)) and isinstance(item.value, ast.Call):
                arguments = []
                for arg in item.value.args:
                    raw = qualified(arg.func) if isinstance(arg, ast.Call) else qualified(arg)
                    arguments.append(bind(raw, bindings, owner) if raw else "")
                target = qualified(item.value.func)
                if target:
                    fixture_calls.add((bind(target, bindings, owner), tuple(arguments)))
            if cls and isinstance(item, ast.Assign):
                for target in item.targets:
                    if isinstance(target, (ast.Tuple, ast.List)) and isinstance(item.value, (ast.Tuple, ast.List)):
                        pairs = zip(target.elts, item.value.elts)
                    else:
                        pairs = [(target, item.value)]
                    for field, value in pairs:
                        raw = qualified(field)
                        if not raw.startswith("self.") or raw.count(".") != 1:
                            continue
                        if isinstance(value, ast.Constant) and value.value is None:
                            continue
                        field = owner + "." + cls + "." + raw.split(".")[1]
                        if name.endswith(".__init__") and isinstance(value, ast.Name) and value.id in args[1:]:
                            constructor_fields[field] = args.index(value.id) - 1
                            continue
                        ref = qualified(value.func) if isinstance(value, ast.Call) else qualified(value)
                        assignments[field].add(bind(ref, bindings, owner) if ref else "")
        for use in walked:
            if isinstance(use, (ast.Name, ast.Attribute)) and isinstance(use.ctx, ast.Load):
                raw = qualified(use)
                if not raw and isinstance(use, ast.Attribute) and isinstance(use.value, ast.Call):
                    # Class(...).method の明示された受け手。lookupが既知の型/戻り型を確認する。
                    if receiver := qualified(use.value.func):
                        raw = receiver + "." + use.attr
                if raw:
                    ref = bind(raw, bindings, owner)
                    refs.add(ref)
                    head = raw.partition(".")[0]
                    if head in imported and imported[head] == bindings.get(head):
                        import_refs.add(ref)
            if isinstance(use, ast.Constant) and isinstance(use.value, str):
                literals.add(use.value)
            if isinstance(use, ast.Call) and (
                control_name := bind(qualified(use.func), bindings, owner)
            ).startswith(("puepy.t.", "components.controls.", "components.ui.")):
                role = {
                    "puepy.t.button": "button",
                    "puepy.t.a": "link",
                    "components.controls.view_button": "button",
                    "components.controls.edit_button": "button",
                    "components.controls.remove_button": "button",
                    "components.ui.button": "button",
                    "components.ui.link": "link",
                }.get(control_name)
                if role and use.args:
                    label = use.args[0]
                    if isinstance(label, ast.Constant) and isinstance(label.value, str):
                        dom_ids.add("role:" + role + ":" + label.value)
                    if isinstance(label, ast.Name) and label.id in args:
                        dom_params.add(("role:" + role + ":", args.index(label.id)))
                for keyword in use.keywords:
                    if keyword.arg == "id":
                        if isinstance(keyword.value, ast.Constant) and isinstance(keyword.value.value, str):
                            dom_ids.add(keyword.value.value)
                        if isinstance(keyword.value, ast.Name) and keyword.value.id in args:
                            dom_params.add(("", args.index(keyword.value.id)))
                    if keyword.arg is None and isinstance(keyword.value, ast.Dict):
                        for key, value in zip(keyword.value.keys, keyword.value.values, strict=True):
                            if (
                                isinstance(key, ast.Constant)
                                and key.value == "id"
                                and isinstance(value, ast.Constant)
                            ):
                                if isinstance(value.value, str):
                                    dom_ids.add(value.value)
        fixtures = False
        yielded, context_yields = set(), set()
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            fixtures = fixture(node)
            if any(
                bind(qualified(decorator.func if isinstance(decorator, ast.Call) else decorator), bindings, owner)
                in {"contextlib.contextmanager", "contextlib.asynccontextmanager"}
                for decorator in node.decorator_list
            ):
                for item in local_nodes:
                    if isinstance(item, (ast.Yield, ast.YieldFrom)):
                        raw = qualified(item.value.func) if isinstance(item.value, ast.Call) else ""
                        context_yields.add(bind(raw, bindings, owner) if raw else "")
            if fixtures:
                for item in walked:
                    if isinstance(item, (ast.Return, ast.Yield, ast.YieldFrom)) and isinstance(
                        item.value, ast.Call
                    ):
                        if raw := qualified(item.value.func):
                            yielded.add(bind(raw, bindings, owner))
            if path.startswith("packages/backend/"):
                if name == "register":
                    for statement in node.body:
                        registration = statement.value if isinstance(statement, ast.Expr) else None
                        if (
                            not isinstance(registration, ast.Call)
                            or qualified(registration.func) != "app.add_api_route"
                        ):
                            continue
                        if len(registration.args) != 2:
                            continue
                        key, endpoint = registration.args
                        methods = next((kw.value for kw in registration.keywords if kw.arg == "methods"), None)
                        if (
                            isinstance(key, ast.Constant)
                            and isinstance(key.value, str)
                            and isinstance(endpoint, ast.Name)
                            and isinstance(methods, ast.List)
                        ):
                            for verb in methods.elts:
                                if (
                                    isinstance(verb, ast.Constant)
                                    and isinstance(verb.value, str)
                                    and verb.value.lower() in METHODS
                                ):
                                    routes[verb.value.upper() + " " + key.value] = owner + "." + endpoint.id
                                    refs.add(owner + "." + endpoint.id)
                for decorator in node.decorator_list:
                    if isinstance(decorator, ast.Call) and decorator.args:
                        target = qualified(decorator.func).split(".")
                        arg = decorator.args[0]
                        if (
                            len(target) == 2
                            and target[0] == "app"
                            and target[1] in METHODS
                            and isinstance(arg, ast.Constant)
                            and isinstance(arg.value, str)
                        ):
                            routes[target[1].upper() + " " + arg.value] = owner + "." + name
        refs.update(inline_python_refs(walked, bindings, owner))
        reads, fragments, names = source_references(walked, path_bindings, path)
        result[owner + "." + name] = dict(
            path=path,
            symbol=name,
            fingerprint=fingerprint(node),
            refs=refs,
            import_refs=import_refs,
            python_modules=runpy_modules(walked, bindings, owner),
            literals=literals,
            args=args,
            fixture=fixtures,
            fixture_type=next(iter(yielded)) if len(yielded) == 1 else None,
            context_type=next(iter(context_yields)) if len(context_yields) == 1 else None,
            return_type=next(iter(returns)) if len(returns) == 1 else None,
            fixture_call=next(iter(fixture_calls)) if fixtures and len(fixture_calls) == 1 else None,
            assignments=assignments,
            constructor_fields=constructor_fields,
            contexts={
                owner + "." + target: next(iter(values))
                for target, values in contexts.items()
                if len(values) == 1 and target not in reassigned
            },
            dom_ids=dom_ids,
            dom_params=dom_params,
            dom_calls=dom_calls,
            call_arguments=call_arguments,
            source_reads=reads,
            source_fragments=fragments,
            source_names=names,
            source_hash_reads=source_identity_paths(walked, constants, bindings, owner),
            tuple_flow=tuple_flow(node, imported, owner),
            direct_calls=direct_function_calls(node, direct_bindings) if cls is None else set(),
            direct_function=cls is None and isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)),
            text="\n".join(lines[node.lineno - 1 : node.end_lineno]) if getattr(node, "lineno", None) else "",
        )

    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            # クラス宣言の属性と各メソッドを個別にする。無関係なメソッドの変更は全メソッド変更としない。
            header = ast.ClassDef(
                name=node.name,
                bases=node.bases,
                keywords=node.keywords,
                decorator_list=node.decorator_list,
                body=[item for item in node.body if not isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))],
                type_params=node.type_params,
            )
            register(node.name, header)
            classes[owner + "." + node.name] = [
                bind(raw, outer, owner) for base in node.bases if (raw := qualified(base))
            ]
            for method in node.body:
                if isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    register(node.name + "." + method.name, method, node.name)
                    # Pydanticの明示的に登録された検査だけ。普通のメソッドや任意のデコレーターは含めない。
                    if any(
                        bind(qualified(dec.func if isinstance(dec, ast.Call) else dec), outer, owner)
                        in {
                            "pydantic.model_validator",
                            "pydantic.field_validator",
                            "pydantic.model_serializer",
                            "pydantic.field_serializer",
                            "pydantic.computed_field",
                        }
                        for dec in method.decorator_list
                    ):
                        result[owner + "." + node.name]["refs"].add(owner + "." + node.name + "." + method.name)
            if owner + "." + node.name + ".__init__" in result:
                result[owner + "." + node.name]["refs"].add(owner + "." + node.name + ".__init__")
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            register(node.name, node)
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            for target in node.targets if isinstance(node, ast.Assign) else [node.target]:
                if isinstance(target, ast.Name):
                    register(target.id, node)
    entrypoints = set()
    for node in tree.body:
        if (
            isinstance(node, ast.If)
            and isinstance(node.test, ast.Compare)
            and isinstance(node.test.left, ast.Name)
            and node.test.left.id == "__name__"
            and len(node.test.ops) == 1
            and isinstance(node.test.ops[0], ast.Eq)
            and isinstance(node.test.comparators[0], ast.Constant)
            and node.test.comparators[0].value == "__main__"
        ):
            for statement in node.body:
                for use in ast.walk(statement):
                    if isinstance(use, ast.Call) and (raw := qualified(use.func)):
                        entrypoints.add(bind(raw, outer, owner))
    return result, classes, routes, {owner + "." + name: ref for name, ref in outer.items()}, entrypoints


def all_files(sha, git):
    files = {}
    for row in git(
        "ls-tree",
        "-r",
        sha,
        "--",
        "packages",
        "tests",
        "conftest.py",
        "deploy",
        ".github/workflows",
        "Taskfile.yml",
    ).splitlines():
        metadata, path = row.split("\t", 1)
        files[path] = metadata.split()[-1]
    return files


@lru_cache(maxsize=2048)
def scanned(path, blob):
    from packages.tools.ci.history import git

    return scan(path, git("cat-file", "blob", blob))


@lru_cache(maxsize=2048)
def blob_text(blob):
    from packages.tools.ci.history import git

    return git("cat-file", "blob", blob)


@lru_cache(maxsize=32768)
def asset_candidates(texts, path):
    import posixpath

    result = set()
    directory = posixpath.dirname(path)
    for text in texts:
        for token in re.findall(r"[\w./@-]+", text):
            if "/" not in token and posixpath.splitext(token)[1] not in ASSETS:
                continue
            token = token.removeprefix("/")
            options = {posixpath.normpath(token), posixpath.normpath(posixpath.join(directory, token))}
            if not posixpath.splitext(token)[1]:
                options |= {name + suffix for name in options for suffix in (".cjs", ".js", ".json")}
            result.update(options)
    return result


def asset_targets(texts, path, known):
    return asset_candidates(tuple(sorted(texts)), path) & known


@lru_cache(maxsize=1024)
def fixture_scopes(path):
    return (
        module_name(path),
        *(module_name(str(parent / "conftest.py")) for parent in PurePosixPath(path).parents),
    )


@lru_cache(maxsize=1024)
def catalog_blob(blob):
    try:
        catalog = read_catalog(blob_text(blob))
        ids = [cid for record in catalog.values() for cid in record["conditions"]]
        return catalog if len(ids) == len(set(ids)) else None
    except AttributeError, SyntaxError, KeyError, TypeError, ValueError:
        return None


def shared_browser_models(files):
    blob = files.get("packages/tools/build_frontend.py")
    if not blob:
        return set()
    try:
        tree = ast.parse(blob_text(blob))
    except SyntaxError, UnicodeError:
        return set()
    paths = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            target = node.targets[0].id
            if target == "SHARED_MODELS" and isinstance(node.value, (ast.Tuple, ast.List)):
                return {
                    paths[item.id]
                    for item in node.value.elts
                    if isinstance(item, ast.Name) and item.id in paths and paths[item.id] in files
                }
            if value := static_path(node.value, paths):
                if value.startswith("packages/model/src/") and value.endswith(".py"):
                    paths[target] = value
    return set()


@lru_cache(maxsize=3)
def collect(sha):
    from packages.tools.ci.history import git

    files = all_files(sha, git)
    nodes, classes, routes, aliases, entrypoints = {}, {}, {}, {}, {}
    errors = []
    for path, blob in files.items():
        if not path.endswith(".py"):
            continue
        try:
            definitions, parents, operations, imports, entry = scanned(path, blob)
        except (SyntaxError, UnicodeError, ValueError) as exc:
            errors.append(f"{path}: {type(exc).__name__}")
            continue
        nodes.update(definitions)
        classes.update(parents)
        routes.update(operations)
        aliases.update(imports)
        entrypoints[module_name(path)] = entry
    short_candidates = defaultdict(set)
    # ブラウザー向け配布コピーが明示された正本だけを短名で参照する。
    # 同じ短名が複数あるときは曖昧なままとする。
    shared = shared_browser_models(files)
    for path in files:
        if (path.startswith(BROWSER) and path.endswith(".py")) or path in shared:
            full = module_name(path)
            ref = module_name(path.removeprefix(BROWSER)) if path.startswith(BROWSER) else full.rsplit(".", 1)[-1]
            short_candidates[ref].add(full)
    short = {name: next(iter(values)) for name, values in short_candidates.items() if len(values) == 1}
    assets = {
        path: blob
        for path, blob in files.items()
        if not path.endswith(".py")
        and (path.startswith(("tests/", "packages/", "deploy/", ".github/workflows/")) or path == "Taskfile.yml")
    }
    edges = defaultdict(set)
    field_types = {}

    def lookup(ref, trail=()):
        prefix = ref
        while prefix:
            if prefix in short:
                ref = short[prefix] + ref[len(prefix) :]
                break
            prefix = prefix.rpartition(".")[0]
        if ref in nodes:
            return ref
        # 明示importで再公開された名前だけを辿る。関数名の一致だけでは辿らない。
        if ref in trail:
            return None
        parts = ref.split(".")
        for end in range(len(parts), 0, -1):
            prefix = ".".join(parts[:end])
            if prefix in aliases:
                replacement = ".".join([aliases[prefix], *parts[end:]])
                return lookup(replacement, (*trail, ref))
        owner, _dot, method = ref.rpartition(".")
        if owner and owner not in trail:
            if owner in field_types:
                return lookup(field_types[owner] + "." + method, (*trail, owner))
            if owner in nodes and (returned := nodes[owner]["return_type"]):
                if (constructor := lookup(returned, (*trail, owner))) in classes:
                    return lookup(constructor + "." + method, (*trail, owner))
        if owner in classes and owner not in trail:
            for parent in classes[owner]:
                if found := lookup(parent + "." + method, (*trail, owner)):
                    return found
        return None

    assigned_fields = defaultdict(set)
    constructor_fields = {}
    for entry in nodes.values():
        for field, refs in entry["assignments"].items():
            assigned_fields[field].update(lookup(ref) for ref in refs)
        constructor_fields.update(entry["constructor_fields"])
    for field, types in assigned_fields.items():
        if len(types) == 1 and (known_type := next(iter(types))) in classes:
            field_types[field] = known_type

    def context_bindings(entry):
        result = {}
        for variable, factory in entry["contexts"].items():
            if (factory_node := lookup(factory)) and (returned := nodes[factory_node]["context_type"]):
                if (constructor := lookup(returned)) in classes:
                    result[variable] = constructor
        return result

    def known_type(ref, trail=()):
        candidate = lookup(ref)
        if candidate in classes:
            return candidate
        if candidate in nodes and candidate not in trail and (returned := nodes[candidate]["return_type"]):
            return known_type(returned, (*trail, candidate))
        return None

    def tuple_type(factory, position, count, trail=()):
        target = lookup(factory)
        if position == -1:
            return target if target in classes else None
        if target not in nodes or target in trail:
            return None
        items, _observed = nodes[target]["tuple_flow"]
        if count != len(items) or position >= len(items):
            return None
        producer, slot, arity = items[position]
        return tuple_type(producer, slot, arity, (*trail, target)) if producer else None

    # 引数型は明示された単一の静的呼出からだけ結ぶ。可変の呼出・曖昧な複数呼出は展開しない。
    callsites = defaultdict(list)
    for entry in nodes.values():
        contexts = context_bindings(entry)
        for target, arguments in entry["call_arguments"]:
            if (
                (callee := lookup(target)) in nodes
                and callee not in classes
                and "." not in nodes[callee]["symbol"]
            ):
                callsites[callee].append([contexts.get(ref) or known_type(ref) for ref in arguments])
    parameter_types = {}
    for callee, calls in callsites.items():
        if len(calls) != 1:
            continue
        entry = nodes[callee]
        owner = module_name(entry["path"])
        parameter_types[callee] = {
            owner + "." + parameter: kind for parameter, kind in zip(entry["args"], calls[0]) if kind in classes
        }

    def visitor_dispatch(ref):
        owner, _, method = ref.rpartition(".")
        # NodeVisitorの明示的なvisit呼出だけがvisit_*を動的に選ぶ。
        if method not in {"visit", "generic_visit"} or not set(classes.get(owner, ())) & {
            "ast.NodeVisitor",
            "ast.NodeTransformer",
        }:
            return set()
        return {node for node in nodes if node.startswith(owner + ".visit_") and node.count(".") == ref.count(".")}

    for key, entry in nodes.items():
        bindings = parameter_types.get(key, {}) | context_bindings(entry)
        owner = module_name(entry["path"])
        if entry["symbol"].startswith("test_") or entry["fixture"]:
            for arg in entry["args"]:
                for fixture_owner in fixture_scopes(entry["path"]):
                    ref = fixture_owner + "." + arg
                    found = nodes.get(ref)
                    if found and found["fixture"]:
                        edges[key].add(ref)
                        if found["fixture_type"]:
                            prefix = owner + "." + arg
                            bindings[prefix] = found["fixture_type"]
                            if found["fixture_call"]:
                                factory, arguments = found["fixture_call"]
                                if (constructor := lookup(factory)) in classes:
                                    contexts = context_bindings(found)
                                    for field, position in constructor_fields.items():
                                        if field.rpartition(".")[0] == constructor and position < len(arguments):
                                            value = arguments[position]
                                            kind = contexts.get(value) or lookup(value)
                                            if kind in classes:
                                                bindings[prefix + "." + field.rsplit(".", 1)[-1]] = kind
                        break
        for ref in entry["refs"]:
            for prefix in sorted(bindings, key=len, reverse=True):
                target = bindings[prefix]
                if ref == prefix or ref.startswith(prefix + "."):
                    ref = target + ref[len(prefix) :]
                    break
            if found := lookup(ref):
                edges[key].add(found)
            edges[key].update(visitor_dispatch(ref))
        for factory, position, count, method in entry["tuple_flow"][1]:
            if (kind := tuple_type(factory, position, count)) and (found := lookup(kind + "." + method)):
                edges[key].add(found)
        edges[key].update(asset_targets(entry["literals"], entry["path"], assets.keys()))
        for module in entry["python_modules"]:
            edges[key].update(target for ref in entrypoints.get(module, ()) if (target := lookup(ref)))
    definitions_by_path = defaultdict(dict)
    for key, entry in nodes.items():
        definitions_by_path[entry["path"]][key] = entry
    source_edges = defaultdict(set)
    for key, entry in nodes.items():
        for path in entry["source_reads"]:
            if path in assets:
                edges[key].add(path)
            definitions = definitions_by_path.get(path, {})
            for name in entry["source_names"].get(path, ()):
                matches = [
                    target
                    for target, definition in definitions.items()
                    if definition["symbol"].rsplit(".", 1)[-1] == name
                ]
                if len(matches) == 1:
                    source_edges[key].update(matches)
            for fragment in entry["source_fragments"].get(path, ()):
                matches = [target for target, definition in definitions.items() if fragment in definition["text"]]
                if len(matches) == 1:
                    source_edges[key].update(matches)
        for path in entry["source_hash_reads"]:
            source_edges[key].update(definitions_by_path.get(path, {}))
            if path in assets:
                source_edges[key].add(path)
    known = assets.keys()
    for path, blob in assets.items():
        if PurePosixPath(path).suffix not in ASSETS:
            continue
        try:
            source = blob_text(blob)
        except UnicodeError:
            continue
        edges[path].update(asset_targets((source,), path, known))
        if path.startswith("tests/e2e/") and path.endswith(".cjs"):
            for module in cjs_python_modules(blob):
                edges[path].update(target for ref in entrypoints.get(module, ()) if (target := lookup(ref)))
    catalog_path = files.get("packages/tools/ci/registry.py") or files.get("packages/tools/ci/conditions.json")
    catalog = catalog_blob(catalog_path) if catalog_path else None
    # ASTが同じでも、その定義が実際に参照する明示import先の変更は取り落とさない。
    hashes = {
        key: hashlib.sha256(
            (
                entry["fingerprint"]
                + json.dumps([(ref, lookup(ref)) for ref in sorted(entry["import_refs"])], ensure_ascii=False)
            ).encode()
        ).hexdigest()
        for key, entry in nodes.items()
    } | assets
    browser_edges = registered_captures(assets, definitions_by_path)
    if scope_conditions := registered_fixture_scope(files, catalog):
        browser_edges["tests.e2e.server.browser_actor"].update(scope_conditions)
    browser_sources = browser_operation_sources(assets, definitions_by_path)
    return nodes, edges, routes, catalog, hashes, errors, source_edges, browser_edges, browser_sources


@lru_cache(maxsize=512)
def cjs_references(blob):
    source = blob_text(blob)
    # 固定撮影IDが同じ呼出の引数に存在し、引用された要素も明示される場合だけ。
    # 変数によるID構築・別関数のセレクタ・曖昧な変数束縛は展開しない。
    lines = [line for line in source.splitlines() if not line.lstrip().startswith(("//", "*"))]
    bindings = defaultdict(set)
    for line in lines:
        if match := re.search(r"\bconst\s+(\w+)\s*=\s*\w+\.locator\(\s*[\"']#([\w-]+)[\"']\s*\)\s*;", line):
            bindings[match.group(1)].add(match.group(2))
    captures = defaultdict(set)
    for line in lines:
        if match := re.search(r"\bawait\s+capture(?:On)?\s*\(([^;]*)\)\s*;?\s*$", line):
            args = [value.strip() for value in match.group(1).split(",")]
            selectors = set()
            for arg in args:
                if len(bindings.get(arg, ())) == 1:
                    selectors.update(bindings[arg])
                elif direct := re.fullmatch(r"\w+\.locator\(\s*[\"']#([\w-]+)[\"']\s*\)", arg):
                    selectors.add(direct.group(1))
            for arg in args:
                if literal := re.fullmatch(r"[\"']([\w-]+)[\"']", arg):
                    captures[literal.group(1)].update(selectors)
    return captures


def registered_fixture_scope(files, catalog):
    """固定の合成actor供給と、同じキーを使う再送検査の明示登録だけを候補にする。"""
    paths = (
        "tests/e2e/server.py",
        "packages/tools/testing/browser_contract.py",
        "packages/tools/testing/draft_retry99.py",
    )
    expected = {
        "QA-176": "test_personal_draft_retry_http",
        "QA-232": "test_personal_draft_response_consistency",
    }
    conditions = (catalog or {}).get("QA", {}).get("conditions", {})
    if any(conditions.get(cid) != name for cid, name in expected.items()):
        return set()
    if not all(path in files for path in paths):
        return set()
    try:
        server, contract, retry = (ast.parse(blob_text(files[path])) for path in paths)
    except SyntaxError, UnicodeError, ValueError:
        return set()

    def single(nodes, name):
        matches = [node for node in nodes if isinstance(node, DEFS) and node.name == name]
        return matches[0] if len(matches) == 1 else None

    def exact(nodes, source):
        expected_shape = fingerprint(ast.parse(source).body[0])
        return sum(fingerprint(node) == expected_shape for node in nodes) == 1

    def expression(node, source):
        return fingerprint(node) == fingerprint(ast.parse(source, mode="eval").body)

    def key_count(node):
        return sum(
            isinstance(item, ast.Constant) and item.value == "fumitsugi.test.actor" for item in ast.walk(node)
        )

    def unique_bindings(node, names):
        count = defaultdict(int)
        for item in ast.walk(node):
            if isinstance(item, ast.alias):
                if item.name == "*":
                    return False
                count[item.asname or item.name.split(".")[0]] += 1
            elif isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                count[item.name] += 1
            elif isinstance(item, ast.Name) and isinstance(item.ctx, (ast.Store, ast.Del)):
                count[item.id] += 1
            elif isinstance(item, ast.arg):
                count[item.arg] += 1
            elif isinstance(item, (ast.ExceptHandler, ast.MatchAs, ast.MatchStar)):
                count[item.name] += 1
            elif isinstance(item, ast.MatchMapping):
                count[item.rest] += 1
            elif isinstance(item, (ast.Global, ast.Nonlocal)):
                for name in item.names:
                    count[name] += 1
        return all(count[name] == 1 for name in names)

    # 条件付きimport・同名定義・shadow・代入も含め、固定名の束縛が一意でなければ推測しない。
    if not (
        unique_bindings(server, {"app", "principal", "TestClient", "observe", "browser_actor"})
        and unique_bindings(contract, {"DRAFT_RETRY_ACTIONS", "draft_retry_query", "draft_retry_rows"})
        and unique_bindings(retry, {"query_shape", "checked_actions", "report_rows"})
    ):
        return set()

    actor = single(server.body, "browser_actor")
    observe = single(contract.body, "observe")
    report = single(contract.body, "report")
    shape = single(retry.body, "query_shape")
    receipt = single(retry.body, "report_rows")
    if not all((actor, observe, report, shape, receipt)):
        return set()
    server_imports = import_bindings(server.body, "tests.e2e")
    if (
        server_imports.get("app") != "packages.backend.src.api.app"
        or server_imports.get("principal") != "packages.backend.src.api.principal"
        or server_imports.get("TestClient") != "fastapi.testclient.TestClient"
        or key_count(server) != 1
        or sum(qualified(node) == "app.dependency_overrides" for node in ast.walk(server)) != 1
        or not exact(actor.body[-2:-1], 'request.scope["fumitsugi.test.actor"] = account[0]')
        or not exact(actor.body[-1:], "return account")
        or not exact(server.body, "app.dependency_overrides[principal] = browser_actor")
    ):
        return set()
    recording = [
        node
        for node in server.body
        if isinstance(node, ast.If) and expression(node.test, 'os.environ.get("RECORD_BROWSER") == "1"')
    ]
    if len(recording) != 1 or not (
        exact(recording[0].body, "from packages.tools.testing.browser_contract import observe")
        and exact(recording[0].body, "api = TestClient(observe(app))")
    ):
        return set()

    imported = import_bindings(contract.body, "packages.tools.testing")
    prefix = "packages.tools.testing.draft_retry99."
    if any(
        imported.get(alias) != prefix + name
        for alias, name in (
            ("DRAFT_RETRY_ACTIONS", "ACTIONS"),
            ("draft_retry_query", "query_shape"),
            ("draft_retry_rows", "report_rows"),
        )
    ):
        return set()
    middleware = single(observe.body, "middleware")
    if middleware is None or not exact(observe.body[-1:], "return middleware"):
        return set()
    guarded = [node for node in middleware.body if isinstance(node, ast.Try)]
    if len(guarded) != 1 or not exact(guarded[0].body[:1], "await app(scope, receive, emit)"):
        return set()
    routes = [
        node for node in guarded[0].body if isinstance(node, ast.If) and expression(node.test, "route and status")
    ]
    if len(routes) != 1 or not exact(
        routes[0].body, 'action = dict(scope["headers"]).get(b"x-test-action", b"").decode("ascii")'
    ):
        return set()
    action_guards = [
        node for node in routes[0].body if isinstance(node, ast.If) and expression(node.test, "action")
    ]
    if len(action_guards) != 1:
        return set()
    branches = [node for node in action_guards[0].body if isinstance(node, ast.If)]
    # 辞書・動的dispatchや別の条件で消費する場合は、候補を推測しない。
    matching, writer = [], []
    for node in branches:
        while isinstance(node, ast.If):
            if expression(node.test, "action in DRAFT_RETRY_ACTIONS"):
                matching.append(node)
            if expression(node.test, "action in WRITER_JOURNEY_ACTIONS"):
                writer.append(node)
            node = node.orelse[0] if len(node.orelse) == 1 else None
    if (
        len(matching) != 1
        or len(matching[0].body) != 1
        or not exact(matching[0].body, 'query = draft_retry_query(query, scope.get("fumitsugi.test.actor"))')
    ):
        return set()

    # 別業務の同じactor供給利用は固定分岐と一意のimportに限定し、再送への対応を増やさない。
    if key_count(contract) != 1 and not (
        key_count(contract) == 2
        and len(writer) == 1
        and len(writer[0].body) == 1
        and exact(writer[0].body, 'query = writer_journey_query(query, scope.get("fumitsugi.test.actor"), action)')
        and unique_bindings(contract, {"WRITER_JOURNEY_ACTIONS", "writer_journey_query"})
        and imported.get("WRITER_JOURNEY_ACTIONS") == "packages.tools.testing.writer_journey99.ACTIONS"
        and imported.get("writer_journey_query") == "packages.tools.testing.writer_journey99.query_shape"
    ):
        return set()

    # 同じ固定操作集合について、実通信と検査の報告・条件名を照合する。文字列だけでは結ばない。
    if not (
        exact(
            report.body, 'draft_retry_checks = [row for row in checks if row.get("action") in DRAFT_RETRY_ACTIONS]'
        )
        and exact(report.body, "rows.extend(draft_retry_rows(events, draft_retry_checks))")
        and exact(retry.body, "ACTIONS = {LOST: Counter({PUT: 1}), REPLAY: Counter({PUT: 2})}")
        and exact(retry.body, 'LOST = "draft-response-lost99"')
        and exact(retry.body, 'REPLAY = "draft-response-replay99"')
        and exact(receipt.body[:1], "checked_actions(events, checks)")
        and len(shape.body) == 2
        and isinstance(shape.body[0], ast.If)
        and expression(shape.body[0].test, 'query != "" or actor != "writer"')
        and len(shape.body[0].body) == 1
        and isinstance(shape.body[0].body[0], ast.Raise)
        and exact(shape.body[-1:], "return query")
    ):
        return set()
    registrations = [
        node
        for node in ast.walk(report)
        if isinstance(node, ast.Call)
        and qualified(node.func) == "route_coverage_rows"
        and len(node.args) == 4
        and isinstance(node.args[-1], ast.Tuple)
        and any(
            expression(row, '("個人下書き再送（QA-176・QA-232）", DRAFT_RETRY_ACTIONS)')
            for row in node.args[-1].elts
        )
    ]
    if len(registrations) != 1:
        return set()
    return {(cid, "当時の合成actor供給・固定再送検査") for cid in expected}


def registered_captures(assets, definitions_by_path):
    browser_edges = defaultdict(set)
    if "tests/e2e/screens.json" not in assets:
        return browser_edges
    try:
        captions = json.loads(blob_text(assets["tests/e2e/screens.json"]))
    except ValueError, UnicodeError:
        return browser_edges
    if not isinstance(captions, dict):
        return browser_edges
    ids = {
        key: match.group(1)
        for key, label in captions.items()
        if isinstance(label, str) and (match := re.match(r"^([A-Z]+-[0-9]{3})[：:]", label))
    }
    # 撮影IDを渡す同じ呼出に明示された要素だけを候補に結び付ける。
    element_symbols = defaultdict(set)
    for source, definitions in definitions_by_path.items():
        if source.startswith(BROWSER):
            for symbol, entry in definitions.items():
                for literal in entry["literals"]:
                    element_symbols[literal].add(symbol)
    for path, blob in assets.items():
        if not path.startswith("tests/e2e/") or not path.endswith(".cjs"):
            continue
        for capture, selectors in cjs_references(blob).items():
            if capture not in ids:
                continue
            cid = ids[capture]
            browser_edges[path].add((cid, "当時のCJS固定撮影ID"))
            for selector in selectors:
                symbols = element_symbols.get(selector, ())
                if len(symbols) == 1:
                    browser_edges[next(iter(symbols))].add((cid, "当時のCJS固定撮影ID・要素参照"))
    return browser_edges


# JSのコメント、引用されたコード文字列と実際のトークンを区別する。
JS_TOKEN = re.compile(
    r"""(?P<comment>//[^\n]*|/\*[\s\S]*?\*/)|(?P<string>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)|(?P<word>[A-Za-z_$][\w$]*)|(?P<symbol>[^\s])"""
)
BROWSER_ACTIONS = {
    "click",
    "dblclick",
    "fill",
    "press",
    "selectOption",
    "check",
    "uncheck",
    "evaluate",
    "inputValue",
    "innerText",
    "textContent",
    "getAttribute",
    "isVisible",
    "count",
    "waitFor",
    "hover",
}


@lru_cache(maxsize=512)
def cjs_python_modules(blob):
    tokens = [(m.lastgroup, m.group()) for m in JS_TOKEN.finditer(blob_text(blob)) if m.lastgroup != "comment"]
    raw = [value for _, value in tokens]
    # node:child_process の明示requireから、実argvの固定 -m モジュールだけを扱う。
    binding = ["const", "{", "execFileSync", "}", "=", "require", "(", "node:child_process", ")"]

    def normalized(start, stop):
        return [
            value[1:-1] if kind == "string" and value[0] in {"'", '"'} else value
            for kind, value in tokens[start:stop]
        ]

    bindings = [i for i in range(len(tokens)) if normalized(i, i + len(binding)) == binding]
    if len(bindings) != 1:
        return set()
    declared = bindings[0] + 2
    if any(
        kind == "word"
        and value == "execFileSync"
        and i != declared
        and (raw[i + 1 : i + 2] != ["("] or raw[i - 1 : i] == ["function"])
        for i, (kind, value) in enumerate(tokens)
    ):
        return set()
    # -mだけで実行プログラムをPythonと決めない。固定Python名、または実テストの
    # 明示的なPython実行パス設定（node:pathの固定fallback）だけを認識する。
    python_names = set()
    for i in range(len(tokens) - 4):
        if raw[i] != "const" or tokens[i + 1][0] != "word" or raw[i + 2] != "=":
            continue
        name = raw[i + 1]
        fixed = normalized(i + 3, i + 4)[0]
        if (
            tokens[i + 3][0] == "string"
            and fixed in {"python", "python3", "python.exe", "bin/python"}
            and raw[i + 4] == ";"
        ):
            python_names.add(name)
        if (
            normalized(i + 3, i + 10) == ["process", ".", "env", ".", "FUMITSUGI_BROWSER_PYTHON", "|", "|"]
            and i + 11 < len(tokens)
            and tokens[i + 10][0] == "string"
            and normalized(i + 10, i + 12) in [[".venv/bin/python", ";"], ["python", ";"], ["python3", ";"]]
        ):
            python_names.add(name)
        fallback = [
            "process",
            ".",
            "env",
            ".",
            "FUMITSUGI_BROWSER_PYTHON",
            "|",
            "|",
            "path",
            ".",
            "resolve",
            "(",
            "process",
            ".",
            "env",
            ".",
            "VIRTUAL_ENV",
            "|",
            "|",
            ".venv",
            ",",
            "bin/python",
            ")",
            ";",
        ]
        if normalized(i + 3, i + 3 + len(fallback)) == fallback and any(
            normalized(j, j + 8) == ["const", "path", "=", "require", "(", "node:path", ")", ";"]
            for j in range(len(tokens))
        ):
            python_names.add(name)
    # 同じ名前の宣言や再代入、引数を持つ別スコープは曖昧として除く。
    python_names = {
        name
        for name in python_names
        if sum(
            kind == "word" and word == name and raw[i + 1 : i + 2] == ["="]
            for i, (kind, word) in enumerate(tokens)
        )
        == 1
        and not any(
            kind == "word"
            and word == name
            and raw[i + 1 : i + 2] in [[")"], [","]]
            and raw[i - 2 : i] != ["execFileSync", "("]
            for i, (kind, word) in enumerate(tokens)
        )
    }
    modules = set()
    for i in range(declared + 1, len(tokens) - 8):
        if raw[i : i + 2] != ["execFileSync", "("] or raw[i + 3 : i + 5] != [",", "["]:
            continue
        if raw[i + 2] not in python_names or tokens[i + 5][0] != "string" or tokens[i + 7][0] != "string":
            continue
        args = normalized(i + 5, i + 8)
        if (
            args[:2] == ["-m", ","]
            and raw[i + 8] in {",", "]"}
            and re.fullmatch(r"[a-zA-Z_]\w*(?:\.[a-zA-Z_]\w*)+", args[2])
        ):
            modules.add(args[2])
    return modules


@lru_cache(maxsize=512)
def cjs_operations(blob):
    """固定IDのlocatorが明示操作・観測に使われる場合だけを返す。"""
    tokens = [(m.lastgroup, m.group()) for m in JS_TOKEN.finditer(blob_text(blob)) if m.lastgroup != "comment"]
    out = set()
    aliases = defaultdict(set)
    declarations = defaultdict(int)

    def values(start, end):
        return [value if kind != "string" else "" for kind, value in tokens[start:end]]

    def action(at):
        a = values(at, at + 3)
        return len(a) == 3 and a[0] == "." and a[1] in BROWSER_ACTIONS and a[2] == "("

    for i in range(len(tokens) - 1):
        if values(i, i + 1) in (["const"], ["let"], ["var"]):
            declarations[values(i + 1, i + 2)[0]] += 1

    def literal(at):
        if at < len(tokens):
            kind, raw = tokens[at]
            if kind == "string" and raw[0] in {"'", '"'} and "\\" not in raw:
                return raw[1:-1]
        return None

    for i in range(2, len(tokens) - 3):
        call = values(i - 1, i + 2)
        identifier = None
        end = i + 4
        if call == [".", "locator", "("] and values(i + 3, i + 4) == [")"]:
            selector = literal(i + 2)
            if selector and re.fullmatch(r"#[\w-]+", selector):
                identifier = selector[1:]
        elif call == [".", "getByRole", "("] and values(i + 3, i + 7) == [",", "{", "name", ":"]:
            role, label = literal(i + 2), literal(i + 7)
            if role in {"button", "link"} and label:
                if values(i + 8, i + 10) == ["}", ")"]:
                    end = i + 10
                    identifier = "role:" + role + ":" + label
                elif values(i + 8, i + 14) == [",", "exact", ":", "true", "}", ")"]:
                    end = i + 14
                    identifier = "role-exact:" + role + ":" + label
                else:
                    continue
        if identifier is None:
            continue
        if action(end):
            out.add(identifier)
        if i >= 5:
            prefix = values(i - 5, i)
            if prefix[0] == "const" and prefix[2] == "=" and prefix[4] == ".":
                aliases[prefix[1]].add((identifier, i))
    for i, (kind, alias) in enumerate(tokens):
        if kind == "word" and declarations[alias] == 1 and len(aliases.get(alias, ())) == 1 and action(i + 1):
            identifier, declared_at = next(iter(aliases[alias]))
            if i > declared_at:
                out.add(identifier)
    # 1引数の固定arrow helperから、明示文字列を使った直接操作だけを展開する。
    # 例: const button=n=>page.getByRole("button",{name:n,exact:true}); button("保存").click()
    helpers = defaultdict(set)
    for i in range(len(tokens) - 20):
        name, parameter = values(i + 1, i + 2)[0], values(i + 3, i + 4)[0]
        if (
            values(i, i + 1) != ["const"]
            or values(i + 2, i + 3) != ["="]
            or not parameter.isidentifier()
            or values(i + 4, i + 6) != ["=", ">"]
            or values(i + 7, i + 10) != [".", "getByRole", "("]
        ):
            continue
        role = literal(i + 10)
        if (
            role not in {"button", "link"}
            or values(i + 11, i + 21) != [",", "{", "name", ":", parameter, ",", "exact", ":", "true", "}"]
            or values(i + 21, i + 22) != [")"]
        ):
            continue
        helpers[name].add(("role:" + role + ":", i))
    for i in range(len(tokens) - 4):
        name = values(i, i + 1)[0]
        if declarations[name] != 1 or len(helpers.get(name, ())) != 1:
            continue
        # 別の代入・引数宣言があるhelperは展開しない。
        prefix, declared = next(iter(helpers[name]))
        if i <= declared or values(i + 1, i + 2) != ["("] or values(i + 3, i + 4) != [")"]:
            continue
        if any(
            kind == "word"
            and value == name
            and j != declared + 1
            and (values(j + 1, j + 2) != ["("] or values(j - 1, j) == ["function"])
            for j, (kind, value) in enumerate(tokens)
        ) or values(i - 1, i) == ["."]:
            continue
        if (label := literal(i + 2)) and action(i + 4):
            out.add(prefix + label)
    return out


def browser_operation_sources(assets, definitions_by_path):
    elements = defaultdict(set)
    helpers = {}
    for path, definitions in definitions_by_path.items():
        if path.startswith(BROWSER):
            for symbol, item in definitions.items():
                if item["dom_params"]:
                    helpers[symbol] = item["dom_params"]
                    helpers[symbol.removeprefix("packages.frontend.src.web_app.")] = item["dom_params"]
    for path, definitions in definitions_by_path.items():
        if path.startswith(BROWSER):
            for symbol, item in definitions.items():
                for identifier in item["dom_ids"]:
                    elements[identifier].add(symbol)
                for target, arguments in item["dom_calls"]:
                    for prefix, position in helpers.get(target, ()):
                        if position < len(arguments) and arguments[position]:
                            elements[prefix + arguments[position]].add(symbol)
    result = defaultdict(set)
    for path, blob in assets.items():
        if not path.startswith("tests/e2e/") or not path.endswith(".cjs"):
            continue
        for identifier in cjs_operations(blob):
            if identifier.startswith("role-exact:"):
                identifier = "role:" + identifier.removeprefix("role-exact:")
            elif identifier.startswith("role:"):
                _, role, label = identifier.split(":", 2)
                kind = "role:" + role
                if any(
                    other != identifier
                    and other.startswith(kind + ":")
                    and label.casefold() in other.removeprefix(kind + ":").casefold()
                    for other in elements
                ):
                    continue
            targets = elements.get(identifier, ())
            if len(targets) == 1:
                result[next(iter(targets))].add(path)
    return result


def trace_links(collected, changed):
    nodes, edges, routes, registry, _hashes, _errors, source_edges, browser_edges, browser_sources = collected
    if registry is None:
        return {}, {}, set()
    test_ids = defaultdict(set)
    for entry in nodes.values():
        if not in_tests(entry["path"]):
            continue
        if entry["symbol"].startswith("test_"):
            test_ids[entry["symbol"]].add(module_name(entry["path"]) + "." + entry["symbol"])
    condition_by_test = defaultdict(dict)
    condition_tests = {}
    by_operation = defaultdict(dict)
    for area in registry.values():
        for cid, name in area["conditions"].items():
            if not name or len(test_ids[name]) != 1:
                continue
            test = next(iter(test_ids[name]))
            point = nodes[test]["path"] + "::" + name
            condition_by_test[test][cid] = point
            condition_tests[cid] = point
            for operation in area.get("operations", ()):
                by_operation[operation][cid] = point
    operations_by_node = defaultdict(set)
    for operation, node in routes.items():
        operations_by_node[node].add(operation)
    reverse = defaultdict(set)
    for node, refs in edges.items():
        for ref in refs:
            reverse[ref].add(node)
    source_reverse = defaultdict(set)
    for test, refs in source_edges.items():
        for ref in refs:
            path = nodes.get(ref, {}).get("path", ref)
            how = (
                "当時のソース原本SHA照合"
                if path in nodes.get(test, {}).get("source_hash_reads", ())
                else "当時のソース検査の明示比較"
            )
            source_reverse[ref].add((test, how))
    links = defaultdict(lambda: {"test": set(), "symbols": set(), "operations": set(), "via": set()})
    operations = defaultdict(set)
    traced = set()
    for symbol in sorted(changed):
        pending = deque([(symbol, False, "")])
        seen = set()
        while pending:
            target, browser, source_how = pending.popleft()
            if (target, browser, source_how) in seen:
                continue
            seen.add((target, browser, source_how))
            pending.extend((path, True, source_how) for path in browser_sources.get(target, ()))
            for cid, point in condition_by_test.get(target, {}).items():
                links[cid]["test"].add(point)
                links[cid]["symbols"].add(symbol)
                links[cid]["via"].add("当時のテスト静的依存")
                if browser:
                    links[cid]["via"].add("当時のCJS明示操作要素")
                if source_how:
                    links[cid]["via"].add(source_how)
                traced.add(symbol)
            for cid, how in browser_edges.get(target, ()):
                if cid in condition_tests:
                    links[cid]["test"].add(condition_tests[cid])
                    links[cid]["symbols"].add(symbol)
                    links[cid]["via"].add(how)
                    traced.add(symbol)
            for reader, how in source_reverse.get(target, ()):
                # helper内の原本比較でも、同じ根拠種別のまま呼出元へ到達する。
                pending.append((reader, browser, source_how or how))
            for operation in operations_by_node.get(target, ()):
                operations[operation].add(symbol)
                for cid, point in by_operation.get(operation, {}).items():
                    links[cid]["test"].add(point)
                    links[cid]["symbols"].add(symbol)
                    links[cid]["operations"].add(operation)
                    links[cid]["via"].add("当時の公開操作と要件登録")
                    traced.add(symbol)
            pending.extend((item, browser, source_how) for item in reverse[target])
    return links, operations, traced


def current_untraced_scope(rows, collected):
    """歴史的未追跡の同一識別子を現行版とだけ照合し、過去の対応・理由を書き換えない。"""
    historical = {item for row in rows for item in row["implementation_impact"]["untraced"]}
    known = historical & collected[4].keys()
    if collected[3] is None:
        return {
            "linked": [],
            "unlinked": [],
            "unresolved": sorted(known),
            "not_identified": sorted(historical - known),
        }
    _, _, linked = trace_links(collected, known)
    return {
        "linked": sorted(linked),
        "unlinked": sorted(known - linked),
        "unresolved": [],
        "not_identified": sorted(historical - known),
    }


def impact(parent, sha):
    if parent is None:
        return {
            "status": "第一親なし",
            "changes": {},
            "links": {},
            "operations": {},
            "untraced": [],
            "unparsed": [],
        }
    return compare_impact(collect(parent), collect(sha))


def compare_impact(before, after):
    a, b = before[4], after[4]
    changed = {ref for ref in a.keys() | b.keys() if a.get(ref) != b.get(ref)}
    changes = {ref: "追加" if ref not in a else "廃止" if ref not in b else "変更" for ref in sorted(changed)}
    errors = sorted(set(before[5] + after[5]))
    links = defaultdict(lambda: defaultdict(set))
    routes = defaultdict(set)
    traced = set()
    for side in (before, after):
        found, operations, linked = trace_links(side, changed)
        traced.update(linked)
        for cid, row in found.items():
            for key, values in row.items():
                links[cid][key].update(values)
        for op, symbols in operations.items():
            routes[op].update(symbols)
    return {
        "status": "当時の条件台帳を復元できず"
        if before[3] is None or after[3] is None
        else "静的影響候補あり"
        if links
        else "影響候補を特定できず"
        if changed or errors
        else "定義・資材差分なし",
        "changes": changes,
        "links": {cid: {key: sorted(values) for key, values in row.items()} for cid, row in sorted(links.items())},
        "operations": {op: sorted(symbols) for op, symbols in sorted(routes.items())},
        "untraced": sorted(changed - traced),
        "unparsed": errors,
    }


def pr_impact(parent, sha):
    """静的候補全量を保持し、明示関数呼出の部分集合だけを宣言照合対象にする。"""
    from packages.tools.ci.history import git

    before, after = collect(parent), collect(sha)
    full = compare_impact(before, after)
    direct = defaultdict(lambda: {"test": set(), "symbols": set()})
    for side in (before, after):
        nodes, edges, _routes, registry, hashes, errors, _source, _browser, _sources = side
        product = {
            symbol
            for symbol in full["changes"]
            if symbol in nodes
            and nodes[symbol]["direct_function"]
            and nodes[symbol]["path"].startswith("packages/")
            and not nodes[symbol]["path"].startswith("packages/tools/")
        }
        # 原本SHA・資材・公開操作の所属のみ・推定型・実行時dispatchを必須IDへ拡張しない。
        calls = {
            name: {
                target
                for target in entry["direct_calls"] & edges.get(name, set())
                if nodes[target]["direct_function"]
            }
            for name, entry in nodes.items()
        }
        narrow = (nodes, calls, {}, registry, hashes, errors, {}, {}, {})
        found, _, _ = trace_links(narrow, product)
        for cid, row in found.items():
            direct[cid]["test"].update(row["test"])
            direct[cid]["symbols"].update(row["symbols"])
    candidates = {cid: {key: sorted(values) for key, values in row.items()} for cid, row in sorted(direct.items())}
    # 現行登録先が一意のものだけを必須宣言へ接続する。廃止・改名候補を推測しない。
    nodes, registry = after[0], after[3]
    current = defaultdict(list)
    for entry in nodes.values():
        if in_tests(entry["path"]) and entry["symbol"].startswith("test_"):
            current[entry["symbol"]].append(entry["path"] + "::" + entry["symbol"])
    required = {}
    for area in (registry or {}).values():
        for cid, name in area["conditions"].items():
            points = current.get(name, [])
            if cid in candidates and len(points) == 1 and candidates[cid]["test"] == points:
                required[cid] = points[0]
    review = {
        "source": sha,
        "base": parent,
        "paths": sorted(git("diff", "--name-only", parent, sha).splitlines()),
        "scope": "既存静的解析対象の候補全量と明示単一名関数呼出の部分集合。全変更パスは別記。業務意味・検査実行の証明ではない。",
        "full": full,
        "direct": candidates,
        "required": required,
        "direct_not_required": sorted(candidates.keys() - required.keys()),
    }

    validate_pr_impact_partition(review)
    return review


def validate_pr_impact_partition(review):
    """元の分母を維持し、未追跡や宣言対象外を落とした集計を拒否する。"""
    full = review["full"]
    linked = {symbol for row in full["links"].values() for symbol in row["symbols"]}
    untraced = set(full["untraced"])
    direct = review["direct"]
    required = review["required"]
    others = set(review["direct_not_required"])
    if (
        len(untraced) != len(full["untraced"])
        or linked & untraced
        or linked | untraced != full["changes"].keys()
        or required.keys() & others
        or len(others) != len(review["direct_not_required"])
        or required.keys() | others != direct.keys()
        or any(
            cid not in full["links"] or set(row["symbols"]) - set(full["links"][cid]["symbols"])
            for cid, row in direct.items()
        )
        or any(direct[cid]["test"] != [point] for cid, point in required.items())
    ):
        raise ValueError("PR影響候補の分母・未追跡・宣言対象の分類が不一致です。")
