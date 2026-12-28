# 出典の版・視点が一致し、AIの操作証跡に欠落・混入・差し替えがあれば配布しない。

検査項目 `tests/architecture/test_distribution.py::test_reader_panel_distribution_provenance`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1879 len(reader_panel_files(directory, source)) == 9 → 9 == 9
期待した例外 ValueError → AI・引用の証跡が不足しているか、未登録ファイルが含まれます。
期待した例外 ValueError → AI・引用の証跡が不足しているか、未登録ファイルが含まれます。
期待した例外 ValueError → AI・引用の撮影条件または画像が不一致です: drawer-deadline-390.png
期待した例外 ValueError → AI・引用の証跡が配布元の版または実ブラウザーと一致しません。
期待した例外 ValueError → AI・引用の証跡が配布元の版または実ブラウザーと一致しません。
期待した例外 ValueError → AI・引用の証跡が登録された場面と一致しません。
L1908 len(reader_panel_files(directory, source)) == 9 → 9 == 9
```
