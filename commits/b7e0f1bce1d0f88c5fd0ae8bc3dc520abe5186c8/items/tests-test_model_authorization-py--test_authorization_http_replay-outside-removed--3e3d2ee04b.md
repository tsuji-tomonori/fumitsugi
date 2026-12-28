# 同じ形式ケースをHTTPで再生し、拒否後の版・節・添付・索引・通知と外部処理回数が変わらないことを確認する。

検査項目 `tests/test_model_authorization.py::test_authorization_http_replay[outside-removed]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 通信記録

合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。

クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う。

操作 1　POST /api/groups　実測 HTTP 201

目的：公開先の責任者・読者・承認者と初期世代を確認する

```sh
curl -i -X POST "$BASE_URL/api/groups" --json '{"kind": "非表示", "leaders": ["非表示"], "members": ["非表示", "非表示"], "name": "非表示"}'
```

```json
{
  "generation": 1,
  "id": "非表示",
  "kind": "非表示",
  "leaders": [
    "非表示"
  ],
  "members": [
    "非表示",
    "非表示"
  ],
  "name": "非表示",
  "steps": []
}
```

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 201`）：期待 201 ／ 実測 201

- 検査式 `assert roster == (["owner"], ["reader", "approver"], 1)`：期待 true ／ 実測 true

操作 2　POST /api/groups　実測 HTTP 201

目的：公開先とは別に作成した編集組織の責任者と公開先を確認する

```sh
curl -i -X POST "$BASE_URL/api/groups" --json '{"kind": "非表示", "leaders": ["非表示", "非表示"], "name": "非表示"}'
```

```json
{
  "generation": 1,
  "id": "非表示",
  "kind": "非表示",
  "leaders": [
    "非表示",
    "非表示"
  ],
  "members": [],
  "name": "非表示",
  "steps": []
}
```

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 201`）：期待 201 ／ 実測 201

- 検査式 `assert scope == (["owner", "approver"], [audience["id"]], True)`：期待 true ／ 実測 true

操作 3　POST /api/documents　実測 HTTP 201

目的：編集組織・公開と閲覧の両承認経路を確認し、初期状態は未公開・版なし

```sh
curl -i -X POST "$BASE_URL/api/documents" --json '{"project": "非表示", "steps": ["非表示"]}'
```

```json
{
  "draft": null,
  "id": "非表示",
  "project": "非表示",
  "published": null,
  "sequence": 1,
  "steps": [
    "非表示"
  ]
}
```

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 201`）：期待 201 ／ 実測 201

- 検査式 `assert policy == (team["id"], ["project_leader"], ["project_leader"], 1, None, None)`：期待 true ／ 実測 true

操作 4　POST /api/documents/{key}/revisions　実測 HTTP 201

目的：申請で対象文書の世代が 1 つ進み、公開版なしで下書きができる

```sh
curl -i -X POST "$BASE_URL/api/documents/{key}/revisions" --json '{"attachments": [{"data": "非表示", "name": "非表示"}], "expected": 1, "sections": [{"heading": "非表示", "text": "非表示"}], "title": "非表示"}'
```

```json
{
  "draft": "非表示",
  "id": "非表示",
  "project": "非表示",
  "published": null,
  "sequence": 2,
  "steps": [
    "非表示"
  ]
}
```

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 201`）：期待 201 ／ 実測 201

- 検査式 `assert submitted == (doc["id"], doc["sequence"] + 1, True, None)`：期待 true ／ 実測 true

操作 5　POST /api/documents/{key}/votes　実測 HTTP 200

目的：申請した版だけが公開され、下書きがなくなり更新番号が一つ進む

```sh
curl -i -X POST "$BASE_URL/api/documents/{key}/votes" --json '{"accept": true, "expected": 2, "revision": "非表示"}'
```

```json
{
  "draft": null,
  "id": "非表示",
  "project": "非表示",
  "published": "非表示",
  "sequence": 3,
  "steps": [
    "非表示"
  ]
}
```

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 200`）：期待 200 ／ 実測 200

- 検査式 `assert state == (doc["id"], vote["expected"] + 1, vote["revision"], None)`：期待 true ／ 実測 true

操作 6　POST /api/documents/{key}/access-requests　実測 HTTP 201

目的：同じ文書の閲覧申請は未投票、承認待ち、初期世代になる

```sh
curl -i -X POST "$BASE_URL/api/documents/{key}/access-requests"
```

```json
{
  "author": "非表示",
  "document": "非表示",
  "generation": 1,
  "id": "非表示",
  "status": "承認待ち",
  "steps": [
    "非表示"
  ],
  "votes": []
}
```

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 201`）：期待 201 ／ 実測 201

- 検査式 `assert request_state == (doc["id"], "reader", "承認待ち", 1, [])`：期待 true ／ 実測 true

- 状態と世代：期待 承認待ち（世代 1） ／ 実測 承認待ち（世代 1）

操作 7　POST /api/access-requests/{key}/votes　実測 HTTP 200

目的：対象申請の承認担当と世代の増分を照合する

```sh
curl -i -X POST "$BASE_URL/api/access-requests/{key}/votes" --json '{"accept": true, "expected": 1}'
```

```json
{
  "author": "非表示",
  "document": "非表示",
  "generation": 2,
  "id": "非表示",
  "status": "承認済み",
  "steps": [
    "非表示"
  ],
  "votes": [
    "非表示"
  ]
}
```

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 200`）：期待 200 ／ 実測 200

- 検査式 `assert granted == (key, "承認済み", decision["expected"] + 1, ["approver"])`：期待 true ／ 実測 true

- 状態と世代：期待 承認済み（世代 2） ／ 実測 承認済み（世代 2）

操作 8　PUT /api/groups/{key}　実測 HTTP 200

目的：公開先の構成員を変更し同じ組織の世代が一つ進む

```sh
curl -i -X PUT "$BASE_URL/api/groups/{key}" --json '{"expected": 1, "kind": "非表示", "leaders": ["非表示"], "members": ["非表示"], "name": "非表示"}'
```

```json
{
  "generation": 2,
  "id": "非表示",
  "kind": "非表示",
  "leaders": [
    "非表示"
  ],
  "members": [
    "非表示"
  ],
  "name": "非表示",
  "steps": []
}
```

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 200`）：期待 200 ／ 実測 200

- 検査式 `assert group == (audience["id"], ["approver"], audience["generation"] + 1)`：期待 true ／ 実測 true

操作 9　GET /api/documents/{key}　実測 HTTP 404

目的：ACCESS-003 outside / removed：文書のモデル期待値を照合

```sh
curl -i -X GET "$BASE_URL/api/documents/{key}"
```

応答本文：非掲載（未認証・権限外・対象を開示しない応答）

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 404`）：期待 404 ／ 実測 404

- 検査式 `assert observations[op] == allowed`（`observations["read"] == False`）：期待 true ／ 実測 true

- 検査式 `assert after == before`：操作前後の状態が一致

操作 10　GET /api/documents/{key}　実測 HTTP 404

目的：KNOW-003 outside / removed：節のモデル期待値を照合

```sh
curl -i -X GET "$BASE_URL/api/documents/{key}"
```

応答本文：非掲載（未認証・権限外・対象を開示しない応答）

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 404`）：期待 404 ／ 実測 404

- 検査式 `assert observations[op] == allowed`（`observations["sections"] == False`）：期待 true ／ 実測 true

- 検査式 `assert after == before`：操作前後の状態が一致

操作 11　GET /api/documents/{key}/attachments/{name}　実測 HTTP 404

目的：ACCESS-009 outside / removed：添付のモデル期待値を照合

```sh
curl -i -X GET "$BASE_URL/api/documents/{key}/attachments/{name}"
```

応答本文：非掲載（未認証・権限外・対象を開示しない応答）

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 404`）：期待 404 ／ 実測 404

- 検査式 `assert observations[op] == allowed`（`observations["attachment"] == False`）：期待 true ／ 実測 true

- 検査式 `assert after == before`：操作前後の状態が一致

操作 12　GET /api/documents/{key}　実測 HTTP 403

目的：PUB-003 outside / removed：編集対象のモデル期待値を照合

```sh
curl -i -X GET "$BASE_URL/api/documents/{key}"
```

応答本文：非掲載（未認証・権限外・対象を開示しない応答）

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 403`）：期待 403 ／ 実測 403

- 検査式 `assert observations[op] == allowed`（`observations["workspace"] == False`）：期待 true ／ 実測 true

- 検査式 `assert after == before`：操作前後の状態が一致

操作 13　POST /api/search　実測 HTTP 200

目的：KNOW-006 outside / removed：検索結果のモデル期待値を照合

```sh
curl -i -X POST "$BASE_URL/api/search" --json '{"query": "非表示"}'
```

```json
[]
```

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 200`）：期待 200 ／ 実測 200

- 検査式 `assert observations[op] == allowed`（`observations["search"] == False`）：期待 true ／ 実測 true

- 検査式 `assert after == before`：操作前後の状態が一致

操作 14　POST /api/answers　実測 HTTP 200

目的：KNOW-004 outside / removed：引用のモデル期待値を照合

```sh
curl -i -X POST "$BASE_URL/api/answers" --json '{"query": "非表示"}'
```

```json
{
  "answer": "非表示",
  "citations": [],
  "request_id": "非表示",
  "status": "根拠不足"
}
```

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 200`）：期待 200 ／ 実測 200

- 検査式 `assert observations[op] == allowed`（`observations["citation"] == False`）：期待 true ／ 実測 true

- 検査式 `assert after == before`：操作前後の状態が一致

操作 15　POST /api/access-requests/{key}/votes　実測 HTTP 403

目的：ACCESS-014 outside / removed：閲覧判断のモデル期待値を照合

```sh
curl -i -X POST "$BASE_URL/api/access-requests/{key}/votes" --json '{"accept": true, "expected": 2}'
```

応答本文：非掲載（未認証・権限外・対象を開示しない応答）

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 403`）：期待 403 ／ 実測 403

- 検査式 `assert observations[op] == allowed`（`observations["access_vote"] == False`）：期待 true ／ 実測 true

- 検査式 `assert after == before`：操作前後の状態が一致

操作 16　POST /api/documents/{key}/votes　実測 HTTP 403

目的：PUB-006 outside / removed：公開判断のモデル期待値を照合

```sh
curl -i -X POST "$BASE_URL/api/documents/{key}/votes" --json '{"accept": true, "expected": 2, "revision": "非表示"}'
```

応答本文：非掲載（未認証・権限外・対象を開示しない応答）

- 検査式 `assert observed_status == operation.route[2]`（`response.status_code == 403`）：期待 403 ／ 実測 403

- 検査式 `assert observations[op] == allowed`（`observations["publish_vote"] == False`）：期待 true ／ 実測 true

- 検査式 `assert after == before`：操作前後の状態が一致

#### 実行した検査式・期待値と観測結果

```text
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f26274d0540> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f26274d0640> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f26274d0540> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/groups → HTTP 201
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L143 record["route"] == list(operation.route) → ['POST', '/api/groups', 201] == ['POST', '/api/groups', 201]
L193 observed_status == operation.route[2] → true [HTTP 1]
L95 roster == (["owner"], ["reader", "approver"], 1) → true [HTTP 1]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/groups → HTTP 201
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L143 record["route"] == list(operation.route) → ['POST', '/api/groups', 201] == ['POST', '/api/groups', 201]
L193 observed_status == operation.route[2] → true [HTTP 2]
L105 scope == (["owner", "approver"], [audience["id"]], True) → true [HTTP 2]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents → HTTP 201
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L143 record["route"] == list(operation.route) → ['POST', '/ap...cuments', 201] == ['POST', '/ap...cuments', 201]
L193 observed_status == operation.route[2] → true [HTTP 3]
L110 policy == (team["id"], ["project_leader"], ["project_leader"], 1, None, None) → true [HTTP 3]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents/{key}/revisions → HTTP 201
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L143 record["route"] == list(operation.route) → ['POST', '/ap...visions', 201] == ['POST', '/ap...visions', 201]
L193 observed_status == operation.route[2] → true [HTTP 4]
L121 submitted == (doc["id"], doc["sequence"] + 1, True, None) → true [HTTP 4]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents/{key}/votes → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L143 record["route"] == list(operation.route) → ['POST', '/ap...}/votes', 200] == ['POST', '/ap...}/votes', 200]
L193 observed_status == operation.route[2] → true [HTTP 5]
L139 state == (doc["id"], vote["expected"] + 1, vote["revision"], None) → true [HTTP 5]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents/{key}/access-requests → HTTP 201
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L143 record["route"] == list(operation.route) → ['POST', '/ap...equests', 201] == ['POST', '/ap...equests', 201]
L193 observed_status == operation.route[2] → true [HTTP 6]
L144 request_state == (doc["id"], "reader", "承認待ち", 1, []) → true [HTTP 6]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/access-requests/{key}/votes → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L143 record["route"] == list(operation.route) → ['POST', '/ap...}/votes', 200] == ['POST', '/ap...}/votes', 200]
L193 observed_status == operation.route[2] → true [HTTP 7]
L152 granted == (key, "承認済み", decision["expected"] + 1, ["approver"]) → true [HTTP 7]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
PUT /api/groups/{key} → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L143 record["route"] == list(operation.route) → ['PUT', '/api...s/{key}', 200] == ['PUT', '/api...s/{key}', 200]
L193 observed_status == operation.route[2] → true [HTTP 8]
L167 group == (audience["id"], ["approver"], audience["generation"] + 1) → true [HTTP 8]
L211 set(checks) == set(CONDITIONS) → {'access_vote...'search', ...} == {'access_vote...'search', ...}
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
GET /api/documents/{key} → HTTP 404
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L228 next(remaining) == key → 'outside:removed:read' == 'outside:removed:read'
L143 record["route"] == list(operation.route) → ['GET', '/api...s/{key}', 404] == ['GET', '/api...s/{key}', 404]
L239 observed_status == operation.route[2] → true [HTTP 9]
L240 observations[op] == allowed → true [HTTP 9]
L242 after == before → true [HTTP 9]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
GET /api/documents/{key} → HTTP 404
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L228 next(remaining) == key → 'outside:removed:sections' == 'outside:removed:sections'
L143 record["route"] == list(operation.route) → ['GET', '/api...s/{key}', 404] == ['GET', '/api...s/{key}', 404]
L239 observed_status == operation.route[2] → true [HTTP 10]
L240 observations[op] == allowed → true [HTTP 10]
L242 after == before → true [HTTP 10]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
GET /api/documents/{key}/attachments/{name} → HTTP 404
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L228 next(remaining) == key → 'outside:removed:attachment' == 'outside:removed:attachment'
L143 record["route"] == list(operation.route) → ['GET', '/api.../{name}', 404] == ['GET', '/api.../{name}', 404]
L239 observed_status == operation.route[2] → true [HTTP 11]
L240 observations[op] == allowed → true [HTTP 11]
L242 after == before → true [HTTP 11]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
GET /api/documents/{key} → HTTP 403
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L228 next(remaining) == key → 'outside:removed:workspace' == 'outside:removed:workspace'
L143 record["route"] == list(operation.route) → ['GET', '/api...s/{key}', 403] == ['GET', '/api...s/{key}', 403]
L239 observed_status == operation.route[2] → true [HTTP 12]
L240 observations[op] == allowed → true [HTTP 12]
L242 after == before → true [HTTP 12]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/search → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L228 next(remaining) == key → 'outside:removed:search' == 'outside:removed:search'
L143 record["route"] == list(operation.route) → ['POST', '/api/search', 200] == ['POST', '/api/search', 200]
L239 observed_status == operation.route[2] → true [HTTP 13]
L240 observations[op] == allowed → true [HTTP 13]
L242 after == before → true [HTTP 13]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/answers → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L228 next(remaining) == key → 'outside:removed:citation' == 'outside:removed:citation'
L143 record["route"] == list(operation.route) → ['POST', '/api/answers', 200] == ['POST', '/api/answers', 200]
L239 observed_status == operation.route[2] → true [HTTP 14]
L240 observations[op] == allowed → true [HTTP 14]
L242 after == before → true [HTTP 14]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/access-requests/{key}/votes → HTTP 403
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L228 next(remaining) == key → 'outside:removed:access_vote' == 'outside:removed:access_vote'
L143 record["route"] == list(operation.route) → ['POST', '/ap...}/votes', 403] == ['POST', '/ap...}/votes', 403]
L239 observed_status == operation.route[2] → true [HTTP 15]
L240 observations[op] == allowed → true [HTTP 15]
L242 after == before → true [HTTP 15]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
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
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents/{key}/votes → HTTP 403
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L228 next(remaining) == key → 'outside:removed:publish_vote' == 'outside:removed:publish_vote'
L143 record["route"] == list(operation.route) → ['POST', '/ap...}/votes', 403] == ['POST', '/ap...}/votes', 403]
L239 observed_status == operation.route[2] → true [HTTP 16]
L240 observations[op] == allowed → true [HTTP 16]
L242 after == before → true [HTTP 16]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L233 op == "unknown" and not traces → ('unknown' == 'unknown'
L240 observations[op] == allowed → False == False
L242 after == before → ([('access', ...Jj"}]}')], []) == ([('access', ...Jj"}]}')], [])
L243 next(remaining, None) is None → None is None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f26273e4b40> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f26274d8f50> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....y:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....y:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
```
