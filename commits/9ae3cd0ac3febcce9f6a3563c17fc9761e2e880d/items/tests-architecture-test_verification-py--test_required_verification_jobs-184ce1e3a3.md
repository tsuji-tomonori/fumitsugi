# マージ判定には品質・受入・Quint・Lean・配布の各検証結果がすべて届く。

検査項目 `tests/architecture/test_verification.py::test_required_verification_jobs`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L26 {"quality", "acceptance", "quint", "lean", "distribution"} <= required → {'acceptance', 'distribution', 'lean', 'quality', 'quint'} <= {'acceptance', 'distribution', 'lean', 'quality', 'quint', 'reports', ...}
```
