# 入口での応答と円建て請求を対象月別に集計し、欠測・未確定・合成値を実績の合格に含めない。

検査項目 `tests/test_operations.py::test_monthly_results`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L509 report()["routes"]["閲覧"]["p95_ms"] == 1900 → 1900 == 1900
L510 report()["routes"]["閲覧"]["passed"] and report()["within_budget"] → (True and True)
L511 report()["routes"]["検索"]["passed"] is None → None is None
L512 report("2026-01-18")["within_budget"] is None → None is None
L513 report("2026-01-18")["routes"]["閲覧"]["passed"] is None → None is None
L516 report()["routes"]["閲覧"]["passed"] is False → False is False
L517 report()["routes"]["閲覧"]["timeout"] == 1 → 1 == 1
L520 report()["within_budget"] is False and report()["routes"]["閲覧"]["passed"] is None → (False is False and None is None)
L522 report()["within_budget"] is None → None is None
期待した例外 ValueError → 要求の分類か重複を確認してください。
```
