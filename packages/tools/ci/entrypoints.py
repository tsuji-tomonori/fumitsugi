"""タスクとワークフローの実入口を列挙し、参照先と引数を検査する。"""

import ast
import re
import subprocess
from functools import cache
from pathlib import Path
from urllib.parse import unquote

from packages.tools.ci.development import definition

ROOT = Path(__file__).resolve().parents[3]
ACTIONS = {
    "setup": "Gitフックと固定依存を導入する",
    "capacity:account": "指定したAWSアカウントの予約可能数を手動で照合する",
    "serve": "合成利用者で起動する",
    "hook:staged": "ステージしたテキストを確認する",
    "lint": "書式と静的検査を実行する",
    "verify": "書式・案内・全受入条件・HTTP操作を検証し資料を生成する",
    "test:mutation": "単独欠陥を注入し検査式による検出を確かめる",
    "test:audit-scale": "合成した監査履歴の照会を計測する",
    "docs": "設計・完成の定義と開発者向け手順を生成する",
    "docs:check": "案内の生成差分と参照先を検査する",
    "docs:write": "案内を実入口から書き直す",
}
COMMAND = re.compile(
    r'(?<![\w-])(?:python3?|"\$interpreter"|coverage run [^|\n]*?)\s+-m\s+([\w.]+)'
    r"""|(?<![\w-])(?:python3?|node|bash|uv\s+run(?:\s+--(?:locked|all-groups))*)\s+["']?"""
    r"""([\w./-]+\.(?:py|cjs|sh)|\$\w+)\b"""
    r"|(?<![\w.])(?:pytest)\s+(?=-|tests/)"
)
NAME = re.compile(r"[A-Za-z_][\w-]*")
OPTION = re.compile(r"(?<!\S)(--[a-zA-Z][\w-]*)")
PYTEST = {
    "--basetemp",
    "--collect-only",
    "--cov",
    "--cov-branch",
    "--cov-report",
    "--junitxml",
    "--write-test-plan",
}


def tracked(root):
    return set(subprocess.check_output(["git", "ls-files", "-z"], cwd=root, text=True).strip("\0").split("\0"))


def check_links(root, files):
    root = root.resolve()

    def markdown(page):
        return re.sub(r"^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*$", "", page.read_text(), flags=re.M | re.S)

    @cache
    def anchors(page):
        text = re.sub(r"\[([^\]\n]+)\]\([^)\n]+\)", r"\1", markdown(page))
        headings = re.findall(r"^#{1,6}[ \t]+(.+)$", text, re.M)
        return {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}

    @cache
    def resolve(folder, path):
        return (folder / path).resolve().relative_to(root)

    for name in sorted(path for path in files if path.endswith(".md")):
        page = root / name
        source = re.sub(r"(`+)[^`\n]*\1", "", markdown(page))
        for link in re.findall(r"\]\(\s*<?([^\s)>]+)|^\[[^\]]+\]:\s*<?(\S+?)>?\s*$", source, re.M):
            raw, _, anchor = unquote(link[0] or link[1]).partition("#")
            path = raw or page.name
            if path.startswith(("https://", "http://", "mailto:")):
                continue
            target = resolve(page.parent, path)
            local = target.as_posix()
            if local not in files and not any(item.startswith(local + "/") for item in files):
                raise ValueError(f"{name} の参照先が追跡されていません。")
            if not (root / target).exists():
                raise ValueError(f"{name} の参照先がありません。")
            if anchor and target.suffix == ".md" and anchor not in anchors(root / target):
                raise ValueError(f"{name} の参照先見出しがありません。")


def check_generated(out):
    files = {
        path.relative_to(out).as_posix() for path in out.rglob("*") if path.is_file() and not path.is_symlink()
    }
    check_links(out, files)


def options(root, path):
    if path == "pytest":
        return PYTEST
    source = (root / path).read_text()
    if path.endswith(".sh"):
        return set()
    if path.endswith(".cjs"):
        return set(re.findall(r"""["'](--[\w-]+)["']""", source))
    tree = ast.parse(source)
    args = {
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and node.value.startswith("--")
    }
    if not any(isinstance(node, ast.If) and "__main__" in ast.unparse(node.test) for node in tree.body):
        raise ValueError(f"実行入口がありません {path}")
    if path == "packages/tools/ci/dependencies.py":
        handler = ast.parse((root / "packages/tools/ci/browser_download.py").read_text())
        args.update(
            node.value
            for node in ast.walk(handler)
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and node.value == "--with-deps"
        )
    return args


def check_pytest(root, files, tail):
    for plugin in re.findall(r"(?:^|\s)-p\s+([\w.]+)", tail):
        if plugin.replace(".", "/") + ".py" not in files:
            raise ValueError("pytest の拡張がありません。")
    for target in re.findall(r"""(?:^|\s)["']?(tests/[\w./:-]+)""", tail):
        path, _, name = target.partition("::")
        if path not in files and not any(item.startswith(path + "/") for item in files):
            raise ValueError("pytest の検証先がありません。")
        if name and not any(
            isinstance(node, ast.FunctionDef) and node.name == name
            for node in ast.parse((root / path).read_text()).body
        ):
            raise ValueError("pytest のテスト名がありません。")


def commands(root, files, source):
    result = []
    scripts = {}
    for line in source.replace("\\\n", " ").splitlines():
        assignment = re.fullmatch(r"""\s*(\w+)=["']?\$PWD/verified-source/([\w./-]+\.py)["']?\s*""", line)
        if assignment:
            scripts["$" + assignment[1]] = assignment[2]
        for match in COMMAND.finditer(line):
            module, script = match.groups()
            if script:
                path = scripts.get(script, script).removeprefix("../verified-source/")
            else:
                path = module.replace(".", "/") + ".py" if module and module != "pytest" else "pytest"
            if path != "pytest" and path not in files:
                raise ValueError("呼出先が追跡対象にありません。")
            tail = re.split(r"[|;&><]", line[match.end() :], maxsplit=1)[0]
            if path == "pytest":
                check_pytest(root, files, tail)
            if path == "packages/infra/app.py":
                tail = tail.split('"', 1)[0]
            flags = sorted(set(OPTION.findall(" " + tail)))
            unknown = set(flags) - options(root, path)
            if unknown:
                raise ValueError(f"未定義の引数 {path}")
            result.append({"path": path, "options": flags})
    return result


def tasks(root, files):
    raw = definition((root / "Taskfile.yml").read_text())["tasks"]
    if raw.keys() != ACTIONS.keys():
        raise ValueError("タスク一覧と案内の目的が一致しません。")
    actions = {}
    for name, task in raw.items():
        deps, entries = [], []
        for cmd in task["cmds"]:
            if isinstance(cmd, dict):
                deps.append(cmd["task"])
            else:
                entries.extend(commands(root, files, cmd))
        paths = [entry["path"] for entry in entries]
        if name in ("setup", "lint"):
            if name == "setup" and "uv sync --locked --all-groups" not in task["cmds"]:
                raise ValueError("初期化時に全ての固定依存が必要です。")
            if name == "lint" and not all(
                f"uv run --locked ruff {cmd}" in task["cmds"] for cmd in ("check .", "format --check .")
            ):
                raise ValueError("静的検査のコマンドに不足があります。")
        elif not entries or len(entries) + len(deps) != len(task["cmds"]):
            raise ValueError("検査できないタスクの入口があります。")
        if name == "serve" and paths != [
            "packages/tools/build_frontend.py",
            "packages/tools/testing/local_portal.py",
        ]:
            raise ValueError("起動に必要な画面構築がありません。")
        if name == "verify" and ("pytest" not in paths or "docs:check" not in deps or "lint" not in deps):
            raise ValueError("一括検証で必要な処理が不足しています。")
        if name in ("docs:write", "docs:check") and entries != [
            {"path": "packages/tools/ci/developer_guide.py", "options": ["--" + name.split(":")[1]]}
        ]:
            raise ValueError("案内を照合する手順と生成手順を確認してください。")
        actions[name] = {"requires": deps, "entries": entries}

    def visit(name, pending):
        if name not in actions or name in pending:
            raise ValueError("未定義または循環するタスクです。")
        for child in actions[name]["requires"]:
            visit(child, pending | {name})

    for name in actions:
        visit(name, set())
    return actions


def bindings(source, env):
    names = set(env)
    secrets = set(re.findall(r"\$\{\{\s*secrets\.([\w-]+)", source))
    if "github.token" in source:
        secrets.add("GITHUB_TOKEN")
    for key, value in env.items():
        if re.search(r"(?:TOKEN|SECRET|PASSWORD|PRIVATE_KEY|ACCESS_KEY)", key, re.I) and not re.fullmatch(
            r"\$\{\{\s*(?:github\.token|secrets\.[\w-]+)\s*\}\}", str(value)
        ):
            raise ValueError("認証情報を直接設定できません。")
    if re.search(r"\b\w*(?:TOKEN|SECRET|PASSWORD|PRIVATE_KEY|ACCESS_KEY)\s*=\s*['\"]?[^$\s'\"]", source, re.I):
        raise ValueError("認証情報のリテラルを手順に含められません。")
    names.update(re.findall(r"\benv\.([A-Z][A-Z_0-9]+)", source))
    names.update(re.findall(r"\b([A-Z][A-Z_0-9]+)=", source))
    if not all(NAME.fullmatch(key) for key in names | secrets):
        raise ValueError("環境変数名を確認してください。")
    return {
        "env": sorted(names),
        "secrets": sorted(secrets),
        "vars": sorted(set(re.findall(r"\bvars\.([\w-]+)", source))),
    }


def workflows(root, files):
    flows = {}
    for name in sorted(path for path in files if re.fullmatch(r"\.github/workflows/[\w-]+\.ya?ml", path)):
        source = (root / name).read_text()
        workflow = definition(source)
        jobs = workflow["jobs"]
        entries: dict[str, list[dict]] = {}
        env = dict(workflow.get("env", {}))
        bindings("", env)
        for key, job in jobs.items():
            if not NAME.fullmatch(key):
                raise ValueError("不正なジョブ名です。")
            entries[key] = []
            for scope in [job, *job.get("steps", [])]:
                values = scope.get("env", {})
                bindings("", values)
                env.update(values)
                entries[key].extend(commands(root, files, scope.get("run", "")))
        events = workflow.get("on", workflow.get(True))
        if not isinstance(events, dict) or not set(events) <= {
            "schedule",
            "workflow_dispatch",
            "push",
            "pull_request",
        }:
            raise ValueError("未確認の起動条件です。")
        if name.endswith("/deploy.yml") and (
            events.get("push") != {"branches": ["main"]}
            or not any(job.get("environment") == "main" for job in jobs.values())
        ):
            raise ValueError("配備の起動条件を確認してください。")
        flows[name] = {**bindings(source, env), "events": sorted(events), "jobs": entries}
    return flows


def inventory(root=ROOT):
    files = tracked(root)
    check_links(root, files)
    actions = tasks(root, files)
    flows = workflows(root, files)
    deploy = flows[".github/workflows/deploy.yml"]
    if not {"AWS_REGION", "AWS_DEPLOY_ROLE_ARN"} <= set(deploy["vars"]) or "push" not in deploy["events"]:
        raise ValueError("配備条件が案内と一致しません。")
    return {"tasks": actions, "workflows": flows}
