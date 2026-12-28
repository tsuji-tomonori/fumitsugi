# 検証担当者はSQLの単独欠陥を狙った検査式と確定行で判定し、別の失敗や未判定を除く。

検査項目 `tests/architecture/test_sql_mutations.py::test_sql_mutation_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L16 required == defects.DEFECTS.keys() == defects.REQUIRED.keys() → dict_keys(['Q...8', 'QA-529']) == dict_keys(['Q...8', 'QA-529'])
L17 {cid for cid, *_ in defects.INJECTIONS} == required → {'QA-520', 'Q...'QA-525', ...} == {'QA-520', 'Q...'QA-525', ...}
L18 all(old and old != new for _, old, new, _ in defects.DEFECTS.values()) → True
L19 [
        defects.verdict(flag, code, exact)
        for flag, code, exact in (
            (None, 0, False),
            (True, 0, False),
            (False, 0, False),
            (False, 2, False),
            (False, 1, False),
            (False, 1, True),
        )
    ] == ["未判定", "等価", "生存", "実行不能", "別の失敗", "検出"] → ['未判定', '等価',... '別の失敗', '検出'] == ['未判定', '等価',... '別の失敗', '検出']
L34 reason not in removed and len(expression) == 64 → ('[sql-primar...別とIDの重複を拒否する' not in '"""既存の永続化契約...世代を上書きしない"\n'
期待した例外 ValueError → SQL欠陥の指定テストではありません。
期待した例外 ValueError → 指定した最後の検査式が欠落・重複しています。
期待した例外 ValueError → 受入テストの不一致または未完了
期待した例外 ValueError → 生存・期待した検査式の失敗ではない
期待した例外 ValueError → 実行不能・期待した検査式の失敗ではない
L81 proof["assertion"] == line and proof["expression"] == expression → (83 == 83 and '6b939eaddd8a...0a71d85ae8819' == '6b939eaddd8a...0a71d85ae8819'
L82 proof["normal"] == normal and proof["mutant"] == mutant → ({'setup': ['s... '{}']]}, ...} == {'setup': ['s... '{}']]}, ...}
L83 path.read_text() == removed → '"""\u65e2\u5...306a\u3044"\n' == '"""\u65e2\u5...306a\u3044"\n'
期待した例外 ValueError → 指定した最後の検査式が欠落・重複しています。
期待した例外 ValueError → SQL欠陥のJUnitまたは実行した検査式が一致しません。
期待した例外 ValueError → SQL欠陥と異なる検査式の失敗です。
期待した例外 ValueError → 検査式の削除で実行内容まで変わりました。
期待した例外 ValueError → SQLの実行記録または確定行がありません。
期待した例外 ValueError → SQLの実行記録または確定行がありません。
期待した例外 ValueError → SQLの実行記録または確定行がありません。
期待した例外 ValueError → SQLの実行記録または確定行がありません。
期待した例外 ValueError → SQLの制約または独立した入力が一致しません。
期待した例外 ValueError → SQLの制約または独立した入力が一致しません。
期待した例外 ValueError → 変更前後の物理行差分がありません。
期待した例外 ValueError → SQLの実行記録または確定行がありません。
期待した例外 ValueError → SQLの返却差分を確認できません。
期待した例外 ValueError → 必須SQL欠陥の分母が異なります。
期待した例外 ValueError → SQL欠陥の版・実行結果・受入原本が一致しません。
期待した例外 ValueError → SQL欠陥の版・実行結果・受入原本が一致しません。
期待した例外 ValueError → SQL欠陥の版・実行結果・受入原本が一致しません。
```
