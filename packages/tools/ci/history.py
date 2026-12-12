"""統合履歴の第一親と受入条件を対応づける。旧版のコードは実行しない。"""

import ast
import hashlib
import json
import subprocess
from functools import lru_cache
from pathlib import Path

from packages.tools.ci.registry import read_catalog
from packages.tools.design_docs import save

PUBLICATION_MODEL = "tests/formal/publication.qnt"
FORMAL_SCOPE = "packages/tools/ci/formal_scope.py"
MIGRATION_WORKER = "packages/backend/src/worker.py"
MIGRATION_STORE = "packages/database/src/store.py"
MIGRATION_CONDITION = "OPS-006"


def git(*args):
    return subprocess.check_output(["git", *args], encoding="utf-8")


@lru_cache(maxsize=512)
def definitions(blob):
    return module(git("cat-file", "blob", blob))


def module(source):
    definitions, imports = {}, {}
    for node in ast.parse(source).body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            definitions[node.name] = node
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            definitions.update((key.id, node) for key in targets if isinstance(key, ast.Name))
        elif isinstance(node, ast.ImportFrom) and not node.level and node.module:
            imports.update((item.asname or item.name, (node.module, item.name)) for item in node.names)
        elif isinstance(node, ast.Import):
            imports.update(
                (
                    item.asname or item.name.split(".")[0],
                    (item.name if item.asname else item.name.split(".")[0], ""),
                )
                for item in node.names
            )
    return definitions, imports


def fixture(node):
    for decorator in node.decorator_list:
        target = decorator.func if isinstance(decorator, ast.Call) else decorator
        if isinstance(target, ast.Attribute) and target.attr == "fixture":
            return True
        if isinstance(target, ast.Name) and target.id == "fixture":
            return True
    return False


def test_fingerprints(files, load=definitions):
    modules = {
        path: load(key) for path, key in files.items() if path.startswith("tests/") and path.endswith(".py")
    }

    def dependencies(path, start):
        seen = set()
        pending = [(path, start)]
        while pending:
            target = pending.pop()
            if target in seen:
                continue
            seen.add(target)
            path, name = target
            defs, imports = modules[path]
            node = defs.get(name)
            yield path, name, ast.dump(node) if node is not None else "定義なし"
            if node is None:
                continue
            for use in ast.walk(node):
                if isinstance(use, ast.Name) and isinstance(use.ctx, ast.Load):
                    if use.id in defs:
                        pending.append((path, use.id))
                    elif use.id in imports and (binding := imports[use.id])[1]:
                        candidate = binding[0].replace(".", "/") + ".py"
                        if candidate in modules:
                            pending.append((candidate, binding[1]))
                if isinstance(use, ast.Attribute) and isinstance(use.value, ast.Name):
                    binding = imports.get(use.value.id)
                    if binding and not binding[1]:
                        candidate = binding[0].replace(".", "/") + ".py"
                        if candidate in modules:
                            pending.append((candidate, use.attr))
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
                            pending.append((path if arg.arg in defs else conftest, arg.arg))
                            break

    result = {}
    for path, (defs, _) in modules.items():
        if not Path(path).match("test_*.py"):
            continue
        for name, node in defs.items():
            if not name.startswith("test_") or not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            dependencies_json = json.dumps(sorted(dependencies(path, name)), ensure_ascii=False)
            result[name] = (path, hashlib.sha256(dependencies_json.encode()).hexdigest())
    return result


def transition(before, after):
    for cid in sorted(before.keys() | after.keys()):
        a = before.get(cid)
        b = after.get(cid)
        if a == b:
            continue
        if a and b and b[0] and a[0] != b[0]:
            raise ValueError(f"ID再利用: {cid}")
        yield cid, "追加" if not a else "廃止" if not b or not b[0] else "変更", (b or a)[1]


def snapshot(sha):
    files = {}
    for row in git(
        "ls-tree", "-r", sha, "--", "tests", "packages/tools/ci/registry.py", "packages/tools/ci/conditions.json"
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
        and point[1].startswith("tests/")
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
    if all(check and check[0] == "test_migration" and check[1].startswith("tests/") for check in checks):
        result["links"] = {MIGRATION_CONDITION: checks[-1][1]}
        result["status"] = "移行定義が変更"
    else:
        result["status"] = "当時のOPS-006を確認できず"
    return result


def history(out):
    if git("rev-parse", "--is-shallow-repository").strip() != "false":
        raise ValueError("履歴が不足しています。")
    lines = [
        "# 要件変更の履歴",
        "",
        "各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。",
        "要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、tests 内のインポート、名前で指定した fixture を含む。",
        "変更ファイルは参照用であり、要件との対応や実際に検証したことを示すものではない。",
        "公開モデルの欄は、両版の明示対応から形式検査先の差分を示す。要件の意味が変わったことや検査の実行結果ではない。",
        "DB移行の欄は、migrateと静的に参照するSCHEMA・connectの差分を示す。同じファイルの補助定義を含み、行位置・コメントは比較しない。検査の実行結果ではない。",
        "",
    ]
    head = git("rev-parse", "HEAD").strip()
    introduced = False
    previous = {}
    rows = []
    parent = None
    for line in git("log", "--reverse", "--first-parent", "--format=%H%x09%s", head).splitlines():
        sha, reason = line.split("\t", 1)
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
            {p for p in files if p.startswith(("packages/", "tests/", "deploy/", ".github/workflows/"))}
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
        )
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
        rows.append(row)
        parent = sha
        lines.append("")
    if not rows:
        raise ValueError("統合履歴がありません。")
    save(out / "history.md", lines)
    (out / "history.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
