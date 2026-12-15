# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '944d7010fbea4ae68fd4d3304ab36f80' in {'63f925cc365f462e9876ab87ff1b5473', '944d7010fbea4ae68fd4d3304ab36f80'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '17c583830cac4370b94e695a63911fde' not in {'63f925cc365f462e9876ab87ff1b5473', '944d7010fbea4ae68fd4d3304ab36f80'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '944d7010fbea4ae68fd4d3304ab36f80' not in {'41ea24e428d8404c84f55c8763752a11', '63f925cc365f462e9876ab87ff1b5473'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '17c583830cac4370b94e695a63911fde' in {'17c583830cac4370b94e695a63911fde', '41ea24e428d8404c84f55c8763752a11', '63f925cc365f462e9876ab87ff1b5473', '944d7010fbea4ae68fd4d3304ab36f80'}
```
