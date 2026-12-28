# 計測に必要な資材だけを固定URL・ハッシュで取得し、内容やパスが異なる資材を拒む。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_wheels_are_pinned`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L550 {row["cache_hit"] for row in first.values()} == {False} → {False} == {False}
L551 urls == [(f"https://cdn.jsdelivr.net/pyodide/v0.27.7/full/{name}.whl", 30) for name in WHEEL_NAMES] → [('https://cd...ing.whl', 30)] == [('https://cd...ing.whl', 30)]
L552 {p.name for p in tmp_path.iterdir()} == {name + ".whl" for name in WHEEL_NAMES} → {'coverage.wh...'sqlite3.whl'} == {'coverage.wh...'sqlite3.whl'}
L554 path.read_bytes() == data → b'locked fixture' == b'locked fixture'
L554 path.read_bytes() == data → b'locked fixture' == b'locked fixture'
L554 path.read_bytes() == data → b'locked fixture' == b'locked fixture'
L554 path.read_bytes() == data → b'locked fixture' == b'locked fixture'
L556 {row["cache_hit"] for row in second.values()} == {True} → {True} == {True}
L557 len(urls) == len(WHEEL_NAMES) → 4 == 4
期待した例外 ValueError → 計測依存が固定版と一致しません: coverage
L562 len(urls) == len(WHEEL_NAMES) → 4 == 4
期待した例外 ValueError → 固定した計測依存の名前またはハッシュが不正です。
L566 not (tmp_path.parent / "coverage.whl").exists() → not False
```
