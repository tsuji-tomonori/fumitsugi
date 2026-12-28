# 全案内の登録観測点を実Nodeの分割工程で計測し、未実行範囲・別版・欠測・改変を区別する。

検査項目 `tests/architecture/test_guide_associations_unit.py::test_split_guide_range_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L262 set(ranges.check_part(measured[part], source, root, 1, receipts[part], part)) == set(stages) → {'demo', 'int...le', 'portal'} == {'demo', 'int...le', 'portal'}
L263 measured[part]["map_sha256"] == ranges.plan(root)["map_sha256"] → 'a4c31f350c2b...5951ddc9e8de5' == 'a4c31f350c2b...5951ddc9e8de5'
L262 set(ranges.check_part(measured[part], source, root, 1, receipts[part], part)) == set(stages) → {'guides'} == {'guides'}
L263 measured[part]["map_sha256"] == ranges.plan(root)["map_sha256"] → 'a4c31f350c2b...5951ddc9e8de5' == 'a4c31f350c2b...5951ddc9e8de5'
L279 summary["conditions"] == {
        **dict.fromkeys([f"UI-{n:03d}" for n in range(1, 6)], ranges.ALL),
        "UI-006": ranges.NONE,
    } → {'UI-001': '全...全実行範囲あり', ...} == {'UI-001': '全...全実行範囲あり', ...}
L283 len(summary["rows"]) == 6 → 6 == 6
L284 f"{ranges.NONE} 1件" in "\n".join(ranges.markdown(summary)) → '未実行範囲 1件' in '[Node実行範囲の明細](guide-node-ranges.json)\nNodeの実行範囲。assert式の評価結果や業務条件の合否、ブラウザー内部、物理端末の保証とは区別します。\n登録観測点 6件／通常案内 6条件。次の表は... 1 | 0 | 0 | 0 |\n| demo | 1 | 0 | 0 | 0 |\n| guides | 1 | 0 | 1 | 0 |\n\n条件別内訳：全実行範囲あり 5件、一部実行範囲あり 0件、未実行範囲 1件、未計測 0件'
期待した例外 ValueError → 分割案内の計測工程に過不足があります。
期待した例外 ValueError → 分割案内の計測工程に過不足があります。
期待した例外 ValueError → 分割案内の実行元・原本・実行範囲が不一致です。
期待した例外 ValueError → 分割案内の実行元・原本・実行範囲が不一致です。
期待した例外 ValueError → 分割案内の実行元・原本・実行範囲が不一致です。
期待した例外 ValueError → 分割案内の実行元・原本・実行範囲が不一致です。
期待した例外 ValueError → Nodeの工程入口を実測できませんでした。guides
期待した例外 ValueError → 分割案内と全工程の実行記録が不一致です。
期待した例外 ValueError → 分割案内の計測試行が不正です。
期待した例外 ValueError → 分割案内の計測工程に過不足があります。
期待した例外 ValueError → 案内の計測ソースと実行元SHAが一致しません。
```
