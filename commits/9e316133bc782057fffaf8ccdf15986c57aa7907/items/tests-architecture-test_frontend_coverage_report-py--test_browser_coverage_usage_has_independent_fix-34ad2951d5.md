# 通常版・計測版の利用集計は別々のDBとポートで走り、終了時に両方停止する。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_usage_has_independent_fixtures`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L515 root.is_dir() → True
L515 root.is_dir() → True
L523 env == {
            "FUMITSUGI_TEST_PORT": "8044",
            "FUMITSUGI_USAGE_BASELINE_PORT": "8045",
            "WIKI_DB": str(tmp_path / "measured" / "fixture.sqlite"),
        } → {'FUMITSUGI_T...PORT': '8045'} == {'FUMITSUGI_T...xture.sqlite'}
L528 calls == [("start", "baseline", 8045), ("start", "measured", 8044)] → [('start', 'b...sured', 8044)] == [('start', 'b...sured', 8044)]
L529 calls[-2:] == [("stop", "measured", 8044), ("stop", "baseline", 8045)] → [('stop', 'me...eline', 8045)] == [('stop', 'me...eline', 8045)]
```
