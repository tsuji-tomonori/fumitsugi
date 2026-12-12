# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '58afd2eda79e48ffb1a4f140460ef1be' in {'58afd2eda79e48ffb1a4f140460ef1be', '83f728155d674121ad430a91c9295406'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '2498b00d261f48519d4d2d691d6b77f3' not in {'58afd2eda79e48ffb1a4f140460ef1be', '83f728155d674121ad430a91c9295406'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '58afd2eda79e48ffb1a4f140460ef1be' not in {'7cafa361c7db446fbcd951eb415dbcfc', '83f728155d674121ad430a91c9295406'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '2498b00d261f48519d4d2d691d6b77f3' in {'2498b00d261f48519d4d2d691d6b77f3', '58afd2eda79e48ffb1a4f140460ef1be', '7cafa361c7db446fbcd951eb415dbcfc', '83f728155d674121ad430a91c9295406'}
```
