# 本文・版・決裁・送信・索引・通知の各中断後に別接続から確定版とキューを照合する。

検査項目 `tests/test_storage.py::test_publication_interruptions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f29be13f640> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f29be13c840> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f29be13f640> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f29c9823ed0> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
期待した例外 TimeoutError → body
L987 record["published"] == (saved[-1] if step.published else None) → None == None
L988 record["draft"] == (saved[-1] if step.draft else None) → None == None
L989 len(db.rows("outbox")) == step.queued → 0 == 0
L990 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L991 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L994 unreferenced(db, saved) == set(saved[:2]) → {'6284c528620...f729ed0ad089'} == {'6284c528620...f729ed0ad089'}
L995 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
期待した例外 TimeoutError → rev
L987 record["published"] == (saved[-1] if step.published else None) → None == None
L988 record["draft"] == (saved[-1] if step.draft else None) → None == None
L989 len(db.rows("outbox")) == step.queued → 0 == 0
L990 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L991 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L994 unreferenced(db, saved) == set(saved[:2]) → {'6284c528620...03ef58479316'} == {'6284c528620...03ef58479316'}
L995 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
L987 record["published"] == (saved[-1] if step.published else None) → None == None
L988 record["draft"] == (saved[-1] if step.draft else None) → 'c3926fabdb79...46840300a1393' == 'c3926fabdb79...46840300a1393'
L989 len(db.rows("outbox")) == step.queued → 0 == 0
L990 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L991 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L994 unreferenced(db, saved) == set(saved[:2]) → {'6284c528620...03ef58479316'} == {'6284c528620...03ef58479316'}
L995 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
期待した例外 TimeoutError → outbox
L987 record["published"] == (saved[-1] if step.published else None) → None == None
L988 record["draft"] == (saved[-1] if step.draft else None) → 'c3926fabdb79...46840300a1393' == 'c3926fabdb79...46840300a1393'
L989 len(db.rows("outbox")) == step.queued → 0 == 0
L990 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L991 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L994 unreferenced(db, saved) == set(saved[:2]) → {'6284c528620...03ef58479316'} == {'6284c528620...03ef58479316'}
L995 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
期待した例外 TimeoutError → doc
L987 record["published"] == (saved[-1] if step.published else None) → None == None
L988 record["draft"] == (saved[-1] if step.draft else None) → 'c3926fabdb79...46840300a1393' == 'c3926fabdb79...46840300a1393'
L989 len(db.rows("outbox")) == step.queued → 0 == 0
L990 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L991 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L994 unreferenced(db, saved) == set(saved[:2]) → {'6284c528620...03ef58479316'} == {'6284c528620...03ef58479316'}
L995 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
L987 record["published"] == (saved[-1] if step.published else None) → 'c3926fabdb79...46840300a1393' == 'c3926fabdb79...46840300a1393'
L988 record["draft"] == (saved[-1] if step.draft else None) → None == None
L989 len(db.rows("outbox")) == step.queued → 1 == 1
L990 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L991 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['c3926fabdb7...6840300a1393'] == ['c3926fabdb7...6840300a1393']
L994 unreferenced(db, saved) == set(saved[:2]) → {'6284c528620...03ef58479316'} == {'6284c528620...03ef58479316'}
L995 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
期待した例外 Problem → 承認対象の版が更新されています。
L987 record["published"] == (saved[-1] if step.published else None) → 'c3926fabdb79...46840300a1393' == 'c3926fabdb79...46840300a1393'
L988 record["draft"] == (saved[-1] if step.draft else None) → None == None
L989 len(db.rows("outbox")) == step.queued → 1 == 1
L990 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L991 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['c3926fabdb7...6840300a1393'] == ['c3926fabdb7...6840300a1393']
L994 unreferenced(db, saved) == set(saved[:2]) → {'6284c528620...03ef58479316'} == {'6284c528620...03ef58479316'}
L995 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
期待した例外 TimeoutError → index
L987 record["published"] == (saved[-1] if step.published else None) → 'c3926fabdb79...46840300a1393' == 'c3926fabdb79...46840300a1393'
L988 record["draft"] == (saved[-1] if step.draft else None) → None == None
L989 len(db.rows("outbox")) == step.queued → 1 == 1
L990 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L991 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['c3926fabdb7...6840300a1393'] == ['c3926fabdb7...6840300a1393']
L994 unreferenced(db, saved) == set(saved[:2]) → {'6284c528620...03ef58479316'} == {'6284c528620...03ef58479316'}
L995 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
期待した例外 TimeoutError → notice
L987 record["published"] == (saved[-1] if step.published else None) → 'c3926fabdb79...46840300a1393' == 'c3926fabdb79...46840300a1393'
L988 record["draft"] == (saved[-1] if step.draft else None) → None == None
L989 len(db.rows("outbox")) == step.queued → 1 == 1
L990 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L991 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['c3926fabdb7...6840300a1393'] == ['c3926fabdb7...6840300a1393']
L994 unreferenced(db, saved) == set(saved[:2]) → {'6284c528620...03ef58479316'} == {'6284c528620...03ef58479316'}
L995 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
L983 op in ("deliver", "duplicate") → 'deliver' in ('deliver', 'duplicate')
L987 record["published"] == (saved[-1] if step.published else None) → 'c3926fabdb79...46840300a1393' == 'c3926fabdb79...46840300a1393'
L988 record["draft"] == (saved[-1] if step.draft else None) → None == None
L989 len(db.rows("outbox")) == step.queued → 0 == 0
L990 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 1 == 1
L991 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['c3926fabdb7...6840300a1393'] == ['c3926fabdb7...6840300a1393']
L994 unreferenced(db, saved) == set(saved[:2]) → {'6284c528620...03ef58479316'} == {'6284c528620...03ef58479316'}
L995 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
L983 op in ("deliver", "duplicate") → 'duplicate' in ('deliver', 'duplicate')
L987 record["published"] == (saved[-1] if step.published else None) → 'c3926fabdb79...46840300a1393' == 'c3926fabdb79...46840300a1393'
L988 record["draft"] == (saved[-1] if step.draft else None) → None == None
L989 len(db.rows("outbox")) == step.queued → 0 == 0
L990 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 1 == 1
L991 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['c3926fabdb7...6840300a1393'] == ['c3926fabdb7...6840300a1393']
L994 unreferenced(db, saved) == set(saved[:2]) → {'6284c528620...03ef58479316'} == {'6284c528620...03ef58479316'}
L995 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f29be13eb40> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f29c9823ed0> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f29c9823ed0> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f29c9823ed0> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....ages/anyio/_backends/_asyncio.py:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....ages/anyio/_backends/_asyncio.py:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
```
