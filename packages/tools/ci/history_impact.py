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
        refs, literals = set(), set()
        for use in walked:
            if isinstance(use, (ast.Name, ast.Attribute)) and isinstance(use.ctx, ast.Load):
                raw = qualified(use)
                if raw:
                    refs.add(bind(raw, bindings, owner))
            if isinstance(use, ast.Constant) and isinstance(use.value, str):
                literals.add(use.value)
        fixtures = False
        yielded = set()
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            fixtures = fixture(node)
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
        return read_catalog(blob_text(blob))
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

    def lookup(ref, trail=()):
        head, dot, tail = ref.partition(".")
        ref = short.get(head, head) + (dot + tail if dot else "")
        if ref in nodes:
            return ref
        owner, _dot, method = ref.rpartition(".")
        if owner in classes and owner not in trail:
            for parent in classes[owner]:
                if found := lookup(parent + "." + method, (*trail, owner)):
                    return found
        return None

    for key, entry in nodes.items():
        bindings = {}
        owner = module_name(entry["path"])
        if entry["symbol"].startswith("test_") or entry["fixture"]:
            for arg in entry["args"]:
                for fixture_owner in fixture_scopes(entry["path"]):
                    ref = fixture_owner + "." + arg
                    found = nodes.get(ref)
                    if found and found["fixture"]:
                        edges[key].add(ref)
                        if found["fixture_type"]:
                            bindings[owner + "." + arg] = found["fixture_type"]
                        break
        for ref in entry["refs"]:
            for prefix, target in bindings.items():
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
    return nodes, edges, routes, catalog, hashes, errors, source_edges, browser_edges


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


def trace_links(collected, changed):
    nodes, edges, routes, registry, _hashes, _errors, source_edges, browser_edges = collected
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
    operations_by_node = {node: operation for operation, node in routes.items()}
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
        pending = deque([symbol])
        seen = set()
        while pending:
            target = pending.popleft()
            if target in seen:
                continue
            seen.add(target)
            for cid, point in condition_by_test.get(target, {}).items():
                links[cid]["test"].add(point)
                links[cid]["symbols"].add(symbol)
                links[cid]["via"].add("当時のテスト静的依存")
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
                pending.append(reader)
            if operation := operations_by_node.get(target):
                operations[operation].add(symbol)
                for cid, point in by_operation.get(operation, {}).items():
                    links[cid]["test"].add(point)
                    links[cid]["symbols"].add(symbol)
                    links[cid]["operations"].add(operation)
                    links[cid]["via"].add("当時の公開操作と要件登録")
                    traced.add(symbol)
            pending.extend(reverse[target])
    return links, operations, traced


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
