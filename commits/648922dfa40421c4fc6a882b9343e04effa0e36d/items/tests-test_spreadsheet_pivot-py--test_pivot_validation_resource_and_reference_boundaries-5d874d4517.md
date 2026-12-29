# 独立集計モデルの不正定義、参照境界、計算資源上限を拒否する。

検査項目 `tests/test_spreadsheet_pivot.py::test_pivot_validation_resource_and_reference_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 指定範囲または名前付きテーブルを一つ選んでください。
期待した例外 ValueError → 行列各3階層、値1〜6個を指定してください。
期待した例外 ValueError → 集計軸の列が重複しています。
期待した例外 ValueError → 集計軸の型・並び順を確認してください。
期待した例外 ValueError → 集計値・方法・比率が不正または重複です。
期待した例外 ValueError → 展開する階層数を確認してください。
期待した例外 ValueError → 全件または表示行を指定してください。
期待した例外 ValueError → 集計内絞り込みは3条件までです。
期待した例外 ValueError → 値選択は明細テーブル側の絞り込みで指定してください。
期待した例外 ValueError → 絞り込む列が重複しています。
期待した例外 ValueError → 集計結果の開始セルを指定してください。
L166 (
        p.compute(sheet, cfg | {"table": None, "source": p.address_range(sheet, (0, 3, 0, 4))})["matrix"][0][1][
            "value"
        ]
        == 3500
    ) → 3500 == 3500
期待した例外 ValueError → 集計元が見つかりません。
L174 p.aggregate([{"kind": "number", "value": 10**15}] * 2, "sum")["value"] == "#NUM!" → '#NUM!' == '#NUM!'
L175 p.text({"kind": "blank", "value": None}) == "空欄" → '\u7a7a\u6b04' == '\u7a7a\u6b04'
L176 p.text({"kind": "number", "value": 0.5, "ratio": True}) == "50.00%" → '50.00%' == '50.00%'
L177 p.text({"kind": "number", "value": 0}) == "0" → '0' == '0'
L178 p.ratio({"kind": "error", "value": "#REF!"}, {"kind": "number", "value": 2})["value"] == "#REF!" → '#REF!' == '#REF!'
L180 p.order_key(label) → ('zz', '', '')
L180 p.order_key(label) → ('error', '#REF!', '#REF!')
L180 p.order_key(label) → ('text', 'a', 'A')
L182 p.output(sheet, cfg, result) → {(8, 0): {'kind': 'text', 'value': '行項目'}, (8, 1): {'kind': 'text', 'value': '総計 / 合計 E 金額'}, (8, 2): {'kind': 'text', 'value': '総計 / 件数 E 金額'}, (8, 3): {'kind': 'text', 'value': '総計 / 平均 E 金額'}, ...}
期待した例外 ValueError → 集計結果の開始セルが存在しません。
期待した例外 ValueError → 集計結果の範囲が足りません。移動先を選択してください。
期待した例外 ValueError → 非表示の範囲を集計の移動先にできません。
期待した例外 ValueError → A9 の既存セル・範囲と重なります。移動先を選択してください。
期待した例外 ValueError → 集計出力のセルは数式から参照できません。移動先を選択してください。
期待した例外 ValueError → 集計出力のセルは数式から参照できません。移動先を選択してください。
期待した例外 ValueError → 集計結果が5,000セルを超えました。軸を折りたたんでください。
```
