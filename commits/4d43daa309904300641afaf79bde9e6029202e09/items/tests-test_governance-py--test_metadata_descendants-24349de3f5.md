# 上位の属性値のリーダーは配下の所属を確認でき、公開値を参照する一般利用者には名簿を伏せる。

検査項目 `tests/test_governance.py::test_metadata_descendants`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L229 next(g for g in wiki.groups() if g["id"] == child["id"])["members"] == ["reader"] → ['reader'] == ['reader']
L231 all("members" not in g for g in wiki.groups()) → True
```
