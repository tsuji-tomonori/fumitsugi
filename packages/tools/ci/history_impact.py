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


def import_bindings(nodes, package):
    values = {}
    for node in nodes:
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


def static_path(node, bindings):
    if isinstance(node, ast.Name):
        return bindings.get(node.id)
    if isinstance(node, ast.Call) and qualified(node.func).split(".")[-1] in {"Path", "PurePath"}:
        if len(node.args) == 1 and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
            return node.args[0].value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div) and isinstance(node.right, ast.Constant):
        if isinstance(node.right.value, str) and (parent := static_path(node.left, bindings)):
            return str(PurePosixPath(parent) / node.right.value)
    return None


def source_references(nodes, path_bindings):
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
                return static_path(node.func.value, bindings)
        return None

    for node in nodes:
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                if not isinstance(target, ast.Name):
                    continue
                if source := static_path(node.value, bindings):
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
            left = right
    return paths, fragments, names


def own_scope(node):
    """入れ子の関数・クラスの型候補を祖先の別関数へ持ち込まない。"""
    yield node
    for child in ast.iter_child_nodes(node):
        if not isinstance(child, (*DEFS, ast.Lambda)):
            yield from own_scope(child)


def scan(path, source):
    """ASTの定義単位の指紋と、実際に現れる参照・HTTP登録を取り出す。"""
    tree = ast.parse(source)
    owner = module_name(path)
    package = owner.rpartition(".")[0]
    outer = import_bindings(tree.body, package)
    path_bindings = {}
    lines = source.splitlines()
    for assignment in tree.body:
        if isinstance(assignment, (ast.Assign, ast.AnnAssign)):
            targets = assignment.targets if isinstance(assignment, ast.Assign) else [assignment.target]
            if value := static_path(assignment.value, path_bindings):
                for target in targets:
                    if isinstance(target, ast.Name):
                        path_bindings[target.id] = value
    result = {}
    classes = {}
    routes = {}

    def register(name, node, cls=None):
        walked = list(ast.walk(node))
        local_nodes = list(own_scope(node))
        bindings = outer | import_bindings(walked, package)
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
        refs, literals, dom_ids = set(), set(), set()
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
                if raw:
                    refs.add(bind(raw, bindings, owner))
            if isinstance(use, ast.Constant) and isinstance(use.value, str):
                literals.add(use.value)
            if isinstance(use, ast.Call) and (target := bind(qualified(use.func), bindings, owner)).startswith(
                "puepy.t."
            ):
                role = {"puepy.t.button": "button", "puepy.t.a": "link"}.get(target)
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
        reads, fragments, names = source_references(walked, path_bindings)
        result[owner + "." + name] = dict(
            path=path,
            symbol=name,
            fingerprint=fingerprint(node),
            refs=refs,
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
    return result, classes, routes


def all_files(sha, git):
    files = {}
    for row in git(
        "ls-tree", "-r", sha, "--", "packages", "tests", "deploy", ".github/workflows", "Taskfile.yml"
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


@lru_cache(maxsize=3)
def collect(sha):
    from packages.tools.ci.history import git

    files = all_files(sha, git)
    nodes, classes, routes = {}, {}, {}
    errors = []
    for path, blob in files.items():
        if not path.endswith(".py"):
            continue
        try:
            definitions, parents, operations = scanned(path, blob)
        except (SyntaxError, UnicodeError, ValueError) as exc:
            errors.append(f"{path}: {type(exc).__name__}")
            continue
        nodes.update(definitions)
        classes.update(parents)
        routes.update(operations)
    short = {
        module_name(path).rsplit(".", 1)[-1]: module_name(path)
        for path in files
        if path.startswith(BROWSER) and path.endswith(".py")
    }
    assets = {
        path: blob
        for path, blob in files.items()
        if not path.endswith(".py")
        and (path.startswith(("tests/", "packages/", "deploy/", ".github/workflows/")) or path == "Taskfile.yml")
    }
    edges = defaultdict(set)
    field_types = {}

    def lookup(ref, trail=()):
        head, dot, tail = ref.partition(".")
        ref = short.get(head, head) + (dot + tail if dot else "")
        if ref in nodes:
            return ref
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
        edges[key].update(asset_targets(entry["literals"], entry["path"], assets.keys()))
    definitions_by_path = defaultdict(dict)
    for key, entry in nodes.items():
        definitions_by_path[entry["path"]][key] = entry
    source_edges = defaultdict(set)
    for key, entry in nodes.items():
        for path in entry["source_reads"]:
            if path in assets:
                edges[key].add(path)
            for target, definition in definitions_by_path.get(path, {}).items():
                if definition["symbol"].rsplit(".", 1)[-1] in entry["source_names"].get(path, ()) or any(
                    fragment in definition["text"] for fragment in entry["source_fragments"]
                ):
                    source_edges[key].add(target)
    known = assets.keys()
    for path, blob in assets.items():
        if PurePosixPath(path).suffix not in ASSETS:
            continue
        try:
            source = blob_text(blob)
        except UnicodeError:
            continue
        edges[path].update(asset_targets((source,), path, known))
    catalog_path = files.get("packages/tools/ci/registry.py") or files.get("packages/tools/ci/conditions.json")
    catalog = catalog_blob(catalog_path) if catalog_path else None
    hashes = {key: entry["fingerprint"] for key, entry in nodes.items()} | assets
    browser_edges = registered_captures(assets, definitions_by_path)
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
        if not entry["path"].startswith("tests/"):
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
            source_reverse[ref].add(test)
    links = defaultdict(lambda: {"test": set(), "symbols": set(), "operations": set(), "via": set()})
    operations = defaultdict(set)
    traced = set()
    for symbol in sorted(changed):
        pending = deque([(symbol, False)])
        seen = set()
        while pending:
            target, browser = pending.popleft()
            if (target, browser) in seen:
                continue
            seen.add((target, browser))
            pending.extend((path, True) for path in browser_sources.get(target, ()))
            for cid, point in condition_by_test.get(target, {}).items():
                links[cid]["test"].add(point)
                links[cid]["symbols"].add(symbol)
                links[cid]["via"].add("当時のテスト静的依存")
                if browser:
                    links[cid]["via"].add("当時のCJS明示操作要素")
                traced.add(symbol)
            for cid, how in browser_edges.get(target, ()):
                if cid in condition_tests:
                    links[cid]["test"].add(condition_tests[cid])
                    links[cid]["symbols"].add(symbol)
                    links[cid]["via"].add(how)
                    traced.add(symbol)
            for reader in source_reverse.get(target, ()):
                for cid, point in condition_by_test.get(reader, {}).items():
                    links[cid]["test"].add(point)
                    links[cid]["symbols"].add(symbol)
                    links[cid]["via"].add("当時のソース検査の明示比較")
                    traced.add(symbol)
                # helper内でソースを検査する場合、呼出元のテストへも到達する。
                pending.append((reader, browser))
            for operation in operations_by_node.get(target, ()):
                operations[operation].add(symbol)
                for cid, point in by_operation.get(operation, {}).items():
                    links[cid]["test"].add(point)
                    links[cid]["symbols"].add(symbol)
                    links[cid]["operations"].add(operation)
                    links[cid]["via"].add("当時の公開操作と要件登録")
                    traced.add(symbol)
            pending.extend((item, browser) for item in reverse[target])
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
    before, after = collect(parent), collect(sha)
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
