# 開発者は規約に合うHTTP処理と例外の報告を保ち、同期入出力・期限なし通信・空の例外処理・曖昧な命名を防げる。

検査項目 `tests/architecture/test_python_policy.py::test_delivery_handlers`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L71 phrase in reason and line > 0 → ('同期ファイル操作' in '同期ファイル操作' and 3 > 0)
L71 phrase in reason and line > 0 → ('同期ファイル操作' in '同期ファイル操作' and 4 > 0)
L71 phrase in reason and line > 0 → ('有限タイムアウト' in '外部HTTPの有限タイムアウト' and 2 > 0)
L71 phrase in reason and line > 0 → ('有限タイムアウト' in '外部HTTPの有限タイムアウト' and 2 > 0)
L71 phrase in reason and line > 0 → ('有限タイムアウト' in '外部HTTPの有限タイムアウト' and 2 > 0)
L71 phrase in reason and line > 0 → ('有限タイムアウト' in '外部HTTPの有限タイムアウト' and 2 > 0)
L71 phrase in reason and line > 0 → ('有限タイムアウト' in '外部HTTPの有限タイムアウト' and 2 > 0)
L71 phrase in reason and line > 0 → ('有限タイムアウト' in '外部HTTPの有限タイムアウト' and 2 > 0)
L71 phrase in reason and line > 0 → ('空の例外' in '空の例外処理' and 2 > 0)
L71 phrase in reason and line > 0 → ('空の例外' in '空の例外処理' and 2 > 0)
L71 phrase in reason and line > 0 → ('空の結果' in '例外を空の結果に変換' and 3 > 0)
L71 phrase in reason and line > 0 → ('空の結果' in '例外を空の結果に変換' and 3 > 0)
L71 phrase in reason and line > 0 → ('空の結果' in '例外を空の結果に変換' and 3 > 0)
L71 phrase in reason and line > 0 → ('空の結果' in '例外を空の結果に変換' and 3 > 0)
L71 phrase in reason and line > 0 → ('クラス名' in 'クラス名' and 1 > 0)
L71 phrase in reason and line > 0 → ('関数名' in '関数名' and 1 > 0)
L71 phrase in reason and line > 0 → ('未実装例外' in '未実装例外' and 1 > 0)
L71 phrase in reason and line > 0 → ('未実装例外' in '未実装例外' and 1 > 0)
L71 phrase in reason and line > 0 → ('名前付きlambda' in '名前付きlambda' and 1 > 0)
L71 phrase in reason and line > 0 → ('名前付きlambda' in '名前付きlambda' and 1 > 0)
L84 list(policy.inspect_source("entry.py", code)) == [] → [] == []
L84 list(policy.inspect_source("entry.py", code)) == [] → [] == []
L84 list(policy.inspect_source("entry.py", code)) == [] → [] == []
L84 list(policy.inspect_source("entry.py", code)) == [] → [] == []
L84 list(policy.inspect_source("entry.py", code)) == [] → [] == []
L84 list(policy.inspect_source("entry.py", code)) == [] → [] == []
L84 list(policy.inspect_source("entry.py", code)) == [] → [] == []
L84 list(policy.inspect_source("entry.py", code)) == [] → [] == []
L84 list(policy.inspect_source("entry.py", code)) == [] → [] == []
L84 list(policy.inspect_source("entry.py", code)) == [] → [] == []
期待した例外 ValueError → 受入テストの冒頭に日本語の説明が必要です。tests/test_api.py::test_me
期待した例外 ValueError → 受入テストの冒頭に日本語の説明が必要です。tests/test_api.py::test_me
期待した例外 ValueError → 受入テストの冒頭に日本語の説明が必要です。tests/test_api.py::test_me
期待した例外 ValueError → 追跡先と理由がない試験の除外です。tests/test_a.py L1
```
