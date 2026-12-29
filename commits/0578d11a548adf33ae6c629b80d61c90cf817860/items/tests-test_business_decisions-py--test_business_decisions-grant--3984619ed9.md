# 検証者は許可と拒否の全有限入力について実際の承認、取消、版と保存結果・送信待ちを独立の業務例と照合できる。

検査項目 `tests/test_business_decisions.py::test_business_decisions[grant]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L209 not table["defects"] → not []
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 200 == 200
L218 actual["writes"] == expected["writes"] → {'access': 1,...'doc': 1, ...} == {'group': 2, ...udit': 1, ...}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → ['閲覧承認'] == ['閲覧承認']
L221 actual == expected → {'status': 20...['閲覧承認'], ...} == {'status': 20...['閲覧承認'], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 200 == 200
L218 actual["writes"] == expected["writes"] → {'access': 1,...udit': 1, ...} == {'group': 2, ...udit': 1, ...}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → ['閲覧承認'] == ['閲覧承認']
L221 actual == expected → {'status': 20...['閲覧承認'], ...} == {'status': 20...['閲覧承認'], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 409 == 409
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L216 not mismatch → not None
L217 actual["status"] == expected["status"] == case["status"] → 403 == 403
L218 actual["writes"] == expected["writes"] → {} == {}
L219 actual["pending"] == expected["pending"] → [] == []
L220 actual["audit"] == expected["audit"] → [] == []
L221 actual == expected → {'status': 40...dit': [], ...} == {'status': 40...dit': [], ...}
L223 len(records) == table["denominator"] → 180 == 180
```
