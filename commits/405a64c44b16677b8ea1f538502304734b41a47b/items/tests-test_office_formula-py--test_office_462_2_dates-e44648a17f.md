# 1900年と1904年の方式、架空の日付を含む59〜61、時刻、経過時間、和暦と先頭ゼロを含む長い識別子を区別できる。

検査項目 `tests/test_office_formula.py::test_office_462_2_dates`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 通信記録

合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。

クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う。

操作 1　POST /api/groups　実測 HTTP 201

```sh
curl -i -X POST "$BASE_URL/api/groups" --json '{"kind": "非表示", "leaders": ["非表示", "非表示"], "members": ["非表示"], "name": "非表示"}'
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
  "members": [
    "非表示"
  ],
  "name": "非表示",
  "steps": []
}
```

操作 2　POST /api/documents　実測 HTTP 201

```sh
curl -i -X POST "$BASE_URL/api/documents" --json '{"project": "非表示", "steps": []}'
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

操作 3　POST /api/documents/{key}/office　実測 HTTP 200

```sh
curl -i -X POST "$BASE_URL/api/documents/{key}/office" --json '{"generation": 0}'
```

```json
{
  "generation": 0
}
```

操作 4　POST /api/documents/{key}/office　実測 HTTP 200

```sh
curl -i -X POST "$BASE_URL/api/documents/{key}/office" --json '{"generation": 0}'
```

```json
{
  "editable": true,
  "generation": 1
}
```

操作 5　POST /api/documents/{key}/office　実測 HTTP 200

```sh
curl -i -X POST "$BASE_URL/api/documents/{key}/office" --json '{"generation": 1}'
```

```json
{
  "generation": 1
}
```

#### 実行した検査式・期待値と観測結果

```text
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f8d607b1e40> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f8d607b2640> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f8d607b1e40> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L78 len(DATES) == 166 and date_display(Decimal(0), "yyyy-mm-dd", False) == "1900-01-00" → (166 == 166 and '1900-01-00' == '1900-01-00'
L79 len([c for c in measured["checks"] if c["issue"] == 462 and c["success"]]) == 2 → 2 == 2
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L84 equivalent(evaluate(calc, formula), cases["serial" + mode][INPUTS.index(formula)]) → True
L86 [from_serial(n, False) for n in (59, 60, 61)] == ["1900-02-28", "1900-02-29", "1900-03-01"] → ['1900-02-28'... '1900-03-01'] == ['1900-02-28'... '1900-03-01']
L87 [from_serial(n, True) for n in (59, 60, 61)] == ["1904-02-29", "1904-03-01", "1904-03-02"] → ['1904-02-29'... '1904-03-02'] == ['1904-02-29'... '1904-03-02']
L88 to_serial(date(1904, 1, 1), True) == 0 → 0 == 0
L89 to_serial(date(1900, 3, 1), False) == 61 → 61 == 61
L90 date_display(Decimal("1.5"), "[h]:mm:ss", False) == "36:00:00" → '36:00:00' == '36:00:00'
L91 date_display(Decimal("0.5"), "hh:mm:ss", False) == "12:00:00" → '12:00:00' == '12:00:00'
L92 date_display(Decimal("61.5"), "yyyy-mm-dd hh:mm:ss", False) == "1900-03-01 12:00:00" → '1900-03-01 12:00:00' == '1900-03-01 12:00:00'
L93 date_display(Decimal(43586), "ggge年m月d日", False) == "令和1年5月1日" → '\u4ee4\u548c...\u67081\u65e5' == '\u4ee4\u548c...\u67081\u65e5'
L94 date_display(Decimal(32516), "ggge年m月d日", False) == "平成1年1月8日" → '\u5e73\u6210...\u67088\u65e5' == '\u5e73\u6210...\u67088\u65e5'
期待した例外 ValueError → 16桁以上の識別子は文字列を選んでください。
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ture pending cb=[Task.task_wakeup()]> cb=[_run_unti
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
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
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/groups → HTTP 201
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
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
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents → HTTP 201
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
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
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents/{key}/office → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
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
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents/{key}/office → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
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
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
POST /api/documents/{key}/office → HTTP 200
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L100 "format" in roundtrip(client, edited)["commands"] → 'format' in {'cell': {'label': 'セルに入力', 'target': 'セル番地', 'value': '値・数式', 'options': [{'key': 'type', 'label': '入力形式', 'sample': ...tions': [{'key': 'scope', 'label': '有効範囲', 'sample': '', 'choices': {'book': 'ブック全体', 'sheet': '選択したシート'}}], ...}, ...}
L101 edited.since1904 and edited.values["Sheet1", "A1"] == string(key) → (True and ('text', '000...890123456789') == ('text', '000...890123456789')
L102 edited.calc.compute("DATE(1904,1,1)") == number(0) → ('number', Decimal('0')) == ('number', Decimal('0'))
L103 load_workbook(BytesIO(edited.pkg.raw)).active["A1"].value == key → '0001234567890123456789' == '0001234567890123456789'
L113 typed(xml.fromstring(f'<c t="{input_type}"><v>{text}</v></c>'), ["共有"]) == pair → ('text', '共有') == ('text', '共有')
L113 typed(xml.fromstring(f'<c t="{input_type}"><v>{text}</v></c>'), ["共有"]) == pair → ('date', '2026-01-01') == ('date', '2026-01-01')
L113 typed(xml.fromstring(f'<c t="{input_type}"><v>{text}</v></c>'), ["共有"]) == pair → ('boolean', True) == ('boolean', True)
L113 typed(xml.fromstring(f'<c t="{input_type}"><v>{text}</v></c>'), ["共有"]) == pair → ('error', '#REF!') == ('error', '#REF!')
L113 typed(xml.fromstring(f'<c t="{input_type}"><v>{text}</v></c>'), ["共有"]) == pair → ('text', '') == ('text', '')
期待した例外 ValueError → セル型または共有文字列の参照を確認してください。
期待した例外 ValueError → セル数値の範囲または型が不正です。
期待した例外 ValueError → セル数値の範囲または型が不正です。
L2371 coro is not None → <coroutine object TaskHandle._run_coro at 0x7f8d5de40a40> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...ed at /home/runner/work/fumitsugi/fumitsugi/.venv/l
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home...up()]> cb=[_run_until_complete_cb() at /usr/lib/pyt
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() running at /home/runner/...sk_done() at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_backends/_asyncio.py:894]> is not None
L901 task_state.cancel_scope is not None → <anyio._backends._asyncio.CancelScope object at 0x7f8d5c6f9d10> is not None
L902 _task in task_state.cancel_scope._tasks → <Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/site-packages/anyio/_core/_tasks.py:322> result=None> in {<Task finished name='anyio.from_thread.BlockingPortal._call_func' coro=<TaskHandle._run_coro() done, defined at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3.14/
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....y:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='anyio.from_thread.start_blocking_portal.<locals>.run_portal' coro=<start_blocking_portal.<locals>....y:2604> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
```

#### 関連する実ブラウザーの画面（別の合成データ）

- [PUB-473：セルに数式を入力して再計算する。](browser-454-office-book-741d2c4500.md)
