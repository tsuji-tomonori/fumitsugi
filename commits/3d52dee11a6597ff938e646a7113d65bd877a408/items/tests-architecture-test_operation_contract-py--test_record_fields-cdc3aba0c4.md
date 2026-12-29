# 検証者はIDと版の所属、必須項目と型、NULL、参照先、削除済み添付枠への書き戻しを検査できる。

検査項目 `tests/architecture/test_operation_contract.py::test_record_fields`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 項目の型・NULLが異なります。doc.sequence
期待した例外 ValueError → 項目の型・NULLが異なります。doc.sequence
期待した例外 ValueError → 許可されていない項目または対象IDです。doc
期待した例外 ValueError → 許可されていない項目または対象IDです。doc
期待した例外 ValueError → 参照先がありません。doc.published
期待した例外 ValueError → 参照先がありません。doc.project
期待した例外 ValueError → 必須項目が欠落しています。doc.draft
期待した例外 ValueError → 別文書の版です。doc.published
期待した例外 ValueError → 非同期処理と版の対応が異なります。notice
期待した例外 ValueError → 許可されていない項目または対象IDです。personal-draft-file
L47 fields.modified(old, records, set(old)) == {"doc": [["sequence"]]} → {'doc': [['sequence']]} == {'doc': [['sequence']]}
L48 fields.modified(records, records, {("doc", "d")}) == {"doc": [[]]} → {'doc': [[]]} == {'doc': [[]]}
L50 result[1] == {"$[].document 作成": 1, "$[].id 公開": 1} → {'$[].documen...$[].id 公開': 1} == {'$[].documen...$[].id 公開': 1}
L51 fields.projection([{"document": "other", "id": "old"}], {"other": "別組織", "old": "旧版"}) != result → ({'$ a': 1, '$[] o': 1, '$[].document s': 1, '$[].id s': 1}, {'$[].document 別組織': 1, '$[].id 旧版': 1}) != ({'$ a': 1, '$[] o': 1, '$[].document s': 1, '$[].id s': 1}, {'$[].document 作成': 1, '$[].id 公開': 1})
L52 fields.projection([{"document": "d", "id": "r"}] * 2, {"d": "作成", "r": "公開"}) != result → ({'$ a': 1, '$[] o': 2, '$[].document s': 2, '$[].id s': 2}, {'$[].document 作成': 2, '$[].id 公開': 2}) != ({'$ a': 1, '$[] o': 1, '$[].document s': 1, '$[].id s': 1}, {'$[].document 作成': 1, '$[].id 公開': 1})
```
