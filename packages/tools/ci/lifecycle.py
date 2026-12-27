"""同じ配備SHAの文書操作を独立した三人で検証し、G6に渡す。"""

import json
import os
import secrets
import subprocess
import sys
from contextlib import ExitStack
from pathlib import Path

import boto3

from packages.tools.ci.auth_smoke import identity, invoke
from packages.tools.ci.release import marker, native_required


def verify(observed, sha, *, native=False):
    required = ["入口", "公開承認", "閲覧承認", "実ナビ", "失効", "別タブ"]
    if native:
        required += ["表計算の公開値・集計・棒グラフ・版指定の失効"]
    if observed != {**marker(sha), "checks": required}:
        raise ValueError("本番検証のSHAまたは検査集合が一致しません。")
    return sha


def diagnostic(stage, status, started):
    import time

    if not (directory := os.environ.get("DIAGNOSTICS")):
        return
    try:
        path = Path(directory) / (stage + ".json")
        path.write_text(
            json.dumps(
                dict(
                    stage=stage,
                    status=status,
                    sha=os.environ.get("GITHUB_SHA"),
                    run=os.environ.get("GITHUB_RUN_ID"),
                    attempt=os.environ.get("GITHUB_RUN_ATTEMPT"),
                    ms=round(1000 * (time.monotonic() - started)),
                ),
                ensure_ascii=False,
            )
        )
    except OSError:
        print("工程の保存に失敗しました。", file=sys.stderr)


def run(outputs, client, sha):
    import time

    marker(sha)
    stack = ExitStack()
    started = time.monotonic()
    try:
        return exercise(outputs, client, sha, stack, started)
    finally:
        begin = time.monotonic()
        failed = sys.exc_info()[0] is not None
        try:
            stack.close()
        except Exception:
            diagnostic("片付け", "失敗", begin)
            if not failed:
                raise
        else:
            diagnostic("片付け", "成功", begin)


def exercise(outputs, client, sha, stack, started):
    marker(sha)
    label = "FT-" + secrets.token_hex(16)
    try:
        accounts = [stack.enter_context(identity(outputs, client)) for _ in range(3)]
    except Exception:
        diagnostic("利用者準備", "失敗", started)
        raise
    else:
        diagnostic("利用者準備", "成功", started)
        config = {
            "marker": label,
            "native": native_required(),
            "sha": sha,
            "portal": outputs["PortalUrl"],
            "origin": outputs["OriginUrl"],
            "accounts": accounts,
        }
        stack.callback(
            invoke,
            client,
            outputs["TestDataCleanupFunction"],
            {"marker": label, "users": [a["username"] for a in accounts]},
        )
        result = subprocess.run(
            ["node", "tests/e2e/lifecycle.cjs"],
            input=json.dumps(config),
            stdout=subprocess.PIPE,
            text=True,
            check=True,
            timeout=360,
        )
        return verify(json.loads(result.stdout), sha, native=config["native"])


if __name__ == "__main__":
    sha = run(
        json.loads(Path(sys.argv[1]).read_text())["Fumitsugi"], boto3.client("lambda"), os.environ["GITHUB_SHA"]
    )
    if native_required():
        print(f"本番E2E {sha} 表計算の公開値・集計・棒グラフ・版指定の失効を確認")
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
        out.write(f"lifecycle_sha={sha}\n")
