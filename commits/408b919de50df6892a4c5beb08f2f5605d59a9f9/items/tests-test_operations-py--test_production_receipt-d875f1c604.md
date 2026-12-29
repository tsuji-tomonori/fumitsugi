# 実配備の最小記録を新規保存・再読込し、同じ版の再送を許しつつ異なる内容を拒否する。

検査項目 `tests/test_operations.py::test_production_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L394 client.put_object.call_args.kwargs == {
        "Bucket": "private",
        "Key": f"commits/{sha}/production.json",
        "IfNoneMatch": "*",
        "Body": data,
        "ContentType": "application/json",
    } → {'Bucket': 'p...ch': '*', ...} == {'Bucket': 'p...aaaaa"}', ...}
期待した例外 ValueError → 保存された検証記録が統合版と一致しません。
期待した例外 ClientError → An error occurred (AccessDenied) when calling the PutObject operation: Unknown
L409 client.get_object.call_count == before → 3 == 3
L421 client.put_object.call_args.kwargs["Bucket"] == "fixture-private" → 'fixture-private' == 'fixture-private'
L422 client.put_object.call_args.kwargs["Key"] == f"commits/{sha}/production.json" → 'commits/aaaa...oduction.json' == 'commits/aaaa...oduction.json'
```
