# 規程の確認者は根拠の真偽・不足・空の組合せから三値を一意に判断できる。

検査項目 `tests/test_controls.py::test_decision_table`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L116 decide(["A", "B"], facts) == expected → <Verdict.UNKN...\u4e0d\u8db3'> == <Verdict.UNKN...\u4e0d\u8db3'>
L116 decide(["A", "B"], facts) == expected → <Verdict.UNKN...\u4e0d\u8db3'> == <Verdict.UNKN...\u4e0d\u8db3'>
L116 decide(["A", "B"], facts) == expected → <Verdict.FAIL: 'NG'> == <Verdict.FAIL: 'NG'>
L116 decide(["A", "B"], facts) == expected → <Verdict.PASS: 'OK'> == <Verdict.PASS: 'OK'>
L116 decide(["A", "B"], facts) == expected → <Verdict.FAIL: 'NG'> == <Verdict.FAIL: 'NG'>
L117 decide([], {}) == Verdict.UNKNOWN → <Verdict.UNKN...\u4e0d\u8db3'> == <Verdict.UNKN...\u4e0d\u8db3'>
```
