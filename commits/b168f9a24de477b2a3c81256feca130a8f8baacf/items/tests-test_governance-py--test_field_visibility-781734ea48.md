# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'de9a09675b7c496eb3f5135dbf31a1d7' in {'a62f892af6ec4ed1adbd62d471d9d352', 'de9a09675b7c496eb3f5135dbf31a1d7'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'd1890f9e64a643f7a5d22b989e2bb6f0' not in {'a62f892af6ec4ed1adbd62d471d9d352', 'de9a09675b7c496eb3f5135dbf31a1d7'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'de9a09675b7c496eb3f5135dbf31a1d7' not in {'2f041140d3e5469f97b2a950599a2cd9', 'a62f892af6ec4ed1adbd62d471d9d352'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'd1890f9e64a643f7a5d22b989e2bb6f0' in {'2f041140d3e5469f97b2a950599a2cd9', 'a62f892af6ec4ed1adbd62d471d9d352', 'd1890f9e64a643f7a5d22b989e2bb6f0', 'de9a09675b7c496eb3f5135dbf31a1d7'}
```
