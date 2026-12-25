# /// script
# requires-python = ">=3.14,<3.15"
# dependencies = ["moto[stepfunctions,sns,sqs]==5.2.1", "pydantic>=2,<3"]
# ///
"""合成した通知経路を専用の仮想SNS・SQSで検査する。"""

import base64
import gzip
import json
import os
import re
import sys
import time
from hashlib import sha256
from pathlib import Path
from uuid import uuid4


def filter_samples():
    return [
        {"level": "INFO"},
        {"level": "ERROR"},
        {"record": {"status": "error"}},
        {"record": {"status": "timeout"}},
        {"record": {"status": "success"}},
    ]


def check_filter(client, pattern):
    events = [json.dumps(item) for item in filter_samples()]
    result = client.test_metric_filter(filterPattern=pattern, logEventMessages=events)
    assert {hit["eventMessage"] for hit in result["matches"]} == set(events[1:4])


def await_delivery(flows, arn):
    """実行が一意で終端成功すること。不変な待機上限を持ち、RUNNINGを成功にしない。"""
    for _ in range(100):
        executions = flows.list_executions(stateMachineArn=arn)["executions"]
        assert len(executions) == 1
        if executions[0]["status"] != "RUNNING":
            break
        time.sleep(0.05)
    assert executions[0]["status"] == "SUCCEEDED", executions[0]["status"]
    return executions


def run(template):
    if not __debug__:
        raise RuntimeError("合成障害配送でアサーションを省略できません。")
    import boto3
    from moto import mock_aws

    from packages.backend.src.operations import notify

    with mock_aws(config={"stepfunctions": {"execute_state_machine": True}}):
        region = "us-east-1"
        os.environ["AWS_DEFAULT_REGION"] = os.environ["AWS_REGION"] = region
        sns, sqs, flows = (boto3.client(s) for s in ("sns", "sqs", "stepfunctions"))
        topic = sns.create_topic(Name="failures")["TopicArn"]
        queue = sqs.create_queue(QueueName="delivery")["QueueUrl"]
        arn = sqs.get_queue_attributes(QueueUrl=queue, AttributeNames=["QueueArn"])["Attributes"]["QueueArn"]
        sns.subscribe(TopicArn=topic, Protocol="sqs", Endpoint=arn)
        resources = json.loads(Path(template).read_text())["Resources"]
        [topic_id] = [k for k, r in resources.items() if r["Type"] == "AWS::SNS::Topic"]
        [workflow] = [
            r["Properties"] for r in resources.values() if r["Type"] == "AWS::StepFunctions::StateMachine"
        ]
        parts = workflow["DefinitionString"]["Fn::Join"][1]
        substitutions = {"AWS::Partition": "aws", topic_id: topic}
        definition = "".join(piece if isinstance(piece, str) else substitutions[piece["Ref"]] for piece in parts)
        os.environ["DELIVERY_ARN"] = flows.create_state_machine(
            name="delivery", definition=definition, roleArn="arn:aws:iam::123456789012:role/delivery"
        )["stateMachineArn"]
        [subscription] = [
            r["Properties"] for r in resources.values() if r["Type"] == "AWS::Logs::SubscriptionFilter"
        ]
        pattern = subscription["FilterPattern"]
        comparisons = re.findall(r'\(\$\.([\w.]+) = "([^"]+)"\)', pattern)
        assert pattern == "{ " + " || ".join(f'($.{key} = "{value}")' for key, value in comparisons) + " }"
        selected = []
        for i, sample in enumerate(filter_samples()):
            if any(
                (sample if "." not in key else sample.get("record", {})).get(key.split(".")[-1]) == value
                for key, value in comparisons
            ):
                selected.append(i)
        assert selected == [1, 2, 3]
        rid = str(uuid4())
        events = [
            {"id": "1", "message": json.dumps({"level": "ERROR", "requestId": rid, "message": "非公開本文"})},
            {"id": "2", "message": json.dumps({"record": {"status": "error", "requestId": rid}})},
        ]

        os.environ["FAILURE_LOG_GROUP"] = "/test"

        def send(rows):
            payload = {
                "messageType": "DATA_MESSAGE",
                "logGroup": "/test",
                "logStream": "2026/12/25/fixture-stream[1][0123456789abcdef0123456789abcdef]",
                "logEvents": rows,
            }
            event = {"awslogs": {"data": base64.b64encode(gzip.compress(json.dumps(payload).encode())).decode()}}
            notify(event, None)

        send(events)
        send(list(reversed(events)))
        executions = await_delivery(flows, os.environ["DELIVERY_ARN"])
        messages = sqs.receive_message(QueueUrl=queue, MaxNumberOfMessages=10)["Messages"]
        [message] = messages
        body = json.loads(message["Body"])
        assert body["TopicArn"] == topic and body["Subject"] == "文継の処理で障害が発生しました"
        assert rid in body["Message"] and "非公開本文" not in body["Message"]
        assert "cloudwatch/home" in body["Message"]
        duplicates = sqs.receive_message(QueueUrl=queue).get("Messages", [])
        assert not duplicates
        print("仮想SNS→SQSの受信1件。要求ID・本文・配送先・再送抑止を確認。実メール受信は対象外。")
        return {
            "filter_selected": selected,
            "execution_statuses": [row["status"] for row in executions],
            "queue_messages": len(messages),
            "duplicates": len(duplicates),
            "topic_bound": body["TopicArn"] == topic,
            "subject_matches": body["Subject"] == "文継の処理で障害が発生しました",
            "correlation_present": rid in body["Message"],
            "private_body_present": "非公開本文" in body["Message"],
            "log_link_present": "cloudwatch/home" in body["Message"],
        }


REPORT = "failure-delivery.json"
SCOPE = "synthetic Moto SNS/SQS/StepFunctions; actual AWS and email delivery not evaluated"


def delivery_receipt(template, observed, source, attempt):
    """同じ合成構成・実行の実測だけを封印し、応答本文や実要求IDの採録を禁止する。"""
    expected = {
        "filter_selected": [1, 2, 3],
        "execution_statuses": ["SUCCEEDED"],
        "queue_messages": 1,
        "duplicates": 0,
        "topic_bound": True,
        "subject_matches": True,
        "correlation_present": True,
        "private_body_present": False,
        "log_link_present": True,
    }
    if (
        type(attempt) is not int
        or attempt < 1
        or json.dumps(observed, sort_keys=True) != json.dumps(expected, sort_keys=True)
    ):
        raise ValueError("合成障害通知の試行または実測結果が一致しません。")
    return {
        "source": source,
        "attempt": attempt,
        "scope": SCOPE,
        "template_sha256": sha256(template.read_bytes()).hexdigest(),
        "measurements": observed,
    }


def verify_delivery(report, template, source, attempt):
    expected = delivery_receipt(template, report.get("measurements"), source, attempt)
    if json.dumps(report, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError("合成障害通知の実行元・構成・記録が一致しません。")
    return report


def main(args):
    if args[0] == "--aws-filter":
        import boto3

        logs = boto3.client("logs")
        group = json.loads(Path(args[1]).read_text())["Fumitsugi"]["FailureLogGroup"]
        [subscription] = logs.describe_subscription_filters(logGroupName=group)["subscriptionFilters"]
        check_filter(logs, subscription["filterPattern"])
    else:
        observations = run(args[0])
        if len(args) == 2:
            from packages.tools.ci.provenance import identity

            result = delivery_receipt(
                Path(args[0]), observations, identity(), int(os.environ["GITHUB_RUN_ATTEMPT"])
            )
            with Path(args[1]).open("x", encoding="utf-8") as out:
                json.dump(result, out, ensure_ascii=False, indent=2)
                out.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
