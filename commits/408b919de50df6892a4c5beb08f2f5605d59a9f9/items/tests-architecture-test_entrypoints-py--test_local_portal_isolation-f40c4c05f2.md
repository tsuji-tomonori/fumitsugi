# ローカル起動で合成用サーバーに認証値と外部の保存先を渡さず、終了時に一時データを消去する。

検査項目 `tests/architecture/test_entrypoints.py::test_local_portal_isolation`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L233 command == [sys.executable, "-m", "tests.e2e.server"] and start_new_session → (['/home/runne...s.e2e.server'] == ['/home/runne...s.e2e.server']
L234 set(env) == {"HOME", "PATH", "WIKI_DB", "WIKI_OBJECTS", "AWS_EC2_METADATA_DISABLED"} → {'AWS_EC2_MET...WIKI_OBJECTS'} == {'AWS_EC2_MET...WIKI_OBJECTS'}
L235 env["AWS_EC2_METADATA_DISABLED"] == "true" and env["PATH"] == os.defpath → ('true' == 'true'
L237 folder.is_dir() and Path(env["WIKI_DB"]).parent == Path(env["WIKI_OBJECTS"]).parent == folder → (True and PosixPath('/tmp/tmp2n8h7wfu') == PosixPath('/tmp/tmp2n8h7wfu'))
L233 command == [sys.executable, "-m", "tests.e2e.server"] and start_new_session → (['/home/runne...s.e2e.server'] == ['/home/runne...s.e2e.server']
L234 set(env) == {"HOME", "PATH", "WIKI_DB", "WIKI_OBJECTS", "AWS_EC2_METADATA_DISABLED"} → {'AWS_EC2_MET...WIKI_OBJECTS'} == {'AWS_EC2_MET...WIKI_OBJECTS'}
L235 env["AWS_EC2_METADATA_DISABLED"] == "true" and env["PATH"] == os.defpath → ('true' == 'true'
L237 folder.is_dir() and Path(env["WIKI_DB"]).parent == Path(env["WIKI_OBJECTS"]).parent == folder → (True and PosixPath('/tmp/tmpfo8l2vvm') == PosixPath('/tmp/tmpfo8l2vvm'))
L249 signal.signal.call_args.args == (signal.SIGTERM, signal.default_int_handler) → (<Signals.SIG..._int_handler>) == (<Signals.SIG..._int_handler>)
L250 server.terminate.call_count == 1 → 1 == 1
L233 command == [sys.executable, "-m", "tests.e2e.server"] and start_new_session → (['/home/runne...s.e2e.server'] == ['/home/runne...s.e2e.server']
L234 set(env) == {"HOME", "PATH", "WIKI_DB", "WIKI_OBJECTS", "AWS_EC2_METADATA_DISABLED"} → {'AWS_EC2_MET...WIKI_OBJECTS'} == {'AWS_EC2_MET...WIKI_OBJECTS'}
L235 env["AWS_EC2_METADATA_DISABLED"] == "true" and env["PATH"] == os.defpath → ('true' == 'true'
L237 folder.is_dir() and Path(env["WIKI_DB"]).parent == Path(env["WIKI_OBJECTS"]).parent == folder → (True and PosixPath('/tmp/tmp_bh0y6en') == PosixPath('/tmp/tmp_bh0y6en'))
期待した例外 CalledProcessError → Command '['/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', '-m', 'tests.e2e.server']' returned non-zero exit status 1.
L253 len(set(sessions)) == 3 and all(not root.exists() for root in sessions) → (3 == 3 and True)
```
