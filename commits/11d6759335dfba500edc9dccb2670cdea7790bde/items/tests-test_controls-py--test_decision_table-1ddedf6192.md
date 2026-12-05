# 規程の確認者は根拠の真偽・不足・空の組合せから三値を一意に判断できる。

検査項目 `tests/test_controls.py::test_decision_table`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L112 decide(["A", "B"], facts) == expected → <Verdict.UNKN...\u4e0d\u8db3'> == <Verdict.UNKN...\u4e0d\u8db3'>
L112 decide(["A", "B"], facts) == expected → <Verdict.UNKN...\u4e0d\u8db3'> == <Verdict.UNKN...\u4e0d\u8db3'>
L112 decide(["A", "B"], facts) == expected → <Verdict.FAIL: 'NG'> == <Verdict.FAIL: 'NG'>
L112 decide(["A", "B"], facts) == expected → <Verdict.PASS: 'OK'> == <Verdict.PASS: 'OK'>
L112 decide(["A", "B"], facts) == expected → <Verdict.FAIL: 'NG'> == <Verdict.FAIL: 'NG'>
L113 decide([], {}) == Verdict.UNKNOWN → <Verdict.UNKN...\u4e0d\u8db3'> == <Verdict.UNKN...\u4e0d\u8db3'>
```
