# 後片付けは実行名・所有者・閲覧範囲を検証し、別グループと通常の文書を保持する。

検査項目 `tests/test_storage.py::test_lifecycle_cleanup`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 検証閲覧グループの構成が異なります。
L183 not removed and db.get("doc", "doc") == doc → (not [] and {'id': 'doc',... ['all'], ...} == {'id': 'doc',... ['all'], ...}
L185 removed == ["revision"] and db.get("doc", "doc") is None and db.get("rev", "revision") is None → (['revision'] == ['revision']
L186 db.get("group", "all") is None and db.get("group", "keep") and db.get("doc", "keep") → (None is None and {'id': 'keep', 'name': '通常のプロジェクト'} and {'id': 'keep', 'project': 'keep'})
```
