"""統合履歴の第一親と受入条件を対応づける。旧版のコードは実行しない。"""

import ast
import json
import subprocess
from functools import lru_cache
from pathlib import Path

from packages.tools.ci.registry import read_catalog
from packages.tools.design_docs import save


def git(*args):
    return subprocess.check_output(["git", *args], encoding="utf-8")


@lru_cache(maxsize=512)
def tests(blob):
    result = {}
    for fn in ast.parse(git("cat-file", "blob", blob)).body:
        if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)) and fn.name.startswith("test_"):
            result[fn.name] = ast.dump(fn)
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
    lookup = {
        name: (path, body)
        for path, key in files.items()
        if Path(path).match("test_*.py")
        for name, body in tests(key).items()
    }
    result = {}
    for area in data.values():
        for cid, name in area["conditions"].items():
            path, body = lookup.get(name, ("廃止" if not name else "当時の検査先不明", ""))
            result[cid] = (name, path + ("::" + name if name else ""), body)
    return result


def history(out):
    if git("rev-parse", "--is-shallow-repository").strip() != "false":
        raise ValueError("履歴が不足しています。")
    lines = [
        "# 要件変更の履歴",
        "",
        "第一親との差分。理由はコミット件名を表示し、当時の検査先が復元できない箇所を区別する。",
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
