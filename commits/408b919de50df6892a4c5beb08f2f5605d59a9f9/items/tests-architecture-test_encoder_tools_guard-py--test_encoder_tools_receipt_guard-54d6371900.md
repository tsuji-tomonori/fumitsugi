# 専用source3本の分母・SHA・実モデル原本と別実行・欠測・水増しを拒否する。

検査項目 `tests/architecture/test_encoder_tools_guard.py::test_encoder_tools_receipt_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L62 all(row == {"line": (4, 4), "branch": (2, 2)} for row in result.values()) → True
期待した例外 ValueError → encoder検査器の配布元・実行・既存実測記録が一致しません。
期待した例外 ValueError → encoder検査器の配布元・実行・既存実測記録が一致しません。
期待した例外 ValueError → encoder検査器の配布元・実行・既存実測記録が一致しません。
期待した例外 ValueError → encoder検査器の配布元・実行・既存実測記録が一致しません。
期待した例外 ValueError → encoder検査器の分岐測定がありません。
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/tools/testing/encoder_probe.py']
期待した例外 ValueError → 網羅率の対象外ファイル: ['foreign']
期待した例外 ValueError → encoder検査器の実ソース分母が不一致です: packages/tools/testing/encoder_probe.py
期待した例外 ValueError → packages/tools/testing/encoder_probe.py branch: 1/2 が 85％を下回っています。
期待した例外 ValueError → encoder検査器の配布元・実行・既存実測記録が一致しません。
期待した例外 ValueError → encoder検査器の配布正本または実測記録が不足しています。
```
