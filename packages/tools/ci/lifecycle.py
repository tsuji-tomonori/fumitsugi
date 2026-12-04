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
from packages.tools.ci.release import marker


def verify(observed, sha):
    required = ["入口", "公開承認", "閲覧承認", "実ナビ", "失効", "別タブ"]
    if observed != {**marker(sha), "checks": required}:
        raise ValueError("本番検証のSHAまたは検査集合が一致しません。")
    return sha


def run(outputs, client, sha):
    marker(sha)
    label = "FT-" + secrets.token_hex(16)
    with ExitStack() as stack:
        accounts = [stack.enter_context(identity(outputs, client)) for _ in range(3)]
        config = {
            "marker": label,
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
        return verify(json.loads(result.stdout), sha)


if __name__ == "__main__":
    sha = run(
        json.loads(Path(sys.argv[1]).read_text())["Fumitsugi"], boto3.client("lambda"), os.environ["GITHUB_SHA"]
    )
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
        out.write(f"lifecycle_sha={sha}\n")
