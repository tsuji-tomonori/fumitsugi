# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '93bfa85636ab44b9a49e11bfe9fda7aa' in {'4ad88427f670414884c8b8cdb93af00f', '93bfa85636ab44b9a49e11bfe9fda7aa'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '690c7cf2fed64bc9adce47c55fca7580' not in {'4ad88427f670414884c8b8cdb93af00f', '93bfa85636ab44b9a49e11bfe9fda7aa'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '93bfa85636ab44b9a49e11bfe9fda7aa' not in {'4ad88427f670414884c8b8cdb93af00f', '644792ca79874aa99b4b63be0fca836a'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '690c7cf2fed64bc9adce47c55fca7580' in {'4ad88427f670414884c8b8cdb93af00f', '644792ca79874aa99b4b63be0fca836a', '690c7cf2fed64bc9adce47c55fca7580', '93bfa85636ab44b9a49e11bfe9fda7aa'}
```
