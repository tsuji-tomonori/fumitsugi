"""配布・開発ツールを同じ固定依存で検査し、既存の診断と新しい診断を区別する。"""

import ast
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import sysconfig
import tempfile
import tokenize
import tomllib
from collections import Counter
from importlib.metadata import version
from pathlib import Path

from packages.tools.ci.suite_layout import PACKAGES, in_tests

REFERENCE = "e1c8055f0ef29e3ac13c3cb72456053d424dc8d6"
STRICT = (
    "packages/model/src/decision.py",
    "packages/backend/src/responses/common.py",
    "packages/backend/src/responses/documents.py",
    "packages/backend/src/responses/knowledge.py",
)
LINT = "B,S102,S103,S104,S108,S110,S112,S113,S301,S307,S308,S311,S313,S501,S506,S602,S605,S608,S609,S701,UP,PT"
TYPED = ("mypy", "pyright")
TOOLS = (*TYPED, "ruff")
DEPENDENCIES = (*TOOLS, "ty", "boto3", "mypy-boto3-lambda")
PROBE = """from mypy_boto3_lambda import LambdaClient

def good(client: LambdaClient, value: int) -> int:
    return client.invoke(FunctionName="probe", Payload=b"{}")["StatusCode"] + value

def needs(value: int) -> int:
    return value + 1

def argument() -> int:
    return needs("invalid")

def result() -> int:
    return "invalid"

def nullable(value: str | None) -> str:
    return value.strip()

def sdk(client: LambdaClient) -> int:
    return client.invoke(FunctionNames="probe")["StatusCode"]
"""
LINT_PROBE = """from typing import List

def valid(value: int) -> int:
    return value + 1

def mutable(values=[]):
    return values

def legacy(values: List[str]):
    return values

def invalid(text):
    return eval(text)

def test_value(self):
    self.assertEqual(1, 2)
"""
EXPECTED = {
    "mypy": {10: {"arg-type"}, 13: {"return-value"}, 16: {"union-attr"}, 19: {"call-arg", "typeddict-item"}},
    "pyright": {
        10: {"reportArgumentType"},
        13: {"reportReturnType"},
        16: {"reportOptionalMemberAccess"},
        19: {"reportCallIssue", "reportArgumentType"},
    },
    "ruff": {1: {"UP035"}, 6: {"B006"}, 9: {"UP006"}, 13: {"S307"}, 16: {"PT009"}},
}


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def scope(paths):
    files = sorted(p for p in paths if (p.startswith("packages/") or in_tests(p)) and p.endswith(".py"))
    areas = {}
    for path in files:
        if in_tests(path):
            continue
        package = path.split("/")[1]
        if path.startswith("packages/model/encoder/"):
            package = "encoder"
        elif path.startswith("packages/tools/ci/cognito/"):
            package = "cognito"
        areas[path] = package
    if set(areas.values()) != set(PACKAGES) | {"encoder", "cognito"} or not set(STRICT) <= areas.keys():
        raise ValueError("静的検査の担当領域が欠落しています。")
    return areas, files


def review(source, path):
    tokens = tokenize.generate_tokens(io.StringIO(source).readline)
    for t in tokens:
        if t.type == tokenize.COMMENT and re.search(
            r"(?i)#\s*(type\s*:\s*ignore|pyright:|mypy:|ruff:|noqa)", t.string
        ):
            raise ValueError(f"静的検査の個別抑止です。{path} L{t.start[0]}")
    for n in ast.walk(ast.parse(source)):
        if (
            isinstance(n, ast.alias)
            and n.name in {"Any", "cast"}
            or isinstance(n, ast.Attribute)
            and n.attr in {"Any", "cast"}
            or isinstance(n, ast.Name)
            and n.id == "Any"
            or any(
                isinstance(annotation, ast.Constant)
                and isinstance(annotation.value, str)
                and re.search(r"\bAny\b", annotation.value)
                for annotation in (getattr(n, "annotation", None), getattr(n, "returns", None))
            )
        ):
            raise ValueError(f"型の迂回です。{path} L{getattr(n, 'lineno', 0)}")


def validate_versions(root, *, installed=True):
    pins = {r["name"]: r["version"] for r in tomllib.loads((root / "uv.lock").read_text())["package"]}
    current = {k: version(k) if installed else pins[k] for k in DEPENDENCIES}
    if (
        any(pins[k] != v for k, v in current.items())
        or current["boto3"].split(".")[:2] != current["mypy-boto3-lambda"].split(".")[:2]
    ):
        raise ValueError("検査器・SDK・型スタブがロックまたは互換系列と異なります。")
    config = tomllib.loads((root / "pyproject.toml").read_text())["tool"]["ruff"]
    if (
        set(config) != {"line-length", "lint", "target-version", "extend-exclude"}
        or config["line-length"] != 115
        or config["lint"] != {"select": ["E4", "E7", "E9", "F", "I"]}
        or config.get("extend-exclude") != ["build", "dist", "cdk.out", "vendor"]
        or config.get("target-version") != "py314"
    ):
        raise ValueError("Ruffの既存規則または対象範囲の変更です。")
    return current


def plan(root, area, files, folder):
    src = sorted(area)
    probes: list[str] = []
    lint: list[str] = []
    for name in sorted(set(area.values())):
        for dest, mode, code in ((probes, "types", PROBE), (lint, "lint", LINT_PROBE)):
            file = folder / f"{mode}_{name}.py"
            file.write_text(code)
            dest.append(file.relative_to(root).as_posix())
    strict = ",".join(p[:-3].replace("/", ".") for p in STRICT)
    origin = "packages/frontend/src/web_app/"
    mapping = folder / "deployed"
    for source in src:
        if source.startswith(origin):
            stub = mapping / Path(source.removeprefix(origin)).with_suffix(".pyi")
            stub.parent.mkdir(parents=True, exist_ok=True)
            stub.write_text(f"from {source[:-3].replace('/', '.')} import *\n")
    (folder / "mypy.ini").write_text(
        f"[mypy]\nmypy_path = {mapping}\n"
        "python_version = 3.14\nexplicit_package_bases = True\n"
        "check_untyped_defs = True\nfollow_imports = silent\nwarn_unused_ignores = True\n"
        "warn_redundant_casts = True\ndisallow_any_explicit = True\n"
        f"[mypy-{strict}]\ndisallow_untyped_defs = True\ndisallow_untyped_calls = True\nwarn_return_any = True\n"
    )
    pyright = {
        "typeCheckingMode": "basic",
        "pythonVersion": "3.14",
        "strict": ["../" + path for path in STRICT],
        "extraPaths": [
            str(root),
            str(root / "packages/frontend/src/web_app"),
            str(root / "packages/model/src"),
            sysconfig.get_paths()["purelib"],
        ],
        "reportMissingModuleSource": True,
    }
    (folder / "pyright.json").write_text(json.dumps(pyright))
    return {
        "mypy": (
            [
                "--config-file",
                str(folder / "mypy.ini"),
                "--cache-dir",
                str(folder / "cache"),
                "--output",
                "json",
                "-v",
            ],
            src,
            probes,
        ),
        "pyright": (
            ["--project", str(folder / "pyright.json"), "--pythonpath", sys.executable, "--outputjson"],
            src,
            probes,
        ),
        "ruff": (
            [
                "check",
                "--isolated",
                "--target-version",
                "py314",
                "--select",
                LINT,
                "--ignore",
                "PT018",
                "--output-format=json",
            ],
            files,
            lint,
        ),
    }


def execute(root, tool, arguments):
    run = subprocess.run(
        [str(Path(sys.executable).parent / tool), *arguments],
        cwd=root,
        capture_output=True,
        text=True,
        timeout=600,
        env={
            k: v
            for k, v in os.environ.items()
            if k
            not in {"MYPYPATH", "MYPY_CONFIG_FILE", "PYTHONPATH", "RUFF_CONFIG", "PYRIGHT_PYTHON_FORCE_VERSION"}
        },
    )
    if run.returncode not in (0, 1):
        raise ValueError(f"検査器が失敗しました。{tool} status={run.returncode} {run.stderr[-420:]}")
    return run.stdout, run.stderr


def relative(p, root):
    return (root / p).relative_to(root).as_posix()


def diagnostics(root, tool, run, files):
    output, stderr = run
    if tool == "pyright":
        data = json.loads(output)
        if stderr.strip() or data["summary"]["filesAnalyzed"] != len(files):
            raise ValueError(f"Pyrightの計測対象・設定に不足があります。{stderr[:220]}")
        for item in data["generalDiagnostics"]:
            if item["severity"] == "error":
                yield (
                    relative(item["file"], root),
                    item["range"]["start"]["line"] + 1,
                    item["rule"],
                    item["message"],
                )
    elif tool == "mypy":
        registered = re.findall(r"Found source:\s+BuildSource\(path='([^']+)'", stderr)
        if Counter(registered) != Counter(files):
            raise ValueError(f"mypyの対象が一致しません。{len(registered)} / {len(files)}")
        for line in output.splitlines():
            record = json.loads(line)
            if record["severity"] == "error":
                yield relative(record["file"], root), record["line"], record["code"], record["message"]
    else:
        for item in json.loads(output):
            yield relative(item["filename"], root), item["location"]["row"], item["code"], item["message"]


def inspect(root, tool, job):
    options, paths, probes = job
    files = paths + probes
    if tool == "ruff":
        selected, _ = execute(root, tool, [*options, "--show-files", *files])
        if Counter(relative(p, root) for p in selected.splitlines()) != Counter(files):
            raise ValueError("Ruffの対象が一致しません。")
    result = execute(root, tool, [*options, *files])
    samples: dict[str, dict[int, str]] = {key: {} for key in probes}
    rows = []
    cache = {}
    for path, line, code, message in diagnostics(root, tool, result, files):
        if path in samples:
            if code not in EXPECTED[tool].get(line, set()):
                raise ValueError(f"正常例または想定外の位置への診断です。{tool} {path} {line} {code}")
            samples[path][line] = code
            continue
        if path not in paths or not code or line <= 0:
            raise ValueError(f"診断位置の不一致です。{tool} {path} {line}")
        if path not in cache:
            cache[path] = (root / path).read_text().splitlines()
        text = cache[path][line - 1].strip()
        message = message.replace(str(root), ".")
        message = re.sub(r"\bline \d+", "line N", message)
        rows.append([path, line, code, sha(text + "\n" + message)])
    if any(set(seen) != EXPECTED[tool].keys() for seen in samples.values()):
        raise ValueError(f"型・Lint対照の検出漏れです。{tool} {list(samples.values())[:1]}")
    return {
        "files": paths,
        "probes": {
            Path(p).stem: sorted([[line, code] for line, code in items.items()]) for p, items in samples.items()
        },
        "diagnostics": sorted(rows),
    }


def measure(root, paths):
    areas, files = scope(paths)
    with tempfile.TemporaryDirectory(dir=root, prefix="static_probe_") as tmp:
        plans = plan(root, areas, files, Path(tmp))
        return {tool: inspect(root, tool, plans[tool]) for tool in TOOLS}
