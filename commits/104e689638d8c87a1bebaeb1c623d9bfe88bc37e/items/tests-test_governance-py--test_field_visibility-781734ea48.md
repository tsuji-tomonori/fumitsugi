# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'ff8e51f9019b4301bac070354edac95e' in {'d6b37848704144cabd179f63422c2cc5', 'ff8e51f9019b4301bac070354edac95e'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '3e55e5513927443ba872f12a53203321' not in {'d6b37848704144cabd179f63422c2cc5', 'ff8e51f9019b4301bac070354edac95e'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'ff8e51f9019b4301bac070354edac95e' not in {'d6b37848704144cabd179f63422c2cc5', 'e8d0e4f8accf4d69b5ef5e48ee821ffc'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '3e55e5513927443ba872f12a53203321' in {'3e55e5513927443ba872f12a53203321', 'd6b37848704144cabd179f63422c2cc5', 'e8d0e4f8accf4d69b5ef5e48ee821ffc', 'ff8e51f9019b4301bac070354edac95e'}
```
