# 本文・版・決裁・送信・索引・通知の各中断後に別接続から確定版とキューを照合する。

検査項目 `tests/test_storage.py::test_publication_interruptions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f3fc098cf40> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f3fc098da40> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f3fc098cf40> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f3fc0d67250> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
期待した例外 TimeoutError → body
L358 record["published"] == (saved[-1] if step.published else None) → None == None
L359 record["draft"] == (saved[-1] if step.draft else None) → None == None
L360 len(db.rows("outbox")) == step.queued → 0 == 0
L361 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L362 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L365 unreferenced(db, saved) == set(saved[:2]) → {'c46ff740aec...b710037b2556'} == {'c46ff740aec...b710037b2556'}
L366 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
期待した例外 TimeoutError → rev
L358 record["published"] == (saved[-1] if step.published else None) → None == None
L359 record["draft"] == (saved[-1] if step.draft else None) → None == None
L360 len(db.rows("outbox")) == step.queued → 0 == 0
L361 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L362 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L365 unreferenced(db, saved) == set(saved[:2]) → {'6cf65376cc8...b710037b2556'} == {'6cf65376cc8...b710037b2556'}
L366 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
L358 record["published"] == (saved[-1] if step.published else None) → None == None
L359 record["draft"] == (saved[-1] if step.draft else None) → 'd6b47eed8837...fbb72cb5ef753' == 'd6b47eed8837...fbb72cb5ef753'
L360 len(db.rows("outbox")) == step.queued → 0 == 0
L361 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L362 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L365 unreferenced(db, saved) == set(saved[:2]) → {'6cf65376cc8...b710037b2556'} == {'6cf65376cc8...b710037b2556'}
L366 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
期待した例外 TimeoutError → outbox
L358 record["published"] == (saved[-1] if step.published else None) → None == None
L359 record["draft"] == (saved[-1] if step.draft else None) → 'd6b47eed8837...fbb72cb5ef753' == 'd6b47eed8837...fbb72cb5ef753'
L360 len(db.rows("outbox")) == step.queued → 0 == 0
L361 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L362 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L365 unreferenced(db, saved) == set(saved[:2]) → {'6cf65376cc8...b710037b2556'} == {'6cf65376cc8...b710037b2556'}
L366 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
期待した例外 TimeoutError → doc
L358 record["published"] == (saved[-1] if step.published else None) → None == None
L359 record["draft"] == (saved[-1] if step.draft else None) → 'd6b47eed8837...fbb72cb5ef753' == 'd6b47eed8837...fbb72cb5ef753'
L360 len(db.rows("outbox")) == step.queued → 0 == 0
L361 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L362 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L365 unreferenced(db, saved) == set(saved[:2]) → {'6cf65376cc8...b710037b2556'} == {'6cf65376cc8...b710037b2556'}
L366 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
L358 record["published"] == (saved[-1] if step.published else None) → 'd6b47eed8837...fbb72cb5ef753' == 'd6b47eed8837...fbb72cb5ef753'
L359 record["draft"] == (saved[-1] if step.draft else None) → None == None
L360 len(db.rows("outbox")) == step.queued → 1 == 1
L361 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L362 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['d6b47eed883...bb72cb5ef753'] == ['d6b47eed883...bb72cb5ef753']
L365 unreferenced(db, saved) == set(saved[:2]) → {'6cf65376cc8...b710037b2556'} == {'6cf65376cc8...b710037b2556'}
L366 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
期待した例外 Problem → 承認対象の版が更新されています。
L358 record["published"] == (saved[-1] if step.published else None) → 'd6b47eed8837...fbb72cb5ef753' == 'd6b47eed8837...fbb72cb5ef753'
L359 record["draft"] == (saved[-1] if step.draft else None) → None == None
L360 len(db.rows("outbox")) == step.queued → 1 == 1
L361 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L362 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['d6b47eed883...bb72cb5ef753'] == ['d6b47eed883...bb72cb5ef753']
L365 unreferenced(db, saved) == set(saved[:2]) → {'6cf65376cc8...b710037b2556'} == {'6cf65376cc8...b710037b2556'}
L366 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
期待した例外 TimeoutError → index
L358 record["published"] == (saved[-1] if step.published else None) → 'd6b47eed8837...fbb72cb5ef753' == 'd6b47eed8837...fbb72cb5ef753'
L359 record["draft"] == (saved[-1] if step.draft else None) → None == None
L360 len(db.rows("outbox")) == step.queued → 1 == 1
L361 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L362 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['d6b47eed883...bb72cb5ef753'] == ['d6b47eed883...bb72cb5ef753']
L365 unreferenced(db, saved) == set(saved[:2]) → {'6cf65376cc8...b710037b2556'} == {'6cf65376cc8...b710037b2556'}
L366 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
期待した例外 TimeoutError → notice
L358 record["published"] == (saved[-1] if step.published else None) → 'd6b47eed8837...fbb72cb5ef753' == 'd6b47eed8837...fbb72cb5ef753'
L359 record["draft"] == (saved[-1] if step.draft else None) → None == None
L360 len(db.rows("outbox")) == step.queued → 1 == 1
L361 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L362 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['d6b47eed883...bb72cb5ef753'] == ['d6b47eed883...bb72cb5ef753']
L365 unreferenced(db, saved) == set(saved[:2]) → {'6cf65376cc8...b710037b2556'} == {'6cf65376cc8...b710037b2556'}
L366 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
L354 op in ("deliver", "duplicate") → 'deliver' in ('deliver', 'duplicate')
L358 record["published"] == (saved[-1] if step.published else None) → 'd6b47eed8837...fbb72cb5ef753' == 'd6b47eed8837...fbb72cb5ef753'
L359 record["draft"] == (saved[-1] if step.draft else None) → None == None
L360 len(db.rows("outbox")) == step.queued → 0 == 0
L361 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 1 == 1
L362 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['d6b47eed883...bb72cb5ef753'] == ['d6b47eed883...bb72cb5ef753']
L365 unreferenced(db, saved) == set(saved[:2]) → {'6cf65376cc8...b710037b2556'} == {'6cf65376cc8...b710037b2556'}
L366 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
L354 op in ("deliver", "duplicate") → 'duplicate' in ('deliver', 'duplicate')
L358 record["published"] == (saved[-1] if step.published else None) → 'd6b47eed8837...fbb72cb5ef753' == 'd6b47eed8837...fbb72cb5ef753'
L359 record["draft"] == (saved[-1] if step.draft else None) → None == None
L360 len(db.rows("outbox")) == step.queued → 0 == 0
L361 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 1 == 1
L362 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['d6b47eed883...bb72cb5ef753'] == ['d6b47eed883...bb72cb5ef753']
L365 unreferenced(db, saved) == set(saved[:2]) → {'6cf65376cc8...b710037b2556'} == {'6cf65376cc8...b710037b2556'}
L366 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f3fc098e140> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f3fc0d67250> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f3fc0d67250> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f3fc0d67250> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....ages/anyio/_backends/_asyncio.py:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....ages/anyio/_backends/_asyncio.py:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
```
