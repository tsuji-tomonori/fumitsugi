# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '0df6a6ac59ed46bdbdb4f933f69fc583' in {'0df6a6ac59ed46bdbdb4f933f69fc583', '80dca41c30c446a4a53d307600ec8639'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '28dd2ddf766b4676b6ef283e24c19b93' not in {'0df6a6ac59ed46bdbdb4f933f69fc583', '80dca41c30c446a4a53d307600ec8639'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '0df6a6ac59ed46bdbdb4f933f69fc583' not in {'80dca41c30c446a4a53d307600ec8639', 'cf26b6932cf34a2e9a12cda6ee852a18'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '28dd2ddf766b4676b6ef283e24c19b93' in {'0df6a6ac59ed46bdbdb4f933f69fc583', '28dd2ddf766b4676b6ef283e24c19b93', '80dca41c30c446a4a53d307600ec8639', 'cf26b6932cf34a2e9a12cda6ee852a18'}
```
