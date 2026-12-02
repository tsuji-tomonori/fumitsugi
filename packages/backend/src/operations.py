"""AWSリクエストの識別子を使い、業務データを含めずに障害を通知する。"""

import base64
import gzip
import hashlib
import json
import logging
import os
from urllib.parse import quote

log = logging.getLogger(__name__)


def api_result(event, context, status):
    claims = event.get("requestContext", {}).get("authorizer", {}).get("jwt", {}).get("claims", {})
    session = claims.get("origin_jti")
    message = {
        "operation": "api",
        "status": status,
        "requestId": getattr(context, "aws_request_id", None),
        "session": hashlib.sha256(session.encode()).hexdigest()[:24] if isinstance(session, str) else None,
    }
    log.log(logging.ERROR if status >= 500 else logging.INFO, json.dumps(message))


def notify(event, context):
    import boto3

    batch = json.loads(gzip.decompress(base64.b64decode(event["awslogs"]["data"])))
    if batch["messageType"] != "DATA_MESSAGE" or not batch["logEvents"]:
        return
    region = os.environ["AWS_REGION"]
    group, stream = (quote(batch[key], safe="").replace("%", "$") for key in ("logGroup", "logStream"))
    url = f"https://{region}.console.aws.amazon.com/cloudwatch/home?region={region}#logsV2:log-groups/log-group/{group}/log-events/{stream}"
    ids = []
    for row in batch["logEvents"][:20]:
        try:
            record = json.loads(row["message"])
        except ValueError:
            record = {}
        ids.append(str(record.get("requestId") or row["id"]) if isinstance(record, dict) else row["id"])
    boto3.client("sns").publish(
        TopicArn=os.environ["TOPIC_ARN"],
        Subject="文継の処理で障害が発生しました",
        Message=f"エラー {len(batch['logEvents'])}件\nリクエストまたはイベントID：{', '.join(ids)}\n{url}",
    )
