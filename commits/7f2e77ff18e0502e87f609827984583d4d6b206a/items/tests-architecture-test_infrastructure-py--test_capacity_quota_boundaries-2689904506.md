# 公式固定上限とアカウント固有割当を混同せず、境界値・超過・未取得・計測元不明を別々に扱う。

検査項目 `tests/architecture/test_infrastructure.py::test_capacity_quota_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1961 CFN_LIMIT == 500 and LAMBDA_LIMIT == 250 * 1024**2 → (500 == 500 and 262144000 == (250 * (1024 ** 2)))
L1964 [margin(value, stack) for value in (499, 500, 501)] == [1, 0, -1] → [1, 0, -1] == [1, 0, -1]
L1966 "既定割当" in default["kind"] and margin(None, default) is None → ('既定割当' in 'リージョン既定割当・調整可能（アカウント実値ではない）' and None is None)
L1974 [margin(value, account) for value in (11, 12, 13)] == [1, 0, -1] → [1, 0, -1] == [1, 0, -1]
L1975 margin(1, None) is None and margin(None, account) is None → (None is None and None is None)
期待した例外 ValueError → 割当の出所か値が不正です。
期待した例外 ValueError → 割当の出所か値が不正です。
期待した例外 ValueError → 使用量が不正です。
```
