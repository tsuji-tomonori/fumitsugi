"""文継で使用するLambda SDK呼出しの正負例を同じ条件で型検査する。"""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

CASES = {
    "valid": 'return client.invoke(FunctionName="model", Payload=b"{}")["StatusCode"]',
    "argument": 'return client.invoke(FunctionNames="model")["StatusCode"]',
    "attribute": 'return client.invoke_missing(FunctionName="model")["StatusCode"]',
    "result": 'return client.invoke(FunctionName="model")["Payload"]',
}


def compare(root):
    for typed in (False, True):
        for case, call in CASES.items():
            prefix = "typed" if typed else "inferred"
            dependency = "from mypy_boto3_lambda import LambdaClient" if typed else "import boto3"
            function = "def invoke(client: LambdaClient) -> int:" if typed else "def invoke() -> int:"
            setup = "" if typed else '    client = boto3.client("lambda")\n'
            (root / f"{prefix}_{case}.py").write_text(f"{dependency}\n\n{function}\n{setup}    {call}\n")

    executables = Path(sys.executable).parent
    commands = {
        "Pyright": [str(executables / "pyright"), "--pythonpath", sys.executable, "--outputjson", str(root)],
        "ty": [
            str(executables / "ty"),
            "check",
            "--python",
            sys.executable,
            "--output-format",
            "gitlab",
            str(root),
        ],
    }
    results = {}
    for checker, command in commands.items():
        run = subprocess.run(command, capture_output=True, text=True, timeout=120)
        if run.returncode not in (0, 1):
            raise RuntimeError(f"{checker}の起動に失敗しました。{run.stderr}")
        data = json.loads(run.stdout)
        if checker == "Pyright":
            diagnostics = [
                (Path(d["file"]), d["range"]["start"]["line"] + 1)
                for d in data["generalDiagnostics"]
                if d["severity"] == "error"
            ]
        else:
            diagnostics = [
                (Path(d["location"]["path"]), d["location"]["positions"]["begin"]["line"]) for d in data
            ]
        found = set()
        for path, line in diagnostics:
            file = root / path.name
            if not file.is_file() or not file.read_text().splitlines()[line - 1].strip().startswith(
                "return client."
            ):
                raise ValueError(f"{checker}の比較対象外のエラー: {path.name}:{line}")
            found.add(path.stem)
        if any(name.endswith("_valid") for name in found):
            raise ValueError(f"{checker}が正常例を拒否しました。")
        expected = {"typed_argument", "typed_result"}
        if missing := expected - found:
            raise ValueError(f"{checker}が型付きSDKの誤りを見逃しました。{sorted(missing)}")
        results[checker] = sorted(found)
    return results


def main():
    root = Path("build/type-comparison")
    root.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=root.parent) as folder:
        result = compare(Path(folder).resolve())
    report = (
        "# Lambda SDKの型誤り検出\n\n| 検査器 | スタブの明示 | 引数 | 属性 | 戻り値 |\n|---|---|---|---|---|\n"
    )
    for checker, detected in result.items():
        for scope, label in (("inferred", "なし"), ("typed", "あり")):
            values = [
                "検出" if f"{scope}_{key}" in detected else "未検出" for key in ("argument", "attribute", "result")
            ]
            report += f"| {checker} | {label} | " + " | ".join(values) + " |\n"
    print(report)
    if path := os.getenv("GITHUB_STEP_SUMMARY"):
        with open(path, "a", encoding="utf-8") as out:
            out.write(report)


if __name__ == "__main__":
    main()
