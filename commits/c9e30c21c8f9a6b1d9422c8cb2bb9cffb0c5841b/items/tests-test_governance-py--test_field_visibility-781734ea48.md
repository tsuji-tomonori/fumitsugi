# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '0ae860fe60eb48f79a547ea4c7f6099e' in {'0ae860fe60eb48f79a547ea4c7f6099e', '41c992ade99c4c87924ead7e33f9b716'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f18a730b76b64861a71333072e0e4910' not in {'0ae860fe60eb48f79a547ea4c7f6099e', '41c992ade99c4c87924ead7e33f9b716'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '0ae860fe60eb48f79a547ea4c7f6099e' not in {'41c992ade99c4c87924ead7e33f9b716', '9b6d49c5ed304b22a41838cbed21c001'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f18a730b76b64861a71333072e0e4910' in {'0ae860fe60eb48f79a547ea4c7f6099e', '41c992ade99c4c87924ead7e33f9b716', '9b6d49c5ed304b22a41838cbed21c001', 'f18a730b76b64861a71333072e0e4910'}
```
