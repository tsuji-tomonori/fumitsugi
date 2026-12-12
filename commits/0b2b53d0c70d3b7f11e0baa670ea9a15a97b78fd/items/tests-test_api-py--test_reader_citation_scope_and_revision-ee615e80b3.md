# 開いている文書だけを質問でき、引用と添付は別の版へ差し替わらない。

検査項目 `tests/test_api.py::test_reader_citation_scope_and_revision`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 通信記録

合成試験の順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。

操作 1　POST /api/groups　実測 HTTP 201

```sh
curl -i -X POST "$BASE_URL/api/groups" --json '{"kind": "非表示", "leaders": ["非表示"], "name": "非表示"}'
```

```json
{
  "generation": 1,
  "id": "非表示",
  "kind": "非表示",
  "leaders": [
    "非表示"
  ],
  "members": [],
  "name": "非表示",
  "steps": []
}
```

操作 2　POST /api/documents　実測 HTTP 201

```sh
curl -i -X POST "$BASE_URL/api/documents" --json '{"project": "非表示"}'
```

```json
{
  "draft": null,
  "id": "非表示",
  "project": "非表示",
  "published": null,
  "sequence": 1,
  "steps": []
}
```

操作 3　POST /api/documents/{key}/revisions　実測 HTTP 201

```sh
curl -i -X POST "$BASE_URL/api/documents/{key}/revisions" --json '{"attachments": [{"data": "非表示", "name": "非表示"}], "expected": 1, "sections": [{"heading": "非表示", "text": "非表示"}], "title": "非表示"}'
```

```json
{
  "draft": null,
  "id": "非表示",
  "project": "非表示",
  "published": "非表示",
  "sequence": 2,
  "steps": []
}
```

操作 4　POST /api/documents　実測 HTTP 201

```sh
curl -i -X POST "$BASE_URL/api/documents" --json '{"project": "非表示"}'
```

```json
{
  "draft": null,
  "id": "非表示",
  "project": "非表示",
  "published": null,
  "sequence": 1,
  "steps": []
}
```

操作 5　POST /api/documents/{key}/revisions　実測 HTTP 201

```sh
curl -i -X POST "$BASE_URL/api/documents/{key}/revisions" --json '{"attachments": [{"data": "非表示", "name": "非表示"}], "expected": 1, "sections": [{"heading": "非表示", "text": "非表示"}], "title": "非表示"}'
```

```json
{
  "draft": null,
  "id": "非表示",
  "project": "非表示",
  "published": "非表示",
  "sequence": 2,
  "steps": []
}
```

操作 6　POST /api/answers　実測 HTTP 200

```sh
curl -i -X POST "$BASE_URL/api/answers" --json '{"document": "非表示", "query": "非表示"}'
```

```json
{
  "answer": "非表示",
  "citations": [
    {
      "document": "非表示",
      "heading": "非表示",
      "number": 2,
      "revision": "非表示",
      "section": 1,
      "text": "非表示",
      "title": "非表示"
    }
  ],
  "request_id": "非表示",
  "status": "引用"
}
```

操作 7　POST /api/answers　実測 HTTP 200

```sh
curl -i -X POST "$BASE_URL/api/answers" --json '{"document": "非表示", "query": "非表示"}'
```

```json
{
  "answer": "非表示",
  "citations": [],
  "request_id": "非表示",
  "status": "根拠不足"
}
```

操作 8　POST /api/answers　実測 HTTP 422

```sh
curl -i -X POST "$BASE_URL/api/answers" --json '{"document": "非表示", "query": "非表示"}'
```

```json
{
  "detail": [
    {}
  ]
}
```

操作 9　GET /api/documents/{key}　実測 HTTP 200

```sh
curl -i -X GET "$BASE_URL/api/documents/{key}"
```

```json
{
  "attachments": [
    "非表示"
  ],
  "author": "非表示",
  "document": "非表示",
  "id": "非表示",
  "metadata": {},
  "number": 2,
  "sections": [
    {
      "heading": "非表示",
      "text": "非表示"
    }
  ],
  "status": "公開済み",
  "title": "非表示"
}
```

操作 10　GET /api/documents/{key}/attachments/{name}　実測 HTTP 200

```sh
curl -i -X GET "$BASE_URL/api/documents/{key}/attachments/{name}"
```

```json
"添付 11 bytes"
```

操作 11　POST /api/documents/{key}/revisions　実測 HTTP 201

```sh
curl -i -X POST "$BASE_URL/api/documents/{key}/revisions" --json '{"attachments": [{"data": "非表示", "name": "非表示"}], "expected": 2, "sections": [{"heading": "非表示", "text": "非表示"}], "title": "非表示"}'
```

```json
{
  "draft": null,
  "id": "非表示",
  "project": "非表示",
  "published": "非表示",
  "sequence": 3,
  "steps": []
}
```

操作 12　GET /api/documents/{key}/attachments/{name}　実測 HTTP 404

```sh
curl -i -X GET "$BASE_URL/api/documents/{key}/attachments/{name}"
```

```json
{
  "detail": "非表示"
}
```

操作 13　GET /api/documents/{key}　実測 HTTP 404

```sh
curl -i -X GET "$BASE_URL/api/documents/{key}"
```

```json
{
  "detail": "非表示"
}
```

操作 14　GET /api/documents/{key}/attachments/{name}　実測 HTTP 200

```sh
curl -i -X GET "$BASE_URL/api/documents/{key}/attachments/{name}"
```

```json
"添付 11 bytes"
```

操作 15　POST /api/answers　実測 HTTP 200

```sh
curl -i -X POST "$BASE_URL/api/answers" --json '{"document": "非表示", "query": "非表示"}'
```

```json
{
  "answer": "非表示",
  "citations": [
    {
      "document": "非表示",
      "heading": "非表示",
      "number": 3,
      "revision": "非表示",
      "section": 1,
      "text": "非表示",
      "title": "非表示"
    }
  ],
  "request_id": "非表示",
  "status": "引用"
}
```

操作 16　POST /api/answers　実測 HTTP 200

```sh
curl -i -X POST "$BASE_URL/api/answers" --json '{"document": "非表示", "query": "非表示"}'
```

```json
{
  "answer": "非表示",
  "citations": [],
  "request_id": "非表示",
  "status": "根拠不足"
}
```

操作 17　GET /api/documents/{key}/attachments/{name}　実測 HTTP 404

```sh
curl -i -X GET "$BASE_URL/api/documents/{key}/attachments/{name}"
```

```json
{
  "detail": "非表示"
}
```

#### 実行した検査式・期待値と観測結果

```text
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x774b93502940> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x774b957b5440> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x774b93502940> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/groups → HTTP 201
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents → HTTP 201
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents/{key}/revisions → HTTP 201
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents → HTTP 201
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents/{key}/revisions → HTTP 201
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/answers → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L92 answer["answer"] == "旅費精算は帰着後3営業日以内。" → '\u65c5\u8cbb...5\u5185\u3002' == '\u65c5\u8cbb...5\u5185\u3002'
L93 [(hit["document"], hit["revision"], hit["section"]) for hit in answer["citations"]] == [
        (guide["id"], guide["published"], 1)
    ] → [('37c514a516...4c86cf96', 1)] == [('37c514a516...4c86cf96', 1)]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/answers → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L96 client.post("/api/answers", json=policy | {"document": "9" * 32}).json()["status"] == "根拠不足" → '\u6839\u62e0\u4e0d\u8db3' == '\u6839\u62e0\u4e0d\u8db3'
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/answers → HTTP 422
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L97 client.post("/api/answers", json=policy | {"document": "invalid"}).status_code == 422 → 422 == 422
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
GET /api/documents/{key} → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L98 client.get(guide_path, params={"revision": guide["published"]}).json()["attachment_details"] == [
        {
            "name": "旅費精算書.xlsx",
            "media_type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            "size": 11,
        }
    ] → [{'name': '旅費..., 'size': 11}] == [{'name': '旅費..., 'size': 11}]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
GET /api/documents/{key}/attachments/{name} → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L105 client.get(file_path, params={"revision": guide["published"]}).content == b"version one" → b'version one' == b'version one'
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents/{key}/revisions → HTTP 201
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L107 revised["published"] != guide["published"] and guide["id"] != distractor["id"] → ('b24bded2a87348c7b2f34fc7f70da7c1' != 'a15d3a2dd83e45b7997fd8aa4c86cf96' and '37c514a5164c4eeca36315c0a3d8bcc9' != 'ce0a2171435f439ba6b8799ba74dc75a')
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
GET /api/documents/{key}/attachments/{name} → HTTP 404
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L108 client.get(file_path, params={"revision": guide["published"]}).status_code == 404 → 404 == 404
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
GET /api/documents/{key} → HTTP 404
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L109 client.get(guide_path, params={"revision": guide["published"]}).status_code == 404 → 404 == 404
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
GET /api/documents/{key}/attachments/{name} → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L110 client.get(file_path, params={"revision": revised["published"]}).content == b"new edition" → b'new edition' == b'new edition'
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/answers → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L111 client.post("/api/answers", json=policy).json()["answer"] == "旅費精算は帰着後5営業日以内。" → '\u65c5\u8cbb...5\u5185\u3002' == '\u65c5\u8cbb...5\u5185\u3002'
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/answers → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L113 client.post("/api/answers", json=policy).json()["status"] == "根拠不足" → '\u6839\u62e0\u4e0d\u8db3' == '\u6839\u62e0\u4e0d\u8db3'
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
GET /api/documents/{key}/attachments/{name} → HTTP 404
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L114 client.get(file_path, params={"revision": revised["published"]}).status_code == 404 → 404 == 404
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x774b957b7840> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x774b9316ba70> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....y:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....y:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
```
