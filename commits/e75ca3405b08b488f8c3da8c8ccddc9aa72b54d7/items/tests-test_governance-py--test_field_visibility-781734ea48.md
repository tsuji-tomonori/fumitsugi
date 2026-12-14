# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'adc5c92d6ead484599ba9e675861bf2f' in {'0b9951faca494e7193fdca8a6881b43e', 'adc5c92d6ead484599ba9e675861bf2f'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '71befc2f0a2c4ca7904831ed87e0238a' not in {'0b9951faca494e7193fdca8a6881b43e', 'adc5c92d6ead484599ba9e675861bf2f'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'adc5c92d6ead484599ba9e675861bf2f' not in {'0b9951faca494e7193fdca8a6881b43e', 'fc1b17715f6542d99973108a2243157f'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '71befc2f0a2c4ca7904831ed87e0238a' in {'0b9951faca494e7193fdca8a6881b43e', '71befc2f0a2c4ca7904831ed87e0238a', 'adc5c92d6ead484599ba9e675861bf2f', 'fc1b17715f6542d99973108a2243157f'}
```
