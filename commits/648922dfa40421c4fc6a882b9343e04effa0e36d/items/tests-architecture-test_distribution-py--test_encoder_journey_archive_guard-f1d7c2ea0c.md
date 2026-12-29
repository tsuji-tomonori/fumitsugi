# 公開時も実モデルの識別子と順位・誤案内・回答保留を別の指標として照合し、不足や改変を拒む。

検査項目 `tests/architecture/test_distribution.py::test_encoder_journey_archive_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2062 journey["metrics"] == {
        "healthy": expected_healthy,
        "version_change": expected_outage,
        "outage": expected_outage,
        "recovered": expected_healthy,
    } → {'healthy': {...ved': 4, ...}} == {'healthy': {...ved': 4, ...}}
L2068 journey["baseline_metrics"]["version_change"] == expected_healthy → {'queries': 7...eved': 4, ...} == {'queries': 7...eved': 4, ...}
L2069 model_identity("11") == hashlib.sha256(b"local-encoder:live:11").hexdigest() → '76f42a41cce7...bf3298472274c' == '76f42a41cce7...bf3298472274c'
L2070 journey["models"]["query"]["outage"] is None → None is None
L2071 journey["models"]["query"]["version_change"] != journey["models"]["index"]["勤務"] → 'dc93cb487b36210351172dab23a28504cbff15d4fa43c8e33c45e9afd7b7b78f' != '76f42a41cce76c2ac39ba3fa8e6fd8d7ea76470f7cb8cd2396cbf3298472274c'
L2072 validate_report(ROOT, probe, source) → True
期待した例外 ValueError → 検索の実モデル・実行元・呼出し証跡が一致しません。
期待した例外 ValueError → 検索の実モデル・実行元・呼出し証跡が一致しません。
期待した例外 ValueError → 検索の実モデル・実行元・呼出し証跡が一致しません。
期待した例外 ValueError → 検索の順位・引用・互換性の受入条件が一致しません。
期待した例外 ValueError → 検索の順位・引用・互換性の受入条件が一致しません。
期待した例外 ValueError → 検索の順位・引用・互換性の受入条件が一致しません。
期待した例外 ValueError → 検索の順位・引用・互換性の受入条件が一致しません。
```
