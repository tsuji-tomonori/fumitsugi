# 変異を検出したと判定するのは同一ケースで指定した業務上の検査式が失敗した場合に限る。

検査項目 `tests/architecture/test_quality_gates.py::test_mutation_judgement`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
期待した例外 ValueError → 期待した検査式の失敗ではない
期待した例外 ValueError → 受入テストの不一致または未完了
期待した例外 ValueError → 期待した検査式の失敗ではない
期待した例外 ValueError → 変更前の検査に失敗
期待した例外 ValueError → 期待した検査式の失敗ではない
期待した例外 ValueError → 期待した検査式の失敗ではない
期待した例外 ValueError → 受入テストの不一致または未完了
期待した例外 ValueError → 受入テストの不一致または未完了
期待した例外 ValueError → 実行件数
L392 failure.get("message").startswith("AssertionError: 別の失敗") → True
```
