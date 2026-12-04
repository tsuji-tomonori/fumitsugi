"""AWSリクエストの識別子を使い、業務データを含めずに障害を通知する。"""

import base64
import gzip
import json
import os
from urllib.parse import quote

from packages.backend.src.event_log import Event, Operation, active, emit, identifier, scope, session_id


def api_result(event, context, status):
    if active.get() is not None:
        return emit(Operation.API, status)
    with scope(context, session=session_id(event)):
        return emit(Operation.API, status)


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
        record = record if isinstance(record, dict) else {}
        try:
            event_record = Event.model_validate_json(record.get("message", ""))
            ids.append(str(event_record.trace))
        except ValueError, TypeError:
            key = identifier(record.get("requestId")) or identifier(row["id"])
            if key or (row["id"].isascii() and row["id"].isdigit() and len(row["id"]) <= 80):
                ids.append(str(key or row["id"]))
    boto3.client("sns").publish(
        TopicArn=os.environ["TOPIC_ARN"],
        Subject="文継の処理で障害が発生しました",
        Message=f"エラー {len(batch['logEvents'])}件\nリクエストまたはイベントID：{', '.join(ids)}\n{url}",
    )
