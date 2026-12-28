# 上位の属性値のリーダーは配下の所属を確認でき、公開値を参照する一般利用者には名簿を伏せる。

検査項目 `tests/test_governance.py::test_metadata_descendants`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L283 next(g for g in wiki.groups() if g["id"] == child["id"])["members"] == ["reader"] → ['reader'] == ['reader']
L285 all("members" not in g for g in wiki.groups()) → True
```
