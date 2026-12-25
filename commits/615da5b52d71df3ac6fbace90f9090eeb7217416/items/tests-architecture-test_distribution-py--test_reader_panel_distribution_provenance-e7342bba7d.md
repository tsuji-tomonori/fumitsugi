# 出典の版・視点が一致し、AIの操作証跡に欠落・混入・差し替えがあれば配布しない。

検査項目 `tests/architecture/test_distribution.py::test_reader_panel_distribution_provenance`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1292 len(reader_panel_files(directory, source)) == 9 → 9 == 9
L1321 len(reader_panel_files(directory, source)) == 9 → 9 == 9
```
