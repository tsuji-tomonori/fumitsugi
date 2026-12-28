# 専用ブラウザー計測器は隔離起動・固定資材・全導線の証跡を拒否条件込みで一件ずつ処理する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_browser_coverage_orchestration_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 RuntimeError → ブラウザー計測用のポートが既に使われています。
L9080 env["WIKI_DB"] == str(tmp_path / "fixture.sqlite") → '/tmp/pytest-...ixture.sqlite' == '/tmp/pytest-...ixture.sqlite'
L9081 "AWS_SECRET_ACCESS_KEY" not in env and "FUMITSUGI_APPROVAL_GRAPH_ENABLED" not in env → ('AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'AWS_EC2_METADATA_DISABLED': 'true', ...} and 'FUMITSUGI_APPROVAL_GRAPH_ENABLED' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp
L9082 env["AWS_EC2_METADATA_DISABLED"] == "true" → 'true' == 'true'
L9083 processes[-1][0][-1] == "tests.e2e.server" → 'tests.e2e.server' == 'tests.e2e.server'
L9088 env["FUMITSUGI_APPROVAL_GRAPH_ENABLED"] == "1" → '1' == '1'
期待した例外 RuntimeError → ブラウザー計測のテスト用サーバーを起動できません。
期待した例外 RuntimeError → ブラウザー計測のテスト用サーバーが応答しません。
期待した例外 ValueError → Pyodideの依存配布版を確定できません。
期待した例外 ValueError → Pyodideの依存配布版を確定できません。
期待した例外 ValueError → 計測依存にリンクを使用できません。
L9121 all(not row["cache_hit"] for row in initial.values()) → True
期待した例外 ValueError → 計測資材のディレクトリを指定してください。
期待した例外 ValueError → 固定した計測依存がキャッシュにありません。
L9177 not output.exists() → not False
L9151 root.is_dir() → True
L9158 args[:2] == ["node", browser.HARNESS] → ['node', 'pac...coverage.cjs'] == ['node', 'pac...coverage.cjs']
L9159 args[2] == str(wheels) and kwargs["check"] and kwargs["timeout"] == 180 → ('/tmp/pytest-...hestr0/wheels' == '/tmp/pytest-...hestr0/wheels'
L9151 root.is_dir() → True
L9158 args[:2] == ["node", browser.HARNESS] → ['node', 'pac...coverage.cjs'] == ['node', 'pac...coverage.cjs']
L9159 args[2] == str(wheels) and kwargs["check"] and kwargs["timeout"] == 180 → ('/tmp/pytest-...hestr0/wheels' == '/tmp/pytest-...hestr0/wheels'
L9151 root.is_dir() → True
L9158 args[:2] == ["node", browser.HARNESS] → ['node', 'pac...coverage.cjs'] == ['node', 'pac...coverage.cjs']
L9159 args[2] == str(wheels) and kwargs["check"] and kwargs["timeout"] == 180 → ('/tmp/pytest-...hestr0/wheels' == '/tmp/pytest-...hestr0/wheels'
L9151 root.is_dir() → True
L9158 args[:2] == ["node", browser.HARNESS] → ['node', 'pac...coverage.cjs'] == ['node', 'pac...coverage.cjs']
L9159 args[2] == str(wheels) and kwargs["check"] and kwargs["timeout"] == 180 → ('/tmp/pytest-...hestr0/wheels' == '/tmp/pytest-...hestr0/wheels'
L9151 root.is_dir() → True
L9158 args[:2] == ["node", browser.HARNESS] → ['node', 'pac...coverage.cjs'] == ['node', 'pac...coverage.cjs']
L9159 args[2] == str(wheels) and kwargs["check"] and kwargs["timeout"] == 180 → ('/tmp/pytest-...hestr0/wheels' == '/tmp/pytest-...hestr0/wheels'
L9151 root.is_dir() → True
L9151 root.is_dir() → True
L9158 args[:2] == ["node", browser.HARNESS] → ['node', 'pac...coverage.cjs'] == ['node', 'pac...coverage.cjs']
L9159 args[2] == str(wheels) and kwargs["check"] and kwargs["timeout"] == 180 → ('/tmp/pytest-...hestr0/wheels' == '/tmp/pytest-...hestr0/wheels'
L9151 root.is_dir() → True
L9151 root.is_dir() → True
L9158 args[:2] == ["node", browser.HARNESS] → ['node', 'pac...coverage.cjs'] == ['node', 'pac...coverage.cjs']
L9159 args[2] == str(wheels) and kwargs["check"] and kwargs["timeout"] == 180 → ('/tmp/pytest-...hestr0/wheels' == '/tmp/pytest-...hestr0/wheels'
L9151 root.is_dir() → True
L9151 root.is_dir() → True
L9158 args[:2] == ["node", browser.HARNESS] → ['node', 'pac...coverage.cjs'] == ['node', 'pac...coverage.cjs']
L9159 args[2] == str(wheels) and kwargs["check"] and kwargs["timeout"] == 180 → ('/tmp/pytest-...hestr0/wheels' == '/tmp/pytest-...hestr0/wheels'
L9151 root.is_dir() → True
L9151 root.is_dir() → True
L9158 args[:2] == ["node", browser.HARNESS] → ['node', 'pac...coverage.cjs'] == ['node', 'pac...coverage.cjs']
L9159 args[2] == str(wheels) and kwargs["check"] and kwargs["timeout"] == 180 → ('/tmp/pytest-...hestr0/wheels' == '/tmp/pytest-...hestr0/wheels'
L9151 root.is_dir() → True
L9151 root.is_dir() → True
L9158 args[:2] == ["node", browser.HARNESS] → ['node', 'pac...coverage.cjs'] == ['node', 'pac...coverage.cjs']
L9159 args[2] == str(wheels) and kwargs["check"] and kwargs["timeout"] == 180 → ('/tmp/pytest-...hestr0/wheels' == '/tmp/pytest-...hestr0/wheels'
L9181 measured == stored["report"] and browser.check_report(stored, sha, files, Path.cwd()) == measured → ({'sha': 'aaaa...ccccc'}}, ...} == {'sha': 'aaaa...ccccc'}}, ...}
L9183 observed == input_validation_fixture() → {'selection-l...]], ...}, ...} == {'selection-l...]], ...}, ...}
L9185 outsider["subject"] == "document-recovery-outsider" and outsider["writes"] == [] → ('document-recovery-outsider' == 'document-recovery-outsider'
L9186 outsider["outcome"] == {
        "createControls": 0,
        "directStatus": 403,
        "documentDelta": 0,
        "deniedPage": True,
        "projectMemberships": 0,
        "workspaceRows": 0,
        "workAvailable": False,
        "admin": False,
        "auditor": False,
    } → {'createContr...e': True, ...} == {'createContr...e': True, ...}
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
期待した例外 ValueError → 作成復帰の役割別HTTP・保存観測が不足または不一致です。
L9209 called == [(key, str(port)) for key, port in browser.scenario_plan(8044, 1).items()] → [('reader', '... '8054'), ...] == [('reader', '... '8054'), ...]
L9210 "C0（行）" in "\n".join(browser.markdown(measured)) → 'C0（行）' in '[ブラウザー実測の入力と集計](browser-coverage.json)\n\n合成データを使った画面操作だけを測定しています。本番・単体の合格判定には使いません。\n\n| 指標 | 実行数 / 対象数 | 実測 |\n| --- | ---: | ---: |\n| C0（行） | 2 / 5 | 40.00％ |\n| C1（分岐） | 1 / 5 | 20.00％ |'
期待した例外 ValueError → 計測結果には新しい保存先を指定してください。
期待した例外 ValueError → ブラウザー網羅率の記録または集計が欠けています。
期待した例外 ValueError → 計測した並列数が指定値と一致しません。
```
