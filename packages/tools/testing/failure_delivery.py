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


def run(template):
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
        for _ in range(100):
            executions = flows.list_executions(stateMachineArn=os.environ["DELIVERY_ARN"])["executions"]
            assert len(executions) == 1
            if executions[0]["status"] != "RUNNING":
                break
            time.sleep(0.05)
        assert executions[0]["status"] == "SUCCEEDED", executions[0]["status"]
        [message] = sqs.receive_message(QueueUrl=queue, MaxNumberOfMessages=10)["Messages"]
        body = json.loads(message["Body"])
        assert body["TopicArn"] == topic and body["Subject"] == "文継の処理で障害が発生しました"
        assert rid in body["Message"] and "非公開本文" not in body["Message"]
        assert "cloudwatch/home" in body["Message"]
        assert not sqs.receive_message(QueueUrl=queue).get("Messages")
        print("仮想SNS→SQSの受信1件。要求ID・本文・配送先・再送抑止を確認。実メール受信は対象外。")


if __name__ == "__main__":
    if sys.argv[1] == "--aws-filter":
        import boto3

        logs = boto3.client("logs")
        group = json.loads(Path(sys.argv[2]).read_text())["Fumitsugi"]["FailureLogGroup"]
        [subscription] = logs.describe_subscription_filters(logGroupName=group)["subscriptionFilters"]
        check_filter(logs, subscription["filterPattern"])
    else:
        run(sys.argv[1])
