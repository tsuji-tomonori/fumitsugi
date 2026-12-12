# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '66a7cd24b76c4e35acb708e1acb2a9d3' in {'66a7cd24b76c4e35acb708e1acb2a9d3', 'b4741600a8d443a397e6a2f6b25f0692'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '0d0d2c81972b4bc3a1b044e1d11d1b65' not in {'66a7cd24b76c4e35acb708e1acb2a9d3', 'b4741600a8d443a397e6a2f6b25f0692'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '66a7cd24b76c4e35acb708e1acb2a9d3' not in {'817f4424957644d3a6a185e04f225cc0', 'b4741600a8d443a397e6a2f6b25f0692'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '0d0d2c81972b4bc3a1b044e1d11d1b65' in {'0d0d2c81972b4bc3a1b044e1d11d1b65', '66a7cd24b76c4e35acb708e1acb2a9d3', '817f4424957644d3a6a185e04f225cc0', 'b4741600a8d443a397e6a2f6b25f0692'}
```
