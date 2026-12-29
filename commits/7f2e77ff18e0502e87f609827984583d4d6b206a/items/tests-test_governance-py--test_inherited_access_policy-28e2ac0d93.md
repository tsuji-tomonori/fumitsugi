# 文書を直接閲覧に設定しても、上位部署で必須にした閲覧承認と所属条件を引き継ぐ。

検査項目 `tests/test_governance.py::test_inherited_access_policy`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L214 wiki.listing()[0]["requires_request"] → True
L219 wiki.read(document["id"])["id"] == document["published"] → '908467b33624...167d7cdcdb13c' == '908467b33624...167d7cdcdb13c'
L223 wiki.listing() == wiki.access_requests() == [] → [] == []
期待した例外 Problem → 文書が見つかりません。
```
