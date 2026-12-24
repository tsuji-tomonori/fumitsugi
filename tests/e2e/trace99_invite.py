"""合成ブラウザーでは招待の外部呼び出し境界だけを決定的な試験応答に置換する。"""

import io
import json
import os
from pathlib import Path

EMAIL = "trace99-invite@example.invalid"
SUBJECT = "trace99-invite-subject"
PAYLOAD = {"email": EMAIL, "name": "照合99招待氏名", "display_name": "照合99表示名"}


def client(service, **_kwargs):
    if service != "lambda":
        raise ValueError("合成招待の試験以外はAWSを呼び出せません。")
    return LocalInvitation()


class LocalInvitation:
    @staticmethod
    def invoke(*, FunctionName, Payload):
        body = json.loads(Payload)
        if (
            FunctionName != "trace99-local-invite"
            or body.get("email") != EMAIL
            or any(os.getenv(n) for n in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"))
        ):
            raise ValueError("合成招待だけを許可します。")
        log = Path(os.getenv("WIKI_DB", "fumitsugi.db")).resolve().with_suffix(".trace99-invite.jsonl")
        with log.open("a", encoding="utf-8") as output:
            output.write(json.dumps(body, ensure_ascii=False) + "\n")
        result = {"subject": SUBJECT} if body == PAYLOAD else {"conflict": True}
        return {"Payload": io.BytesIO(json.dumps(result).encode())}


def install():
    import boto3

    if any(os.getenv(name) for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER", "INVITE_FUNCTION")):
        raise ValueError("有効な外部サービス設定では合成招待を実行できません。")
    os.environ["INVITE_FUNCTION"] = "trace99-local-invite"
    boto3.client = client
