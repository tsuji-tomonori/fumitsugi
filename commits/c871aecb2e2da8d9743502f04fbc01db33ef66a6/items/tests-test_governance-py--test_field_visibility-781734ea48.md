# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '6a2f2f7106454d0da39c7e04fe90eca4' in {'6a2f2f7106454d0da39c7e04fe90eca4', 'f0c69af7ca9d42429f33e946718ec54b'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'ade73682bba8438bba0d8d3bcfaf80b2' not in {'6a2f2f7106454d0da39c7e04fe90eca4', 'f0c69af7ca9d42429f33e946718ec54b'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '6a2f2f7106454d0da39c7e04fe90eca4' not in {'4d28b94761c84eef98752194fcc20608', 'f0c69af7ca9d42429f33e946718ec54b'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'ade73682bba8438bba0d8d3bcfaf80b2' in {'4d28b94761c84eef98752194fcc20608', '6a2f2f7106454d0da39c7e04fe90eca4', 'ade73682bba8438bba0d8d3bcfaf80b2', 'f0c69af7ca9d42429f33e946718ec54b'}
```
