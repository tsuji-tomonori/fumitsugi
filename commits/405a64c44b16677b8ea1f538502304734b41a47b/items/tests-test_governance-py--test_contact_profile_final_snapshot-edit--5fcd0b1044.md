# 確認済み連絡先の外部照合後に本人行を読む途中で停止・訂正が確定しても、古い情報を返さない。

検査項目 `tests/test_governance.py::test_contact_profile_final_snapshot[edit]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f8d7a2b7340> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f8d7a2b6e40> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f8d7a2b7340> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d7a3c1c70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L3701 db.execute("PRAGMA journal_mode=WAL").fetchone() == ("wal",) → ('wal',) == ('wal',)
L477 self._host_task is not None → <Task pending name='Task-756' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-756' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-756' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-756' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-756' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-756' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-756' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-756' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-756' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-756' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-756' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L3717 save(actor, name) == (
            200,
            {"id": actor, "name": name["name"], "display_name": name["display_name"], "generation": 1},
        ) → (200, {'id': ...neration': 1}) == (200, {'id': ...neration': 1})
L477 self._host_task is not None → <Task pending name='Task-757' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-757' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-757' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-757' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-757' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-757' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-757' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-757' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-757' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-757' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-757' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L3717 save(actor, name) == (
            200,
            {"id": actor, "name": name["name"], "display_name": name["display_name"], "generation": 1},
        ) → (200, {'id': ...neration': 1}) == (200, {'id': ...neration': 1})
L477 self._host_task is not None → <Task pending name='Task-758' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-758' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-758' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-758' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-758' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-758' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-758' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-758' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-758' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-758' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-758' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L3717 save(actor, name) == (
            200,
            {"id": actor, "name": name["name"], "display_name": name["display_name"], "generation": 1},
        ) → (200, {'id': ...neration': 1}) == (200, {'id': ...neration': 1})
L477 self._host_task is not None → <Task pending name='Task-759' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-759' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-759' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-759' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-759' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-759' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-759' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-759' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-759' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-759' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-759' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L3735 status == 200 and ticket["admin_retained"] == admin → (200 == 200 and 'admin364' == 'admin364'
L477 self._host_task is not None → <Task pending name='Task-760' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-760' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-760' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-760' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-760' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L3740 payload == {"operation": "verified_contact", "username": "identity364", "subject": owner} → {'operation':... 'contact364'} == {'operation':... 'contact364'}
L3741 unavailable == "確認済みの連絡先を取得できません。" → '\u78ba\u8a8d...b\u3093\u3002' == '\u78ba\u8a8d...b\u3093\u3002'
L3776 observed[number].wait(5) → True
L477 self._host_task is not None → <Task pending name='Task-761' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-761' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-761' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-761' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-761' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-761' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-761' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-761' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-761' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-761' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-761' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L3789 results[-1][0] == 200 → 200 == 200
L3758 committed[number].wait(5) → True
L477 self._host_task is not None → <Task pending name='Task-760' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-760' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-760' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-760' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-760' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-760' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L3804 all(st.is_set() for st in [*observed, *committed]) → True
L3805 len(lookups) == 1 → 1 == 1
L3819 changed == {("profile", owner)} → {('profile', 'contact364')} == {('profile', 'contact364')}
L3820 after[("profile", owner)][1] == changes[-1][1] | {"private": "合成本人非公開"} → {'id': 'conta...tion': 2, ...} == {'id': 'conta...tion': 2, ...}
L3821 after[("profile", owner)][0] == before[("profile", owner)][0] + count → 3 == (2 + 1)
L3823 received[:2] == (
                200,
                changes[0][1] | {"contact_status": "確認済み", "verified_contact": address},
            ) → (200, {'id': ...ion': 2, ...}) == (200, {'id': ...ion': 2, ...})
L3827 received[2]["cache-control"] == "private, no-store" → 'private, no-store' == 'private, no-store'
L3831 after[("profile", peer)] == before[("profile", peer)] → (1, {'id': 'n...neration': 1}) == (1, {'id': 'n...neration': 1})
L3832 after[("profile", admin)] == before[("profile", admin)] → (1, {'id': 'a...neration': 1}) == (1, {'id': 'a...neration': 1})
L3833 all(secret not in repr(received) for secret in ("合成本人非公開", "identity364")) → True
L3834 address not in repr(after) → 'verified364...mple.invalid' not in "{('profile'...ation': 1})}"
L3835 rows() == after → {('profile', ...eration': 1})} == {('profile', ...eration': 1})}
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f8d5da15540> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d7a3c1c70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d7a3c1c70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d7a3c1c70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....ages/anyio/_backends/_asyncio.py:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....ages/anyio/_backends/_asyncio.py:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
```
