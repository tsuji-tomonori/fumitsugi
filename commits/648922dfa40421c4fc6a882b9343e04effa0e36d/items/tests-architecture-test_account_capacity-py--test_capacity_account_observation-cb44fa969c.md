# 公式SDKの合成応答で対象アカウントとリージョンを照合し、未予約枠を実行中の関数数と取り違えない。

検査項目 `tests/architecture/test_account_capacity.py::test_capacity_account_observation`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L101 region_name == REGION and config.connect_timeout == 5 and config.read_timeout == 10 → ('ap-northeast-1' == 'ap-northeast-1'
L102 config.retries["total_max_attempts"] == 2 → 2 == 2
L101 region_name == REGION and config.connect_timeout == 5 and config.read_timeout == 10 → ('ap-northeast-1' == 'ap-northeast-1'
L102 config.retries["total_max_attempts"] == 2 → 2 == 2
L119 result["remaining"] == 170 and result["quota"] == 1000 and result["already_reserved"] == 705 → (170 == 170 and 1000 == 1000 and 705 == 705)
L101 region_name == REGION and config.connect_timeout == 5 and config.read_timeout == 10 → ('ap-northeast-1' == 'ap-northeast-1'
L102 config.retries["total_max_attempts"] == 2 → 2 == 2
L101 region_name == REGION and config.connect_timeout == 5 and config.read_timeout == 10 → ('ap-northeast-1' == 'ap-northeast-1'
L102 config.retries["total_max_attempts"] == 2 → 2 == 2
期待した例外 ValueError → Lambdaの割当を確認できません。
L101 region_name == REGION and config.connect_timeout == 5 and config.read_timeout == 10 → ('ap-northeast-1' == 'ap-northeast-1'
L102 config.retries["total_max_attempts"] == 2 → 2 == 2
期待した例外 ValueError → 対象アカウントと認証先が一致しません。
L126 session.client.call_count == 5 → 5 == 5
期待した例外 ValueError → 対象アカウントとリージョンを明示してください。
期待した例外 ValueError → 対象アカウントとリージョンを明示してください。
期待した例外 ValueError → 指定したリージョンの標準エンドポイントが必要です。
```
