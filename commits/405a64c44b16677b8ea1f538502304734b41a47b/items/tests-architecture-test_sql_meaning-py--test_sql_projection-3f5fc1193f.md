# 検証者は実SQLの物理キー、NULL、所属候補、重複、競合と拒否後の全行を独立例と照合できる。

検査項目 `tests/architecture/test_sql_meaning.py::test_sql_projection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L25 result["index"] == {"primary": ["kind", "id"], "non_null": ["kind", "id", "version", "payload"]} → {'primary': [...', 'payload']} == {'primary': [...', 'payload']}
L26 [row["name"] for row in result["rows"]] == list(db.CASES) → ['specific', ...plicate', ...] == ['specific', ...plicate', ...]
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...team'}}, ...]} == {'status': 'o...', 'team']}}]}
L29 row["args"] == db.parameters(row["name"]) → ['doc', 'd'] == ['doc', 'd']
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...team'}}, ...]} == {'status': 'o...e': 'twin'}}]}
L29 row["args"] == db.parameters(row["name"]) → ['index', 'd'] == ['index', 'd']
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...team'}}, ...]} == {'status': 'o...election': []}
L29 row["args"] == db.parameters(row["name"]) → ['index', 'a'] == ['index', 'a']
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...team'}}, ...]} == {'status': 'o...'another']}}]}
L29 row["args"] == db.parameters(row["name"]) → ['doc', "h'"] == ['doc', "h'"]
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...team'}}, ...]} == {'status': 'o...s': 'team'}}]}
L29 row["args"] == db.parameters(row["name"]) → ['doc', '', '[]', 10] == ['doc', '', '[]', 10]
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...team'}}, ...]} == {'status': 'o...', 'team']}}]}
L29 row["args"] == db.parameters(row["name"]) → ['doc', '', '... "team"]', 10] == ['doc', '', '... "team"]', 10]
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...team'}}, ...]} == {'status': 'o...s': 'team'}}]}
L29 row["args"] == db.parameters(row["name"]) → ['doc', 'd', '["team"]', 1] == ['doc', 'd', '["team"]', 1]
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...team'}}, ...]} == {'status': 'o...', 'team']}}]}
L29 row["args"] == db.parameters(row["name"]) → ['doc', 'b', ...ewhere"]', 10] == ['doc', 'b', ...ewhere"]', 10]
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...team'}}, ...]} == {'status': 'o...election': []}
L29 row["args"] == db.parameters(row["name"]) → ['doc', '', '["team"]', 0] == ['doc', '', '["team"]', 0]
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...team'}}, ...]} == {'status': 'o...election': []}
L29 row["args"] == db.parameters(row["name"]) → ['doc', "h'",...another"]', 9] == ['doc', "h'",...another"]', 9]
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...team'}}, ...]} == {'status': 'o...], 'count': 1}
L29 row["args"] == db.parameters(row["name"]) → ['index', 'a'...value":"変更"}'] == ['index', 'a'...value":"変更"}']
L28 row["actual"] == db.expected(row["name"]) → {'status': 'd...team'}}, ...]} == {'status': 'd...], 'count': 0}
L29 row["args"] == db.parameters(row["name"]) → ['doc', 'a', ...value":"変更"}'] == ['doc', 'a', ...value":"変更"}']
L28 row["actual"] == db.expected(row["name"]) → {'status': 'n...team'}}, ...]} == {'status': 'n...], 'count': 0}
L29 row["args"] == db.parameters(row["name"]) → ['doc', 'i', None] == ['doc', 'i', None]
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...team'}}, ...]} == {'status': 'o...], 'count': 1}
L29 row["args"] == db.parameters(row["name"]) → ['{"id":"d","...'doc', 'd', 4] == ['{"id":"d","...'doc', 'd', 4]
L28 row["actual"] == db.expected(row["name"]) → {'status': 'c...team'}}, ...]} == {'status': 'c...], 'count': 0}
L29 row["args"] == db.parameters(row["name"]) → ['{"id":"d","...'doc', 'd', 3] == ['{"id":"d","...'doc', 'd', 3]
L28 row["actual"] == db.expected(row["name"]) → {'status': 'c...team'}}, ...]} == {'status': 'c...], 'count': 0}
L29 row["args"] == db.parameters(row["name"]) → ['{"id":"d","...'doc', 'd', 5] == ['{"id":"d","...'doc', 'd', 5]
L28 row["actual"] == db.expected(row["name"]) → {'status': 'c...team'}}, ...]} == {'status': 'c...], 'count': 0}
L29 row["args"] == db.parameters(row["name"]) → ['{"id":"a","...ndex', 'a', 4] == ['{"id":"a","...ndex', 'a', 4]
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...eam']}}, ...]} == {'status': 'o...], 'count': 1}
L29 row["args"] == db.parameters(row["name"]) → ['doc', 'd'] == ['doc', 'd']
L28 row["actual"] == db.expected(row["name"]) → {'status': 'o...team'}}, ...]} == {'status': 'o...], 'count': 0}
L29 row["args"] == db.parameters(row["name"]) → ['index', 'e'] == ['index', 'e']
L30 db.expected("stale")["rows"] == db.initial() → [{'kind': 'do...'team'}}, ...] == [{'kind': 'do...'team'}}, ...]
L31 db.expected("null")["status"] == "null" → 'null' == 'null'
L32 db.expected("already")["status"] == "duplicate" → 'duplicate' == 'duplicate'
L36 db.physical(server, "postgres") == result["index"] → {'primary': [...', 'payload']} == {'primary': [...', 'payload']}
L45 connection is server → <Mock id='140245194211744'> is <Mock id='140245194211744'>
期待した例外 RuntimeError → 途中停止
L47 [call.args[0][-1] for call in run.call_args_list] == ["--auth-host=reject", "start", "stop"] → ['--auth-host...tart', 'stop'] == ['--auth-host...tart', 'stop']
L48 "listen_addresses=''" in run.call_args_list[1].args[0][-3] → "listen_addresses=''" in "-k /tmp/fumitsugi-sql-agceva9g -c listen_addresses='' -c unix_socket_permissions=0700"
L49 all(not ({"PGHOST", "AWS_REGION"} & set(call.kwargs["env"])) for call in run.call_args_list) → True
期待した例外 ValueError → 実DBの主キーまたはNULL制約が異なります。
```
