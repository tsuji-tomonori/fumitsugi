# 最終判定で同じ版の受入と網羅率を照合し、部分実行・別版・未達を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u5206\u5c90\u4e0d\u8db3]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → coverage.json: backend branch: 84/100 が 85％を下回っています。
```
