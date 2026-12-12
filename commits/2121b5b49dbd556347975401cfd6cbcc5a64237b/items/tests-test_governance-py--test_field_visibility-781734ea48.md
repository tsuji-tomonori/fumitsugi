# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '5baa7fd8a7854a1aacd20d8a6baca7af' in {'5baa7fd8a7854a1aacd20d8a6baca7af', '8985c1c52e6a414c88fe8aaf916e0fa8'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a07343d23acd4fd680570d3757820bbb' not in {'5baa7fd8a7854a1aacd20d8a6baca7af', '8985c1c52e6a414c88fe8aaf916e0fa8'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '5baa7fd8a7854a1aacd20d8a6baca7af' not in {'7ae379ad237144f7b74b063ee7212963', '8985c1c52e6a414c88fe8aaf916e0fa8'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a07343d23acd4fd680570d3757820bbb' in {'5baa7fd8a7854a1aacd20d8a6baca7af', '7ae379ad237144f7b74b063ee7212963', '8985c1c52e6a414c88fe8aaf916e0fa8', 'a07343d23acd4fd680570d3757820bbb'}
```
