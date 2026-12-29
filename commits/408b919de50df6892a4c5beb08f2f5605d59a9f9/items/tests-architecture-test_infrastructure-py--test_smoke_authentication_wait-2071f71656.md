# 未設定と本人確認失敗を区別し、本人確認成功後も初期描画を待ってから画面操作を許可する。

検査項目 `tests/architecture/test_infrastructure.py::test_smoke_authentication_wait`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L510 subprocess.run(["node", "-e", program], check=True).returncode == 0 → 0 == 0
L512 missing.returncode == 1 and "設定が不足" in missing.stderr → (1 == 1 and '設定が不足' in '配備検証の設定が不足しています。\n')
```
