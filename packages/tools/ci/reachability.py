"""配布名で関数・モジュール・資材の入口からの参照をたどる。"""

import ast
import json
import re
from collections import defaultdict
from functools import lru_cache
from importlib.util import resolve_name
from pathlib import Path, PurePosixPath

from packages.tools.ci.suite_layout import in_tests

DEFS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
ENTRY = {
    "app": "PyscriptのHTML起動点",
    "packages.infra.app": "CDK app",
    "packages.model.encoder.handler.handler": "埋め込みLambdaの配布ハンドラー",
}
BROWSER = "packages/frontend/src/web_app/"
INLINE_HANDLERS = {"index.handler": "CDK内のインラインLambda。配布Pythonモジュールではない。"}
ROUTE_DECORATORS = {
    "get",
    "post",
    "put",
    "patch",
    "delete",
    "head",
    "options",
    "api_route",
    "websocket",
    "middleware",
    "exception_handler",
    "on_event",
}


def raw_module(path):
    return path[:-3].replace("/", ".")


def module(path):
    return raw_module(path.removeprefix(BROWSER))


def qualified(expr):
    parts = []
    while isinstance(expr, ast.Attribute):
        parts.append(expr.attr)
        expr = expr.value
    if isinstance(expr, ast.Name):
        return ".".join([expr.id, *reversed(parts)])
    return ""


def imported(node, package):
    if isinstance(node, ast.Import):
        for alias in node.names:
            yield (
                alias.asname or alias.name.split(".")[0],
                alias.name,
                alias.name if alias.asname else alias.name.split(".")[0],
            )
    elif isinstance(node, ast.ImportFrom):
        prefix = resolve_name("." * node.level + (node.module or ""), package)
        for alias in node.names:
            ref = prefix + "." + alias.name
            yield alias.asname or alias.name, ref, ref


def cdk_script_imports(tree, owner):
    """CDK appのモジュール起動と同じ兄弟ファイルのスクリプト起動だけを対にする。"""
    if owner != "packages.infra.app":
        return []
    pairs = []
    for node in tree.body:
        if not isinstance(node, ast.If) or qualified(node.test) != "__package__":
            continue
        for relative in node.body:
            if not isinstance(relative, ast.ImportFrom) or relative.level != 1 or not relative.module:
                continue
            for direct in node.orelse:
                if (
                    isinstance(direct, ast.ImportFrom)
                    and direct.level == 0
                    and direct.module == relative.module
                    and [(name.name, name.asname) for name in direct.names]
                    == [(name.name, name.asname) for name in relative.names]
                ):
                    pairs.append((relative, direct))
    return pairs


def runtime_imports(node, bindings, *, module_scope=False):
    """TYPE_CHECKING分岐は型検査専用。本番import循環に数えない。"""
    if module_scope and isinstance(node, DEFS):
        return
    if isinstance(node, ast.If):
        test = qualified(node.test)
        head, dot, tail = test.partition(".")
        ref = bindings.get(head, head) + (dot + tail if dot else "")
        if ref == "typing.TYPE_CHECKING":
            for child in node.orelse:
                yield from runtime_imports(child, bindings, module_scope=module_scope)
            return
    if isinstance(node, (ast.Import, ast.ImportFrom)):
        yield node
        return
    for child in ast.iter_child_nodes(node):
        yield from runtime_imports(child, bindings, module_scope=module_scope)


def registration(node, owner):
    """任意のコメント文字列ではなく、配備時のハンドラー登録とHTTPデコレーターを入口にする。"""
    if isinstance(node, DEFS):
        for decorator in node.decorator_list:
            target = qualified(decorator.func if isinstance(decorator, ast.Call) else decorator)
            if (
                owner == "packages.backend.src.api"
                and target.startswith("app.")
                and target.split(".")[-1] in ROUTE_DECORATORS
            ):
                yield owner + "." + node.name, "FastAPI公開操作・ミドルウェア登録"
            if owner == "app" and target == "app.page":
                yield owner + "." + node.name, "PuePyページ登録"
    if owner != "packages.infra.app":
        return
    for expr in ast.walk(node):
        if not isinstance(expr, ast.Call):
            continue
        values = [kw.value for kw in expr.keywords if kw.arg == "handler"]
        if qualified(expr.func) == "function" and len(expr.args) >= 2:
            values.append(expr.args[1])
        for value in values:
            if isinstance(value, ast.Constant) and isinstance(value.value, str):
                yield value.value, "CDK Lambda handler登録"


def shared_browser_paths(files):
    """配布正本に明記された共有モデルのみ、Pyodideでの短縮import名に対応する。"""
    build = files.get("packages/tools/build_frontend.py")
    if not build:
        return set()
    constants, names = {}, None
    for node in ast.parse(build).body:
        if not isinstance(node, ast.Assign) or len(node.targets) != 1 or not isinstance(node.targets[0], ast.Name):
            continue
        name, value = node.targets[0].id, node.value
        if (
            isinstance(value, ast.Call)
            and qualified(value.func) == "Path"
            and len(value.args) == 1
            and isinstance(value.args[0], ast.Constant)
            and isinstance(value.args[0].value, str)
        ):
            constants[name] = value.args[0].value
        if name == "SHARED_MODELS":
            names = value
    if names is None:
        return set()
    if not isinstance(names, (ast.Tuple, ast.List)) or any(
        not isinstance(item, ast.Name) or item.id not in constants for item in names.elts
    ):
        raise ValueError("共有ブラウザー配布正本が解決できません。")
    paths = [constants[item.id] for item in names.elts]
    if len(paths) != len(set(paths)) or any(
        path not in files or not re.fullmatch(r"packages/model/src/[a-z_][a-z_0-9]*\.py", path) for path in paths
    ):
        raise ValueError("共有ブラウザー配布正本が欠落または重複しています。")
    return set(paths)


def graph(files, *, include_reasons=False, shared=()):
    sources = {
        module(path): ast.parse(text) for path, text in files.items() if path.endswith(".py") and text is not None
    }
    originals = {module(path): raw_module(path) for path in files if path.endswith(".py")}
    aliases_by_module = {original: canonical for canonical, original in originals.items()}
    for path in shared:
        canonical, alias = raw_module(path), Path(path).stem
        if canonical not in sources or alias in sources or alias in aliases_by_module:
            raise ValueError("共有ブラウザーのimport名が欠落または衝突しています。")
        aliases_by_module[alias] = canonical
    exported = {}

    if "packages.model.encoder.handler" in sources:
        aliases_by_module["handler"] = "packages.model.encoder.handler"
    names = {m + "." + n.name for m, tree in sources.items() for n in tree.body if isinstance(n, DEFS)}
    assigned = {
        m + "." + target.id
        for m, tree in sources.items()
        for node in tree.body
        if isinstance(node, (ast.Assign, ast.AnnAssign))
        for target in (node.targets if isinstance(node, ast.Assign) else [node.target])
        if isinstance(target, ast.Name)
    }
    edges = defaultdict(set)
    imports = defaultdict(set)
    private = set()
    roots = set()
    reasons = {}
    seen_registrations = {}

    ordered_aliases = sorted(aliases_by_module, key=len, reverse=True)

    def canonical(ref):
        for original in ordered_aliases:
            if ref == original or ref.startswith(original + "."):
                return aliases_by_module[original] + ref[len(original) :]
        return ref

    @lru_cache(maxsize=None)
    def resolve(ref):
        seen = set()
        while (ref := canonical(ref)) not in seen:
            seen.add(ref)
            target = next(
                (
                    name
                    for name in sorted(exported, key=len, reverse=True)
                    if ref == name or ref.startswith(name + ".")
                ),
                None,
            )
            if not target:
                return ref
            ref = exported[target] + ref[len(target) :]
        return ref

    def declared_in(ref):
        ref = resolve(ref)
        parts = ref.split(".")
        for i in range(len(parts), 0, -1):
            candidate = ".".join(parts[:i])
            if candidate in sources:
                return candidate
        return None

    def add_private(owner, ref):
        ref = resolve(ref)
        base = declared_in(ref)
        if base and base != owner and ref.startswith(base + "."):
            symbol = ref[len(base) + 1 :].split(".")[0]
            if symbol.startswith("_"):
                private.add((owner, base + "." + symbol))

    pairs = {owner: cdk_script_imports(tree, owner) for owner, tree in sources.items()}
    fallback = {}
    for owner, items in pairs.items():
        package = originals[owner].rpartition(".")[0]
        for relative, direct in items:
            for (_, target, _), (_, alternate, _) in zip(
                imported(relative, package), imported(direct, package), strict=True
            ):
                if declared_in(target):
                    fallback[owner, alternate] = target

    def local_imports(owner, nodes, package, bindings, caller):
        for node in nodes:
            for key, ref, binding in imported(node, package):
                if (canonical := fallback.get((owner, ref))) is not None:
                    ref, binding = canonical, canonical
                base = declared_in(ref)
                if base and base != owner:
                    imports[owner].add(base)
                    # 実際にこの定義が到達して初めて、内部importの対象にも到達する。
                    edges[caller].add(base)
                add_private(owner, ref)
                bindings[key] = binding

    module_bindings = {}
    # 条件付きのmodule-level import（CPython/Pyodideの分岐を含む）を後続関数へ引き継ぐ。
    # importされた別名の明示再公開だけを解決し、関数内部の別名はmoduleへ輸出しない。
    for m, tree in sources.items():
        package = originals[m].rpartition(".")[0]
        outer = {}
        local_imports(m, tree.body, package, outer, m)
        for node in tree.body:
            if m == "packages.infra.app" and isinstance(node, ast.If) and qualified(node.test) == "__package__":
                continue  # CDK script/module imports must match exactly via paired resolution.
            if not isinstance(node, (ast.Import, ast.ImportFrom, *DEFS)):
                local_imports(m, runtime_imports(node, outer, module_scope=True), package, outer, m)
        for relative, direct in pairs[m]:
            local_imports(m, (relative, direct), package, outer, m)
        module_bindings[m] = outer
        # Moduleの実定義による上書きは登録済importの再公開ではない。
        for key, target in outer.items():
            name = m + "." + key
            if name not in names and name not in assigned and canonical(target) != name and declared_in(target):
                exported[name] = canonical(target)
                resolve.cache_clear()

    for m, tree in sources.items():
        package = originals[m].rpartition(".")[0]
        outer = module_bindings[m]
        for node in tree.body:
            caller = m + "." + node.name if isinstance(node, DEFS) else m
            bindings = dict(outer)
            if isinstance(node, DEFS):
                edges[caller].add(m)
                local_imports(m, runtime_imports(node, bindings), package, bindings, caller)
            elif not isinstance(node, (ast.Import, ast.ImportFrom)):
                local_imports(m, runtime_imports(node, bindings), package, bindings, caller)
            for ref, reason in registration(node, m):
                ref = resolve(ref)
                seen_registrations[ref] = reason
                target = ref if ref in names else declared_in(ref) if ref in assigned else None
                if target:
                    if reason == "CDK Lambda handler登録":
                        edges[caller].add(target)
                    else:
                        roots.add(target)
                    reasons[ref] = reason
            for expr in ast.walk(node):
                if not isinstance(expr, (ast.Name, ast.Attribute)):
                    continue
                raw = qualified(expr)
                if not raw:
                    continue
                head, dot, tail = raw.partition(".")
                ref = resolve(bindings.get(head, m + "." + head) + (dot + tail if dot else ""))
                base = declared_in(ref)
                if base and base != m:
                    edges[caller].add(base)
                add_private(m, ref)
                # 属性の下にある定義(class.method等)はクラスを参照する。
                parts = ref.split(".")
                for i in range(len(parts), 0, -1):
                    candidate = ".".join(parts[:i])
                    if candidate in names:
                        edges[caller].add(candidate)
                        break
    if include_reasons:
        return sources, names, edges, imports, roots, private, reasons, seen_registrations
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


def analyze(files, entry, *, shared=()):
    modules, names, edges, imports, roots, private = graph(files, shared=shared)
    active = expand(edges, set(entry) | roots)
    # 函数を入口に指定した場合もそのモジュールは配布されている。
    active |= {module_name for module_name in modules if any(ref.startswith(module_name + ".") for ref in active)}
    cycles = {(m, n) for m, targets in imports.items() for n in targets if m in expand(imports, {n})}
    return names - active, cycles, private, set(modules) - active


def regression(before, after, entry):
    previous = analyze(before, entry)
    current = analyze(after, entry)
    return [sorted(new - old) for old, new in zip(previous, current, strict=True)]


# 資材の参照は既存のファイル名・パスに限定する。任意の文字列をPython定義の入口にはしない。
FILE_TOKEN = re.compile(r"[\w./@-]+")
MODULE_TOKEN = re.compile(r"\b(?:packages|tests)\.[a-zA-Z_]\w*(?:\.[a-zA-Z_]\w*)+")
ASSET_SUFFIXES = {
    ".cjs",
    ".js",
    ".json",
    ".html",
    ".css",
    ".svg",
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".gif",
    ".ico",
    ".yml",
    ".yaml",
    ".toml",
    ".ini",
    ".config",
    ".lock",
    ".qnt",
    ".lean",
    ".cedar",
    ".sh",
    ".txt",
}
FIXED_ROOTS = {
    "README.md": "リポジトリの案内",
    "AGENTS.md": "開発エージェントの作業入口",
    "Taskfile.yml": "Taskコマンド",
    "pyproject.toml": "uv/pytest/ruffの設定",
    "uv.lock": "uv固定依存",
    "lean-toolchain": "Leanツールチェーン指定",
    ".github/dependabot.yml": "Dependabot設定",
    ".github/pull_request_template.md": "GitHubのPRテンプレート",
    ".githooks/commit-msg": "Git commit-msgフック",
    ".githooks/pre-commit": "Git pre-commitフック",
    ".githooks/pre-push": "Git pre-pushフック",
    ".gitignore": "Git設定",
    ".gitattributes": "Git属性",
    ".editorconfig": "エディター設定",
    "packages/frontend/public/index.html": "ブラウザー公開入口",
    "demo/render.cjs": "デモ動画の手動生成入口（ファイル冒頭に実行手順）",
    "packages/frontend/src/web_app/app.py": "Pyscript画面の配布起動点",
    "packages/infra/app.py": "CDKアプリケーション",
    "packages/model/encoder/handler.py": "別梱包の埋め込みLambdaハンドラー",
    "packages/tools/vendor/git-secrets/LICENSE.txt": "同梱git-secretsのライセンス（実行時参照は不要）",
    "packages/tools/vendor/git-secrets/NOTICE.txt": "同梱git-secretsの通知文書（実行時参照は不要）",
    "deploy/aws/verify-failure-filter.json": "運用者の権限設定用CloudFormation資材（手動適用、適用実績は別）",
    "deploy/aws/verify-release-versions.json": "運用者のリリース版読取権限設定資材（手動適用、適用実績は別）",
}


def asset(path):
    if path.endswith("/__init__.py"):
        return False
    if (path.startswith("packages/tools/") or in_tests(path)) and path.endswith(".py"):
        return True
    if path.startswith((".githooks/", "packages/tools/vendor/")):
        return True
    return (
        path.startswith((".github/", "packages/", "tests/", "deploy/", "demo/"))
        and Path(path).suffix in ASSET_SUFFIXES
    )


def resource_roots(files):
    import yaml

    roots = {path: reason for path, reason in FIXED_ROOTS.items() if path in files}
    for path, text in files.items():
        if path.startswith(".github/workflows/") and text:
            data = yaml.safe_load(text)
            if isinstance(data, dict):
                triggers = data.get("on", data.get(True))
                triggers = [triggers] if isinstance(triggers, str) else triggers
                if isinstance(triggers, (list, dict)) and set(triggers) - {"workflow_call"}:
                    roots[path] = "GitHub Actionsの直接トリガー"
        if in_tests(path) and Path(path).match("test_*.py"):
            roots[path] = "pytestの試験収集"
        if in_tests(path) and Path(path).name == "conftest.py":
            roots[path] = "pytestのfixture登録"
    return roots


def literals(path, text):
    if path.endswith(".py"):
        return [
            node.value
            for node in ast.walk(ast.parse(text))
            if isinstance(node, ast.Constant) and isinstance(node.value, str)
        ]
    if path.endswith((".html", ".css", ".js", ".cjs")):
        # コメント中の参照は資材の到達経路と認めない。
        text = re.sub(r"<!--.*?-->|/\*.*?\*/", "", text, flags=re.S)
        text = re.sub(r"(?m)^\s*//.*$", "", text)
    elif path.endswith((".yml", ".yaml", ".sh")) or path.startswith(".githooks/"):
        text = re.sub(r"(?m)^\s*#.*$", "", text)
        if "root=$(git rev-parse --show-toplevel)" in text:
            text = text.replace("$root/", "")
    return [text]


def normalized(path, target):
    import posixpath

    return posixpath.normpath(str(PurePosixPath(path).parent / target))


def resource_graph(files):
    known = set(files)
    module_paths = {raw_module(path): path for path in files if path.endswith(".py") and files[path] is not None}
    module_paths.update(
        {module(path): path for path in files if path.startswith(BROWSER) and path.endswith(".py")}
    )
    module_paths.update({Path(path).stem: path for path in shared_browser_paths(files)})
    by_name = defaultdict(set)
    for path in files:
        by_name[PurePosixPath(path).name].add(path)
    edges = defaultdict(set)
    roots = resource_roots(files)

    def resolve_path(source, token):
        token = token.removeprefix("/")
        # require("./flow")のような拡張子省略も照合する。
        candidates = [str(PurePosixPath(token)), normalized(source, token)]
        if source == ".github/workflows/deploy.yml" and "verified-source/" in token:
            candidates.append(token.split("verified-source/", 1)[1])
        if source.startswith(("packages/frontend/public/", BROWSER)):
            candidates.extend(["packages/frontend/public/" + token, BROWSER + token])
        expanded = set(candidates)
        for candidate in candidates:
            if not PurePosixPath(candidate).suffix:
                expanded.update(candidate + ext for ext in (".cjs", ".js", ".json", ".py"))
            # npm --prefix / uv --project のディレクトリ指定はそのプロジェクトのマニフェストを指す。
            expanded.update(candidate + "/" + manifest for manifest in ("package.json", "pyproject.toml"))
        return expanded & known

    for path, text in files.items():
        if text is None:
            continue
        for literal in literals(path, text):
            for token in FILE_TOKEN.findall(literal):
                if "/" not in token and "." not in token and token not in by_name:
                    continue
                matches = resolve_path(path, token)
                if not matches and "/" not in token and token in by_name:
                    # Path("tests/e2e") / "screens.json" のように分割された固定パスを解決する。
                    matches = {name for name in by_name[token] if str(PurePosixPath(name).parent) in text}
                edges[path].update(matches)
            for token in MODULE_TOKEN.findall(literal):
                if token in module_paths:
                    edges[path].add(module_paths[token])
        if path.endswith(".py"):
            package = raw_module(path).rpartition(".")[0]
            for node in ast.walk(ast.parse(text)):
                for _key, ref, _binding in imported(node, package):
                    parts = ref.split(".")
                    for size in range(len(parts), 0, -1):
                        candidate = ".".join(parts[:size])
                        if candidate in module_paths:
                            edges[path].add(module_paths[candidate])
                            break
        if path.endswith(".py") and path + ".lock" in known:
            edges[path].add(path + ".lock")
        if Path(path).name == "package.json":
            lock = normalized(path, "package-lock.json")
            if lock in known:
                edges[path].add(lock)
        if Path(path).name == "pyproject.toml":
            lock = normalized(path, "uv.lock")
            if lock in known:
                edges[path].add(lock)
    # CDK配備ハンドラーは文字列で宣言している。関数名を除いたモジュールを資材の参照へ結び付ける。
    infra = files.get("packages/infra/app.py")
    if infra:
        for node in ast.parse(infra).body:
            for ref, _reason in registration(node, "packages.infra.app"):
                name = ref.rpartition(".")[0]
                if name in module_paths:
                    edges["packages/infra/app.py"].add(module_paths[name])
    return edges, roots


def asset_analysis(files):
    edges, roots = resource_graph(files)
    reachable = expand(edges, roots)
    return {path for path in files if asset(path)} - reachable, roots


def snapshot(ref, git):
    images = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".ico", ".zip", ".pdf", ".mp4"}
    files = {}
    for path in git("ls-tree", "-r", "--name-only", ref).splitlines():
        if Path(path).suffix.lower() in images:
            files[path] = None
        else:
            try:
                files[path] = git("show", f"{ref}:{path}")
            except UnicodeDecodeError:
                files[path] = None
    return files


def production(files):
    return {
        path: text
        for path, text in files.items()
        if path.startswith("packages/") and not in_tests(path) and "/tools/" not in path and path.endswith(".py")
    }


def inspect_snapshot(files):
    product = production(files)
    shared = shared_browser_paths(files)
    _modules, _names, _edges, _imports, _roots, _private, registered, registration_refs = graph(
        product, include_reasons=True, shared=shared
    )
    unresolved = {
        name: reason
        for name, reason in registration_refs.items()
        if name not in registered and name not in INLINE_HANDLERS
    }
    unused, roots = asset_analysis(files)
    return (*analyze(product, set(ENTRY), shared=shared), unused, set(unresolved)), registered, unresolved, roots


def evidence(before, after, base_sha, source_sha):
    categories = ("孤立定義", "循環参照", "非公開参照", "未到達モジュール", "未到達資材", "未解決登録")
    current, registered, unresolved, roots = inspect_snapshot(after)
    previous = inspect_snapshot(before)[0] if base_sha and base_sha != source_sha else current
    test_refs = {}
    # テスト内のimportはテスト専用利用の根拠として別に記録し、本番到達とは混同しない。
    for path, text in after.items():
        if in_tests(path) and path.endswith(".py") and text is not None:
            package = raw_module(path).rpartition(".")[0]
            for node in ast.walk(ast.parse(text)):
                for _key, ref, _binding in imported(node, package):
                    if ref in current[0]:
                        test_refs.setdefault(ref, set()).add(path)
    return {
        "source": source_sha,
        "base": base_sha,
        "comparison": "PR差分" if base_sha else "基準未指定（現行の棚卸しのみ）",
        "scope": "追跡対象の静的参照。動的実行の完全性を証明するものではない。行番号は識別子に含めない。",
        "entries": dict(ENTRY),
        "registered": registered,
        "inline_handlers": INLINE_HANDLERS,
        "unresolved_registration": unresolved,
        "resource_entries": roots,
        "test_only_references": {ref: sorted(paths) for ref, paths in sorted(test_refs.items())},
        "checks": {
            key: {
                "base": sorted(old) if base_sha else None,
                "current": sorted(now),
                "new": sorted(now - old) if base_sha else None,
            }
            for key, old, now in zip(categories, previous, current, strict=True)
        },
    }


def create_report(base, git, producer=None, attempt=None):
    source_sha = git("rev-parse", "HEAD").strip()
    base_sha = git("rev-parse", base).strip() if base else None
    if producer is not None and (producer.get("sha") != source_sha or type(attempt) is not int or attempt <= 0):
        raise ValueError("到達性の証跡元・試行が一致しません。")
    if producer is None and attempt is not None:
        raise ValueError("到達性の証跡元がありません。")
    after = snapshot(source_sha, git)
    before = snapshot(base_sha, git) if base_sha else after
    return evidence(before, after, base_sha, source_sha) | {"producer": producer, "attempt": attempt}


def require_pass(report):
    failures = {key: row["new"] for key, row in report["checks"].items() if row["new"]}
    if failures:
        raise ValueError(f"新しい孤立・循環・非公開参照: {failures}")


def check(base, git, output=Path("build/evidence/reachability.json"), *, producer=None, attempt=None):
    report = create_report(base, git, producer, attempt)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    require_pass(report)
    return report


def verify_saved(path, git, base, producer, attempt):
    """他の成功ジョブの記録を同じcheckout・基準・実行・試行から独立に照合する。"""
    if (
        path.is_symlink()
        or not path.is_file()
        or {item.name for item in path.parent.iterdir()} != {path.name}
        or producer is None
    ):
        raise ValueError("到達性の成果物に欠落・余剰または検証元の欠落があります。")
    stored = json.loads(path.read_text(encoding="utf-8"))
    expected = create_report(base, git, producer, attempt)
    # JSONの配列化でtupleの表現が変わるので、同じシリアライズ表現で比較する。
    if stored != json.loads(json.dumps(expected, ensure_ascii=False, sort_keys=True)):
        raise ValueError("到達性の証跡元・試行・差分結果が独立再計算と一致しません。")
    require_pass(expected)
    return stored


if __name__ == "__main__":
    import argparse
    import os
    import subprocess

    from packages.tools.ci.provenance import identity

    parser = argparse.ArgumentParser()
    parser.add_argument("report", type=Path)
    parser.add_argument("--check-attempt", type=int, required=True)
    arguments = parser.parse_args()

    def git(*args):
        return subprocess.check_output(["git", *args], encoding="utf-8")

    verify_saved(arguments.report, git, os.environ.get("PR_BASE"), identity(), arguments.check_attempt)
