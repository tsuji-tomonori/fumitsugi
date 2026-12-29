# 型の排他・境界、無効式と時刻依存、範囲・ID・結合の欠陥を明示拒否する。

検査項目 `tests/test_native_rules.py::test_native_rule_invalid_combinations_and_formula_fail_closed`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 条件の数式は=で始まり2,000文字以内です。
L295 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
期待した例外 ValueError → 条件の数式を確認してください。
L295 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
期待した例外 ValueError → 入力規則・条件書式に時刻依存の数式は使えません。
L295 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
期待した例外 ValueError → 数式条件のときだけ数式を指定できます。
L295 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
期待した例外 ValueError → 重複のない選択肢を設定してください。
L295 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
期待した例外 ValueError → 重複のない選択肢を設定してください。
L295 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
期待した例外 ValueError → 重複のない選択肢を設定してください。
L295 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
期待した例外 ValueError → 選択肢の規則でだけ候補を指定できます。
L295 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
期待した例外 ValueError → 下限と上限を同じ型で順に指定してください。
L295 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
期待した例外 ValueError → 下限と上限を同じ型で順に指定してください。
L295 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
期待した例外 ValueError → 整数の下限・上限を指定してください。
L295 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
期待した例外 ValueError → 文字数の範囲は0〜8,000です。
L295 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
期待した例外 ValueError → 範囲を検査する規則でだけ上下限を指定できます。
L295 g.sheet == before → {'id': 'sheet...: 'c5'}], ...} == {'id': 'sheet...: 'c5'}], ...}
期待した例外 ValueError → 条件の数式は=で始まり2,000文字以内です。
期待した例外 ValueError → 値の条件には比較する値を指定してください。
期待した例外 ValueError → 値の条件には比較する値を指定してください。
期待した例外 ValueError → 値の条件には比較する値を指定してください。
期待した例外 RuleColorError → 色は#RRGGBBで指定してください。
期待した例外 RuleFormatSelectionError → 条件に適用する書式を指定してください。
期待した例外 ValueError → 規則の範囲が存在しません。
期待した例外 ValueError → 規則の範囲は5,000セル以内の長方形を選択してください。
期待した例外 ValueError → 同じ規則IDが重複しています。
期待した例外 ValueError → 解除済みの規則IDは再利用できません。
期待した例外 ValueError → 結合範囲全体を選択して規則を設定してください。
期待した例外 ValueError → 規則の範囲は5,000セル以内の長方形を選択してください。
期待した例外 ValueError → シート全体の規則対象は合計20,000セル以内です。
L340 rules.warnings(g.sheet) → 'A1 保存不可: 数式の条件を満たす値へ修正してください。'
期待した例外 ValueError → A1 数式の条件を満たす値へ修正してください。
期待した例外 FormulaLimit → 計算時間の上限です。変更を確定しません。
期待した例外 FormulaLimit → 計算時間の上限です。変更を確定しません。
```
