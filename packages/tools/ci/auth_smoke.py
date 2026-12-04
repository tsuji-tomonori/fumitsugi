"""main配備のプロセス内だけで資格情報を受け渡し、終了時に検証利用者を削除する。"""

import json
import os
import secrets
import subprocess
import sys
from pathlib import Path

import boto3


def check(outputs, client):
    function = outputs["TestIdentityFunction"]
    run = f"{os.environ['GITHUB_RUN_ID']}-{os.environ['GITHUB_RUN_ATTEMPT']}-{secrets.token_hex(16)}"

    def invoke(action, **values):
        reply = client.invoke(FunctionName=function, Payload=json.dumps({"action": action, "run": run, **values}))
        if reply.get("FunctionError"):
            raise RuntimeError(f"検証利用者の操作失敗（{action}）")
        return json.load(reply["Payload"])

    account = invoke("create")
    try:
        subprocess.run(
            ["node", "tests/e2e/authenticated.cjs", outputs["PortalUrl"]],
            input=json.dumps(account),
            text=True,
            check=True,
            timeout=240,
        )
    finally:
        invoke("remove", id=account["id"])


if __name__ == "__main__":
    check(json.loads(Path(sys.argv[1]).read_text())["Fumitsugi"], boto3.client("lambda"))
