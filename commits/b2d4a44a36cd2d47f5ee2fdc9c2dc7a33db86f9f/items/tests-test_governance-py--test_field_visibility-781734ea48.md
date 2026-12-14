# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '3be7710dfed5400d9c24121aa54eb9ab' in {'3405f7a21b1d451aa5303510bc15acfe', '3be7710dfed5400d9c24121aa54eb9ab'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '83d59a7078384e908e7eead4aec2cbf0' not in {'3405f7a21b1d451aa5303510bc15acfe', '3be7710dfed5400d9c24121aa54eb9ab'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '3be7710dfed5400d9c24121aa54eb9ab' not in {'3405f7a21b1d451aa5303510bc15acfe', '97d8f36608774a18a4b3c985b8706d6e'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '83d59a7078384e908e7eead4aec2cbf0' in {'3405f7a21b1d451aa5303510bc15acfe', '3be7710dfed5400d9c24121aa54eb9ab', '83d59a7078384e908e7eead4aec2cbf0', '97d8f36608774a18a4b3c985b8706d6e'}
```
