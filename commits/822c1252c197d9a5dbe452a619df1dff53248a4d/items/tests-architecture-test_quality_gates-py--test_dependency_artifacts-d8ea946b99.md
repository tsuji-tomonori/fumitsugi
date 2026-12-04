# 依存の通常・セキュリティ更新を区別し、画像・JUnit・受入JSONの欠落や改変を検出する。

検査項目 `tests/architecture/test_quality_gates.py::test_dependency_artifacts`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L326 set(ecosystems) == {"uv", "github-actions"} → {'github-actions', 'uv'} == {'github-actions', 'uv'}
L327 set(ecosystems["uv"]["directories"]) == {"/", "/packages/model/encoder"} → {'/', '/packa...odel/encoder'} == {'/', '/packa...odel/encoder'}
L329 item["schedule"]["interval"] == "weekly" → 'weekly' == 'weekly'
L330 {g["applies-to"] for g in item["groups"].values()} == {"version-updates", "security-updates"} → {'security-up...sion-updates'} == {'security-up...sion-updates'}
L329 item["schedule"]["interval"] == "weekly" → 'weekly' == 'weekly'
L330 {g["applies-to"] for g in item["groups"].values()} == {"version-updates", "security-updates"} → {'security-up...sion-updates'} == {'security-up...sion-updates'}
期待した例外 ValueError → 版・実行元・内容の不一致: verification
期待した例外 ValueError → 版・実行元・内容の不一致: verification
```
