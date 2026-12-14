# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '19d05502e81444f69838badf2109cebe' in {'19d05502e81444f69838badf2109cebe', '8a7d19f3d3864134a714e4b345443482'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f5761a57ffb64692aee0e72028673ead' not in {'19d05502e81444f69838badf2109cebe', '8a7d19f3d3864134a714e4b345443482'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '19d05502e81444f69838badf2109cebe' not in {'5d137c923c87446a95c751e1783c521c', '8a7d19f3d3864134a714e4b345443482'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f5761a57ffb64692aee0e72028673ead' in {'19d05502e81444f69838badf2109cebe', '5d137c923c87446a95c751e1783c521c', '8a7d19f3d3864134a714e4b345443482', 'f5761a57ffb64692aee0e72028673ead'}
```
