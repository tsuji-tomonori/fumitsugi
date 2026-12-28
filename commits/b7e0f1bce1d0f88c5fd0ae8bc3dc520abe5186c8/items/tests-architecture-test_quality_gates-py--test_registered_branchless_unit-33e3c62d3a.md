# 明示登録した分岐なし正本だけを実Coverage.pyと静的解析で照合し、C0不足・偽の0分岐・欠落を拒む。

検査項目 `tests/architecture/test_quality_gates.py::test_registered_branchless_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2706 registered == {path: reason} → {'packages/ag...分岐は委譲先で検査する。'} == {'packages/ag...分岐は委譲先で検査する。'}
期待した例外 ValueError → 分岐なし登録の理由がありません。
期待した例外 ValueError → 分岐なし登録の理由がありません。
期待した例外 ValueError → 分岐なしは独立単体の明示登録に限定します。
L2717 branchless_unit_files() == {} → {} == {}
L2726 measurement["summary"]["num_branches"] == 0 and measurement["summary"]["covered_lines"] == 3 → (0 == 0 and 3 == 3)
L2736 result["agent"] == {"line": (103, 103), "branch": (100, 100)} → {'line': (103...': (100, 100)} == {'line': (103...': (100, 100)}
L2738 proof == {
        "source_sha256": hashlib.sha256(file.read_bytes()).hexdigest(),
        "reason": reason,
        "line": [3, 3],
        "branch": [0, 0],
    } → {'source_sha2...anch': [0, 0]} == {'source_sha2...anch': [0, 0]}
期待した例外 ValueError → packages/agent/src/fixture.py branch: 測定の分母がありません。
期待した例外 ValueError → 分岐なしは独立単体の明示登録に限定します。
期待した例外 ValueError → 分岐なしは独立単体の明示登録に限定します。
期待した例外 ValueError → agent branch: 測定の分母がありません。
期待した例外 ValueError → packages/agent/src/fixture.py line: 2/3 が 90％を下回っています。
期待した例外 ValueError → 分岐なし登録と実行明細が不一致です: packages/agent/src/fixture.py
期待した例外 ValueError → 分岐なし登録と実行明細が不一致です: packages/agent/src/fixture.py
期待した例外 ValueError → 分岐なし登録と実行明細が不一致です: packages/agent/src/fixture.py
期待した例外 ValueError → 分岐なし登録に条件・制御分岐があります: packages/agent/src/fixture.py
期待した例外 ValueError → 分岐なし登録に条件・制御分岐があります: packages/agent/src/fixture.py
期待した例外 ValueError → 分岐なしの正本を解析できません: packages/agent/src/fixture.py
期待した例外 ValueError → 分岐なしの正本を解析できません: packages/agent/src/fixture.py
期待した例外 ValueError → 分岐なし登録の理由がありません: packages/agent/src/fixture.py
期待した例外 ValueError → 独立単体計測の対象がありません: packages/agent/src/fixture.py
L2798 branchless_receipt(path, measurement, reason) == proof → {'source_sha2...anch': [0, 0]} == {'source_sha2...anch': [0, 0]}
```
