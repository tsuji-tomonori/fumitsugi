# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '01a9350b1ca44d949912d18add790706' in {'01a9350b1ca44d949912d18add790706', '12869c4ca2644b8b9af21aa7593f199f'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '16964f6ebdea46fb93fb0d0e022a08e9' not in {'01a9350b1ca44d949912d18add790706', '12869c4ca2644b8b9af21aa7593f199f'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '01a9350b1ca44d949912d18add790706' not in {'12869c4ca2644b8b9af21aa7593f199f', '9c78f91792f245cabf22cfee25d3881c'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '16964f6ebdea46fb93fb0d0e022a08e9' in {'01a9350b1ca44d949912d18add790706', '12869c4ca2644b8b9af21aa7593f199f', '16964f6ebdea46fb93fb0d0e022a08e9', '9c78f91792f245cabf22cfee25d3881c'}
```
