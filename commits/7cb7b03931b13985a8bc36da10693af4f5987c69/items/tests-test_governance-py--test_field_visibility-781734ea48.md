# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '64ff0689f221466ab112b42a460518c6' in {'64ff0689f221466ab112b42a460518c6', '9652edbb30a1426f8c3cf482f7b2f866'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'd8dd052dcfaf41ec9c62fa968aeed19f' not in {'64ff0689f221466ab112b42a460518c6', '9652edbb30a1426f8c3cf482f7b2f866'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '64ff0689f221466ab112b42a460518c6' not in {'42561f1318d8491684e2b8cf99a65af8', '9652edbb30a1426f8c3cf482f7b2f866'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'd8dd052dcfaf41ec9c62fa968aeed19f' in {'42561f1318d8491684e2b8cf99a65af8', '64ff0689f221466ab112b42a460518c6', '9652edbb30a1426f8c3cf482f7b2f866', 'd8dd052dcfaf41ec9c62fa968aeed19f'}
```
