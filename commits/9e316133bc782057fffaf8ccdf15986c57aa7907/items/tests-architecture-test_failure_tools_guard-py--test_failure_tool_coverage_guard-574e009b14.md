# フィルターの取り違え・通知実測欠損・実メールの混同・別版を拒否する。

検査項目 `tests/architecture/test_failure_tools_guard.py::test_failure_tool_coverage_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L60 failure_delivery.await_delivery(running, "fixture-arn") == [{"status": "SUCCEEDED"}] → [{'status': 'SUCCEEDED'}] == [{'status': 'SUCCEEDED'}]
L61 running.calls == 2 and pauses == [0.05] → (2 == 2 and [0.05] == [0.05]
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
期待した例外 AssertionError → RUNNING
L65 timeout.calls == 100 and len(pauses) == 101 → (100 == 100 and 101 == 101)
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
期待した例外 AssertionError → 
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
期待した例外 AssertionError → FAILED
L53 stateMachineArn == "fixture-arn" → 'fixture-arn' == 'fixture-arn'
期待した例外 AssertionError → 
L73 service == "logs" → 'logs' == 'logs'
L38 [json.loads(row) for row in logEventMessages] == [
                {"level": "INFO"},
                {"level": "ERROR"},
                {"record": {"status": "error"}},
                {"record": {"status": "timeout"}},
                {"record": {"status": "success"}},
            ] → [{'level': 'I...: 'success'}}] == [{'level': 'I...: 'success'}}]
L80 calls == ["fixture-group", "fixture-pattern"] → ['fixture-gro...ture-pattern'] == ['fixture-gro...ture-pattern']
期待した例外 AssertionError → 
L110 not cli_output.exists() → not False
L112 json.loads(cli_output.read_text()) == receipt → {'source': {'...b0ef011', ...} == {'source': {'...b0ef011', ...}
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_failure_tool_coverage_gua0/fake-cli-receipt.json'
L116 cli_output.read_bytes() == before → b'{\n  "sourc...rue\n  }\n}\n' == b'{\n  "sourc...rue\n  }\n}\n'
L117 cli_observed == [str(template)] * 3 → ['/tmp/pytest...emplate.json'] == ['/tmp/pytest...emplate.json']
L118 failure_delivery.verify_delivery(receipt, template, source, 1) == receipt → {'source': {'...b0ef011', ...} == {'source': {'...b0ef011', ...}
L119 "actual AWS and email delivery not evaluated" in receipt["scope"] → 'actual AWS and email delivery not evaluated' in 'synthetic Moto SNS/SQS/StepFunctions; actual AWS and email delivery not evaluated'
期待した例外 ValueError → 合成障害通知の試行または実測結果が一致しません。
期待した例外 ValueError → 合成障害通知の試行または実測結果が一致しません。
期待した例外 ValueError → 合成障害通知の試行または実測結果が一致しません。
期待した例外 ValueError → 合成障害通知の試行または実測結果が一致しません。
期待した例外 ValueError → 合成障害通知の試行または実測結果が一致しません。
期待した例外 ValueError → 合成障害通知の試行または実測結果が一致しません。
期待した例外 ValueError → 合成障害通知の実行元・構成・記録が一致しません。
期待した例外 ValueError → 合成障害通知の実行元・構成・記録が一致しません。
期待した例外 ValueError → 合成障害通知の実行元・構成・記録が一致しません。
期待した例外 ValueError → 合成障害通知の実行元・構成・記録が一致しません。
L172 check(report) == {FAILURE_TOOL: {"line": (4, 4), "branch": (2, 2)}} → {'packages/to...nch': (2, 2)}} == {'packages/to...nch': (2, 2)}}
期待した例外 ValueError → 障害配信検査器の版・試行・実測原本が一致しません。
期待した例外 ValueError → 障害配信検査器の版・試行・実測原本が一致しません。
期待した例外 ValueError → 障害配信検査器の版・試行・実測原本が一致しません。
期待した例外 ValueError → 障害配信検査器の版・試行・実測原本が一致しません。
期待した例外 ValueError → packages/tools/testing/failure_delivery.py branch: 1/2 が 85％を下回っています。
期待した例外 ValueError → 障害配信検査器の実ソース分母が不一致です: packages/tools/testing/failure_delivery.py
期待した例外 ValueError → 障害配信検査器の版・試行・実測原本が一致しません。
期待した例外 ValueError → 合成障害通知の実行元・構成・記録が一致しません。
期待した例外 ValueError → 障害配信検査器のソース・ロックまたは実測原本が不足しています。
```
