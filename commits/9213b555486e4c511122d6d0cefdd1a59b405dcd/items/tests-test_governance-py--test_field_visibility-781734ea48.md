# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '5e6096aba5bd479ea6e241818a07a3de' in {'07e945a7b6e84a8ca9aa34d2962ae949', '5e6096aba5bd479ea6e241818a07a3de'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'ace4541fb6c6403481d47b16a86f443f' not in {'07e945a7b6e84a8ca9aa34d2962ae949', '5e6096aba5bd479ea6e241818a07a3de'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '5e6096aba5bd479ea6e241818a07a3de' not in {'07e945a7b6e84a8ca9aa34d2962ae949', '941b01254ca24779aa89f49cb8702f6c'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'ace4541fb6c6403481d47b16a86f443f' in {'07e945a7b6e84a8ca9aa34d2962ae949', '5e6096aba5bd479ea6e241818a07a3de', '941b01254ca24779aa89f49cb8702f6c', 'ace4541fb6c6403481d47b16a86f443f'}
```
