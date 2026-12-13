# 障害を処理・DB・タイムアウト・外部依存・非同期に分け、正常・不正形式と機密値を除外する。

検査項目 `tests/test_operations.py::test_failure_categories`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L236 [
        failure_kind(e)
        for e in (
            ValueError(),
            sqlite3.OperationalError(),
            TimeoutError(),
            EndpointConnectionError(endpoint_url="sensitive"),
        )
    ] == [Failure.APPLICATION, Failure.DATABASE, Failure.TIMEOUT, Failure.DEPENDENCY] → [<Failure.APP...ENCY: '外部依存'>] == [<Failure.APP...ENCY: '外部依存'>]
L259 classify({"message": json.dumps(event)})[:3] == (category, rid, rid) → (<Failure.APP...000000000001') == (<Failure.APP...000000000001')
L260 classify({"message": json.dumps(event | {"status": 200})}) is None → None is None
L259 classify({"message": json.dumps(event)})[:3] == (category, rid, rid) → (<Failure.DAT...000000000001') == (<Failure.DAT...000000000001')
L260 classify({"message": json.dumps(event | {"status": 200})}) is None → None is None
L259 classify({"message": json.dumps(event)})[:3] == (category, rid, rid) → (<Failure.TIM...000000000001') == (<Failure.TIM...000000000001')
L260 classify({"message": json.dumps(event | {"status": 200})}) is None → None is None
L259 classify({"message": json.dumps(event)})[:3] == (category, rid, rid) → (<Failure.DEP...000000000001') == (<Failure.DEP...000000000001')
L260 classify({"message": json.dumps(event | {"status": 200})}) is None → None is None
L259 classify({"message": json.dumps(event)})[:3] == (category, rid, rid) → (<Failure.ASY...000000000001') == (<Failure.ASY...000000000001')
L260 classify({"message": json.dumps(event | {"status": 200})}) is None → None is None
L261 classify({"record": {"status": "timeout", "requestId": rid}}) == (Failure.TIMEOUT, rid, rid, [rid]) → (<Failure.TIM...00000000001']) == (<Failure.TIM...00000000001'])
L262 classify({"record": "unknown", "level": "INFO"}) is None → None is None
L263 "sensitive" not in str(classify({"level": "ERROR", "requestId": "sensitive"})) → 'sensitive' not in "(<Failure.A...7f7a27ae3'])"
```
