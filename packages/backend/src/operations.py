"""AWSリクエストの識別子を使い、業務データを含めずに障害を通知する。"""

import base64
import gzip
import hashlib
import json
import os
import re
from datetime import date
from urllib.parse import quote

from packages.backend.src.event_log import Event, Failure, Operation, active, emit, identifier, scope, session_id


def api_result(event, context, status):
    if active.get() is not None:
        return emit(Operation.API, status)
    with scope(context, session=session_id(event)):
        return emit(Operation.API, status)


NOTICE_MAX_BYTES = 8192
CONTEXT_MS = 300000


def incidents(rows):
    """購読配信内で同じ実行の行だけをまとめ、異なる相関IDを混ぜない。"""
    groups = {}
    for row in rows:
        event = failure_event(row)
        if event is None:
            continue
        category, request_id, trace, key = event
        group = groups.setdefault(
            tuple(key), {"request": request_id, "trace": trace, "categories": set(), "ids": set(), "stamps": []}
        )
        if group["trace"] != trace or row["id"] in group["ids"]:
            continue
        group["ids"].add(row["id"])
        group["categories"].add(category)
        stamp = row.get("timestamp")
        if type(stamp) is int and 0 < stamp < 10**14:
            group["stamps"].append(stamp)
    return groups


def incident_message(batch, incident, region):
    req, trace = incident["request"], incident["trace"]
    categories = "、".join(sorted(incident["categories"]))
    text = f"障害分類：{categories}\n要求ID：{req}\n相関ID：{trace}\n"
    text += f"障害ログ件数：{len(incident['ids'])}（今回の購読配信内・重複行を除く）\n"
    if identifier(req):
        terms = " ".join(f'"{value}"' for value in dict.fromkeys((req, trace)))
        text += f"ログ内の絞り込み条件：{terms}\n"
    else:
        text += "要求ID未記録。ストリームと時間帯で調査してください。\n"
    stamps = incident["stamps"]
    if stamps:
        start, end = max(0, min(stamps) - CONTEXT_MS), max(stamps) + CONTEXT_MS
        text += f"調査時間帯（Unix時刻ms）：{start}〜{end}\n"
    else:
        text += "調査時間帯：記録なし\n"
    text += "ログの原文は閲覧権限のある運用担当者だけが確認してください。\n"
    # 固定された購読グループだけをURLへ転記し、不明なストリームはグループと時刻で調べる。
    group = os.environ.get("FAILURE_LOG_GROUP")
    fallback = text + "ログのリンクを生成できません。運用担当者が該当ロググループを確認してください。"
    if not group or group != batch.get("logGroup") or not re.fullmatch(r"[A-Za-z0-9_./#-]{1,512}", group):
        return fallback
    encoded = quote(group, safe="").replace("%", "$")
    base = f"https://{region}.console.aws.amazon.com/cloudwatch/home?region={region}#logsV2:log-groups/log-group/{encoded}"
    stream = batch.get("logStream")
    if lambda_log_stream(stream):
        url = base + "/log-events/" + quote(stream, safe="").replace("%", "$")
        if stamps:
            url += f"$3Fstart$3D{start}$26end$3D{end}"
        if len((text + url).encode()) <= NOTICE_MAX_BYTES:
            return text + url
    group_link = fallback + "\n" + base
    return group_link if len(group_link.encode()) <= NOTICE_MAX_BYTES else fallback


def lambda_log_stream(value):
    # Lambdaカスタムグループ: YYYY/MM/DD/<function_name>[<version>][<execution_environment_GUID>]
    # https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-loggroups.html
    if not isinstance(value, str) or not 0 < len(value) <= 512:
        return False
    match = re.fullmatch(
        r"(\d{4})/(\d{2})/(\d{2})/[A-Za-z0-9_-]{1,64}\[(?:\$LATEST|[1-9][0-9]*)\]"
        r"\[(?:[a-fA-F0-9]{32}|[a-fA-F0-9]{8}(?:-[a-fA-F0-9]{4}){3}-[a-fA-F0-9]{12})\]",
        value,
        flags=re.ASCII,
    )
    if match is None:
        return False
    try:
        date(*map(int, match.groups()))
    except ValueError:
        return False
    return True


def notify(event, context):
    import boto3
    from botocore.config import Config
    from botocore.exceptions import ClientError

    batch = json.loads(gzip.decompress(base64.b64decode(event["awslogs"]["data"])))
    if batch["messageType"] != "DATA_MESSAGE" or not batch["logEvents"]:
        return
    # 旧版は環境変数を持たない。新版のCDKは購読元を明示して配送自体の通知ループを二重に防ぐ。
    if (source := os.environ.get("FAILURE_LOG_GROUP")) and batch["logGroup"] != source:
        return
    region = os.environ["AWS_REGION"]
    client = boto3.client(
        "stepfunctions", config=Config(connect_timeout=2, read_timeout=4, retries={"total_max_attempts": 1})
    )
    for key, incident in incidents(batch["logEvents"]).items():
        # 旧版と同じ識別子のままにし、再送や切戻しでも同じ実行を二重配送しない。
        name = hashlib.sha256(json.dumps([batch["logGroup"], key]).encode()).hexdigest()
        message = incident_message(batch, incident, region)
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
    # 購読データの各行は独立。壊れた一行で残りの正規ログの配送を止めない。
    if (
        not isinstance(row, dict)
        or not isinstance(row.get("id"), str)
        or not row["id"]
        or not isinstance(row.get("message"), str)
    ):
        return None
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
        # API・公開は入口の実行IDを相関IDにする。異なる相関を持つのはキュー索引だけ。
        # 先着した不正な相関で同じ実行の正規ログを上書き・遮断させない。
        if typed.operation != Operation.INDEX and req != trace:
            return None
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
