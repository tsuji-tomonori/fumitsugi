# 配置形式・初期可視ID・重複ID・削除履歴・旧クライアントの喪失を拒否する。

検査項目 `tests/test_native_sheets.py::test_native_sheet_layout_contract_negatives`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L427 old.get("layout_version") is None → None is None
期待した例外 ValueError → シート配置の形式を確認してください。
期待した例外 ValueError → シート配置の形式が不明です。
期待した例外 ValueError → 削除したシートIDは再利用できません。
期待した例外 ValueError → 本文には可視のシートを一つ選択してください。
期待した例外 ValueError → シート名は重複しない1〜200文字、シート数は1〜10件です。
期待した例外 ValueError → 重複しない1〜200文字のシート名を入力してください。
期待した例外 ValueError → 行列数を確認してください。
期待した例外 ValueError → 行列数を確認してください。
期待した例外 ValueError → 重複しない1〜200文字のシート名を入力してください。
期待した例外 ValueError → 対象のシートが見つかりません。
期待した例外 ValueError → シート名は重複しない1〜200文字、シート数は1〜10件です。
L449 layout.move(many, identifier, -1) == many → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L450 layout.move(many, "s8", 1) == many → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
期待した例外 ValueError → シート対応の編集画面で最新版を再取得してください。
期待した例外 ValueError → 旧クライアントによるシートの消失を拒否しました。
期待した例外 ValueError → 旧クライアントによるシートの消失を拒否しました。
```
