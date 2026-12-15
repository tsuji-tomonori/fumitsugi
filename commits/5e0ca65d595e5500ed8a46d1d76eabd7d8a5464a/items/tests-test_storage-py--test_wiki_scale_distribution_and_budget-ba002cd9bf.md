# 同じ条件で同じ版・権限・監査履歴を生成し、クエリの退行を検出する。

検査項目 `tests/test_storage.py::test_wiki_scale_distribution_and_budget`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L209 first["dataset_sha256"] == second["dataset_sha256"] → '6e38c8abe4ea...ab8a45d511d78' == '6e38c8abe4ea...ab8a45d511d78'
L210 first["authorized"] == 36 and first["audit_events"] == 576 → (36 == 36 and 576 == 576)
```
