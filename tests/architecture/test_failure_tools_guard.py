"""合成障害配信の計測封印とCloudWatch境界の独立検査。実AWSには接続しない。"""

import json
import runpy
import sys
from copy import deepcopy
from hashlib import sha256

from packages.tools.testing import failure_delivery
from packages.tools.testing.coverage_gate import (
    FAILURE_TOOL,
    FAILURE_TOOL_RUNNER,
    SYNTHETIC_TOOL_RUNNER,
    verify_failure_tools,
)


def test_failure_tool_coverage_guard(tmp_path, expected_error, monkeypatch):
    """フィルターの取り違え・通知実測欠損・実メールの混同・別版を拒否する。"""
    import boto3

    source = {"sha": "a" * 40, "run": "fixture"}
    evidence = tmp_path / "evidence"
    evidence.mkdir()
    template = evidence / "synthetic-lifecycle-template.json"
    template.write_text('{"Resources":{}}')
    filter_stack = tmp_path / "simulated-stack.json"
    filter_stack.write_text('{"Fumitsugi":{"FailureLogGroup":"fixture-group"}}')
    calls = []

    class Logs:
        def describe_subscription_filters(self, *, logGroupName):
            calls.append(logGroupName)
            return {"subscriptionFilters": [{"filterPattern": "fixture-pattern"}]}

        def test_metric_filter(self, *, filterPattern, logEventMessages):
            calls.append(filterPattern)
            assert [json.loads(row) for row in logEventMessages] == [
                {"level": "INFO"},
                {"level": "ERROR"},
                {"record": {"status": "error"}},
                {"record": {"status": "timeout"}},
                {"record": {"status": "success"}},
            ]
            return {"matches": [{"eventMessage": row} for row in logEventMessages[1:4]]}

    class Flows:
        def __init__(self, statuses):
            self.statuses = iter(statuses)
            self.calls = 0

        def list_executions(self, *, stateMachineArn):
            assert stateMachineArn == "fixture-arn"
            self.calls += 1
            return {"executions": [{"status": status} for status in next(self.statuses)]}

    pauses = []
    monkeypatch.setattr(failure_delivery.time, "sleep", pauses.append)
    running = Flows([["RUNNING"], ["SUCCEEDED"]])
    assert failure_delivery.await_delivery(running, "fixture-arn") == [{"status": "SUCCEEDED"}]
    assert running.calls == 2 and pauses == [0.05]
    timeout = Flows([["RUNNING"]] * 100)
    with expected_error(AssertionError, match="RUNNING"):
        failure_delivery.await_delivery(timeout, "fixture-arn")
    assert timeout.calls == 100 and len(pauses) == 101
    for states in ([], ["FAILED"], ["SUCCEEDED", "SUCCEEDED"]):
        with expected_error(AssertionError):
            failure_delivery.await_delivery(Flows([states]), "fixture-arn")

    logs = Logs()

    def boundary(service):
        assert service == "logs", "only isolated CloudWatch mock"
        return logs

    # この実行のSDK通信は実装入口で遮断する。実サービスを一切使用しない。
    monkeypatch.setattr(boto3, "client", boundary)
    monkeypatch.setattr(sys, "argv", ["failure_delivery", "--aws-filter", str(filter_stack)])
    runpy.run_module("packages.tools.testing.failure_delivery", run_name="__main__")
    assert calls == ["fixture-group", "fixture-pattern"]
    monkeypatch.setattr(logs, "test_metric_filter", lambda **_: {"matches": []})
    with expected_error(AssertionError):
        failure_delivery.check_filter(logs, "fixture-pattern")

    observations = {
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
    # 架空の既知観測。実Moto測定は別ジョブの既存試験からのみ生産する。
    receipt = failure_delivery.delivery_receipt(template, observations, source, 1)
    # CLIの写像だけは固定観測で単体検査する。実Motoの本体位置はこの試験では計測されない。
    cli_observed = []

    def fixture_delivery(path):
        cli_observed.append(path)
        return observations.copy()

    monkeypatch.setattr(failure_delivery, "run", fixture_delivery)
    monkeypatch.setattr("packages.tools.ci.provenance.identity", lambda: source)
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "1")
    cli_output = tmp_path / "fake-cli-receipt.json"
    failure_delivery.main([str(template)])
    assert not cli_output.exists()
    failure_delivery.main([str(template), str(cli_output)])
    assert json.loads(cli_output.read_text()) == receipt
    before = cli_output.read_bytes()
    with expected_error(FileExistsError):
        failure_delivery.main([str(template), str(cli_output)])
    assert cli_output.read_bytes() == before
    assert cli_observed == [str(template)] * 3
    assert failure_delivery.verify_delivery(receipt, template, source, 1) == receipt
    assert "actual AWS and email delivery not evaluated" in receipt["scope"]
    for delta in (
        {"duplicates": 1},
        {"private_body_present": True},
        {"queue_messages": True},
        {"filter_selected": [0, 1, 2, 3]},
        {"execution_statuses": ["RUNNING"]},
    ):
        with expected_error(ValueError, match="実測結果"):
            failure_delivery.delivery_receipt(template, observations | delta, source, 1)
    with expected_error(ValueError, match="試行"):
        failure_delivery.delivery_receipt(template, observations, source, 0)
    for delta in ({"scope": "production"}, {"attempt": 2}, {"attempt": True}, {"source": {"sha": "b" * 40}}):
        with expected_error(ValueError, match="構成・記録"):
            failure_delivery.verify_delivery(receipt | delta, template, source, 1)

    (evidence / failure_delivery.REPORT).write_text(json.dumps(receipt))
    names = (FAILURE_TOOL, FAILURE_TOOL + ".lock", FAILURE_TOOL_RUNNER, SYNTHETIC_TOOL_RUNNER)
    for name in names:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("def check(n):\n    if n:\n        return 1\n    return 2\n")
    (tmp_path / "pyproject.toml").write_text("[tool.fumitsugi.coverage]\nline=90\nbranch=85\n")

    def hashes():
        return {
            name: sha256((evidence / name).read_bytes()).hexdigest()
            for name in (failure_delivery.REPORT, template.name)
        }

    report = {
        "source": source,
        "attempt": 1,
        "sources": {name: sha256((tmp_path / name).read_bytes()).hexdigest() for name in names},
        "receipts": hashes(),
        "coverage": {
            "meta": {"branch_coverage": True},
            "files": {
                FAILURE_TOOL: {
                    "summary": {"covered_lines": 4, "num_statements": 4, "covered_branches": 2, "num_branches": 2},
                    "executed_lines": [1, 2, 3, 4],
                    "missing_lines": [],
                    "excluded_lines": [],
                    "executed_branches": [[2, 3], [2, 4]],
                    "missing_branches": [],
                }
            },
        },
    }

    def check(value):
        return verify_failure_tools(tmp_path, evidence, value, source, 1)

    assert check(report) == {FAILURE_TOOL: {"line": (4, 4), "branch": (2, 2)}}
    for key, bad in (("attempt", 2), ("sources", {}), ("source", {}), ("receipts", {})):
        with expected_error(ValueError, match="一致しません"):
            check(report | {key: bad})
    wrong = deepcopy(report)
    row = wrong["coverage"]["files"][FAILURE_TOOL]
    row["missing_branches"].append(row["executed_branches"].pop())
    row["summary"]["covered_branches"] -= 1
    with expected_error(ValueError, match="下回っています"):
        check(wrong)
    wrong = deepcopy(report)
    wrong["coverage"]["files"][FAILURE_TOOL]["executed_lines"][0] = 100
    with expected_error(ValueError, match="分母"):
        check(wrong)
    (evidence / failure_delivery.REPORT).write_text(json.dumps(receipt | {"scope": "production"}))
    with expected_error(ValueError, match="実測原本"):
        check(report)
    with expected_error(ValueError, match="構成・記録"):
        check(report | {"receipts": hashes()})
    (evidence / failure_delivery.REPORT).unlink()
    with expected_error(ValueError, match="不足"):
        check(report)
