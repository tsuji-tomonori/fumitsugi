# 検証担当者はテスト本体の関数・SQL発行と保存操作をケース単位で観測し、引数や別ケースの混入を防げる。

検査項目 `tests/architecture/test_obligations.py::test_obligation_runtime`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L147 subprocess.check_output([sys.executable, "-c", script], text=True).strip() == "" → '' == ''
期待した例外 ValueError → 検証義務の計測にJUnit原本が必要です。
期待した例外 ValueError → 検証義務の二重計測です。
L169 db.get("profile", "secret-id")["name"] == "private-value" → 'private-value' == 'private-value'
L178 key == "obligation" and result["source"] == source and result["attempt"] == 3 → ('obligation' == 'obligation'
L179 result["node"] == "test::first" and "secret-id" not in raw and "private-value" not in raw → ('test::first' == 'test::first'
L180 any(file == runtime.STORE for file, _ in result["calls"]) → True
L181 all(type(column) is int and column > 0 for _, _, column, _, _ in result["sql"]) → True
L182 any(verb == "INSERT" and kind == "profile" for _, _, _, verb, kind in result["sql"]) → True
L183 any(kind == "outbox" for _, _, _, kind in result["sites"]) → True
L184 ["process", "SELECT", "outbox"] in result["entry_sql"] → ['process', 'SELECT', 'outbox'] in [['process', 'SELECT', 'outbox']]
L186 len(audit) == 3 and len({line for line, _ in audit}) == 2 → (3 == 3 and 2 == 2)
L187 all(
        [runtime.STORE, line, col] in [s["entry"] for s in scope.statements().values()] for line, col in audit
    ) → True
L190 not json.loads(follow.user_properties[0][1])["sql"] → not []
L191 runtime.sql_point(SimpleNamespace(f_back=None)) is None → None is None
L197 observer.observe(test_obligation_runtime.__code__, 0) is sys.monitoring.DISABLE → <object object at 0xaaa4f0> is <object object at 0xaaa4f0>
L198 observer.observe(worker.process.__code__, 0) is None → None is None
L199 not observer.calls → not set()
L202 runtime.location(missing) is None → None is None
L205 list(runtime.stack_entries(SimpleNamespace(f_code=other, f_back=chain))) == ["process"] → ['process'] == ['process']
L206 not list(runtime.stack_entries(SimpleNamespace(f_code=missing, f_back=None))) → not []
L210 not observer.sites and kind not in observer.kinds → (not set() and 'unregistered' not in {'office-draft': '共同下書きの保存世代と申請済みのOffice版を分離する', 'office-operation': '同一操作の再送で新しい保存世代を作らない', 'office-presence': '現在の世代の作業位置を編集者にだけ共有する', 'access': '申請の世代と現在の閲覧承認経路を照合する', ...})
L214 (runtime.STORE, Store.get.__code__.co_firstlineno) in observer.calls → ('packages/database/src/store.py', 424) in {('packages/backend/src/worker.py', 17), ('packages/database/src/store.py', 268), ('packages/database/src/store.py', 424)}
L215 not observer.sql and not observer.sites and kind == "profile" → (not set() and not set() and 'profile' == 'profile'
L221 next(iter(observer.sql))[3:] == ("SELECT", kind) → ('SELECT', 'profile') == ('SELECT', 'profile')
L222 next(iter(observer.sites))[2:] == ("get", kind) → ('get', 'profile') == ('get', 'profile')
L223 query and args == (kind,) → ('SELECT * FROM entries WHERE kind=?' and ('profile',) == ('profile',)
L224 (
        runtime.sql_point(SimpleNamespace(f_back=SimpleNamespace(f_code=worker.process.__code__), f_locals={}))
        is None
    ) → None is None
```
