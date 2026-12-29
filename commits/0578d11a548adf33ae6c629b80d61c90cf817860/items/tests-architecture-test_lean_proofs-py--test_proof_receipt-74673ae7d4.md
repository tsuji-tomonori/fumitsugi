# 審査者は同一SHAの命題・依存ログと実装照合を公開し、旧原本、異なる試行や未実測を拒否できる。

検査項目 `tests/architecture/test_lean_proofs.py::test_proof_receipt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L78 (directory / "Challenge.lean").read_text().endswith("Fumitsugi.SingleDecision\n") → True
L79 bool(extra) == (args[-1] in ("Audit.lean", "Challenge.lean")) → False == ('Claims.lean' in ('Audit.lean', 'Challenge.lean'))
L78 (directory / "Challenge.lean").read_text().endswith("Fumitsugi.SingleDecision\n") → True
L79 bool(extra) == (args[-1] in ("Audit.lean", "Challenge.lean")) → False == ('Claims' in ('Audit.lean', 'Challenge.lean'))
L78 (directory / "Challenge.lean").read_text().endswith("Fumitsugi.SingleDecision\n") → True
L79 bool(extra) == (args[-1] in ("Audit.lean", "Challenge.lean")) → True == ('Audit.lean' in ('Audit.lean', 'Challenge.lean'))
L78 (directory / "Challenge.lean").read_text().endswith("Fumitsugi.SingleDecision\n") → True
L79 bool(extra) == (args[-1] in ("Audit.lean", "Challenge.lean")) → True == ('Challenge.lean' in ('Audit.lean', 'Challenge.lean'))
L97 not output → not []
期待した例外 ValueError → 未来の証明試行です。
期待した例外 ValueError → 証明、実行元または同版の再検査記録が一致しません。
期待した例外 ValueError → 証明、実行元または同版の再検査記録が一致しません。
期待した例外 ValueError → 証明、実行元または同版の再検査記録が一致しません。
期待した例外 ValueError → 証明、実行元または同版の再検査記録が一致しません。
期待した例外 ValueError → 証明、実行元または同版の再検査記録が一致しません。
期待した例外 ValueError → 証明、実行元または同版の再検査記録が一致しません。
L164 all(cid in report for cid in claims) → True
期待した例外 ValueError → 実装照合が未実行です。QA-516
```
