# 証跡公開はmain統合SHAに対応する一件のマージ済みPRだけを受け入れる。

検査項目 `tests/architecture/test_quality_gates.py::test_archive_lineage`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L162 result["head"] == pr["head"]["sha"] and result["merged_pr"] == 5 → ('bbbbbbbbbbbb...bbbbbbbbbbbbb' == 'bbbbbbbbbbbb...bbbbbbbbbbbbb'
期待した例外 ValueError → 統合版とマージ済みPRが一致しません。
期待した例外 ValueError → 統合版とマージ済みPRが一致しません。
期待した例外 ValueError → 統合版とマージ済みPRが一致しません。
期待した例外 ValueError → 統合版とマージ済みPRが一致しません。
```
