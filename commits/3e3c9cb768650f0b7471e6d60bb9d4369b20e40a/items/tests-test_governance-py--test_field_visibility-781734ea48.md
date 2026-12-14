# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '61c8a22c83d34af29bb39316d2d070ac' in {'5e1e24351a834634b6886582e7d2d7d3', '61c8a22c83d34af29bb39316d2d070ac'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'bc6afafa47a2433c849145127bab1379' not in {'5e1e24351a834634b6886582e7d2d7d3', '61c8a22c83d34af29bb39316d2d070ac'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '61c8a22c83d34af29bb39316d2d070ac' not in {'5e1e24351a834634b6886582e7d2d7d3', 'fb5b747b55884396aae8cff117b6f099'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'bc6afafa47a2433c849145127bab1379' in {'5e1e24351a834634b6886582e7d2d7d3', '61c8a22c83d34af29bb39316d2d070ac', 'bc6afafa47a2433c849145127bab1379', 'fb5b747b55884396aae8cff117b6f099'}
```
