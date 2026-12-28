# 依存の通常・セキュリティ更新を区別し、画像・JUnit・受入JSONの欠落や改変を検出する。

検査項目 `tests/architecture/test_quality_gates.py::test_dependency_artifacts`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1196 set(ecosystems) == {"uv", "github-actions"} → {'github-actions', 'uv'} == {'github-actions', 'uv'}
L1197 set(ecosystems["uv"]["directories"]) == {"/", "/packages/model/encoder"} → {'/', '/packa...odel/encoder'} == {'/', '/packa...odel/encoder'}
L1199 item["schedule"]["interval"] == "weekly" → 'weekly' == 'weekly'
L1200 {g["applies-to"] for g in item["groups"].values()} == {"version-updates", "security-updates"} → {'security-up...sion-updates'} == {'security-up...sion-updates'}
L1199 item["schedule"]["interval"] == "weekly" → 'weekly' == 'weekly'
L1200 {g["applies-to"] for g in item["groups"].values()} == {"version-updates", "security-updates"} → {'security-up...sion-updates'} == {'security-up...sion-updates'}
期待した例外 ValueError → 版・実行元・内容の不一致: verification
期待した例外 ValueError → 版・実行元・内容の不一致: verification
```
