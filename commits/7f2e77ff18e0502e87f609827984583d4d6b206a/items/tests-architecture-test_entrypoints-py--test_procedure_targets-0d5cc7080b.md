# 手順の壊れた相対リンク、削除タスクや循環、存在しない実行先と引数を拒否する。

検査項目 `tests/architecture/test_entrypoints.py::test_procedure_targets`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → README.md の参照先見出しがありません。
期待した例外 ValueError → README.md の参照先が追跡されていません。
期待した例外 ValueError → '/tmp/pytest-of-runner/pytest-0/outside' is not in the subpath of '/tmp/pytest-of-runner/pytest-0/test_procedure_targets0'
期待した例外 ValueError → '/tmp/pytest-of-runner/pytest-0/README.md' is not in the subpath of '/tmp/pytest-of-runner/pytest-0/test_procedure_targets0'
期待した例外 ValueError → README.md の参照先見出しがありません。
期待した例外 ValueError → README.md の参照先がありません。
期待した例外 ValueError → 実行入口がありません app.py
L139 entries.commands(tmp_path, {"app.py"}, "python -m app --current") == [
        {"path": "app.py", "options": ["--current"]}
    ] → [{'path': 'ap...'--current']}] == [{'path': 'ap...'--current']}]
期待した例外 ValueError → 呼出先が追跡対象にありません。
期待した例外 ValueError → 呼出先が追跡対象にありません。
期待した例外 ValueError → 呼出先が追跡対象にありません。
期待した例外 ValueError → 呼出先が追跡対象にありません。
期待した例外 ValueError → pytest の検証先がありません。
期待した例外 ValueError → pytest のテスト名がありません。
期待した例外 ValueError → pytest の拡張がありません。
期待した例外 ValueError → 未定義の引数 app.py
期待した例外 ValueError → 呼出先が追跡対象にありません。
期待した例外 ValueError → 呼出先が追跡対象にありません。
期待した例外 ValueError → 未定義の引数 pytest
期待した例外 ValueError → 設定には名前付きの項目が必要です。
L165 entries.tasks(tmp_path, files) == entries.tasks(ROOT, files) → {'setup': {'r...es': []}, ...} == {'setup': {'r...es': []}, ...}
期待した例外 ValueError → タスク一覧と案内の目的が一致しません。
期待した例外 ValueError → 未定義または循環するタスクです。
期待した例外 ValueError → 未定義または循環するタスクです。
期待した例外 ValueError → 一括検証で必要な処理が不足しています。
期待した例外 ValueError → 初期化時に全ての固定依存が必要です。
期待した例外 ValueError → 静的検査のコマンドに不足があります。
期待した例外 ValueError → 起動に必要な画面構築がありません。
期待した例外 ValueError → 案内を照合する手順と生成手順を確認してください。
期待した例外 ValueError → 未定義の引数 packages/tools/ci/developer_guide.py
期待した例外 ValueError → 検査できないタスクの入口があります。
```
