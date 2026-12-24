# 本文・版・決裁・送信・索引・通知の各中断後に別接続から確定版とキューを照合する。

検査項目 `tests/test_storage.py::test_publication_interruptions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f60cf4f5740> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f60bd179540> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f60cf4f5740> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f60bd5e9630> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
期待した例外 TimeoutError → body
L321 record["published"] == (saved[-1] if step.published else None) → None == None
L322 record["draft"] == (saved[-1] if step.draft else None) → None == None
L323 len(db.rows("outbox")) == step.queued → 0 == 0
L324 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L325 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L328 unreferenced(db, saved) == set(saved[:2]) → {'eb01db0366f...494f1fc8399b'} == {'eb01db0366f...494f1fc8399b'}
L329 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
期待した例外 TimeoutError → rev
L321 record["published"] == (saved[-1] if step.published else None) → None == None
L322 record["draft"] == (saved[-1] if step.draft else None) → None == None
L323 len(db.rows("outbox")) == step.queued → 0 == 0
L324 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L325 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L328 unreferenced(db, saved) == set(saved[:2]) → {'eb01db0366f...123889633774'} == {'eb01db0366f...123889633774'}
L329 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
L321 record["published"] == (saved[-1] if step.published else None) → None == None
L322 record["draft"] == (saved[-1] if step.draft else None) → 'c9cfe62fc7e5...b3e3790cd185d' == 'c9cfe62fc7e5...b3e3790cd185d'
L323 len(db.rows("outbox")) == step.queued → 0 == 0
L324 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L325 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L328 unreferenced(db, saved) == set(saved[:2]) → {'eb01db0366f...123889633774'} == {'eb01db0366f...123889633774'}
L329 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
期待した例外 TimeoutError → outbox
L321 record["published"] == (saved[-1] if step.published else None) → None == None
L322 record["draft"] == (saved[-1] if step.draft else None) → 'c9cfe62fc7e5...b3e3790cd185d' == 'c9cfe62fc7e5...b3e3790cd185d'
L323 len(db.rows("outbox")) == step.queued → 0 == 0
L324 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L325 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L328 unreferenced(db, saved) == set(saved[:2]) → {'eb01db0366f...123889633774'} == {'eb01db0366f...123889633774'}
L329 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
期待した例外 TimeoutError → doc
L321 record["published"] == (saved[-1] if step.published else None) → None == None
L322 record["draft"] == (saved[-1] if step.draft else None) → 'c9cfe62fc7e5...b3e3790cd185d' == 'c9cfe62fc7e5...b3e3790cd185d'
L323 len(db.rows("outbox")) == step.queued → 0 == 0
L324 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L325 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → [] == []
L328 unreferenced(db, saved) == set(saved[:2]) → {'eb01db0366f...123889633774'} == {'eb01db0366f...123889633774'}
L329 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → False == False
L321 record["published"] == (saved[-1] if step.published else None) → 'c9cfe62fc7e5...b3e3790cd185d' == 'c9cfe62fc7e5...b3e3790cd185d'
L322 record["draft"] == (saved[-1] if step.draft else None) → None == None
L323 len(db.rows("outbox")) == step.queued → 1 == 1
L324 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L325 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['c9cfe62fc7e...3e3790cd185d'] == ['c9cfe62fc7e...3e3790cd185d']
L328 unreferenced(db, saved) == set(saved[:2]) → {'eb01db0366f...123889633774'} == {'eb01db0366f...123889633774'}
L329 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
期待した例外 Problem → 承認対象の版が更新されています。
L321 record["published"] == (saved[-1] if step.published else None) → 'c9cfe62fc7e5...b3e3790cd185d' == 'c9cfe62fc7e5...b3e3790cd185d'
L322 record["draft"] == (saved[-1] if step.draft else None) → None == None
L323 len(db.rows("outbox")) == step.queued → 1 == 1
L324 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L325 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['c9cfe62fc7e...3e3790cd185d'] == ['c9cfe62fc7e...3e3790cd185d']
L328 unreferenced(db, saved) == set(saved[:2]) → {'eb01db0366f...123889633774'} == {'eb01db0366f...123889633774'}
L329 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
期待した例外 TimeoutError → index
L321 record["published"] == (saved[-1] if step.published else None) → 'c9cfe62fc7e5...b3e3790cd185d' == 'c9cfe62fc7e5...b3e3790cd185d'
L322 record["draft"] == (saved[-1] if step.draft else None) → None == None
L323 len(db.rows("outbox")) == step.queued → 1 == 1
L324 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L325 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['c9cfe62fc7e...3e3790cd185d'] == ['c9cfe62fc7e...3e3790cd185d']
L328 unreferenced(db, saved) == set(saved[:2]) → {'eb01db0366f...123889633774'} == {'eb01db0366f...123889633774'}
L329 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
期待した例外 TimeoutError → notice
L321 record["published"] == (saved[-1] if step.published else None) → 'c9cfe62fc7e5...b3e3790cd185d' == 'c9cfe62fc7e5...b3e3790cd185d'
L322 record["draft"] == (saved[-1] if step.draft else None) → None == None
L323 len(db.rows("outbox")) == step.queued → 1 == 1
L324 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 0 == 0
L325 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['c9cfe62fc7e...3e3790cd185d'] == ['c9cfe62fc7e...3e3790cd185d']
L328 unreferenced(db, saved) == set(saved[:2]) → {'eb01db0366f...123889633774'} == {'eb01db0366f...123889633774'}
L329 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
L317 op in ("deliver", "duplicate") → 'deliver' in ('deliver', 'duplicate')
L321 record["published"] == (saved[-1] if step.published else None) → 'c9cfe62fc7e5...b3e3790cd185d' == 'c9cfe62fc7e5...b3e3790cd185d'
L322 record["draft"] == (saved[-1] if step.draft else None) → None == None
L323 len(db.rows("outbox")) == step.queued → 0 == 0
L324 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 1 == 1
L325 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['c9cfe62fc7e...3e3790cd185d'] == ['c9cfe62fc7e...3e3790cd185d']
L328 unreferenced(db, saved) == set(saved[:2]) → {'eb01db0366f...123889633774'} == {'eb01db0366f...123889633774'}
L329 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
L317 op in ("deliver", "duplicate") → 'duplicate' in ('deliver', 'duplicate')
L321 record["published"] == (saved[-1] if step.published else None) → 'c9cfe62fc7e5...b3e3790cd185d' == 'c9cfe62fc7e5...b3e3790cd185d'
L322 record["draft"] == (saved[-1] if step.draft else None) → None == None
L323 len(db.rows("outbox")) == step.queued → 0 == 0
L324 len(db.rows("index")) == len(db.rows("notice")) == step.indexed → 1 == 1
L325 [a["revision"] for a in db.rows("audit") if a["kind"] == "公開"] == (
                [saved[-1]] if step.published else []
            ) → ['c9cfe62fc7e...3e3790cd185d'] == ['c9cfe62fc7e...3e3790cd185d']
L328 unreferenced(db, saved) == set(saved[:2]) → {'eb01db0366f...123889633774'} == {'eb01db0366f...123889633774'}
L329 bool(list(Wiki(db, objects, "owner").evidence_sections())) == bool(step.published) → True == True
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f60bd179f40> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f60bd5e9630> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f60bd5e9630> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f60bd5e9630> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....ages/anyio/_backends/_asyncio.py:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....ages/anyio/_backends/_asyncio.py:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
```
