# 合成テンプレートの文字列置換から実資源の依存をたどり、エスケープと別名を依存に含めない。

検査項目 `tests/architecture/test_infrastructure.py::test_capacity_substitution_dependencies`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L714 dependencies == ["Bucket", "Conditional", "Explicit", "Mapped"] → ['Bucket', 'C...it', 'Mapped'] == ['Bucket', 'C...it', 'Mapped']
L715 "固定値" not in row and "AWS::Region" not in row → ('固定値' not in '|Reader|構築パ...icit、Mapped|'
```
