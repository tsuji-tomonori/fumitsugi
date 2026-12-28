# 上位方針の追加後は旧経路の承認を止め、現在の設定で再提出する。

検査項目 `tests/test_publication.py::test_policy_changes`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → 承認経路が変わりました。新版を提出してください。
L213 wiki.listing(True)[0]["pending"] → True
L214 wiki.groups() → [{'id': '59361c72fbe14d3d8d577d4c02fcb1ef', 'kind': '部署', 'name': '部署', 'is_member': False, ...}, {'id': '95f5ffac1a3c4d94905ff21da0103aca', 'generation': 1, 'kind': 'プロジェクト', 'name': 'プロジェクト', ...}]
期待した例外 Problem → 対象が見つかりません。
```
