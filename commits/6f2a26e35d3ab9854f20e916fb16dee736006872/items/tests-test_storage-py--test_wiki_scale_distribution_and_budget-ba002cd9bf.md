# 同じ条件で同じ版・権限・監査履歴を生成し、クエリの退行を検出する。

検査項目 `tests/test_storage.py::test_wiki_scale_distribution_and_budget`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L204 first["dataset_sha256"] == second["dataset_sha256"] → '6e38c8abe4ea...ab8a45d511d78' == '6e38c8abe4ea...ab8a45d511d78'
L205 first["authorized"] == 36 and first["audit_events"] == 576 → (36 == 36 and 576 == 576)
```
