# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'f65807b00f0b436e88dd30f8ca4641ce' in {'1bc9a8bba8b641a495ba4500de381a87', 'f65807b00f0b436e88dd30f8ca4641ce'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a2d3fe46cae446d89c4574e0d5df45fb' not in {'1bc9a8bba8b641a495ba4500de381a87', 'f65807b00f0b436e88dd30f8ca4641ce'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'f65807b00f0b436e88dd30f8ca4641ce' not in {'1bc9a8bba8b641a495ba4500de381a87', '5996d86f55d444c1bee592e00ffbe914'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a2d3fe46cae446d89c4574e0d5df45fb' in {'1bc9a8bba8b641a495ba4500de381a87', '5996d86f55d444c1bee592e00ffbe914', 'a2d3fe46cae446d89c4574e0d5df45fb', 'f65807b00f0b436e88dd30f8ca4641ce'}
```
