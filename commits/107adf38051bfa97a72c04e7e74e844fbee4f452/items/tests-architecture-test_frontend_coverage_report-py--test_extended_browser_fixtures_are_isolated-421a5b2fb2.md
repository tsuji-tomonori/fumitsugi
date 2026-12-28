# 追加導線では実測と通常版を別DBで動かし、並列承認の明示機能有効化をその導線だけに限定する。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_extended_browser_fixtures_are_isolated`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L645 env["FUMITSUGI_BASELINE_PORT"] == "8045" → '8045' == '8045'
L646 env["WIKI_DB"] == str(scenario / "measured" / "fixture.sqlite") → '/tmp/pytest-...ixture.sqlite' == '/tmp/pytest-...ixture.sqlite'
L648 calls == [("baseline", 8045, expected), ("measured", 8044, expected)] → [('baseline',...raph': True})] == [('baseline',...raph': True})]
L645 env["FUMITSUGI_BASELINE_PORT"] == "8045" → '8045' == '8045'
L646 env["WIKI_DB"] == str(scenario / "measured" / "fixture.sqlite") → '/tmp/pytest-...ixture.sqlite' == '/tmp/pytest-...ixture.sqlite'
L648 calls == [("baseline", 8045, expected), ("measured", 8044, expected)] → [('baseline',...d', 8044, {})] == [('baseline',...d', 8044, {})]
L645 env["FUMITSUGI_BASELINE_PORT"] == "8045" → '8045' == '8045'
L646 env["WIKI_DB"] == str(scenario / "measured" / "fixture.sqlite") → '/tmp/pytest-...ixture.sqlite' == '/tmp/pytest-...ixture.sqlite'
L648 calls == [("baseline", 8045, expected), ("measured", 8044, expected)] → [('baseline',...d', 8044, {})] == [('baseline',...d', 8044, {})]
L645 env["FUMITSUGI_BASELINE_PORT"] == "8045" → '8045' == '8045'
L646 env["WIKI_DB"] == str(scenario / "measured" / "fixture.sqlite") → '/tmp/pytest-...ixture.sqlite' == '/tmp/pytest-...ixture.sqlite'
L648 calls == [("baseline", 8045, expected), ("measured", 8044, expected)] → [('baseline',...d', 8044, {})] == [('baseline',...d', 8044, {})]
```
