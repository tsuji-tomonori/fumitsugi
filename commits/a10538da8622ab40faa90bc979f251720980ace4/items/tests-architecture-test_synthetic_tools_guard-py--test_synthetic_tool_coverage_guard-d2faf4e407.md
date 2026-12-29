# 架空の位置明細は検査器の単体期待値。実Motoの実測合格を表さない。

検査項目 `tests/architecture/test_synthetic_tools_guard.py::test_synthetic_tool_coverage_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L55 verify(record) == {SYNTHETIC_TOOL: {"line": (4, 4), "branch": (2, 2)}} → {'packages/to...nch': (2, 2)}} == {'packages/to...nch': (2, 2)}}
L56 invoked == [({"fixture": receipts[0]}, {"fixture": receipts[1]}, source, 1)] → [({'fixture':...un': '1'}, 1)] == [({'fixture':...un': '1'}, 1)]
期待した例外 ValueError → 合成検査器の版・試行・原本が一致しません。
期待した例外 ValueError → 合成検査器の版・試行・原本が一致しません。
期待した例外 ValueError → 合成検査器の版・試行・原本が一致しません。
期待した例外 ValueError → 合成検査器の版・試行・原本が一致しません。
期待した例外 ValueError → 網羅率ファイル欠落: ['packages/tools/testing/synthetic_lifecycle.py']
期待した例外 ValueError → 合成検査器の実ソース分母が不一致です: packages/tools/testing/synthetic_lifecycle.py
期待した例外 ValueError → packages/tools/testing/synthetic_lifecycle.py branch: 1/2 が 85％を下回っています。
期待した例外 ValueError → 合成検査器の版・試行・原本が一致しません。
期待した例外 ValueError → 合成実測の意味が一致しません
期待した例外 ValueError → 合成検査器のソース・ロックまたは実測原本が不足しています。
```
