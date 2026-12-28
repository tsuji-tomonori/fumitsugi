"""統合履歴の第一親と受入条件を対応づける。旧版のコードは実行しない。"""

import ast
import hashlib
import json
import re
import subprocess
from collections import Counter, defaultdict
from functools import lru_cache
from importlib.util import resolve_name
from pathlib import Path

from packages.tools.ci.registry import read_catalog
from packages.tools.ci.suite_layout import PACKAGES, in_tests
from packages.tools.design_docs import save

PUBLICATION_MODEL = "tests/formal/publication.qnt"
FORMAL_SCOPE = "packages/tools/ci/formal_scope.py"
MIGRATION_WORKER = "packages/backend/src/worker.py"
MIGRATION_STORE = "packages/database/src/store.py"
MIGRATION_CONDITION = "OPS-006"
DEPLOYMENT_STACK = "packages/infra/app.py"
STORAGE_CONDITION = "OPS-011"
STORAGE_TEST = "tests/architecture/test_infrastructure.py::test_durable_storage"
SESSION_PATH = "/login/session"
SESSION_SOURCE = "packages/backend/src/browser_session.py"
SESSION_HANDLER = "packages.backend.src.browser_session.handler"
SESSION_TESTS = {
    "ACCESS-018": "tests/architecture/test_infrastructure.py::test_http_routes_require_jwt",
    "ACCESS-001": "tests/test_operations.py::test_browser_session_exchange",
}
# 8e352f6 の対象検査を目視し、検査本体・直接使うfixture・importを固定する。
# 未レビューの構文は明示対応にしない。値、比較演算、検査対象を指紋から除かない。
SESSION_CHECK_SHAPES = {
    "ACCESS-018": (
        ("template", "synthesize", "prepare_synthesis"),
        ("json", "os", "shutil", "subprocess", "sys", "pytest", "Path", "Template"),
        (
            "270cdd749e7133a01befa169f957dd21926982dce9167d08af5091c62ef45f79",
            # 並列承認の設定・補助モジュールも合成用の隔離checkoutへコピーする版。
            # 認証設定の検査本体・実テンプレート読み戻しは従来どおり。
            "4135c81d14b91dda02b3d3dd7800f2ada985fd52faa81ee03c0fd55fca5082a3",
            # 共同床の表計算設定ファイルも合成環境に追加する版。他の検査条件は同一。
            "796690469ee577507f29a9b45741b73a52af1e142459bec4a69e87f182473425",
            # 共同床の読取り互換性判定へ実ソースを渡すため、隔離資材に依存ファイルもコピーする。
            # 同じ認証検査・CDK合成・出力テンプレートの読み戻しを保持する版。
            "371c3328ffc553cc547c9c8ad966bb01f8458c5f83526ac18fe6ed2f70becdaf",
            # --verify-only で書込許可を発行せずに同じCDK経路と認証設定を検査する版。
            "1764b311607b99ff238034537efcd1ea1b1dfddb9ad764e494460fa18fcc8bcd",
        ),
    ),
    "ACCESS-001": ((), ("json", "Mock"), ("a5680af4014731762b08a87aa31af8ad77ec1326b3c803e53153e4ccbd78aaef",)),
}
STORAGE_FIELDS = {
    "AWS::S3::Bucket": {"PublicAccessBlockConfiguration", "VersioningConfiguration", "DeletionPolicy"},
    "AWS::DSQL::Cluster": {"DeletionProtectionEnabled", "DeletionPolicy"},
}


def git(*args):
    return subprocess.check_output(["git", *args], encoding="utf-8")


@lru_cache(maxsize=512)
def definitions(blob):
    return module(git("cat-file", "blob", blob))


def import_bindings(nodes):
    imports = {}
    for node in nodes:
        if isinstance(node, ast.ImportFrom) and (node.module or node.level):
            name = "." * node.level + (node.module or "")
            imports.update((item.asname or item.name, (name, item.name)) for item in node.names)
        elif isinstance(node, ast.Import):
            imports.update(
                (
                    item.asname or item.name.split(".")[0],
                    (item.name if item.asname else item.name.split(".")[0], ""),
                )
                for item in node.names
            )
    return imports


def module(source):
    definitions = {}
    statements = ast.parse(source).body
    for node in statements:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            definitions[node.name] = node
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            definitions.update((key.id, node) for key in targets if isinstance(key, ast.Name))
    return definitions, import_bindings(statements)


def import_module(raw, path):
    if raw.startswith("."):
        try:
            return resolve_name(raw, ".".join(Path(path).parent.parts))
        except ImportError:
            return None  # 当時の相対参照先が不明な場合は推定しない。
    return raw


def dotted_name(node):
    names = []
    while isinstance(node, ast.Attribute):
        names.append(node.attr)
        node = node.value
    return [node.id, *reversed(names)] if isinstance(node, ast.Name) else []


def fixture(node):
    for decorator in node.decorator_list:
        target = decorator.func if isinstance(decorator, ast.Call) else decorator
        if isinstance(target, ast.Attribute) and target.attr == "fixture":
            return True
        if isinstance(target, ast.Name) and target.id == "fixture":
            return True
    return False


def test_fingerprints(files, load=definitions):
    modules = {path: load(key) for path, key in files.items() if in_tests(path) and path.endswith(".py")}

    @lru_cache(maxsize=None)
    def module_path(name):
        if not name:
            return None
        candidate = name.replace(".", "/")
        return next((p for p in (candidate + ".py", candidate + "/__init__.py") if p in modules), None)

    @lru_cache(maxsize=None)
    def direct_dependencies(path, name):
        defs, imports = modules[path]
        node = defs.get(name)
        if node is None:
            return "定義なし", ()
        pending = set()
        # 関数内importも、その検査・fixture自身の静的参照に含める。
        bindings = imports | import_bindings(ast.walk(node))
        for use in ast.walk(node):
            if isinstance(use, ast.Name) and isinstance(use.ctx, ast.Load):
                if use.id in defs:
                    pending.add((path, use.id))
                elif (binding := bindings.get(use.id)) and binding[1]:
                    if candidate := module_path(import_module(binding[0], path)):
                        pending.add((candidate, binding[1]))
            if isinstance(use, ast.Attribute) and (names := dotted_name(use)):
                binding = bindings.get(names[0])
                if not binding or len(names) < 2:
                    continue
                owner = import_module(binding[0], path)
                if owner:
                    pieces = [owner, *([binding[1]] if binding[1] else []), *names[1:-1]]
                    if candidate := module_path(".".join(pieces)):
                        pending.add((candidate, names[-1]))
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and (
            name.startswith("test_") or fixture(node)
        ):
            args = node.args
            for arg in (*args.posonlyargs, *args.args, *args.kwonlyargs):
                for parent in Path(path).parents:
                    conftest = (parent / "conftest.py").as_posix()
                    conftest_defs = modules.get(conftest, ({}, {}))[0]
                    found = defs.get(arg.arg) or conftest_defs.get(arg.arg)
                    if isinstance(found, (ast.FunctionDef, ast.AsyncFunctionDef)) and fixture(found):
                        pending.add((path if arg.arg in defs else conftest, arg.arg))
                        break
        return ast.dump(node), tuple(sorted(pending))

    def dependencies(path, start):
        seen = set()
        pending = [(path, start)]
        while pending:
            target = pending.pop()
            if target in seen:
                continue
            seen.add(target)
            text, refs = direct_dependencies(*target)
            yield *target, text
            pending.extend(refs)

    result = {}
    ambiguous = set()
    for path, (defs, _) in modules.items():
        if not Path(path).match("test_*.py"):
            continue
        for name, node in defs.items():
            if not name.startswith("test_") or not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if name in result:
                ambiguous.add(name)
                continue
            dependencies_json = json.dumps(sorted(dependencies(path, name)), ensure_ascii=False)
            result[name] = (path, hashlib.sha256(dependencies_json.encode()).hexdigest())
    # 固定IDは検査名を登録する。複数ファイルの同名定義を読取順で選ぶことはできない。
    return {name: value for name, value in result.items() if name not in ambiguous}


def dependency_changed_tests(previous_sources, current_sources):
    """PRの検査本体・静的参照先を双方の版から比較し、変更された登録検査ノードを返す。"""
    before = test_fingerprints(previous_sources, load=module)
    after = test_fingerprints(current_sources, load=module)
    return {f"{path}::{name}" for name, (path, digest) in after.items() if before.get(name) != (path, digest)}


def transition(before, after):
    for cid in sorted(before.keys() | after.keys()):
        a = before.get(cid)
        b = after.get(cid)
        if a == b:
            continue
        if a and b and b[0] and a[0] != b[0]:
            raise ValueError(f"ID再利用: {cid}")
        yield cid, "追加" if not a else "廃止" if not b or not b[0] else "変更", (b or a)[1]


def remember_conditions(known, current):
    """復元できた固定IDの生涯を追う。読めない版からは廃止・追加を推定しない。"""
    if current is None:
        return
    names = {cid: item[0] for cid, item in current.items()}
    for cid, name in names.items():
        if cid in known and name is not None and known[cid] != name:
            raise ValueError(f"過去の固定ID再利用: {cid}")
    # 読み取れた台帳から消えたIDは、明示廃止と同じく再利用できない。
    known.update(dict.fromkeys(known.keys() - names.keys()))
    known.update(names)


def snapshot(sha):
    files = {}
    for row in git(
        "ls-tree",
        "-r",
        sha,
        "--",
        "tests",
        "conftest.py",
        *(f"packages/{owner}/tests" for owner in sorted(PACKAGES)),
        "packages/tools/ci/registry.py",
        "packages/tools/ci/conditions.json",
    ).splitlines():
        metadata, name = row.split("\t", 1)
        files[name] = metadata.split()[-1]
    blob = files.get("packages/tools/ci/registry.py") or files.get("packages/tools/ci/conditions.json")
    if not blob:
        return None
    data = read_catalog(git("cat-file", "blob", blob))
    lookup = test_fingerprints(files)
    result = {}
    for area in data.values():
        meaning = [area.get(key) for key in ("goal", "actor", "term", "meaning", "prerequisite")]
        definition = json.dumps([*meaning, sorted(area.get("operations", ()))], ensure_ascii=False)
        scope_hash = hashlib.sha256(definition.encode()).hexdigest()
        for cid, name in area["conditions"].items():
            if cid in result:
                raise ValueError(f"当時の固定IDが重複しています: {cid}")
            path, body = lookup.get(name, ("廃止" if not name else "当時の検査先不明", ""))
            result[cid] = (name, path + ("::" + name if name else ""), (scope_hash, body))
    return result


def version_text(sha, path):
    if sha and git("ls-tree", sha, "--", path):
        return git("show", f"{sha}:{path}")
    return None


def publication_checks(sha, tests):
    source = version_text(sha, FORMAL_SCOPE) if tests else None
    if source is None:
        return {}
    try:
        entries, _ = module(source)
        definition = entries.get("BINDINGS")
        bindings = (
            ast.literal_eval(definition.value) if isinstance(definition, (ast.Assign, ast.AnnAssign)) else None
        )
    except SyntaxError, TypeError, ValueError:
        return {}
    if not isinstance(bindings, dict):
        return {}
    return {
        cid: point[1]
        for cid, point in tests.items()
        if cid.startswith("PUB-")
        and isinstance(sources := bindings.get(cid), (list, tuple))
        and PUBLICATION_MODEL in sources
        and in_tests(point[1])
    }


def publication_change(parent, sha, previous, current):
    original = version_text(parent, PUBLICATION_MODEL)
    revised = version_text(sha, PUBLICATION_MODEL)
    links = {}
    if original is None or revised is None:
        status = "モデルの追加・廃止で比較不能"
    elif [line for line in original.splitlines() if line.strip()] == [
        line for line in revised.splitlines() if line.strip()
    ]:
        status = "空行だけの変更"
    else:
        before = publication_checks(parent, previous)
        after = publication_checks(sha, current)
        links.update((cid, after[cid]) for cid in sorted(before.keys() & after.keys()))
        status = "関連する形式検査先が変更" if links else "当時の対応を確認できず"
    return dict(path=PUBLICATION_MODEL, binding_source=FORMAL_SCOPE, status=status, links=links)


def implementation_shape(entry, definitions, imports, separate=()):
    found = {}
    pending = [entry]
    while pending:
        name = pending.pop()
        if name in found:
            continue
        node = definitions[name]
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and ast.get_docstring(node):
            node.body = node.body[1:]
        used = {
            expr.id for expr in ast.walk(node) if isinstance(expr, ast.Name) and isinstance(expr.ctx, ast.Load)
        }
        found[name] = (ast.dump(node), sorted((alias, imports[alias]) for alias in used & imports.keys()))
        pending.extend((used & definitions.keys()).difference(separate))
    return found


def migration_version(sha):
    worker = version_text(sha, MIGRATION_WORKER)
    store = version_text(sha, MIGRATION_STORE)
    if worker is None or store is None:
        return None
    backend, backend_imports = module(worker)
    database, database_imports = module(store)
    migrate, schema, connect = backend.get("migrate"), database.get("SCHEMA"), database.get("connect")
    if (
        not isinstance(migrate, ast.FunctionDef)
        or not isinstance(connect, ast.FunctionDef)
        or not isinstance(schema, (ast.Assign, ast.AnnAssign))
        or not isinstance(schema.value, ast.Constant)
        or not isinstance(schema.value.value, str)
    ):
        return None
    used = {node.id for node in ast.walk(migrate) if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)}
    local_imports = {
        item.asname or item.name: (node.module, item.name)
        for node in ast.walk(migrate)
        if isinstance(node, ast.ImportFrom) and node.level == 0
        for item in node.names
    }
    bindings = backend_imports | local_imports
    store_module = MIGRATION_STORE.removesuffix(".py").replace("/", ".")
    if {item for alias, (path, item) in bindings.items() if alias in used and path == store_module} != {
        "SCHEMA",
        "connect",
    }:
        return None
    return {
        f"{MIGRATION_WORKER}::migrate": implementation_shape("migrate", backend, backend_imports),
        f"{MIGRATION_STORE}::SCHEMA": implementation_shape("SCHEMA", database, database_imports),
        f"{MIGRATION_STORE}::connect": implementation_shape("connect", database, database_imports, ("SCHEMA",)),
    }


def migration_change(parent, sha, previous, current):
    try:
        before, after = migration_version(parent), migration_version(sha)
    except SyntaxError, UnicodeError, subprocess.CalledProcessError:
        before = after = None
    result = dict(status="移行定義の追加・廃止または復元不能で比較できず", links={}, symbols=[])
    if before is None or after is None:
        return result
    result["symbols"] = [symbol for symbol in after if before[symbol] != after[symbol]]
    if not result["symbols"]:
        result["status"] = "移行定義の差分なし"
        return result
    checks = [(snapshot or {}).get(MIGRATION_CONDITION) for snapshot in (previous, current)]
    if all(check and check[0] == "test_migration" and in_tests(check[1]) for check in checks):
        result["links"] = {MIGRATION_CONDITION: checks[-1][1]}
        result["status"] = "移行定義が変更"
    else:
        result["status"] = "当時のOPS-006を確認できず"
    return result


def cdk_name(expr, imports):
    if isinstance(expr, ast.Name) and expr.id in imports:
        return ".".join(filter(None, imports[expr.id]))
    if isinstance(expr, ast.Attribute) and (owner := cdk_name(expr.value, imports)):
        return f"{owner}.{expr.attr}"
    return ""


def storage_keywords(call, imports, fields):
    if any(item.arg is None for item in call.keywords):
        raise ValueError("展開されたCDKの設定")
    keywords = {item.arg: item.value for item in call.keywords}
    if len(keywords) != len(call.keywords):
        raise ValueError("重複したCDKの設定")
    result = {}
    for key, kind in fields.items():
        if (value := keywords.get(key)) is None:
            result[key] = None
        elif kind == "bool" and isinstance(value, ast.Constant) and type(value.value) is bool:
            result[key] = value.value
        elif kind != "bool" and (name := cdk_name(value, imports)).rpartition(".")[0] == kind:
            result[key] = name
        else:
            raise ValueError("動的なCDKの設定")
    return result


def storage_shape(source):
    """既知のリソース生成構文だけを正規化する。合成した値は推測しない。"""
    defs, imports = module(source)
    stack = defs.get("PortalStack")
    if not isinstance(stack, ast.ClassDef):
        raise ValueError("既知の配備入口がありません。")
    [init] = [node for node in stack.body if isinstance(node, ast.FunctionDef) and node.name == "__init__"]
    statements = [node for node in init.body if isinstance(node, ast.Assign)]
    calls = [node for node in ast.walk(stack) if isinstance(node, ast.Call)]
    [bucket] = [node for node in calls if cdk_name(node.func, imports) == "aws_cdk.aws_s3.Bucket"]
    [cluster] = [node for node in calls if cdk_name(node.func, imports) == "aws_cdk.aws_dsql.CfnCluster"]
    [assignment] = [
        node for node in statements if isinstance(node.value, ast.ListComp) and node.value.elt == bucket
    ]
    [group] = assignment.targets
    [loop] = assignment.value.generators
    [cluster_var] = [key for node in statements if node.value == cluster for key in node.targets]
    if (
        len(bucket.args) != 2
        or len(cluster.args) != 2
        or any(not isinstance(call.args[0], ast.Name) or call.args[0].id != "self" for call in (bucket, cluster))
        or not isinstance(bucket.args[1], ast.Name)
        or not isinstance(loop.target, ast.Name)
        or loop.target.id != bucket.args[1].id
        or loop.ifs
        or loop.is_async
        or not isinstance(loop.iter, (ast.Tuple, ast.List))
        or not isinstance(cluster_var, ast.Name)
        or not isinstance(group, (ast.Tuple, ast.List))
        or len(group.elts) != len(loop.iter.elts)
        or any(not isinstance(item, ast.Name) for item in group.elts)
    ):
        raise ValueError("未対応のCDK構文")
    locals_ = [
        node.id for node in ast.walk(init) if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store)
    ]
    watched = {cluster_var.id, *(item.id for item in group.elts)}
    if len(watched) != len(group.elts) + 1 or any(locals_.count(name) != 1 for name in watched):
        raise ValueError("CDKリソースの再束縛")
    if any(name in imports and imports[name][0].startswith("aws_cdk") for name in locals_):
        raise ValueError("CDKの参照名を上書き")
    if any(
        isinstance(node, ast.Attribute)
        and isinstance(node.ctx, (ast.Store, ast.Del))
        and isinstance(node.value, ast.Name)
        and node.value.id in watched
        for node in ast.walk(init)
    ):
        raise ValueError("生成後のCDKプロパティ変更")
    identifiers = [*loop.iter.elts, cluster.args[1]]
    if any(
        not isinstance(item, ast.Constant) or not isinstance(item.value, str) or not item.value
        for item in identifiers
    ):
        raise ValueError("動的なCDKのリソースID")
    bucket_ids = [item.value for item in loop.iter.elts]
    if not bucket_ids or len(bucket_ids) != len(set(bucket_ids)):
        raise ValueError("CDKのリソースIDを特定できません。")
    policies = [
        call
        for call in calls
        if isinstance(call.func, ast.Attribute)
        and call.func.attr == "apply_removal_policy"
        and isinstance(call.func.value, ast.Name)
        and call.func.value.id == cluster_var.id
    ]
    policy = None
    if policies:
        [call] = policies
        if (
            len(call.args) != 1
            or call.keywords
            or not any(isinstance(node, ast.Expr) and node.value == call for node in init.body)
        ):
            raise ValueError("動的なDSQLの削除ポリシー")
        policy = cdk_name(call.args[0], imports)
        if policy.rpartition(".")[0] != "aws_cdk.RemovalPolicy":
            raise ValueError("動的なDSQLの削除ポリシー")
    settings = storage_keywords(
        bucket,
        imports,
        {
            "versioned": "bool",
            "block_public_access": "aws_cdk.aws_s3.BlockPublicAccess",
            "removal_policy": "aws_cdk.RemovalPolicy",
        },
    )
    database = storage_keywords(cluster, imports, {"deletion_protection_enabled": "bool"})
    database["removal_policy"] = policy
    return {
        **{f"AWS::S3::Bucket/{key}": settings for key in bucket_ids},
        f"AWS::DSQL::Cluster/{cluster.args[1].value}": database,
    }


def storage_check(sha, snapshot, kinds):
    check = snapshot.get(STORAGE_CONDITION)
    if not check or check[:2] != ("test_durable_storage", STORAGE_TEST):
        return False
    filename, name = STORAGE_TEST.split("::")
    defs, _ = module(version_text(sha, filename) or "")
    node = defs.get(name)
    if not isinstance(node, ast.FunctionDef):
        return False
    resources = {
        n.args[0].value
        for n in ast.walk(node)
        if isinstance(n, ast.Call)
        and isinstance(n.func, ast.Attribute)
        and n.func.attr == "find_resources"
        and n.args
        and isinstance(n.args[0], ast.Constant)
        and isinstance(n.args[0].value, str)
    }
    assertions = {
        part.value
        for check in ast.walk(node)
        if isinstance(check, ast.Assert)
        for part in ast.walk(check.test)
        if isinstance(part, ast.Constant) and isinstance(part.value, str)
    }
    return kinds <= resources and all(STORAGE_FIELDS[kind] <= assertions for kind in kinds)


def storage_change(parent, sha, previous, current):
    result = dict(path=DEPLOYMENT_STACK, status="永続ストレージ配備を静的に復元できず", links={}, resources=[])
    try:
        before, after = version_text(parent, DEPLOYMENT_STACK), version_text(sha, DEPLOYMENT_STACK)
        if before is None or after is None:
            return {**result, "status": "配備定義の追加・廃止で比較不能"}
        first, second = storage_shape(before), storage_shape(after)
        resources = sorted(key for key in first.keys() | second.keys() if first.get(key) != second.get(key))
        if not resources:
            return {**result, "status": "既知の永続ストレージ配備定義の差分なし"}
        result["resources"] = resources
        if previous is None or current is None:
            result["status"] = "当時のOPS-011との対応を確認できず"
        elif any(STORAGE_CONDITION not in version for version in (previous, current)):
            result["status"] = "当時はOPS-011未登録"
        else:
            kinds = {item.split("/", 1)[0] for item in resources}
            if storage_check(parent, previous, kinds) and storage_check(sha, current, kinds):
                result["status"] = "永続ストレージ配備定義が変更"
                result["links"] = {STORAGE_CONDITION: STORAGE_TEST}
            else:
                result["status"] = "当時のOPS-011との対応を確認できず"
        return result
    except SyntaxError, UnicodeError, ValueError, subprocess.CalledProcessError:
        return result


def call_options(call):
    options = {item.arg: item.value for item in call.keywords}
    if None in options or len(options) != len(call.keywords):
        raise ValueError("経路の設定を確定できません。")
    return options


def session_route_shape(source):
    defs, imports = module(source)
    stack = defs.get("PortalStack")
    if not isinstance(stack, ast.ClassDef):
        raise ValueError("既知の配備入口がありません。")
    [init] = [node for node in stack.body if isinstance(node, ast.FunctionDef) and node.name == "__init__"]
    assignments = {
        node.targets[0].id: node.value
        for node in init.body
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name)
    }
    [api] = [
        name
        for name, node in assignments.items()
        if isinstance(node, ast.Call) and cdk_name(node.func, imports) == "aws_cdk.aws_apigatewayv2.HttpApi"
    ]
    calls = [
        node
        for node in ast.walk(init)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "add_routes"
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == api
    ]
    routes = [(call, call_options(call)) for call in calls]
    if any(not isinstance(options.get("path"), ast.Constant) for _, options in routes):
        raise ValueError("動的な経路定義")
    matched = [(call, options) for call, options in routes if options["path"].value == SESSION_PATH]
    if not matched:
        return None
    [(call, options)] = matched
    if call.args or not any(isinstance(node, ast.Expr) and node.value == call for node in init.body):
        raise ValueError("既知の登録方式と異なります。")
    if options.keys() - {"path", "methods", "integration", "authorizer", "authorization_scopes"}:
        raise ValueError("未知の登録設定")
    methods = options.get("methods")
    if not isinstance(methods, (ast.Tuple, ast.List)):
        raise ValueError("動的なHTTPメソッド")
    names = [cdk_name(node, imports).rpartition(".") for node in methods.elts]
    if not names or any(namespace != "aws_cdk.aws_apigatewayv2.HttpMethod" for namespace, _, _ in names):
        raise ValueError("HTTPメソッドを確定できません。")
    integration = options.get("integration")
    if (
        not isinstance(integration, ast.Call)
        or cdk_name(integration.func, imports) != "aws_cdk.aws_apigatewayv2_integrations.HttpLambdaIntegration"
        or integration.keywords
        or len(integration.args) != 2
        or not isinstance(integration.args[0], ast.Constant)
        or not isinstance(integration.args[0].value, str)
        or not isinstance(integration.args[1], ast.Name)
    ):
        raise ValueError("経路の接続先を確定できません。")
    target = assignments.get(integration.args[1].id)
    if not isinstance(target, ast.Call) or not isinstance(target.func, ast.Name) or len(target.args) != 2:
        raise ValueError("動的な接続先")
    [factory] = [node for node in init.body if isinstance(node, ast.FunctionDef) and node.name == target.func.id]
    [returned] = [node.value for node in factory.body if isinstance(node, ast.Return)]
    if (
        len(factory.body) != 1
        or len(factory.args.args) < 2
        or not isinstance(returned, ast.Call)
        or cdk_name(returned.func, imports) != "aws_cdk.aws_lambda.Function"
    ):
        raise ValueError("未知の接続先の定義")
    parameter = next((item.value for item in returned.keywords if item.arg == "handler"), None)
    if not isinstance(parameter, ast.Name) or parameter.id != factory.args.args[1].arg:
        raise ValueError("ハンドラの参照を確定できません。")
    if any(not isinstance(arg, ast.Constant) or not isinstance(arg.value, str) for arg in target.args):
        raise ValueError("動的なハンドラ参照")
    # 設定式の値は実行せず、式の比較結果だけを証跡に出す。
    return {
        "HTTPメソッド": tuple(sorted({name for _, _, name in names})),
        "認証設定": ast.dump(options["authorizer"]) if "authorizer" in options else None,
        "認証範囲": ast.dump(options["authorization_scopes"]) if "authorization_scopes" in options else None,
        "接続定義": (integration.args[0].value, *(arg.value for arg in target.args)),
    }


def session_check_shape(source, name, fixtures, globals_):
    defs, imports = module(source)
    shapes = []
    for symbol in (name, *fixtures):
        node = defs.get(symbol)
        if not isinstance(node, ast.FunctionDef):
            return None
        if ast.get_docstring(node) is not None:
            node.body = node.body[1:]
        shapes.append(ast.dump(node))
    if any(alias in defs or alias not in imports for alias in globals_):
        return None
    bindings = [imports[alias] for alias in globals_]
    return hashlib.sha256(json.dumps([shapes, bindings], ensure_ascii=False).encode()).hexdigest()


def session_asserts(sha, snapshot, cid, methods):
    filename, name = SESSION_TESTS[cid].split("::")
    check = snapshot.get(cid)
    if not check or check[:2] != (name, SESSION_TESTS[cid]) or not methods or set(methods) - {"POST", "DELETE"}:
        return False
    fixtures, globals_, expected = SESSION_CHECK_SHAPES[cid]
    return session_check_shape(version_text(sha, filename) or "", name, fixtures, globals_) in expected


def session_revision(sha):
    stack = version_text(sha, DEPLOYMENT_STACK)
    shape = session_route_shape(stack) if stack is not None else None
    if shape is None:
        return None
    if shape["接続定義"][-1] == SESSION_HANDLER:
        defs, imports = module(version_text(sha, SESSION_SOURCE) or "")
        if not isinstance(defs.get("handler"), ast.FunctionDef):
            raise ValueError("参照ハンドラを復元できません。")
        shape["参照実装"] = implementation_shape("handler", defs, imports)
    return shape


def session_change(parent, sha, previous, current):
    result = dict(path=SESSION_PATH, status="経路または参照実装を静的に復元できず", aspects={}, links={})
    try:
        before, after = session_revision(parent), session_revision(sha)
        if before is None or after is None:
            return {
                **result,
                "status": (
                    "既知の非掲載経路の導入前"
                    if before is None and after is None
                    else "非掲載経路の導入・廃止で比較不能"
                ),
            }
    except SyntaxError, UnicodeError, ValueError, subprocess.CalledProcessError:
        return result
    aspects = {
        key: "検査との明示対応なし"
        for key in sorted(before.keys() | after.keys())
        if before.get(key) != after.get(key)
    }
    if not aspects:
        return {**result, "status": "既知の経路・参照実装の差分なし"}
    result.update(status="既知の経路・参照実装が変更", aspects=aspects)
    comparisons = (("認証設定", "ACCESS-018"), ("参照実装", "ACCESS-001"))
    for aspect, cid in comparisons:
        if aspect not in aspects:
            continue
        if cid == "ACCESS-001" and not all("参照実装" in shape for shape in (before, after)):
            continue
        if previous is None or current is None:
            aspects[aspect] = f"当時の{cid}との対応を確認できず"
        elif any(cid not in data for data in (previous, current)):
            aspects[aspect] = f"当時は{cid}未登録"
        else:
            try:
                matched = all(
                    session_asserts(key, snapshot, cid, shape["HTTPメソッド"])
                    for key, snapshot, shape in ((parent, previous, before), (sha, current, after))
                )
            except SyntaxError, UnicodeError, ValueError, subprocess.CalledProcessError:
                matched = False
            if matched:
                aspects[aspect] = "当時の明示対応"
                result["links"][cid] = SESSION_TESTS[cid]
            else:
                aspects[aspect] = f"当時の{cid}との対応を確認できず"
    return result


def recorded_messages(head):
    """Gitに実際に残った理由だけを取得する。件名や後日のPR本文から理由を推定しない。"""
    parts = git("log", "--format=%H%x00%B%x00", head).split("\x00")
    reasons = {}
    for key, body in zip(parts[0::2], parts[1::2], strict=False):
        sha = key.strip()
        rows = []
        for line in body.splitlines():
            match = re.match(r"^(受入変更理由|要件への影響なし|要件への影響|要件対応)[：:][ \t]*(\S.*?)\s*$", line)
            if match:
                rows.append({"field": match.group(1), "text": match.group(2)})
        if rows:
            reasons[sha] = rows
    return reasons


def integration_reasons(sha, parent, messages):
    candidates = [sha]
    if messages and parent:
        candidates = git("rev-list", "--reverse", f"{parent}..{sha}").splitlines()
    entries = [{"sha": key, **row} for key in candidates for row in messages.get(key, [])]
    explicit_reason = any(row["field"] in {"受入変更理由", "要件への影響なし"} for row in entries)
    return {
        "status": "Gitコミット本文の明記"
        if explicit_reason
        else "変更理由は未記録（対応宣言のみ）"
        if entries
        else "Gitに明記なし（件名のみ）",
        "entries": entries,
    }


def reverse_index(rows):
    index = defaultdict(list)
    for row in rows:
        shared = {
            "sha": row["sha"],
            "first_parent": row["first_parent"],
            "reason": row["reason"],
            "reason_source": row["reason_source"],
            "recorded_reason": row["recorded_reason"],
        }
        for cid, kind, test in row["changes"]:
            index[cid].append(shared | {"kind": kind, "test": [test], "via": "要件定義・受入検査の差分"})
        for key, label in (
            ("formal_publication", "形式モデル"),
            ("database_migration", "DB移行"),
            ("deployment_storage", "配備定義"),
            ("session_route", "非掲載経路"),
        ):
            for cid, test in row.get(key, {}).get("links", {}).items():
                index[cid].append(shared | {"kind": "当時の明示対応", "test": [test], "via": label})
        for cid, details in row["implementation_impact"]["links"].items():
            index[cid].append(shared | {"kind": "実装・資材影響候補", **details})
    return dict(sorted(index.items()))


def save_reverse_index(out, rows, head):
    index = reverse_index(rows)
    (out / "history-by-condition.json").write_text(
        json.dumps({"source": head, "conditions": index}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    lines = [
        "# 受入条件から統合SHAを逆引き",
        "",
        f"対象SHA：`{head}`",
        "",
        "実装・資材影響候補は静的参照に基づく候補。要件の意味変更や検査の成功を示さない。",
        "",
    ]
    for cid, records in index.items():
        lines.extend([f"## {cid}", ""])
        for item in records:
            test = "、".join(item["test"])
            lines.append(
                f"- [{item['sha'][:12]}](history.md#{item['sha']})　{item['kind']}　{test}　{item['recorded_reason']['status']}"
            )
        lines.append("")
    save(out / "history-by-condition.md", lines)


def history_summary(rows, head, expected_count, current_scope=None):
    """第一親全履歴の分母と未追跡・未記録を、実行結果と分けて集計する。"""
    if (
        not rows
        or len(rows) != expected_count
        or len({row["sha"] for row in rows}) != len(rows)
        or rows[0]["first_parent"] is not None
        or rows[-1]["sha"] != head
        or any(right["first_parent"] != left["sha"] for left, right in zip(rows, rows[1:], strict=False))
    ):
        raise ValueError("第一親の履歴が不足・重複または断絶しています。")
    statuses = Counter(row["status"] for row in rows)
    reasons = Counter(row["recorded_reason"]["status"] for row in rows)
    untraced = [item for row in rows for item in row["implementation_impact"]["untraced"]]
    unparsed = [item for row in rows for item in row["implementation_impact"]["unparsed"]]
    latest = rows[-1]["implementation_impact"]
    lines = [
        "## 全第一親履歴の集計",
        "",
        f"- 対象：全{len(rows)}版、最初のSHA `{rows[0]['sha']}`、検証対象SHA `{head}`。",
        "- 状態：" + "、".join(f"{key} {value}版" for key, value in sorted(statuses.items())) + "。",
        "- 変更理由：" + "、".join(f"{key} {value}版" for key, value in sorted(reasons.items())) + "。",
        f"- 静的未追跡：延べ{len(untraced)}件（異なる識別子{len(set(untraced))}件）。復元不能：延べ{len(unparsed)}ファイル。",
        f"- 最新統合差分の未追跡：{len(latest['untraced'])}件、復元不能：{len(latest['unparsed'])}ファイル。",
        "- 過去の未記録・未追跡を推定で埋めない。延べ件数を現行の未テスト件数に読み替えない。",
        "",
    ]
    if current_scope is not None:
        groups = (
            ("linked", "同じ現行識別子に静的対応候補あり"),
            ("unlinked", "現行定義あり・静的対応候補未特定"),
            ("unresolved", "現行定義あり・条件台帳復元不能のため判定なし"),
            ("not_identified", "現行に同じ識別子を確認できない"),
        )
        flattened = [item for key, _ in groups for item in current_scope[key]]
        if len(flattened) != len(set(flattened)) or set(flattened) != set(untraced):
            raise ValueError("歴史的未追跡と現行照合の分類が不一致です。")
        lines.extend(
            [
                "### 歴史的未追跡の現行版との照合",
                "",
                "現行版の静的参照に限る。対応候補は当時の影響・理由・実行成功を証明しない。同一識別子が見つからない場合も廃止・改名・復元不能を推定で区別しない。",
                "",
            ]
        )
        for key, label in groups:
            lines.append(f"- {label}：{len(current_scope[key])}件。")
        lines.append("")
        for key, label in groups:
            if current_scope[key]:
                lines.extend([f"#### {label}", "", "、".join(f"`{item}`" for item in current_scope[key]), ""])
    return lines


def history(out):
    if git("rev-parse", "--is-shallow-repository").strip() != "false":
        raise ValueError("履歴が不足しています。")
    lines = [
        "# 要件変更の履歴",
        "",
        "各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。",
        "要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、共通試験・各パッケージの単体試験内のインポート、名前で指定した fixture を含む。",
        "変更ファイルは参照用であり、要件との対応や実際に検証したことを示すものではない。",
        "公開モデルの欄は、両版の明示対応から形式検査先の差分を示す。要件の意味が変わったことや検査の実行結果ではない。",
        "DB移行の欄は、migrateと静的に参照するSCHEMA・connectの差分を示す。同じファイルの補助定義を含み、行位置・コメントは比較しない。検査の実行結果ではない。",
        "永続ストレージ配備の欄は、既知のCDK構文からS3の公開遮断・世代管理・保持とDSQLの削除保護・保持だけを比較する。合成結果・実際の配備・検査の実行結果ではない。",
        "非掲載経路の欄は、既知の /login/session のCDK登録と直接参照するハンドラ定義を比較する。稼働時の認証設定や検査の実行結果ではない。",
        "実装・資材影響候補は当時の静的な検査参照と公開操作の登録に基づく。動的実行、要件の意味変更、検査成功は推定しない。",
        "固定Pathのソース読取と明示比較、CJSの固定撮影ID・明示操作要素を区別する。固定引数の操作helper、明示的なPython子処理、NodeVisitorの訪問候補も静的に辿る。動的・曖昧な参照は推定しない。",
        "原本SHA照合の候補は、定義の変更がファイル原本の照合に影響することを示す。個々の関数の実行・動作合格を示さない。パッケージ用の明示importと配布登録の正本を照合する。",
        "Gitの本文に明記された理由だけを根拠とし、記載がない時期は未記録として残す。",
        "読取可能な全版で同じ固定IDの再利用を拒否する。比較不能な版を挟んでも既知の検査を別名に置き換えない。同名検査が複数ある場合は検査先不明とする。",
        "[受入条件から統合SHAを逆引き](history-by-condition.md)",
        "",
    ]
    head = git("rev-parse", "HEAD").strip()
    messages = recorded_messages(head)
    from packages.tools.ci.history_impact import impact as implementation_impact

    introduced = False
    previous = {}
    known = {}
    rows = []
    parent = None
    summary_position = len(lines)
    expected_count = int(git("rev-list", "--count", "--first-parent", head).strip())
    for line in git("log", "--reverse", "--first-parent", "--format=%H%x09%P%x09%s", head).splitlines():
        sha, parents, reason = line.split("\t", 2)
        first_parent = parents.split()[0] if parents else None
        if first_parent != parent:
            raise ValueError("第一親の実コミットと履歴が一致しません。")
        changes = []
        comparison_base = previous
        try:
            current = snapshot(sha)
        except AttributeError, SyntaxError, KeyError, TypeError, ValueError:
            if sha == head:
                raise
            state = "旧形式を復元できず"
            previous = current = None
        else:
            if current is None:
                state = "旧形式を復元できず" if introduced or previous is None else "固定IDの導入前"
                if state != "固定IDの導入前":
                    previous = None
            else:
                # 第一親の比較不能を、既知IDの再利用許可として扱わない。
                remember_conditions(known, current)
                introduced = True
                if previous is None:
                    state = "第一親を復元できず比較不能"
                else:
                    changes = list(transition(previous, current))
                    state = "変更あり" if changes else "受入テスト定義の変更なし"
                previous = current
        files = (
            git("diff", "--name-only", parent, sha).splitlines()
            if parent
            else git("ls-tree", "-r", "--name-only", sha).splitlines()
        )
        impact = sorted(
            {p for p in files if in_tests(p) or p.startswith(("packages/", "deploy/", ".github/workflows/"))}
        )
        lines.extend([f"## {sha}", "", f"第一親：{parent or 'なし'}", f"Gitの件名：{reason or '件名なし'}", ""])
        if changes:
            lines.extend(f"- {op}　{cid}　`{node}`" for cid, op, node in changes)
        else:
            lines.append(state)
        row = dict(
            sha=sha,
            first_parent=parent,
            reason=reason,
            reason_source="git_subject",
            changes=changes,
            paths=impact,
            status=state,
            recorded_reason=integration_reasons(sha, parent, messages),
        )
        recorded = row["recorded_reason"]
        lines.extend(["", f"変更理由：{recorded['status']}"])
        lines.extend(f"- `{value['sha']}` {value['field']}：{value['text']}" for value in recorded["entries"])
        if parent and current is not None and comparison_base is not None:
            implementation = implementation_impact(parent, sha)
            if not comparison_base and implementation["status"] == "当時の条件台帳を復元できず":
                implementation["status"] = "固定ID導入時（第一親に固定IDなし）"
        else:
            implementation = {
                "status": "当時の固定IDまたは第一親の比較不能",
                "changes": {},
                "links": {},
                "operations": {},
                "untraced": [],
                "unparsed": [],
            }
        row["implementation_impact"] = implementation
        lines.extend(
            [
                "",
                f"実装・資材影響：{implementation['status']}",
                f"- 静的変更 {len(implementation['changes'])} 件、影響候補 {len(implementation['links'])} 条件、"
                f"未追跡 {len(implementation['untraced'])} 件、復元不能 {len(implementation['unparsed'])} ファイル。",
            ]
        )
        if implementation["links"]:
            lines.append("- 候補条件：" + "、".join(implementation["links"]))
        if PUBLICATION_MODEL in files:
            formal = publication_change(parent, sha, comparison_base, current)
            row["formal_publication"] = formal
            lines.extend(["", f"公開モデル `{PUBLICATION_MODEL}`：{formal['status']}"])
            lines.extend(f"- 当時の明示対応　{cid}　`{node}`" for cid, node in formal["links"].items())
        if {MIGRATION_WORKER, MIGRATION_STORE}.intersection(files):
            migration = migration_change(parent, sha, comparison_base, current)
            row["database_migration"] = migration
            lines.extend(["", f"DB移行：{migration['status']}"])
            lines.extend(f"- 対象定義　`{symbol}`" for symbol in migration["symbols"])
            lines.extend(f"- 当時の明示対応　{cid}　`{node}`" for cid, node in migration["links"].items())
        if DEPLOYMENT_STACK in files:
            storage = storage_change(parent, sha, comparison_base, {} if state == "固定IDの導入前" else current)
            row["deployment_storage"] = storage
            lines.extend(["", f"永続ストレージ配備 `{DEPLOYMENT_STACK}`：{storage['status']}"])
            lines.extend(f"- 対象リソース　`{resource}`" for resource in storage["resources"])
            lines.extend(f"- 当時の明示対応　{cid}　`{node}`" for cid, node in storage["links"].items())
        if {DEPLOYMENT_STACK, SESSION_SOURCE}.intersection(files):
            session = session_change(parent, sha, comparison_base, {} if state == "固定IDの導入前" else current)
            row["session_route"] = session
            lines.extend(["", f"非掲載経路 `{SESSION_PATH}`：{session['status']}"])
            lines.extend(f"- 対象定義　{aspect}：{status}" for aspect, status in session["aspects"].items())
            lines.extend(f"- 当時の明示対応　{cid}　`{node}`" for cid, node in session["links"].items())
        rows.append(row)
        parent = sha
        lines.append("")
    if not rows:
        raise ValueError("統合履歴がありません。")
    current_scope = None
    if any(row["implementation_impact"]["untraced"] for row in rows):
        from packages.tools.ci.history_impact import collect, current_untraced_scope

        current_scope = current_untraced_scope(rows, collect(head))
    lines[summary_position:summary_position] = [
        *history_summary(rows, head, expected_count, current_scope),
        f"- 読取可能な全版で既知の固定ID {len(known)} 件（現行参照 {sum(name is not None for name in known.values())} 件）。再利用拒否。",
        "",
    ]
    save(out / "history.md", lines)
    (out / "history.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
    save_reverse_index(out, rows, head)
