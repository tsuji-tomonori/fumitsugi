# 実行SQL全体と固定のSQL・DDLを照合し、未登録の結合・別種別・直接更新を拒否する。

検査項目 `tests/test_storage.py::test_storage_sql_full_statement_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f596b79fd40> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f596a1bb240> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f596b79fd40> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f596b4727b0> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L3906 [row["id"] for row in db.rows("doc")] == ["public"] → ['public'] == ['public']
L3907 len(list(db.indexed_audit("a" * 32))) == 1 → 1 == 1
L3908 [row["id"] for row in db.window("doc", "", 1, memberships=[])] == ["public"] → ['public'] == ['public']
L3909 observer.receipt(before, storage_trace.snapshot(), set()) == {
        "commit": True,
        "changed": 0,
        "mutations": {},
    } → {'commit': Tr...utations': {}} == {'commit': Tr...utations': {}}
L3914 ("SELECT", "audit-trace", None) in observer.native → ('SELECT', 'audit-trace', None) in [('BEGIN', None, None), ('SELECT', 'doc', None), ('SELECT', 'audit-trace', None), ('SELECT', 'audit', None), ('SELECT', 'audit', None), ('SELECT', 'audit', None), ...]
L3930 observer.events == [("SELECT", "doc", None)] → [('SELECT', 'doc', None)] == [('SELECT', 'doc', None)]
L3931 ("UNREGISTERED", None, None) in observer.native → ('UNREGISTERED', None, None) in [('BEGIN', None, None), ('UNREGISTERED', None, None), ('COMMIT', None, None)]
期待した例外 ValueError → 未登録の直接SQLが実行されました。
L3930 observer.events == [("SELECT", "doc", None)] → [('SELECT', 'doc', None)] == [('SELECT', 'doc', None)]
L3931 ("UNREGISTERED", None, None) in observer.native → ('UNREGISTERED', None, None) in [('BEGIN', None, None), ('UNREGISTERED', None, None), ('COMMIT', None, None)]
期待した例外 ValueError → 未登録の直接SQLが実行されました。
L3930 observer.events == [("SELECT", "doc", None)] → [('SELECT', 'doc', None)] == [('SELECT', 'doc', None)]
L3931 ("UNREGISTERED", None, None) in observer.native → ('UNREGISTERED', None, None) in [('BEGIN', None, None), ('UNREGISTERED', None, None), ('COMMIT', None, None)]
期待した例外 ValueError → 未登録の直接SQLが実行されました。
L3937 ("SELECT", "profile", None) in observer.native and observer.events == [] → (('SELECT', 'profile', None) in [('BEGIN', None, None), ('SELECT', 'profile', None), ('COMMIT', None, None)] and [] == []
期待した例外 ValueError → 実行したSQLite SQLと共通Storeの観測が一致しません。
L3941 storage_trace.native_operation(sql) == ("UNREGISTERED", None, None) → ('UNREGISTERED', None, None) == ('UNREGISTERED', None, None)
L3941 storage_trace.native_operation(sql) == ("UNREGISTERED", None, None) → ('UNREGISTERED', None, None) == ('UNREGISTERED', None, None)
L3941 storage_trace.native_operation(sql) == ("UNREGISTERED", None, None) → ('UNREGISTERED', None, None) == ('UNREGISTERED', None, None)
L3941 storage_trace.native_operation(sql) == ("UNREGISTERED", None, None) → ('UNREGISTERED', None, None) == ('UNREGISTERED', None, None)
L3942 storage_trace.snapshot() == before → {('audit', 'y...t': '非公開合成'})} == {('audit', 'y...t': '非公開合成'})}
L3943 "非公開合成" not in repr(observer.events) + repr(observer.native) → '非公開合成' not in "[][('BEGIN'...None, None)]"
L3950 storage_inventory.sources(candidate) == expected → [('access', '...efetch'), ...] == [('access', '...efetch'), ...]
L3967 original.count(old) >= 1 → 1 >= 1
期待した例外 ValueError → SQL定数の登録が不一致です。
L3967 original.count(old) >= 1 → 2 >= 1
期待した例外 ValueError → SQL定数の登録が不一致です。
L3967 original.count(old) >= 1 → 1 >= 1
期待した例外 ValueError → 物理表の定義か主キーが登録と異なります。
L3967 original.count(old) >= 1 → 1 >= 1
期待した例外 ValueError → 物理表の定義か主キーが登録と異なります。
期待した例外 ValueError → SQL定数の登録が不一致です。
期待した例外 ValueError → 未登録の直接SQL呼出しです。activity.py:173
期待した例外 ValueError → 未登録の直接SQL呼出しです。activity.py:173
期待した例外 ValueError → 保存先の別名・非直接呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の反射呼出しが未登録です。activity.py:173
L3987 storage_inventory.sources(candidate) == expected → [('access', '...efetch'), ...] == [('access', '...efetch'), ...]
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f596a0baa40> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f596b4727b0> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f596b4727b0> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f596b4727b0> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....ages/anyio/_backends/_asyncio.py:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....ages/anyio/_backends/_asyncio.py:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
```
