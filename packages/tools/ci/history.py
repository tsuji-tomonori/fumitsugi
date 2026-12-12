"""統合履歴の第一親と受入条件を対応づける。旧版のコードは実行しない。"""

import ast
import hashlib
import json
import subprocess
from functools import lru_cache
from pathlib import Path

from packages.tools.ci.registry import read_catalog
from packages.tools.design_docs import save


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


def history(out):
    if git("rev-parse", "--is-shallow-repository").strip() != "false":
        raise ValueError("履歴が不足しています。")
    lines = [
        "# 要件変更の履歴",
        "",
        "第一親との差分。理由はコミット件名を表示し、当時の検査先が復元できない箇所を区別する。要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、tests 内のインポート、名前で指定した fixture を含む。",
        "",
    ]
    previous = {}
    rows = []
    parent = None
    for line in git("log", "--reverse", "--first-parent", "--format=%H%x09%s", "HEAD").splitlines():
        sha, reason = line.split("\t", 1)
        try:
            current = snapshot(sha)
        except SyntaxError, KeyError, TypeError, ValueError:
            if sha == git("rev-parse", "HEAD").strip():
                raise
            state = "旧形式を復元できず"
            current = None
        else:
            state = "固定IDの導入前" if current is None else "受入テスト定義の変更なし"
        changes = list(transition(previous, current)) if current is not None else []
        if current is not None:
            previous = current
        files = (
            git("diff", "--name-only", parent, sha).splitlines()
            if parent
            else git("ls-tree", "-r", "--name-only", sha).splitlines()
        )
        parent = sha
        impact = sorted({p for p in files if p.startswith(("packages/", "tests/", ".github/workflows/"))})
        lines.extend([f"## {sha}", "", reason or "件名なし", ""])
        if changes:
            lines.extend(f"- {op}　{cid}　`{node}`" for cid, op, node in changes)
        else:
            lines.append(state)
        rows.append(
            dict(sha=sha, reason=reason, changes=changes, paths=impact, status="変更あり" if changes else state)
        )
        lines.append("")
    if not rows:
        raise ValueError("統合履歴がありません。")
    save(out / "history.md", lines)
    (out / "history.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
