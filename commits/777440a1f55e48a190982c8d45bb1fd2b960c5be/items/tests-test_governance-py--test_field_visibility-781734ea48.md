# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '598b7cef21dd4e2294fd99f7d00e991d' in {'154fae7e76b14d3cac758b1d6c4f0af0', '598b7cef21dd4e2294fd99f7d00e991d'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a551969379e94eae89801b3ec6803928' not in {'154fae7e76b14d3cac758b1d6c4f0af0', '598b7cef21dd4e2294fd99f7d00e991d'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '598b7cef21dd4e2294fd99f7d00e991d' not in {'154fae7e76b14d3cac758b1d6c4f0af0', 'b8f91a525f4946158fa17d5c7653764f'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a551969379e94eae89801b3ec6803928' in {'154fae7e76b14d3cac758b1d6c4f0af0', '598b7cef21dd4e2294fd99f7d00e991d', 'a551969379e94eae89801b3ec6803928', 'b8f91a525f4946158fa17d5c7653764f'}
```
