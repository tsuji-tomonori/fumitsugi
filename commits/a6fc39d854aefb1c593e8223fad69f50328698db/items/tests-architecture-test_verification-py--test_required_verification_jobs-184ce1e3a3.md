# マージ判定には品質・受入・Quint・Lean・配布の各検証結果がすべて届く。

検査項目 `tests/architecture/test_verification.py::test_required_verification_jobs`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L26 {"quality", "acceptance", "quint", "lean", "distribution"} <= required → {'acceptance', 'distribution', 'lean', 'quality', 'quint'} <= {'G1', 'G2', 'G3', 'G4', 'G5', 'acceptance', ...}
```
