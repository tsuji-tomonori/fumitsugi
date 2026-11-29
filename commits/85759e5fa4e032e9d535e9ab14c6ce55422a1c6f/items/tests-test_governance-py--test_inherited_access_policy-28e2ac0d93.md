# 文書を直接閲覧に設定しても、上位部署で必須にした閲覧承認と所属条件を引き継ぐ。

検査項目 `tests/test_governance.py::test_inherited_access_policy`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L178 wiki.listing()[0]["requires_request"] → True
L183 wiki.read(document["id"])["id"] == document["published"] → 'eef716e14ae8...f0d2bb0e74476' == 'eef716e14ae8...f0d2bb0e74476'
L187 wiki.listing() == wiki.access_requests() == [] → [] == []
```
