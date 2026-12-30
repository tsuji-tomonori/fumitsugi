# JSON応答と添付のバイナリ契約を登録し、誤った成功応答と未登録の操作を拒否する。

検査項目 `tests/architecture/test_api.py::test_response_schema_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L39 spec["servers"] == [{"url": "/"}] → [{'url': '/'}] == [{'url': '/'}]
L40 spec["security"] == [{"accessToken": [], "browserSession": []}] → [{'accessToke...Session': []}] == [{'accessToke...Session': []}]
L41 spec["components"]["securitySchemes"]["browserSession"]["name"] == COOKIE → '__Host-fumitsugi-session' == '__Host-fumitsugi-session'
L54 spec["components"]["schemas"][name]["required"] → ['subject', 'auditor', 'admin']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'name', 'display_name', 'generation']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'name', 'display_name', 'generation']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'label', 'visibility', 'generation']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'label', 'visibility', 'generation']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'steps', 'access_steps', 'generation']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'steps', 'access_steps', 'generation']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'document', 'author', 'steps', 'votes', 'generation', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'document', 'author', 'steps', 'votes', 'generation', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'document', 'author', 'steps', 'votes', 'generation', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'document', 'author', 'steps', 'votes', 'generation', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'project', 'owner', 'published', 'draft', 'sequence', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'document', 'author', 'steps', 'votes', 'generation', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'kind', 'name', 'is_member', 'can_list_members']
L54 spec["components"]["schemas"][name]["required"] → ['receipt', 'generation', 'groups', 'documents', 'references']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'actor', 'time', 'impact', 'command']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'name', 'display_name']
L54 spec["components"]["schemas"][name]["required"] → ['subject', 'name', 'display_name', 'source', 'group', 'membership', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'kind', 'name', 'generation', 'leaders', 'members']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'kind', 'name', 'generation', 'leaders', 'members']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'project', 'owner', 'published', 'draft', 'sequence', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'project', 'owner', 'published', 'draft', 'sequence', ...]
L54 spec["components"]["schemas"][name]["required"] → ['document', 'applicant', 'sequence', 'saved', 'candidate', 'pending_publication', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'title', 'revision', 'metadata', 'requires_request', 'can_view_metrics', ...]
L54 spec["components"]["schemas"][name]["required"] → ['number', 'total', 'rows', 'spaces', 'work', 'metrics', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'title', 'revision', 'metadata', 'requires_request', 'can_view_metrics', ...]
L54 spec["components"]["schemas"][name]["required"] → ['favorite']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'document', 'title', 'author', 'created', 'number', ...]
L48 response["application/octet-stream"]["schema"]["format"] == "binary" → 'binary' == 'binary'
L54 spec["components"]["schemas"][name]["required"] → ['action', 'generation']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'project', 'owner', 'published', 'draft', 'sequence', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'project', 'owner', 'published', 'draft', 'sequence', ...]
L54 spec["components"]["schemas"][name]["required"] → ['views', 'readers', 'citations']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'time', 'actor', 'kind', 'document', 'revision']
L54 spec["components"]["schemas"][name]["required"] → ['time', 'kind', 'trace']
L54 spec["components"]["schemas"][name]["required"] → ['time', 'kind', 'trace']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'reporter', 'time', 'trace', 'status']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'reporter', 'time', 'trace', 'status']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'reporter', 'time', 'trace', 'status', 'generation', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'reporter', 'time', 'trace', 'status', 'generation', ...]
L54 spec["components"]["schemas"][name]["required"] → ['document', 'revision', 'number', 'title', 'section', 'heading', ...]
L54 spec["components"]["schemas"][name]["required"] → ['request_id', 'inquiry_proof', 'answer', 'citations', 'status']
L54 spec["components"]["schemas"][name]["required"] → ['views', 'readers', 'citations', 'document', 'title', 'audience', ...]
L54 spec["components"]["schemas"][name]["required"] → ['rows', 'total', 'page', 'pages', 'as_of', 'snapshot']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'time', 'actor', 'kind', 'document', 'revision', ...]
L54 spec["components"]["schemas"][name]["required"] → ['draft']
L54 spec["components"]["schemas"][name]["required"] → ['title', 'text', 'reason', 'expected', 'generation']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'title', 'number', 'time', 'current', 'reason']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'document', 'title', 'author', 'created', 'number', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'project', 'owner', 'published', 'draft', 'sequence', ...]
L54 spec["components"]["schemas"][name]["required"] → ['items', 'unread', 'pending']
L54 spec["components"]["schemas"][name]["required"] → ['items', 'unread', 'pending']
L54 spec["components"]["schemas"][name]["required"] → ['target', 'kind', 'count', 'title', 'receipt', 'sent']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'title', 'revision', 'metadata', 'requires_request', 'can_view_metrics', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'project', 'title', 'checks', 'author', 'approved_by']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'project', 'title', 'checks', 'author', 'approved_by']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'project', 'title', 'checks', 'author', 'approved_by']
L54 spec["components"]["schemas"][name]["required"] → ['id', 'rule', 'reviewer', 'time', 'trace', 'project', ...]
L54 spec["components"]["schemas"][name]["required"] → ['id', 'rule', 'reviewer', 'time', 'trace', 'project', ...]
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d8aaf4550> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d8aaf4550> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d8aaf4550> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d8aaf4550> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d8aaf4550> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d8aaf4550> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d8aaf4550> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d8aaf4550> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d8aaf4550> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/
L477 self._host_task is not None → <Task cancelling name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<local...y:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task cancelling name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<local...y:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
期待した例外 ResponseValidationError → 1 validation error:
L69 Output.model_validate({"extra": "保持"}).model_dump() == {"extra": "保持"} → {'extra': '保持'} == {'extra': '保持'}
L70 ErrorDetail.model_validate({"detail": "状態が変化しました。"}).model_dump() == {
        "detail": "状態が変化しました。"
    } → {'detail': '状態が変化しました。'} == {'detail': '状態が変化しました。'}
期待した例外 ValidationError → 1 validation error for ErrorDetail
期待した例外 ValidationError → 1 validation error for ErrorDetail
L86 NativeCitation.model_validate(native).model_dump()["source_sheet_name"] == "明細" → '\u660e\u7d30' == '\u660e\u7d30'
期待した例外 ValidationError → 1 validation error for NativeCitation
期待した例外 ValidationError → 1 validation error for NativeCitation
期待した例外 ValidationError → 1 validation error for NativeCitation
L107 Answer.model_validate(answer).model_dump()["citations"][0]["native"]["sheet"] == "s" → 's' == 's'
期待した例外 ValidationError → 1 validation error for Answer
L119 ReviewRecord.model_validate(record).verdict == "根拠不足" → '\u6839\u62e0\u4e0d\u8db3' == '\u6839\u62e0\u4e0d\u8db3'
期待した例外 ValidationError → 1 validation error for ReviewRecord
L127 Identity.model_validate(identity).model_dump(exclude_none=True) == identity → {'subject': '...admin': False} == {'subject': '...admin': False}
L129 Identity.model_validate(enabled).model_dump(exclude_none=True) == enabled → {'subject': '...': False, ...} == {'subject': '...g': True, ...}
期待した例外 ValidationError → 1 validation error for Identity
L133 CatalogPage.model_validate(listing).model_dump() == listing → {'number': 1,...ces': [], ...} == {'number': 1,...ces': [], ...}
L134 CatalogPage.model_validate(listing | {"pending_total": 0}).model_dump() == listing | {
        "pending_total": 0
    } → {'number': 1,...ces': [], ...} == {'number': 1,...ces': [], ...}
期待した例外 ValidationError → 1 validation error for CatalogPage
L140 ChangeImpact.model_validate(change).model_dump() == change → {'receipt': '...nts': [], ...} == {'receipt': '...nts': [], ...}
L152 ChangeImpact.model_validate(extended).model_dump() == extended → {'receipt': '...nts': [], ...} == {'receipt': '...nts': [], ...}
L154 OwnProfileContact.model_validate(profile).model_dump() == profile → {'id': 'reade...eneration': 1} == {'id': 'reade...eneration': 1}
L155 (
        OwnProfileContact.model_validate(profile | {"contact_status": None, "verified_contact": None}).model_dump()
        == profile
    ) → {'id': 'reade...eneration': 1} == {'id': 'reade...eneration': 1}
L159 OwnProfileContact.model_validate(profile | {"contact_status": "未確認"}).model_dump() == profile | {
        "contact_status": "未確認"
    } → {'id': 'reade...tion': 1, ...} == {'id': 'reade...tion': 1, ...}
L163 OwnProfileContact.model_validate(confirmed).model_dump() == confirmed → {'id': 'reade...tion': 1, ...} == {'id': 'reade...tion': 1, ...}
期待した例外 ValidationError → 1 validation error for OwnProfileContact
期待した例外 ValidationError → 1 validation error for OwnProfileContact
期待した例外 ValidationError → 1 validation error for OwnProfileContact
期待した例外 ValidationError → 1 validation error for OwnProfileContact
期待した例外 ValidationError → 1 validation error for OwnProfileContact
期待した例外 ValidationError → 1 validation error for OwnProfileContact
期待した例外 ValidationError → 1 validation error for OwnProfileContact
期待した例外 ValidationError → 1 validation error for OwnProfileContact
期待した例外 ValidationError → 1 validation error for OwnProfileContact
期待した例外 ValidationError → 1 validation error for OwnProfileContact
L180 len(max_address) == 254 and OwnProfileContact.model_validate(bounded).model_dump() == bounded → (254 == 254 and {'id': 'reade...tion': 1, ...} == {'id': 'reade...tion': 1, ...}
L181 OwnProfileContact.model_validate(
        profile | {"contact_status": "未確認", "verified_contact": None}
    ).model_dump() == profile | {"contact_status": "未確認"} → {'id': 'reade...tion': 1, ...} == {'id': 'reade...tion': 1, ...}
L206 "spreadsheet" not in model.model_validate(data).model_dump() → 'spreadsheet' not in {'id': 'v1', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '手順', 'author': 'owner', ...}
L208 (
            version["spreadsheet"]["document"] == revision["document"] and version["spreadsheet"]["tables"] == []
        ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
期待した例外 ValidationError → 1 validation error for DocumentVersion
L206 "spreadsheet" not in model.model_validate(data).model_dump() → 'spreadsheet' not in {'id': 'v1', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '手順', 'author': 'owner', ...}
L208 (
            version["spreadsheet"]["document"] == revision["document"] and version["spreadsheet"]["tables"] == []
        ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
期待した例外 ValidationError → 1 validation error for ArchivedVersion
L206 "spreadsheet" not in model.model_validate(data).model_dump() → 'spreadsheet' not in {'title': '手順', 'text': '初版', 'reason': None, 'expected': 0, ...}
L208 (
            version["spreadsheet"]["document"] == revision["document"] and version["spreadsheet"]["tables"] == []
        ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
期待した例外 ValidationError → 1 validation error for SavedDraft
L213 "publication_comparison" not in DocumentVersion.model_validate(ordinary).model_dump() → 'publication_comparison' not in {'id': 'v1', 'document': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'title': '手順', 'author': 'owner', ...}
L214 (
        DocumentVersion.model_validate(ordinary | {"publication_comparison": comparison}).model_dump()[
            "publication_comparison"
        ]
        == comparison
    ) → {'base': None...n': None, ...} == {'base': None...n': None, ...}
期待した例外 ValueError → 公開操作の要件対応: ['GET /api/example']
```
