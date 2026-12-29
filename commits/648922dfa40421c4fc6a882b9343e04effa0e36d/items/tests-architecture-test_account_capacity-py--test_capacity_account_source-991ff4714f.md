# 配布した容量記録と合成結果を同じ統合版に固定し、予約同時実行の残量ゼロと超過を分ける。

検査項目 `tests/architecture/test_account_capacity.py::test_capacity_account_source`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L37 step["env"]["CDK_DEFAULT_ACCOUNT"] == ACCOUNT → '111111111111' == '111111111111'
L38 (
        step["env"]["AWS_REGION"]
        == step["env"]["AWS_DEFAULT_REGION"]
        == step["env"]["CDK_DEFAULT_REGION"]
        == REGION
    ) → 'ap-northeast-1' == 'ap-northeast-1'
L44 step["run"].index("--verify-only") < step["run"].index("packages.tools.ci.capacity") → 353 < 394
L48 config == dict(sha=sha, run="21", attempt=2, template_sha256=sha_file(tmp_path / TEMPLATE), planned=0) → {'sha': 'aaaa...87b5c25', ...} == {'sha': 'aaaa...87b5c25', ...}
期待した例外 ValueError → 指定した統合版の配布物を選択してください。
期待した例外 ValueError → 指定した統合版の配布物を選択してください。
期待した例外 ValueError → 指定した統合版の配布物を選択してください。
期待した例外 ValueError → 指定した統合版の配布物を選択してください。
期待した例外 ValueError → 配布物の容量記録または合成結果に差があります。
期待した例外 ValueError → 配布物の容量記録または合成結果に差があります。
L70 result["remaining"] == left and result["fits"] == (left >= 0) → (1 == 1 and True == (1 >= 0))
L71 result["already_reserved"] == 695 and result["available_for_new_reservations"] == 5 → (695 == 695 and 5 == 5)
L70 result["remaining"] == left and result["fits"] == (left >= 0) → (0 == 0 and True == (0 >= 0))
L71 result["already_reserved"] == 695 and result["available_for_new_reservations"] == 5 → (695 == 695 and 5 == 5)
L70 result["remaining"] == left and result["fits"] == (left >= 0) → (-1 == -1 and False == (-1 >= 0))
L71 result["already_reserved"] == 695 and result["available_for_new_reservations"] == 5 → (695 == 695 and 5 == 5)
L72 quota.projection(10, 10, 0)["remaining"] == 0 → 0 == 0
L73 quota.projection(90, 80, 1)["fits"] is False → False is False
期待した例外 ValueError → 割当・未予約数・追加見込みのいずれかが不正です。
期待した例外 ValueError → 割当・未予約数・追加見込みのいずれかが不正です。
期待した例外 ValueError → 割当・未予約数・追加見込みのいずれかが不正です。
期待した例外 ValueError → 割当・未予約数・追加見込みのいずれかが不正です。
```
