# 合成した入口・キュー・保存先を照合し、隔離した復元先で承認・本文・添付・失効と通知再構築を確認する。

検査項目 `tests/architecture/test_infrastructure.py::test_isolated_recovery`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 隔離した合成環境だけを指定してください。
期待した例外 ValueError → 隔離した合成環境だけを指定してください。
L588 not result["production"] and result["rto_ns"] > 0 and result["rpo_ns"] >= 0 → (not False and 228938292 > 0 and 321465 >= 0)
L589 result["deleted"] >= result["resumed"] → 1797403509378369891 >= 1797403509377676153
期待した例外 ValueError → 必要な許可がありません。
```
