# 固定依存の脆弱性と取得失敗を区別し、ブラウザーの一時的な取得障害だけを最大3回試す。

検査項目 `tests/architecture/test_quality_gates.py::test_audit_outcomes`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L562 audit(str(n), lock, lock) == (n == 0) → True == (0 == 0)
L563 json.loads(Path(f"build/dependencies/{n}-result.json").read_text())["status"] == label → '\u5408\u683c' == '\u5408\u683c'
L562 audit(str(n), lock, lock) == (n == 0) → False == (1 == 0)
L563 json.loads(Path(f"build/dependencies/{n}-result.json").read_text())["status"] == label → '\u8106\u5f31\u6027' == '\u8106\u5f31\u6027'
L562 audit(str(n), lock, lock) == (n == 0) → False == (2 == 0)
L563 json.loads(Path(f"build/dependencies/{n}-result.json").read_text())["status"] == label → '\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L570 retry.call_count == 2 → 2 == 2
期待した例外 RuntimeError → ブラウザー取得に失敗しました。
L575 denied.call_count == count → 3 == 3
期待した例外 RuntimeError → ブラウザー取得に失敗しました。
L575 denied.call_count == count → 1 == 1
期待した例外 RuntimeError → ブラウザー取得に失敗しました。
L575 denied.call_count == count → 1 == 1
```
