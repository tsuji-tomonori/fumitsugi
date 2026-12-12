# 文書を直接閲覧に設定しても、上位部署で必須にした閲覧承認と所属条件を引き継ぐ。

検査項目 `tests/test_governance.py::test_inherited_access_policy`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L179 wiki.listing()[0]["requires_request"] → True
L184 wiki.read(document["id"])["id"] == document["published"] → '4c0c8ed6e06b...d0907b36f79b3' == '4c0c8ed6e06b...d0907b36f79b3'
L188 wiki.listing() == wiki.access_requests() == [] → [] == []
```
