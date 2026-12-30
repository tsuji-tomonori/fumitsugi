# 検証者は公理、依存版、独立カーネル、型の負例の欠落・取違え・実行失敗を検出できる。

検査項目 `tests/architecture/test_lean_proofs.py::test_kernel_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L103 lean.invoke(tmp_path, [], sys.executable, "-V")["exit"] == 0 → 0 == 0
L78 (directory / "Challenge.lean").read_text().endswith("Fumitsugi.SingleDecision\n") → True
L79 bool(extra) == (args[-1] in ("Audit.lean", "Challenge.lean")) → False == ('Claims.lean' in ('Audit.lean', 'Challenge.lean'))
L78 (directory / "Challenge.lean").read_text().endswith("Fumitsugi.SingleDecision\n") → True
L79 bool(extra) == (args[-1] in ("Audit.lean", "Challenge.lean")) → False == ('Claims' in ('Audit.lean', 'Challenge.lean'))
L78 (directory / "Challenge.lean").read_text().endswith("Fumitsugi.SingleDecision\n") → True
L79 bool(extra) == (args[-1] in ("Audit.lean", "Challenge.lean")) → True == ('Audit.lean' in ('Audit.lean', 'Challenge.lean'))
L78 (directory / "Challenge.lean").read_text().endswith("Fumitsugi.SingleDecision\n") → True
L79 bool(extra) == (args[-1] in ("Audit.lean", "Challenge.lean")) → True == ('Challenge.lean' in ('Audit.lean', 'Challenge.lean'))
L97 not output → not []
L106 lean.checked(steps) == raw["results"] → {'keepOne': {... 3, ...}, ...} == {'denyReturns...y', ...}, ...}
L107 {goal["goal"] for goal in raw["results"].values()} == {v[0] for v in lean.GOALS.values()} → {'AdminSafety..., 'Witnesses'} == {'AdminSafety..., 'Witnesses'}
期待した例外 ValueError → 証明と独立検査または負例の実行に失敗しました。
期待した例外 ValueError → zip() argument 2 is shorter than argument 1
期待した例外 ValueError → 証明と独立検査または負例の実行に失敗しました。
期待した例外 ValueError → カーネル再検査または型の取違えの検出が欠落しています。
期待した例外 ValueError → 証明と独立検査または負例の実行に失敗しました。
期待した例外 ValueError → zip() argument 3 is shorter than arguments 1-2
期待した例外 ValueError → 証明と独立検査または負例の実行に失敗しました。
期待した例外 ValueError → カーネル再検査または型の取違えの検出が欠落しています。
期待した例外 ValueError → 公理の追加または出力の欠落です。keepOne
期待した例外 ValueError → 独立検査の依存先または命題が異なります。keepOne
期待した例外 ValueError → 独立検査の依存先または命題が異なります。keepOne
期待した例外 ValueError → 独立検査の依存先または命題が異なります。keepOne
期待した例外 ValueError → 独立検査の依存先または命題が異なります。keepOne
期待した例外 ValueError → 独立検査器の依存版が異なります。
期待した例外 ValueError → 固定Leanと実行版が異なります。
```
