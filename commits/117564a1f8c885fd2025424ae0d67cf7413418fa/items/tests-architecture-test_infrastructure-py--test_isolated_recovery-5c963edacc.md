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
L417 not result["production"] and result["rto_ns"] > 0 and result["rpo_ns"] >= 0 → (not False and 109477927 > 0 and 327624 >= 0)
L418 result["deleted"] >= result["resumed"] → 1797185531324136789 >= 1797185531323435812
期待した例外 ValueError → 必要な許可がありません。
```
