# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'dc3e054e733842c18729993f7b24b12e' in {'19adc4709d35485a9b9f78021594ec43', 'dc3e054e733842c18729993f7b24b12e'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '9269c399097d489abb4361ccf3c74b01' not in {'19adc4709d35485a9b9f78021594ec43', 'dc3e054e733842c18729993f7b24b12e'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'dc3e054e733842c18729993f7b24b12e' not in {'12b281e84bc84b30bab953c2a2d5e899', '19adc4709d35485a9b9f78021594ec43'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '9269c399097d489abb4361ccf3c74b01' in {'12b281e84bc84b30bab953c2a2d5e899', '19adc4709d35485a9b9f78021594ec43', '9269c399097d489abb4361ccf3c74b01', 'dc3e054e733842c18729993f7b24b12e'}
```
