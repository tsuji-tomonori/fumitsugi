# 公開履歴の旧版読取と監査確定の間で編集資格が失効した場合に、原本を返さず監査を増やさない。

検査項目 `tests/test_storage.py::test_archived_document_revoked_during_read`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 公開履歴の再認可と保存先（QA-148）

実HTTP・別接続の合成SQLite。固定旧版の原本を読み終えた時点で、別の許可されたHTTPが編集資格を更新する。

- 正常HTTP 200：読取り再開 1 回、確定監査本体・索引 2 行。

- 外部の組織変更 1 行後に旧版取得 HTTP 403：拒否側の確定差分 0 行、ROLLBACK 2 回。

- 旧版・現行版の原本を変更せず、拒否側の新規監査なし。実DSQLの並行性や最終認可後の競合を一般証明するものではない。

#### 実行した検査式・期待値と観測結果

```text
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f404814de40> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f404858f940> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f404814de40> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f404cf83bb0> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='Task-2612' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-2612' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2612' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2612' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2612' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2612' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2612' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2612' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2612' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2612' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2612' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L2763 status == 201 → 201 == 201
L477 self._host_task is not None → <Task pending name='Task-2613' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-2613' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2613' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2613' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2613' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2613' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2613' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2613' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2613' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2613' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2613' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L2766 status == 201 → 201 == 201
L477 self._host_task is not None → <Task pending name='Task-2614' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-2614' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2614' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2614' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2614' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2614' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2614' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2614' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2614' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2614' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2614' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L2773 status == 201 and first["published"] → (201 == 201 and '9db43fa077684e52bdfc0a76213b6592')
L477 self._host_task is not None → <Task pending name='Task-2615' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-2615' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2615' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2615' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2615' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2615' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2615' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2615' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2615' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2615' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2615' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L2779 status == 201 and second["published"] != revision → (201 == 201 and 'b2d08697ad844bbf95c979d31f16de63' != '9db43fa077684e52bdfc0a76213b6592')
L477 self._host_task is not None → <Task pending name='Task-2616' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-2616' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2616' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2616' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2616' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2616' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2616' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2616' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2616' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2616' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2616' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L2785 status == 200 and result["id"] == revision and result["sections"] == old_content["sections"] → (200 == 200 and '9db43fa07768...c0a76213b6592' == '9db43fa07768...c0a76213b6592'
L2789 sorted(kind for kind, _ in expected) == ["audit", "audit-trace"] → ['audit', 'audit-trace'] == ['audit', 'audit-trace']
L2791 ("ROLLBACK", None, None) in observer.native and observer.native.count(("BEGIN", None, None)) == 2 → (('ROLLBACK', None, None) in [('BEGIN', None, None), ('SELECT', 'governance', None), ('SELECT', 'doc', None), ('SELECT', 'group', None), ('SELECT', 'audit', None), ('SELECT', 'rev', None), ...] and 2 == 2)
L2795 accepted["changed"] == 2 → 2 == 2
L2798 (event["actor"], event["document"], event["revision"], event["kind"]) == (
        writer,
        key,
        revision,
        "公開履歴閲覧",
    ) → ('archive-wri...92', '公開履歴閲覧') == ('archive-wri...92', '公開履歴閲覧')
L2805 after["audit-trace", index][1] == {"id": index, "event": event["id"]} → {'id': '4301b...eee8588d2f32'} == {'id': '4301b...eee8588d2f32'}
L2806 object_snapshot() == objects → {'9db43fa0776...hments": []}'} == {'9db43fa0776...hments": []}'}
L477 self._host_task is not None → <Task pending name='Task-2617' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-2617' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2617' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2617' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2617' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2618' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-2618' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2618' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2618' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2618' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2618' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2618' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2618' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2618' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2618' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2618' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L2827 status == 200 and updated["members"] == [] → (200 == 200 and [] == []
L2828 changed(before_revoke, after_revoke) == {("group", project)} → {('group', 'f...62fc7411a7a')} == {('group', 'f...62fc7411a7a')}
L2829 after_revoke["group", project][0] == before_revoke["group", project][0] + 1 → 5 == (4 + 1)
L477 self._host_task is not None → <Task pending name='Task-2617' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2617' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2617' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-2617' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L2839 status == 403 and rejected == {"detail": "公開履歴の閲覧権限がありません。"} → (403 == 403 and {'detail': '公開履歴の閲覧権限がありません。'} == {'detail': '公開履歴の閲覧権限がありません。'}
L2840 len(external) == 1 and snapshot() == external[0] → (1 == 1 and {('audit', 'y...', ...}), ...} == {('audit', 'y...', ...}), ...}
L2842 denied["mutations"] == {} → {} == {}
L2843 observer.native.count(("ROLLBACK", None, None)) == 2 → 2 == 2
L2844 object_snapshot() == objects → {'9db43fa0776...hments": []}'} == {'9db43fa0776...hments": []}'}
L2845 "合成原本旧版" not in str(rejected) → '合成原本旧版' not in "{'detail': ...覧権限がありません。'}"
L2857 archive_receipt == {
        "allowed": {"commit": True, "changed": 2, "mutations": {"INSERT audit": 1, "INSERT audit-trace": 1}},
        "denied": {"commit": False, "changed": 0, "mutations": {}},
        "allowed_status": 200,
        "denied_status": 403,
        "read_renewals": 1,
        "denied_rollbacks": 2,
        "external_group_updates": 1,
        "originals_unchanged": True,
    } → {'allowed': {...us': 403, ...} == {'allowed': {...us': 403, ...}
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f405108f740> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f404cf83bb0> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f404cf83bb0> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f404cf83bb0> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....ages/anyio/_backends/_asyncio.py:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....ages/anyio/_backends/_asyncio.py:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
```
