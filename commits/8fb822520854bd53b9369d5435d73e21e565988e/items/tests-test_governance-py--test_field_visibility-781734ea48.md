# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'beecb72743484a6699d1b4491c7cfdaf' in {'beecb72743484a6699d1b4491c7cfdaf', 'f5ccbbdc0ddd4dd6a2d85dff7ba10413'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '9a465c380a6f4f1ab5b1d64fd5c0c4e1' not in {'beecb72743484a6699d1b4491c7cfdaf', 'f5ccbbdc0ddd4dd6a2d85dff7ba10413'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'beecb72743484a6699d1b4491c7cfdaf' not in {'95a840c4c0c641e8a0992b77f7aa3856', 'f5ccbbdc0ddd4dd6a2d85dff7ba10413'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '9a465c380a6f4f1ab5b1d64fd5c0c4e1' in {'95a840c4c0c641e8a0992b77f7aa3856', '9a465c380a6f4f1ab5b1d64fd5c0c4e1', 'beecb72743484a6699d1b4491c7cfdaf', 'f5ccbbdc0ddd4dd6a2d85dff7ba10413'}
```
