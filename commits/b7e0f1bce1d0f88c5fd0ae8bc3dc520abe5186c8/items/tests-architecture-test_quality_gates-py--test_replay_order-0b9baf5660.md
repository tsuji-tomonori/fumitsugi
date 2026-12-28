# 各公開操作の中断・逆順・重複と、認可の未知操作、古い所属と権限拡大を検出する。

検査項目 `tests/architecture/test_quality_gates.py::test_replay_order`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 操作順・観測結果の重複または欠落です。
期待した例外 ValueError → 操作順・観測結果の重複または欠落です。
期待した例外 ValueError → 操作順・観測結果の重複または欠落です。
期待した例外 ValueError → 操作順・観測結果の重複または欠落です。
期待した例外 ValueError → 操作順・観測結果の重複または欠落です。
期待した例外 ValueError → 操作順・観測結果の重複または欠落です。
期待した例外 ValueError → 操作順・観測結果の重複または欠落です。
期待した例外 ValueError → 操作順・観測結果の重複または欠落です。
期待した例外 ValueError → 操作順・観測結果の重複または欠落です。
L2973 not permitted("owner", "granted", "unknown") → not False
L2974 not permitted("owner", "draft", "publish_vote") → not False
L2975 permitted("reader", "granted", "attachment") → True
L2976 not permitted("reader", "removed", "attachment") → not False
```
