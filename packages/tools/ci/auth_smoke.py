"""main配備のプロセス内だけで資格情報を受け渡し、終了時に検証利用者を削除する。"""

import json
import os
import secrets
import subprocess
import sys
from contextlib import contextmanager
from pathlib import Path

import boto3


def invoke(client, function, payload):
    reply = client.invoke(FunctionName=function, Payload=json.dumps(payload))
    if reply.get("FunctionError"):
        raise RuntimeError("検証専用関数の処理に失敗しました。")
    return json.load(reply["Payload"])


@contextmanager
def identity(outputs, client):
    function = outputs["TestIdentityFunction"]
    run = f"{os.environ['GITHUB_RUN_ID']}-{os.environ['GITHUB_RUN_ATTEMPT']}-{secrets.token_hex(16)}"
    account = invoke(client, function, {"action": "create", "run": run})
    try:
        yield account
    finally:
        removed = invoke(client, function, {"action": "remove", "run": run, "id": account["id"]})
        if removed.get("removed") is not True:
            raise RuntimeError("検証用の利用者を削除できませんでした。")


def check(outputs, client):
    with identity(outputs, client) as account:
        subprocess.run(
            ["node", "tests/e2e/authenticated.cjs", outputs["PortalUrl"]],
            input=json.dumps(account),
            text=True,
            check=True,
            timeout=240,
        )


if __name__ == "__main__":
    check(json.loads(Path(sys.argv[1]).read_text())["Fumitsugi"], boto3.client("lambda"))
