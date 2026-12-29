# 実配布フォルダとZIPの展開サイズをLambdaと付属レイヤーへ結び、未観測・版ずれ・未登録を合格扱いしない。

検査項目 `tests/architecture/test_infrastructure.py::test_capacity_asset_manifest`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1784 result == {
        "layers": {"Layer": 5},
        "functions": {"Api": {"code": 3, "layers": ["Layer"], "total": 8, "reserved": None}},
    } → {'layers': {'...rved': None}}} == {'layers': {'...rved': None}}}
L1790 report["observations"] == {
        "スタック資源数": 7,
        "最大関数サイズ（バイト）": 8,
        "最大付属レイヤー数": 1,
        "同時実行": None,
    } → {'スタック資源数': 7... '同時実行': None} == {'スタック資源数': 7... '同時実行': None}
L1796 report["account"]["status"] == "未取得" and report["reserved_concurrency"] == 0 → ('\u672a\u53d6\u5f97' == '\u672a\u53d6\u5f97'
L1797 validate_report(template, report, source, sha) == report → {'source': {'...', ...}], ...} == {'source': {'...', ...}], ...}
期待した例外 ValueError → 容量証跡の合成元・配布サイズまたは取得元が一致しません。
期待した例外 ValueError → 容量証跡の合成元・配布サイズまたは取得元が一致しません。
期待した例外 ValueError → 容量証跡の合成元・配布サイズまたは取得元が一致しません。
期待した例外 ValueError → Lambda配布資材をmanifestで特定できません。
期待した例外 ValueError → 配布資材が合成フォルダの外を参照しています。
期待した例外 ValueError → 付属Lambdaレイヤーの実サイズが未確認です。
L1823 (
                capacity_report(template, measured, source, sha)["observations"]["最大関数サイズ（バイト）"]
                == size
            ) → 262143999 == 262143999
L1823 (
                capacity_report(template, measured, source, sha)["observations"]["最大関数サイズ（バイト）"]
                == size
            ) → 262144000 == 262144000
期待した例外 ValueError → Lambdaの配布サイズ・レイヤー・上限が不正です。
L1834 capacity_report(expanded, result, source, sha)["observations"]["スタック資源数"] == 500 → 500 == 500
期待した例外 ValueError → スタック資源上限または配布サイズが不正です。
```
