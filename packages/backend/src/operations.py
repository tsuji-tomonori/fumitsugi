"""AWSリクエストの識別子を使い、業務データを含めずに障害を通知する。"""

import base64
import gzip
import hashlib
import json
import os
from urllib.parse import quote

from packages.backend.src.event_log import Event, Failure, Operation, active, emit, identifier, scope, session_id


def api_result(event, context, status):
    if active.get() is not None:
        return emit(Operation.API, status)
    with scope(context, session=session_id(event)):
        return emit(Operation.API, status)


def notify(event, context):
    import boto3
    from botocore.exceptions import ClientError

    batch = json.loads(gzip.decompress(base64.b64decode(event["awslogs"]["data"])))
    if batch["messageType"] != "DATA_MESSAGE" or not batch["logEvents"]:
        return
    region = os.environ["AWS_REGION"]
    group, stream = (quote(batch[key], safe="").replace("%", "$") for key in ("logGroup", "logStream"))
    url = f"https://{region}.console.aws.amazon.com/cloudwatch/home?region={region}#logsV2:log-groups/log-group/{group}/log-events/{stream}"
    client = boto3.client("stepfunctions")
    for row in batch["logEvents"]:
        incident = failure_event(row)
        if incident is None:
            continue
        category, request_id, trace, key = incident
        name = hashlib.sha256(json.dumps([batch["logGroup"], key]).encode()).hexdigest()
        message = f"障害分類：{category}\n要求ID：{request_id}\n相関ID：{trace}\n{url}"
        try:
            client.start_execution(
                stateMachineArn=os.environ["DELIVERY_ARN"],
                name=name,
                input=json.dumps({"message": message}, ensure_ascii=False),
            )
        except ClientError as exc:
            if exc.response["Error"]["Code"] != "ExecutionAlreadyExists":
                raise


def failure_event(row):
    try:
        data = json.loads(row["message"])
    except ValueError:
        return None
    if not isinstance(data, dict):
        return None
    try:
        typed = Event.model_validate_json(data.get("message", ""))
    except ValueError, TypeError:
        typed = None
    if typed:
        if typed.status < 500:
            return None
        req = str(typed.requestId or typed.trace)
        trace = str(typed.trace)
        key = [req, trace] if typed.operation == Operation.INDEX else [req]
        return typed.failure or Failure.APPLICATION, req, trace, key
    runtime = data.get("record")
    runtime = runtime if isinstance(runtime, dict) else {}
    status = runtime.get("status")
    if status not in ("timeout", "error") and data.get("level") != "ERROR":
        return None
    req = identifier(runtime.get("requestId")) or identifier(data.get("requestId"))
    event_id = str(row["id"])
    safe = str(req) if req else hashlib.sha256(event_id.encode()).hexdigest()
    category = Failure.TIMEOUT if status == "timeout" else Failure.APPLICATION
    return category, safe, safe, [safe]
