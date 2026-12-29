# 同じ版・試行でも別撮影の案内を混ぜず、producerダイジェスト表記差とHTTP断片の欠損を拒む。

検査項目 `tests/architecture/test_browser_python_trace.py::test_guide_capture_producer_boundary`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L454 accepted["data"] == evidence → {'http': '["g...ers': 1}, ...} == {'imported': ... 3, ...}, ...}
L455 accepted["sha256"] == sha256(path.read_bytes()).hexdigest() → 'acedd51c26ff...69da32fc6576d' == 'acedd51c26ff...69da32fc6576d'
L456 accepted["producer"]["artifact"] == "12" and accepted["producer"]["attempt"] == 3 → ('12' == '12'
L457 accepted["data"]["ranges"]["attempt"] == 3 → 3 == 3
期待した例外 ValueError → 案内と通常撮影の版・生成元・原本が異なります。
期待した例外 ValueError → 案内と通常撮影の成果物が重複しています。
期待した例外 ValueError → 案内と通常撮影の成果物が重複しています。
期待した例外 ValueError → 案内と通常撮影の版・生成元・原本が異なります。
期待した例外 ValueError → 案内と通常撮影の版・生成元・原本が異なります。
期待した例外 ValueError → 案内の実HTTP観測が不足または不正です。
期待した例外 ValueError → 案内の実HTTP観測が不足または不正です。
期待した例外 ValueError → 案内の実HTTP観測が不足または不正です。
L480 path.read_bytes() == before → b'{\n  "http"...ace": {}\n}\n' == b'{\n  "http"...ace": {}\n}\n'
```
