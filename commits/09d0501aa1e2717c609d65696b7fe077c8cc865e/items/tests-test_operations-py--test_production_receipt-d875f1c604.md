# 実配備の最小記録を新規保存・再読込し、同じ版の再送を許しつつ異なる内容を拒否する。

検査項目 `tests/test_operations.py::test_production_receipt`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L277 client.put_object.call_args.kwargs == {
        "Bucket": "private",
        "Key": f"commits/{sha}/production.json",
        "IfNoneMatch": "*",
        "Body": data,
        "ContentType": "application/json",
    } → {'Bucket': 'p...ch': '*', ...} == {'Bucket': 'p...aaaaa"}', ...}
期待した例外 ValueError → 保存された検証記録が統合版と一致しません。
```
