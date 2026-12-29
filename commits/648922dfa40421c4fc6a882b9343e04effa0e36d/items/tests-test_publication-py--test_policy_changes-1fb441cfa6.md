# 上位方針の追加後は旧経路の承認を止め、現在の設定で再提出する。

検査項目 `tests/test_publication.py::test_policy_changes`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → 承認経路が変わりました。新版を提出してください。
L213 wiki.listing(True)[0]["pending"] → True
L214 wiki.groups() → [{'id': '633d9c0ce8a34131b12663941c6d2ca5', 'generation': 1, 'kind': 'プロジェクト', 'name': 'プロジェクト', ...}, {'id': 'a814de7c1b034f62a346613aa43fdfbf', 'kind': '部署', 'name': '部署', 'is_member': False, ...}]
期待した例外 Problem → 対象が見つかりません。
```
