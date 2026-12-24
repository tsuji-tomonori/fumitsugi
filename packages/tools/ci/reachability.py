"""配布時のモジュール名で画面・関数の参照元をたどる。"""

import ast
from collections import defaultdict
from pathlib import Path

DEFS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)


def module(path):
    return Path(path).stem if path.startswith("packages/frontend/src/web_app/") else path[:-3].replace("/", ".")


def cdk_entry_imports(m, tree, sources):
    """CDKの実際の二つの起動方式で同じ同階層モジュールを解決する。"""
    result = {}
    if m != "packages.infra.app":
        return result
    for branch in tree.body:
        if (
            not isinstance(branch, ast.If)
            or not isinstance(branch.test, ast.Name)
            or branch.test.id != "__package__"
        ):
            continue
        relative = [node for node in branch.body if isinstance(node, ast.ImportFrom) and node.level == 1]
        direct = [node for node in branch.orelse if isinstance(node, ast.ImportFrom) and node.level == 0]
        for node in relative:
            ref = m.rpartition(".")[0] + "." + (node.module or "")
            if ref not in sources:
                continue
            for other in direct:
                if node.module == other.module and [(a.name, a.asname) for a in node.names] == [
                    (a.name, a.asname) for a in other.names
                ]:
                    result[node] = result[other] = ref + "."
    return result


def graph(files):
    sources = {module(path): ast.parse(text) for path, text in files.items() if path.endswith(".py")}
    names = {m + "." + n.name for m, tree in sources.items() for n in tree.body if isinstance(n, DEFS)}
    edges = defaultdict(set)
    imports = defaultdict(set)
    private = set()
    roots = set()
    for m, tree in sources.items():
        aliases = {}
        cdk_prefix = cdk_entry_imports(m, tree, sources)
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                for alias in node.names:
                    prefix = cdk_prefix.get(
                        node, node.module + "." if isinstance(node, ast.ImportFrom) and node.module else ""
                    )
                    ref = prefix + alias.name
                    base = ref if ref in sources else ref.rpartition(".")[0]
                    if base in sources and base != m:
                        imports[m].add(base)
                    aliases[alias.asname or (alias.name if prefix else alias.name.split(".")[0])] = (
                        ref if alias.asname or prefix else alias.name.split(".")[0]
                    )
                    if ref in names and alias.name.startswith("_") and base != m:
                        private.add((m, ref))
        for node in tree.body:
            caller = m + "." + node.name if isinstance(node, DEFS) else m
            if isinstance(node, DEFS) and (node.decorator_list or node.name.startswith("test_")):
                roots.add(caller)
            for expr in ast.walk(node):
                if isinstance(expr, ast.Constant) and isinstance(expr.value, str) and expr.value in names:
                    roots.add(expr.value)
                if not isinstance(expr, (ast.Name, ast.Attribute)):
                    continue
                parts = []
                while isinstance(expr, ast.Attribute):
                    parts.append(expr.attr)
                    expr = expr.value
                if not isinstance(expr, ast.Name):
                    continue
                ref = aliases.get(expr.id, m + "." + expr.id)
                if ref in sources:
                    edges[caller].add(ref)
                for part in reversed(parts):
                    ref += "." + part
                if ref in names:
                    edges[caller].add(ref)
        edges[m].update(imports[m])
    return sources, names, edges, imports, roots, private


def expand(edges, start):
    seen = set()
    stack = list(start)
    while stack:
        name = stack.pop()
        if name not in seen:
            seen.add(name)
            stack.extend(edges.get(name, ()))
    return seen


def analyze(files, entry):
    modules, names, edges, imports, roots, private = graph(files)
    active = expand(edges, set(entry) | roots)
    cycles = {(m, n) for m, targets in imports.items() for n in targets if m in expand(imports, {n})}
    return names - active, cycles, private, set(modules) - active


def regression(before, after, entry):
    previous = analyze(before, entry)
    current = analyze(after, entry)
    return [sorted(new - old) for old, new in zip(previous, current, strict=True)]


def check(base, git):
    def snapshot(ref):
        return {
            p: git("show", f"{ref}:{p}")
            for p in git("ls-tree", "-r", "--name-only", ref, "--", "packages").splitlines()
            if p.endswith(".py") and "/tools/" not in p
        }

    entry = {"app", "packages.infra.app", "packages.model.encoder.handler.handler"}
    before, after = snapshot(base), snapshot("HEAD")
    lost, cycles, private, modules = regression(before, after, entry)
    if cycles or private or modules or lost:
        raise ValueError(
            f"新しい未参照定義 {lost}、循環 {cycles}、非公開参照 {private}、未到達モジュール {modules}"
        )
