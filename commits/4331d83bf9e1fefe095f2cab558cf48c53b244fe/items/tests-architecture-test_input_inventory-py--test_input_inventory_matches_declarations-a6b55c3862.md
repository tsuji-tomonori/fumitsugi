# 入力宣言と台帳を双方向に照合し、実試験の根拠と未検証事項を区別する。

検査項目 `tests/architecture/test_input_inventory.py::test_input_inventory_matches_declarations`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L103 key is not None → Constant(value='screen-search', kind=None) is not None
L103 key is not None → Constant(value='表示モード', kind=None) is not None
L103 key is not None → Name(id='key', ctx=Load()) is not None
L103 key is not None → BinOp(left=Name(id='key', ctx=Load()), op=Add(), right=Constant(value='-mode', kind=None)) is not None
L103 key is not None → Name(id='name', ctx=Load()) is not None
L103 key is not None → Name(id='k', ctx=Load()) is not None
L103 key is not None → Name(id='key', ctx=Load()) is not None
L103 key is not None → Constant(value='grid-sheet', kind=None) is not None
L103 key is not None → Constant(value='grid-value', kind=None) is not None
L103 key is not None → Constant(value='grid-value-kind', kind=None) is not None
L103 key is not None → BinOp(left=Constant(value='grid-size-', kind=None), op=Add(), right=Name(id='axis', ctx=Load())) is not None
L103 key is not None → BinOp(left=Constant(value='grid-frozen-', kind=None), op=Add(), right=Name(id='axis', ctx=Load())) is not None
L103 key is not None → Constant(value='contenteditable', kind=None) is not None
L103 key is not None → Constant(value='リンク先の https://、http:// または ./添付ファイル名を入力', kind=None) is not None
L103 key is not None → Constant(value='cover-attachment', kind=None) is not None
L103 key is not None → Constant(value='approval-preview-applicant', kind=None) is not None
L103 key is not None → Constant(value='viewers', kind=None) is not None
L103 key is not None → Constant(value='step-order', kind=None) is not None
L103 key is not None → Constant(value='access-order', kind=None) is not None
L103 key is not None → Constant(value='read-mode', kind=None) is not None
L103 key is not None → Constant(value='vote-reason', kind=None) is not None
L103 key is not None → Constant(value='title', kind=None) is not None
L103 key is not None → Constant(value='body', kind=None) is not None
L103 key is not None → Constant(value='doc-metadata', kind=None) is not None
L103 key is not None → Constant(value='keep-files', kind=None) is not None
L103 key is not None → Constant(value='files', kind=None) is not None
L103 key is not None → Constant(value='revision-reason', kind=None) is not None
L103 key is not None → Constant(value='project', kind=None) is not None
L103 key is not None → Constant(value='change-action', kind=None) is not None
L103 key is not None → Constant(value='change-target', kind=None) is not None
L103 key is not None → Constant(value='change-parent', kind=None) is not None
L103 key is not None → Constant(value='my-name', kind=None) is not None
L103 key is not None → Constant(value='my-display', kind=None) is not None
L103 key is not None → Constant(value='invite-email', kind=None) is not None
L103 key is not None → Constant(value='invite-name', kind=None) is not None
L103 key is not None → Constant(value='invite-display_name', kind=None) is not None
L103 key is not None → Constant(value='kind', kind=None) is not None
L103 key is not None → Constant(value='name', kind=None) is not None
L103 key is not None → Name(id='key', ctx=Load()) is not None
L103 key is not None → Constant(value='parent', kind=None) is not None
L103 key is not None → Constant(value='leaders', kind=None) is not None
L103 key is not None → Constant(value='members', kind=None) is not None
L103 key is not None → Constant(value='native-book', kind=None) is not None
L103 key is not None → Constant(value='native-name', kind=None) is not None
L103 key is not None → Constant(value='native-rows', kind=None) is not None
L103 key is not None → Constant(value='native-columns', kind=None) is not None
L103 key is not None → Constant(value='native-candidate', kind=None) is not None
L103 key is not None → Constant(value='native-numeric', kind=None) is not None
L103 key is not None → Constant(value='native-existing', kind=None) is not None
L103 key is not None → Constant(value='native-export', kind=None) is not None
L103 key is not None → BinOp(left=Constant(value='reply-', kind=None), op=Add(), right=Subscript(value=Name(id='row', ctx=Load(...)), slice=Constant(value='id', kind=None), ctx=Load())) is not None
L103 key is not None → BinOp(left=Constant(value='audit-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L103 key is not None → BinOp(left=Constant(value='audit-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L103 key is not None → BinOp(left=Constant(value='period-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L103 key is not None → Constant(value='audience-id', kind=None) is not None
L103 key is not None → Constant(value='bulletin-title', kind=None) is not None
L103 key is not None → Constant(value='search', kind=None) is not None
L103 key is not None → Constant(value='metadata-filter', kind=None) is not None
L103 key is not None → Constant(value='question', kind=None) is not None
L103 key is not None → Name(id='reason_key', ctx=Load()) is not None
L103 key is not None → Constant(value='field-key', kind=None) is not None
L103 key is not None → Constant(value='field-label', kind=None) is not None
L103 key is not None → Constant(value='field-scope', kind=None) is not None
L103 key is not None → Constant(value='publish-order', kind=None) is not None
L103 key is not None → Constant(value='read-order', kind=None) is not None
L103 key is not None → Constant(value='reader-scope', kind=None) is not None
L103 key is not None → Constant(value='reader-question', kind=None) is not None
L103 key is not None → JoinedStr(values=[Constant(value='source-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L103 key is not None → JoinedStr(values=[Constant(value='quote-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L103 key is not None → JoinedStr(values=[Constant(value='truth-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L103 key is not None → Constant(value='rule-title', kind=None) is not None
L103 key is not None → Constant(value='rule-project', kind=None) is not None
L103 key is not None → Constant(value='checks', kind=None) is not None
L103 key is not None → Constant(value='review-id', kind=None) is not None
L103 key is not None → Name(id='key', ctx=Load()) is not None
L103 key is not None → Name(id='key', ctx=Load()) is not None
L103 key is not None → Name(id='key', ctx=Load()) is not None
L103 key is not None → BinOp(left=Name(id='key', ctx=Load()), op=Add(), right=Constant(value='-choice', kind=None)) is not None
L103 key is not None → Name(id='key', ctx=Load()) is not None
L103 key is not None → Constant(value='auto-values', kind=None) is not None
L103 key is not None → Constant(value='import-files', kind=None) is not None
L103 key is not None → JoinedStr(values=[Constant(value='import-file-', kind=None), FormattedValue(value=Name(id='index', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L103 key is not None → JoinedStr(values=[FormattedValue(value=Name(id='label', ctx=Load(...)), conversion=-1, format_spec=None), Constant(value=' セル入力', kind=None)]) is not None
L103 key is not None → JoinedStr(values=[FormattedValue(value=Name(id='label', ctx=Load(...)), conversion=-1, format_spec=None), Constant(value=' 入力の型', kind=None)]) is not None
L146 all(count == 1 for count in declared.values()) → True
L150 contracted == fields.keys() → {'access-orde...-values', ...} == dict_keys(['i...cess-reason'])
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/inquiry-threads/{key}'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Inquiry Action', 'operationId': 'inquiry_action_api_inquiry_threads__key__post', 'parameters': [... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/InquiryAction'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/inquiry-threads/{key}：回答時だけ1–200字必須。空欄と201字を送らず、訂正後に同じタスクを確認。' and ['reply-{id}'] and 'タスク・問い合わせ')
L158 entry["form_fields"] or entry["non_form_reason"] → (['inquiry-answer'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/inquiry_reply108.cjs#reply-', 'tests/e2e/flows/inquiry_reply108.cjs#[ticket-draft-on-retry]', 'tests...8.cjs#[inquiry-answer-preserve-unicode]', 'tests/e2e/flows/inquiry_reply108.cjs#[inquiry-answer-length-no-write]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'reply-' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[ticket-draft-on-retry]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[inquiry-handoff-no-old-draft]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[inquiry-reply-field-error]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[inquiry-answer-preserve-unicode]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[inquiry-answer-length-no-write]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[inquiry-answer-single-post]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[inquiry-answer-single-notice]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['GET /api/usage', 'GET /api/documents/{key}/metrics', 'GET /api/documents/{key}/audit'])
L156 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Usage Summary', 'operationId': 'usage_summary_api_usage_get', 'parameters': [{'name': 'start', 'i...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Metrics', 'operationId': 'metrics_api_documents__key__metrics_get', 'parameters': [{'name': 'key'...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Audit', 'operationId': 'audit_api_documents__key__audit_get', 'parameters': [{'name': 'key', 'in'...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('GET /api/usage, documents/{key}/metrics, /audit：独立した利用集計期間。日付は任意、空欄省略、開始日≤終了日、日本時間。' and ['period-start', 'period-end'] and '閲覧状況・監査')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or 'HTTP query date を dashboard_inputs.py で検証。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-period-before-request]', 'tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-corrected-requests]', 'tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-filters-optional]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[dashboard-period-before-request]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[dashboard-corrected-requests]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[dashboard-filters-optional]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['GET /api/audit-records', 'POST /api/audit-export'])
L156 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Audit Records', 'operationId': 'audit_records_api_audit_records_get', 'parameters': [{'name': 'st...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Audit Export', 'operationId': 'audit_export_api_audit_export_post', 'parameters': [{'name': 'sta...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('GET /api/audit-records・POST /api/audit-export：traceは任意UUID、document/operationは任意文字列。検索時の受領票で同一結果を出力。503後は条件を保持し再検索、再出力する。' and ['audit-trace', 'audit-document', 'audit-operation'] and '所属組織の監査検索・同一検索の出力')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or 'HTTP query。trace形式は dashboard_inputs.py、他の2項目は任意文字列。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-trace-before-request]', 'tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-corrected-requests]', 'tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-audit-snapshot-before-request]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[dashboard-trace-before-request]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[dashboard-corrected-requests]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[dashboard-audit-snapshot-before-request]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['GET /api/audit-records', 'POST /api/audit-export'])
L156 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Audit Records', 'operationId': 'audit_records_api_audit_records_get', 'parameters': [{'name': 'st...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Audit Export', 'operationId': 'audit_export_api_audit_export_post', 'parameters': [{'name': 'sta...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('GET /api/audit-records と POST /api/audit-export：利用集計とは独立の監査期間。開始日≤終了日、日本時間。空欄は指定なし。' and ['audit-start', 'audit-end'] and '所属組織の監査期間')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or '監査専用のHTTP query日付を dashboard_inputs.py の検査を再利用して送信前に検証。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-audit-period-before-request]', 'tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-filters-optional]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[dashboard-audit-period-before-request]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[dashboard-filters-optional]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/bulletins'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Send Bulletin', 'operationId': 'send_bulletin_api_bulletins_post', 'requestBody': {'content': {'...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('周知の確認・送信：対象と内容は必須1–200字、確認票を照合し確定時だけ送信。' and ['audience-id', 'bulletin-title'] and '周知')
L158 entry["form_fields"] or entry["non_form_reason"] → (['audience-id', 'bulletin-title'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/bulletin115.cjs#[bulletin-invalid-no-preview]', 'tests/e2e/flows/bulletin115.cjs#[bulletin-cancel-no-send]', 'tests/e2e/flows/bulletin115.cjs#[bulletin-once]', 'tests/e2e/flows/bulletin115.cjs#[bulletin-codepoint-limit]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[bulletin-invalid-no-preview]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function bulletinInputs(browser, portal, guid...\n        assert.equal(calls.length,before+1);\n      }\n    }\n\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[bulletin-cancel-no-send]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function bulletinInputs(browser, portal, guid...\n        assert.equal(calls.length,before+1);\n      }\n    }\n\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[bulletin-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function bulletinInputs(browser, portal, guid...\n        assert.equal(calls.length,before+1);\n      }\n    }\n\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[bulletin-codepoint-limit]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function bulletinInputs(browser, portal, guid...\n        assert.equal(calls.length,before+1);\n      }\n    }\n\n  } finally {\n    await context.close();\n  }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/search', 'GET /api/documents'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Search', 'operationId': 'search_api_search_post', 'requestBody': {'content': {'application/json'...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'get' in {'post': {'summary': 'Doc New', 'operationId': 'doc_new_api_documents_post', 'requestBody': {'required': True, 'conten...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/search：Query.query 最大200、空欄は送信しない。属性絞込みはURL/queryの表示条件。' and ['search', 'metadata-filter'] and '文書一覧検索')
L158 entry["form_fields"] or entry["non_form_reason"] → (['search'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/search_input115.cjs#search', 'tests/e2e/flows/list_return112.cjs#search', 'tests/e2e/flows/search_re...ws/search_retry115.cjs#[list-search-503-position]', 'tests/e2e/flows/search_retry115.cjs#[list-search-503-retry-once]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'search' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture = async () => {}) => {\n  cons...undary},{query:"復旧"}],"[header-search-empty-no-request]");\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'search' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function listReturn(browser, origin,guideCapt...GET"&&r[1]!=="/api/catalog"));\n    }finally{await old.close();}\n  } finally {\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[list-search-503-input]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[list-search-503-tag]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[list-search-503-position]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[list-search-503-retry-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/answers'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Answer', 'operationId': 'answer_api_answers_post', 'requestBody': {'content': {'application/json...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/answers：Query.query 必須1–200字、訂正時のみ送信。' and ['question'] and '公開文書への質問')
L158 entry["form_fields"] or entry["non_form_reason"] → (['question'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#question-before-request', 'tests/e2e/flows/question_example113.cjs#[question-example-keep-input]', 'tests/e2e/flows/question_example113.cjs#[question-example-retry-once]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'question-before-request' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[question-example-keep-input]' in 'const assert = require("node:assert/strict");\n\n// KNOW-006: 質問例は入力の補助であり、狭い画面でも明示的な送信だけを実行する。\nmodule.exports = asy...dth);\n      } finally {\n        release();\n      }\n    } finally {\n      await context.close();\n    }\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[question-example-retry-once]' in 'const assert = require("node:assert/strict");\n\n// KNOW-006: 質問例は入力の補助であり、狭い画面でも明示的な送信だけを実行する。\nmodule.exports = asy...dth);\n      } finally {\n        release();\n      }\n    } finally {\n      await context.close();\n    }\n  }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/access-requests/{key}/votes'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Access Vote', 'operationId': 'access_vote_api_access_requests__key__votes_post', 'parameters': [...y': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/AccessVote'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/access-requests/{key}/votes：理由任意1–200字、版競合防止。' and ['reason-{id}'] and '閲覧承認')
L158 entry["form_fields"] or entry["non_form_reason"] → (['access-reason'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/access_stages116.cjs#[access-return-reason-bound]', 'tests/e2e/flows/access_stages116.cjs#[access-return-reason-before-request]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[access-return-reason-bound]' in 'const assert = require("node:assert/strict");\n\n// ACCESS-008: 同じ画面にほかの申請があっても、文書名で対象の表を探せること。\nmodule.exports = asy...     } finally {\n        await context.close();\n      }\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[access-return-reason-before-request]' in 'const assert = require("node:assert/strict");\n\n// ACCESS-008: 同じ画面にほかの申請があっても、文書名で対象の表を探せること。\nmodule.exports = asy...     } finally {\n        await context.close();\n      }\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['PUT /api/metadata/{key}'])
L156 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Configure Metadata', 'operationId': 'configure_metadata_api_metadata__key__put', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/MetadataField'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('PUT /api/metadata/{key}：新規キー英小文字1–63、ラベル必須1–200、公開範囲は三択、更新時は現行版とキー固定。' and ['field-key', 'field-label', 'field-scope'] and '属性の定義')
L158 entry["form_fields"] or entry["non_form_reason"] → (['field-key', 'field-label', 'field-scope'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#[metadata-key-before-request]', 'tests/e2e/portal.cjs#[metadata-label-before-request]', 'tests/...lows/form_retry115.cjs#[metadata-corrected-once]', 'tests/e2e/flows/form_retry115.cjs#[metadata-conflict-denied]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[metadata-key-before-request]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[metadata-label-before-request]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[metadata-error-input-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[metadata-cancel-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[metadata-corrected-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[metadata-conflict-denied]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[metadata-conflict-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[metadata-conflict-current]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['PUT /api/approval-policy'])
L156 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Approval Policy', 'operationId': 'approval_policy_api_approval_policy_get', 'responses': {'200': ...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('PUT /api/approval-policy：公開・閲覧経路は任意最大32段、要素1–200字、ロールはAPIが照合。' and ['publish-order', 'read-order'] and '全体承認経路')
L158 entry["form_fields"] or entry["non_form_reason"] → (['publish-order', 'read-order'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#publish-order', 'tests/e2e/portal.cjs#read-order', 'tests/e2e/flows/legacy_route_bounds115.cjs#...cjs#[legacy-route-choice-cancel-no-write]', 'tests/e2e/flows/legacy_route_bounds115.cjs#[legacy-route-saved-readback]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'publish-order' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'read-order' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[legacy-route-length-kept]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[legacy-route-server-rejected]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[legacy-route-choice-cancel-no-write]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[legacy-route-saved-readback]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents', 'POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Doc New', 'operationId': 'doc_new_api_documents_post', 'requestBody': {'required': True, 'conten...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('Markdown/添付の選択はローカル。IMPORT_LIMITSで検証後の文書作成・版保存のみAPI操作。未選択・不適合は送信しない。 直接作成と取り込みは同じ作成済みID・条件・結果不明の状態を共有する。' and ['import-files', 'import-file-{index}'] and 'Markdown取り込み')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or '生成IMPORT_LIMITSとローカル選択。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/markdown-intake.cjs#取り込んで編集', 'tests/e2e/flows/intake_retry145.cjs#setInputFiles', 'tests/e2e/flows/docume...15.cjs#[markdown-boundary-no-request]', 'tests/e2e/flows/markdown_bounds115.cjs#[markdown-boundary-created-once]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '取り込んで編集' in 'const assert = require("node:assert/strict");\nconst { execFileSync } = require("node:child_process");\nconst { mkdir...    } finally { await browser.close(); }\n  })().catch(error => { console.error(error); process.exitCode = 1; });\n}\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'setInputFiles' in 'const assert = require("node:assert/strict");\nconst {mkdir} = require("node:fs/promises");\nconst {join} = require("...e))); }\n    finally { await browser.close(); }\n  })().catch(error=>{console.error(error);process.exitCode=1;});\n}\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[document-guard-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[markdown-boundary-input-retained]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[markdown-boundary-no-request]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[markdown-boundary-created-once]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[markdown-boundary-published-once]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[create-known-commit-retry-no-post]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'test_document_create_recovery_contract' in '"""画面案内と入力部品の実装を検証する。"""\n\nimport ast\nimport json\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.backe...-role-routes-all]" in script\n    assert "assert.deepEqual([...checkedRoutes].sort(),[...guideIds].sort()" in script\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/answers'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Answer', 'operationId': 'answer_api_answers_post', 'requestBody': {'content': {'application/json...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/answers：質問必須1–200字、文書IDは任意（現在文書が既定、公開文書全体なら省略）。' and ['reader-scope', 'reader-question'] and '文書内の質問')
L158 entry["form_fields"] or entry["non_form_reason"] → (['reader-question'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/reader_anchor145.cjs#[reader-question-keeps-original]', 'tests/e2e/flows/reader_anchor145.cjs#[reade...sts/e2e/flows/reader_panel.cjs#[reader-deadline-inline]', 'tests/e2e/flows/reader_panel.cjs#[reader-deadline-cleared]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[reader-question-keeps-original]' in 'const assert = require("node:assert/strict");\nconst {mkdir,readFile} = require("node:fs/promises");\nconst {join} = ...); }\n    finally { await browser.close(); }\n  })().catch(error=>{ console.error(error); process.exitCode=1; });\n}\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[reader-question-before-request]' in 'const assert = require("node:assert/strict");\nconst {mkdir,readFile} = require("node:fs/promises");\nconst {join} = ...); }\n    finally { await browser.close(); }\n  })().catch(error=>{ console.error(error); process.exitCode=1; });\n}\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[reader-drawer-deadline]' in 'const assert = require("node:assert/strict");\nconst {createHash} = require("node:crypto");\nconst {execFileSync} = r... finally {\n      await browser.close();\n    }\n  })().catch(error=>{console.error(error);process.exitCode=1;});\n}\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[reader-drawer-cleared]' in 'const assert = require("node:assert/strict");\nconst {createHash} = require("node:crypto");\nconst {execFileSync} = r... finally {\n      await browser.close();\n    }\n  })().catch(error=>{console.error(error);process.exitCode=1;});\n}\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[reader-deadline-inline]' in 'const assert = require("node:assert/strict");\nconst {createHash} = require("node:crypto");\nconst {execFileSync} = r... finally {\n      await browser.close();\n    }\n  })().catch(error=>{console.error(error);process.exitCode=1;});\n}\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[reader-deadline-cleared]' in 'const assert = require("node:assert/strict");\nconst {createHash} = require("node:crypto");\nconst {execFileSync} = r... finally {\n      await browser.close();\n    }\n  })().catch(error=>{console.error(error);process.exitCode=1;});\n}\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/rules/{key}/reviews'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Evaluate', 'operationId': 'evaluate_api_rules__key__reviews_post', 'parameters': [{'name': 'key'...y': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Evaluation'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/rules/{key}/reviews：yes/noでFactのdocument/revision/sectionと引用1–1500必須、?ではFactなし。' and ['source-{i}', 'quote-{i}', 'truth-{i}'] and '規程判定')
L158 entry["form_fields"] or entry["non_form_reason"] → (['source', 'quote'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/rule_review.cjs#quote-', 'tests/e2e/flows/rule_review.cjs#truth-', 'tests/e2e/flows/rule_review.cjs#...rity115.cjs#[review-old-source-denied]', 'tests/e2e/flows/review_authority115.cjs#[review-denied-source-removed]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'quote-' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'truth-' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[fact-backend-rejected]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[fact-backend-input-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[review-old-source-denied]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[review-denied-source-removed]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[review-new-source-confirmed-once]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[review-rights-loss-denied]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[review-rights-loss-filtered]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/rules'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'get': {'summary': 'Rules', 'operationId': 'rules_api_rules_get', 'responses': {'200': {'description': 'Successful Re...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/rules：題名・所属プロジェクト必須、観点1–24、各行1–200字、重複禁止。' and ['rule-title', 'rule-project', 'checks'] and '規程の提案')
L158 entry["form_fields"] or entry["non_form_reason"] → (['rule-title', 'rule-project', 'checks'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/rule_review.cjs#[rule-required]', 'tests/e2e/flows/rule_review.cjs#[rule-cancel-keeps-input]', 'test...m_retry115.cjs#[rule-title-codepoint-retention]', 'tests/e2e/flows/form_retry115.cjs#[rule-title-before-request]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[rule-required]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[rule-cancel-keeps-input]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[rule-item-length-no-mutation]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[rule-duplicate-no-mutation]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[rule-title-codepoint-retention]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[rule-title-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[rule-proposal-keep-input]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[rule-proposal-retry-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['GET /api/reviews/{key}'])
L156 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Replay', 'operationId': 'replay_api_reviews__key__get', 'parameters': [{'name': 'key', 'in': 'pat...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('GET /api/reviews/{key}：判定IDで既存判定・根拠を再読込。' and ['review-id'] and '過去判定の再生')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or 'API pathは判定ID。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/rule_review.cjs#review-id', 'tests/e2e/flows/rule_review.cjs#[replay-empty-no-request]', 'tests/e2e/...rity115.cjs#[replay-rights-loss-denied]', 'tests/e2e/flows/review_authority115.cjs#[replay-denied-proof-removed]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'review-id' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[replay-empty-no-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[replay-backend-input-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[replay-corrected-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[replay-rights-loss-denied]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[replay-denied-proof-removed]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[replay-rights-restored]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('整形操作とリンク入力はローカル。本文をMarkdownへ変換してRevision/PersonalDraft保存の検査対象とする。' and ['contenteditable', 'リンク先入力（window.prompt）'] and 'リッチエディター')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or '本文の編集支援。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/rich_editor.cjs#rich-body', 'tests/e2e/flows/editor_limits115.cjs#[editor-section-before-request]', 'tests...'tests/e2e/flows/link_input115.cjs#[link-input-corrected]', 'tests/e2e/flows/link_input115.cjs#[link-input-no-writes]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'rich-body' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {submitPublication} = require("....ingify(structures));\n  return guideCapture?screenshots.slice(1):screenshots;\n } finally {await actor.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[editor-section-before-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[link-input-cancel-source]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function linkInput(page){\n const origin=new URL(...ue(),initial);\n  assert.deepEqual(writes,[],"[link-input-no-writes]");\n }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[link-input-invalid-source]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function linkInput(page){\n const origin=new URL(...ue(),initial);\n  assert.deepEqual(writes,[],"[link-input-no-writes]");\n }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[link-input-corrected]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function linkInput(page){\n const origin=new URL(...ue(),initial);\n  assert.deepEqual(writes,[],"[link-input-no-writes]");\n }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[link-input-no-writes]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function linkInput(page){\n const origin=new URL(...ue(),initial);\n  assert.deepEqual(writes,[],"[link-input-no-writes]");\n }finally{page.off("request",observe);}\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/search'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Search', 'operationId': 'search_api_search_post', 'requestBody': {'content': {'application/json'...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/search：空欄・IME未確定は送信せず、最大200コードポイント。検索原文を送信。' and ['screen-search'] and 'ヘッダー検索')
L158 entry["form_fields"] or entry["non_form_reason"] → (['screen-search'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/search_input115.cjs#screen-search', 'tests/e2e/flows/header_search_ime145.cjs#変換中のキー操作はIMEに渡す'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'screen-search' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture = async () => {}) => {\n  cons...undary},{query:"復旧"}],"[header-search-empty-no-request]");\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '変換中のキー操作はIMEに渡す' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function headerSearchIme(page, capture = asyn...作ガイド",exact:true}).waitFor();\n  } finally {\n    page.off("request",observe);\n    await session.detach();\n  }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → ([] or 'localStorage表示設定。')
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('light/dark等の表示設定。APIの業務更新ではない。' and ['表示モード'] and '表示モード')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or 'localStorage表示設定。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#表示モード'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '表示モード' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L153 entry["operations"] or entry["non_form_reason"] → ([] or '個々の業務項目は呼出し元の行に登録。')
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('生成FORM_FIELDSを必須・文字数・件数・行長・正規表現に接続。呼出し元が入力値の契約を指定。' and ['field(key): textarea', 'field(key): input', 'choices(key): select'] and '共通入力部品')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or '個々の業務項目は呼出し元の行に登録。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#[group-dictionary-bound]', 'tests/e2e/flows/invitation115.cjs#[invite-required-marker]', 'tests/e2e/flows/profile_input115.cjs#[profile-full-unicode-input]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[group-dictionary-bound]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[invite-required-marker]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[profile-full-unicode-input]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function profileInputs(browser, origin, guide...ame);\n    assert.equal(await display.inputValue(),goodDisplay);\n  } finally {\n    await context.close();\n  }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → ([] or '各route_input呼出し元の生成契約を使う既存順次方式。並列方式の宣言は別項目。')
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('承認担当の追加選択はローカル。各要素をRouteSettings.steps/access_stepsの行へ追加する。' and ['{key}-choice', '{key}'] and '承認経路選択部品')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or '各route_input呼出し元の生成契約を使う既存順次方式。並列方式の宣言は別項目。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/document_guard115.cjs#[document-guard-retains-route]', 'tests/e2e/flows/document_guard115.cjs#[docum...cjs#[legacy-route-choice-cancel-no-write]', 'tests/e2e/flows/legacy_route_bounds115.cjs#[legacy-route-saved-readback]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[document-guard-retains-route]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[document-guard-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[legacy-route-length-kept]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[legacy-route-server-rejected]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[legacy-route-choice-cancel-no-write]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[legacy-route-saved-readback]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['PUT /api/approval-policy', 'POST /api/groups', 'PUT /api/groups/{key}', 'POST /api/documents', 'PUT /api/documents/{key}/settings'])
L156 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Approval Policy', 'operationId': 'approval_policy_api_approval_policy_get', 'responses': {'200': ...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'post' in {'get': {'summary': 'Groups', 'operationId': 'groups_api_groups_get', 'responses': {'200': {'description': 'Successful...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Group Edit', 'operationId': 'group_edit_api_groups__key__put', 'parameters': [{'name': 'key', 'in...stBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Group'}}}}, ...}}
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Doc New', 'operationId': 'doc_new_api_documents_post', 'requestBody': {'required': True, 'conten...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Doc Settings', 'operationId': 'doc_settings_api_documents__key__settings_put', 'parameters': [{'n...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Document'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('RouteSettings.auto_valuesは任意最大32件。' and ['auto-values'] and '閲覧承認省略の選択')
L158 entry["form_fields"] or entry["non_form_reason"] → (['auto-values'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/collection_limits115.cjs#auto-values', 'tests/e2e/flows/collection_limits115.cjs#[selection-count-po...limits115.cjs#[selection-count-group-once]', 'tests/e2e/flows/collection_limits115.cjs#[selection-count-group-cancel]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'auto-values' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[selection-count-policy-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[selection-count-policy-cancel]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[selection-count-group-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[selection-count-group-cancel]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('Revision/PersonalDraft attachments最大5、1件base64 700000以下、合計1MB、名1–100・重複不可。カバーは任意250KB、PNG内容はサーバー検査。既存添付は保持選択。' and ['cover-attachment', 'keep-files', 'files'] and 'カバー・添付')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or '生成IMPORT_LIMITS/COVER_MAX_BYTESと添付PII保護。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/editor_limits115.cjs#[editor-file-before-publication]', 'tests/e2e/flows/editor_limits115.cjs#[edito...s/e2e/flows/cover_input115.cjs#[cover-server-', 'tests/e2e/flows/cover_input115.cjs#[cover-server-rejected-no-change]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[editor-file-before-publication]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[editor-file-before-draft]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[editor-cover-before-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'cover_attachment' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst sample = "iVBORw0KGgoAAAANSUhEUg...or(".reader-cover").count(),0);\n    return guideCapture?keys.slice(1):keys;\n  } finally {await actor.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[cover-server-' in 'const assert=require("node:assert/strict");\nconst {deflateSync}=require("node:zlib");\nfunction crc32(data){\n let c...ver-rejected-no-change]");\n }\n assert.deepEqual(attempted,["malformed","dimension"]);\n};\nmodule.exports.png=png;\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[cover-server-rejected-no-change]' in 'const assert=require("node:assert/strict");\nconst {deflateSync}=require("node:zlib");\nfunction crc32(data){\n let c...ver-rejected-no-change]");\n }\n assert.deepEqual(attempted,["malformed","dimension"]);\n};\nmodule.exports.png=png;\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/groups', 'PUT /api/groups/{key}', 'POST /api/documents', 'PUT /api/documents/{key}/settings'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'get': {'summary': 'Groups', 'operationId': 'groups_api_groups_get', 'responses': {'200': {'description': 'Successful...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Group Edit', 'operationId': 'group_edit_api_groups__key__put', 'parameters': [{'name': 'key', 'in...stBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Group'}}}}, ...}}
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Doc New', 'operationId': 'doc_new_api_documents_post', 'requestBody': {'required': True, 'conten...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Doc Settings', 'operationId': 'doc_settings_api_documents__key__settings_put', 'parameters': [{'n...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Document'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('Group/Document.viewer最大32、承認経路最大32・各200字、request_access事前承認boolean初期false。' and ['viewers', 'step-order', 'access-order', 'read-mode'] and '閲覧範囲・文書公開設定')
L158 entry["form_fields"] or entry["non_form_reason"] → (['viewers', 'step-order', 'access-order'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/collection_limits115.cjs#viewers', 'tests/e2e/flows/document_guard115.cjs#[document-guard-no-write]'...s115.cjs#[legacy-route-length-kept]', 'tests/e2e/flows/legacy_route_bounds115.cjs#[legacy-route-server-rejected]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'viewers' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[document-guard-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[selection-count-group-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[selection-count-group-cancel]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[legacy-route-length-kept]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[legacy-route-server-rejected]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[legacy-route-choice-cancel-no-write]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[legacy-route-saved-readback]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/votes'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Vote', 'operationId': 'vote_api_documents__key__votes_post', 'parameters': [{'name': 'key', 'in'...estBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Vote'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/documents/{key}/votes：差戻し時だけUIで理由1–200字必須、承認時は省略。' and ['vote-reason'] and '公開承認の差戻し')
L158 entry["form_fields"] or entry["non_form_reason"] → (['vote-reason'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/review_diff145.cjs#vote-reason', 'tests/e2e/flows/review_diff145.cjs#[review-return-reason-keeps-tex...ows/review_diff145.cjs#[return-reason-retained]', 'tests/e2e/flows/review_diff145.cjs#[return-reason-retry-once]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'vote-reason' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[review-return-reason-keeps-text]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[review-return-reason-before-request]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[return-reason-unavailable]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[return-reason-retained]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[return-reason-retry-once]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[return-reason-cancelled]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function returnCancel(page,reason,getState,votePa...請版・段階を保持");\n  assert.deepEqual(sends,[],"[return-cancel-no-request]");\n }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[return-cancel-preserves-request]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function returnCancel(page,reason,getState,votePa...請版・段階を保持");\n  assert.deepEqual(sends,[],"[return-cancel-no-request]");\n }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[return-cancel-no-request]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function returnCancel(page,reason,getState,votePa...請版・段階を保持");\n  assert.deepEqual(sends,[],"[return-cancel-no-request]");\n }finally{page.off("request",observe);}\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('Revision題名1–200、節1–50、見出し1–200、節1–8000、本文50000UTF8バイト。PersonalDraftは節未完成を許容し本文50000UTF8。属性任意32、理由任意1–200。' and ['title', 'body', 'doc-metadata', 'revision-reason'] and '直接編集・個人下書き')
L158 entry["form_fields"] or entry["non_form_reason"] → (['title', 'body', 'doc-metadata', 'revision-reason'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/editor_limits115.cjs#[editor-section-before-request]', 'tests/e2e/flows/editor_limits115.cjs#[editor... 'tests/e2e/flows/collection_limits115.cjs#doc-metadata', 'tests/e2e/flows/draft_feedback145.cjs#revision-reason', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[editor-section-before-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[editor-unfinished-draft-once]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[editor-publication-corrected-once]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[personal-draft-byte-limit]' in 'const assert = require("node:assert/strict");\nconst {mkdir} = require("node:fs/promises");\nconst {join} = require("...ound,label);\n  assert.equal(stop.border,stop.foreground,label);\n  assert.ok(main.focus && neutral.focus,label);\n}\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'doc-metadata' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'revision-reason' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...\n    assert.deepEqual(issues,[],"プレビューと下書き保存の表示で公開・保存中・失敗を区別");\n  } finally {\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[metadata-publication-before-request]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...on,...values}=previous;\n   await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[metadata-publication-readback]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...on,...values}=previous;\n   await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[publication-503-all-input-retained]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...(await page.getByRole("dialog",{name:"公開内容を確認"}).isVisible(),false);\n return response.request().postDataJSON();\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[publication-503-no-business-change]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...(await page.getByRole("dialog",{name:"公開内容を確認"}).isVisible(),false);\n return response.request().postDataJSON();\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[publication-503-corrected-same-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Doc New', 'operationId': 'doc_new_api_documents_post', 'requestBody': {'required': True, 'conten...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/documents：所属プロジェクト1件必須。未所属は選べない。 作成確定後に一覧詳細取得に失敗した場合は同一IDの再取得のみ、別プロジェクト・経路では明示拒否する。送信結果が不明なら文書一覧を確認してから再試行を明示選択し、取消なら入力保持・送信0。' and ['project'] and '文書作成')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or 'Document.projectの必須選択を所属情報で制限。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#project', 'tests/e2e/flows/document_guard115.cjs#project', 'tests/e2e/flows/legacy_route_bounds...js#[create-post-503-no-persist]', 'tests/e2e/flows/document_guard115.cjs#[create-uncertain-retry-cancel-no-post]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'project' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'project' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[document-create-cancel-list]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[document-create-cancel-no-write]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[create-post-503-no-persist]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[create-uncertain-retry-cancel-no-post]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[create-known-commit-one-document]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[create-changed-project-no-repeat]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[create-changed-conditions-no-repeat]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[create-known-commit-retry-no-post]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[create-known-commit-retry-no-additional-document]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[create-new-form-normal-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[create-forbidden-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[create-access-lost-no-repeat]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/organization-changes/preview', 'POST /api/organization-changes'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Preview Change', 'operationId': 'preview_change_api_organization_changes_preview_post', 'request...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Commit Change', 'operationId': 'commit_change_api_organization_changes_post', 'requestBody': {'c...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/organization-changes/preview, /organization-changes：action五択、target必須1–200、移管時だけparent必須、確認票と一致。' and ['change-action', 'change-target', 'change-parent'] and '組織管理変更')
L158 entry["form_fields"] or entry["non_form_reason"] → (['change-target'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/operation_evidence94.cjs#change-parent', 'tests/e2e/flows/org_delete_actions116.cjs#[org-action-clea...tests/test_governance.py#apply(wiki, command, initial[', 'tests/test_governance.py#apply(wiki, command, current[', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'change-parent' in 'const assert = require("node:assert/strict");\n\n// 他の試験が使う所属には触れない。初回の申請と、移管だけに使う別の組織を用意する。\nmodule.exports = async ...t.name);\n  assert.equal(await parent.inputValue(),department.id);\n  await capture("94-transfer-saved",parent);\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[org-action-clearance]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function orgDangerActions(page, confirm, canc...served.ring && observed.hit && observed.fits,\n    "[org-action-clearance] "+label+" "+JSON.stringify(observed));\n}\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[org-transfer-no-mutation]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[org-transfer-required]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'apply(wiki, command, initial[' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n...il, "外部非公開"))\n    assert all(secret not in caplog.text for secret in (email, peer_email, "外部非公開", "旧主体限定", "別人限定"))\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'apply(wiki, command, current[' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n...il, "外部非公開"))\n    assert all(secret not in caplog.text for secret in (email, peer_email, "外部非公開", "旧主体限定", "別人限定"))\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'apply(wiki, alternate, stale[' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n...il, "外部非公開"))\n    assert all(secret not in caplog.text for secret in (email, peer_email, "外部非公開", "旧主体限定", "別人限定"))\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'role-mismatch' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n...il, "外部非公開"))\n    assert all(secret not in caplog.text for secret in (email, peer_email, "外部非公開", "旧主体限定", "別人限定"))\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[organization-change-failure-no-state-change]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function organizationChangeRetry(page,endpoint,co...alue(),command.parent);\n  assert.equal(await page.getByRole("button",{name:"変更を確定",exact:true}).count(),0);\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'readChange' in 'const assert = require("node:assert/strict");\n\n// 他の試験が使う所属には触れない。初回の申請と、移管だけに使う別の組織を用意する。\nmodule.exports = async ...t.name);\n  assert.equal(await parent.inputValue(),department.id);\n  await capture("94-transfer-saved",parent);\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['PUT /api/profile'])
L156 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'My Profile', 'operationId': 'my_profile_api_profile_get', 'parameters': [{'name': 'contact', 'in'...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('PUT /api/profile：氏名/表示名1–200、既存値の変更はexpected版一致。' and ['my-name', 'my-display'] and '本人プロフィール')
L158 entry["form_fields"] or entry["non_form_reason"] → (['my-name', 'my-display'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/profile_input115.cjs#[profile-oversize-no-update]', 'tests/e2e/flows/profile_cancel116.cjs#my-displa...lict111.cjs#[profile-contact-keeps-dirty]', 'tests/e2e/flows/profile_conflict111.cjs#[profile-contact-read-only]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[profile-oversize-no-update]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function profileInputs(browser, origin, guide...ame);\n    assert.equal(await display.inputValue(),goodDisplay);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'my-display' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function profileCancel(page, capture) {\n  co...y {\n    page.off("dialog",decide);\n    page.off("request",record);\n    await page.setViewportSize(size);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[profile-conflict-keep-input]' in 'const assert = require("node:assert/strict");\n\n// ACCESS-043: 同一利用者の別タブから古い入力を保存しても、先の保存は失われない。\nmodule.exports = a...deCapture(second,"100-profile-contact-unconfirmed",unconfirmed);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[profile-conflict-no-overwrite]' in 'const assert = require("node:assert/strict");\n\n// ACCESS-043: 同一利用者の別タブから古い入力を保存しても、先の保存は失われない。\nmodule.exports = a...deCapture(second,"100-profile-contact-unconfirmed",unconfirmed);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[profile-contact-keeps-dirty]' in 'const assert = require("node:assert/strict");\n\n// ACCESS-043: 同一利用者の別タブから古い入力を保存しても、先の保存は失われない。\nmodule.exports = a...deCapture(second,"100-profile-contact-unconfirmed",unconfirmed);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[profile-contact-read-only]' in 'const assert = require("node:assert/strict");\n\n// ACCESS-043: 同一利用者の別タブから古い入力を保存しても、先の保存は失われない。\nmodule.exports = a...deCapture(second,"100-profile-contact-unconfirmed",unconfirmed);\n  } finally {\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[profile-dirty-cancel]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function profileCancel(page, capture) {\n  co...y {\n    page.off("dialog",decide);\n    page.off("request",record);\n    await page.setViewportSize(size);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[profile-no-update]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function profileCancel(page, capture) {\n  co...y {\n    page.off("dialog",decide);\n    page.off("request",record);\n    await page.setViewportSize(size);\n  }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/invitations'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Invite Member', 'operationId': 'invite_member_api_invitations_post', 'requestBody': {'content': ...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/invitations：メール形式最大254・氏名・表示名1–200の全必須。 合成ブラウザー応答・模擬招待サービスによる保存照合。実メール配送はこの試験の対象外。' and ['invite-email', 'invite-name', 'invite-display_name'] and '利用者招待')
L158 entry["form_fields"] or entry["non_form_reason"] → (['invite-email', 'invite-name', 'invite-display_name'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/invitation115.cjs#[invite-required-marker]', 'tests/e2e/flows/invitation115.cjs#[invite-format]', 't...invitation115.cjs#[invite-over-limit-before-request]', 'tests/e2e/flows/invitation115.cjs#[invite-boundary-once]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[invite-required-marker]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[invite-format]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[invite-no-mutation]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[invite-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[invite-over-limit-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[invite-boundary-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'test_directory_invitation' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n...il, "外部非公開"))\n    assert all(secret not in caplog.text for secret in (email, peer_email, "外部非公開", "旧主体限定", "別人限定"))\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'function.invoke.assert_not_called()' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n...il, "外部非公開"))\n    assert all(secret not in caplog.text for secret in (email, peer_email, "外部非公開", "旧主体限定", "別人限定"))\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'assert json.loads(function.invoke.call_args.kwargs' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n...il, "外部非公開"))\n    assert all(secret not in caplog.text for secret in (email, peer_email, "外部非公開", "旧主体限定", "別人限定"))\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/groups', 'PUT /api/groups/{key}'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'get': {'summary': 'Groups', 'operationId': 'groups_api_groups_get', 'responses': {'200': {'description': 'Successful...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Group Edit', 'operationId': 'group_edit_api_groups__key__put', 'parameters': [{'name': 'key', 'in...stBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Group'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST/PUT /api/groups：name/kind必須1–200、リーダー1–64、メンバー0–1000、各1–200。新規の親種別/権限限定、既存kind/parent不変、非管理者本人リーダー必須。' and ['kind', 'name', 'parent', 'leaders', 'members'] and '組織作成・変更')
L158 entry["form_fields"] or entry["non_form_reason"] → (['kind', 'name', 'leaders', 'members'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/organization_inputs115.cjs#[org-parent-candidates]', 'tests/e2e/flows/organization_inputs115.cjs#[or...15.cjs#[group-cancel-avoids-writes]', 'tests/e2e/flows/organization_inputs115.cjs#[org-existing-parent-retained]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[org-parent-candidates]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[org-parent-immutable]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[org-self-leader-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[org-self-leader-corrected]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[group-cancel-avoids-writes]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, guideCapture) => {\n  const title = "入...   }\n    await require("./dictionary_edit115.cjs")(page);\n\n  } finally {\n    page.off("request",watch);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[org-existing-parent-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[org-existing-self-leader-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[org-existing-self-leader-corrected]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[hidden-parent-not-in-visible-groups]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function hiddenParent(page,api,child,parent){\n a...nt("部署"),"PUT",{\n   label:previous.label,visibility:previous.visibility,expected:current.generation,\n  });\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[hidden-parent-name-protected]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function hiddenParent(page,api,child,parent){\n a...nt("部署"),"PUT",{\n   label:previous.label,visibility:previous.visibility,expected:current.generation,\n  });\n }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[hidden-parent-retains-id]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function hiddenParent(page,api,child,parent){\n a...nt("部署"),"PUT",{\n   label:previous.label,visibility:previous.visibility,expected:current.generation,\n  });\n }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/groups', 'PUT /api/groups/{key}'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'get': {'summary': 'Groups', 'operationId': 'groups_api_groups_get', 'responses': {'200': {'description': 'Successful...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Group Edit', 'operationId': 'group_edit_api_groups__key__put', 'parameters': [{'name': 'key', 'in...stBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Group'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('Group.aliases/keywords/exclusionsは任意各32、要素1–200字。分類値にだけ表示・送信。' and ['aliases', 'keywords', 'exclusions'] and '属性値の辞書')
L158 entry["form_fields"] or entry["non_form_reason"] → (['aliases', 'keywords', 'exclusions'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#[group-dictionary-bound]', 'tests/e2e/portal.cjs#[group-dictionary-item-bound]', 'tests/e2e/flo...cjs#[dictionary-edit-cancel-readback]', 'tests/e2e/flows/dictionary_edit115.cjs#[dictionary-edit-corrected-once]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[group-dictionary-bound]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[group-dictionary-item-bound]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[dictionary-edit-bound-retained]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function dictionaryEdit(page){\n const origin=new..."入力を中止",exact:true}).click();\n  await panel.waitFor({state:"hidden"});\n }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[dictionary-edit-before-request]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function dictionaryEdit(page){\n const origin=new..."入力を中止",exact:true}).click();\n  await panel.waitFor({state:"hidden"});\n }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[dictionary-edit-cancel-readback]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function dictionaryEdit(page){\n const origin=new..."入力を中止",exact:true}).click();\n  await panel.waitFor({state:"hidden"});\n }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[dictionary-edit-corrected-once]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function dictionaryEdit(page){\n const origin=new..."入力を中止",exact:true}).click();\n  await panel.waitFor({state:"hidden"});\n }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[dictionary-edit-saved-readback]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function dictionaryEdit(page){\n const origin=new..."入力を中止",exact:true}).click();\n  await panel.waitFor({state:"hidden"});\n }finally{page.off("request",observe);}\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/approval-preview'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Approval Preview', 'operationId': 'approval_preview_api_documents__key__approval_preview_post', ...red': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/ApprovalPreview-Input'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/documents/{key}/approval-preview: 申請者IDは1–200文字、本人または管理者。試行は設定や版を保存しない。' and ['approval-preview-applicant'] and '文書承認経路の試行')
L158 entry["form_fields"] or entry["non_form_reason"] → (['approval-preview-applicant'])
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/approval_preview105.cjs#approval-preview-applicant', 'tests/test_approval_preview.py#approval_previe...licant-boundary-domain-rejected]', 'tests/e2e/flows/approval_preview_input115.cjs#[preview-applicant-correction-only]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'approval-preview-applicant' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function approvalPreview(browser, portal, cap...\n      } finally {\n        await context.close();\n      }\n    }\n  } finally {\n    await seed.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'approval_preview' in 'from pathlib import Path\n\nfrom packages.backend.src.api import app, principal\nfrom packages.database.src.store imp...and original_revision["votes"] == []\n        assert db.get("doc", doc["id"])["published"] == published["published"]\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[preview-applicant-bound-retained]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function approvalPreviewInput(page,resource,getSt...icant-correction-only]");\n  assert.deepEqual(await getState(),before);\n }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[preview-applicant-before-request]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function approvalPreviewInput(page,resource,getSt...icant-correction-only]");\n  assert.deepEqual(await getState(),before);\n }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[preview-applicant-boundary-domain-rejected]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function approvalPreviewInput(page,resource,getSt...icant-correction-only]");\n  assert.deepEqual(await getState(),before);\n }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[preview-applicant-correction-only]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function approvalPreviewInput(page,resource,getSt...icant-correction-only]");\n  assert.deepEqual(await getState(),before);\n }finally{page.off("request",observe);}\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['PUT /api/approval-policy', 'PUT /api/groups/{key}', 'PUT /api/documents/{key}/settings', 'POST /api/documents/{key}/approval-preview'])
L156 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Approval Policy', 'operationId': 'approval_policy_api_approval_policy_get', 'responses': {'200': ...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Group Edit', 'operationId': 'group_edit_api_groups__key__put', 'parameters': [{'name': 'key', 'in...stBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Group'}}}}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Doc Settings', 'operationId': 'doc_settings_api_documents__key__settings_put', 'parameters': [{'n...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Document'}}}}, ...}}
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Approval Preview', 'operationId': 'approval_preview_api_documents__key__approval_preview_post', ...red': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/ApprovalPreview-Input'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('順次／構造化PlanStageを別々に検証。段階最大32、段階ID一意・担当・先行・適用/除外条件それぞれを検証し循環・未知担当を拒否。無効化時は既存経路を変更しない。' and ['方式', '{key}-{index}-id', 'assignee', 'after', 'when_any', 'unless_any', ...] and '全体・組織・文書の並列承認経路')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or '構造化経路をフォームから生成し、グラフ行の検査をapproval_uiとAPIで共有。テンプレートの5入力名も静的列挙。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/approval_graph105.cjs#data-graph-field', 'tests/e2e/flows/approval_graph_layers105.cjs#data-graph-fi..._bounds115.cjs#[graph-assignee-bound]', 'tests/e2e/flows/graph_input_bounds115.cjs#[graph-predecessor-duplicate]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'data-graph-field' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function approvalGraph(browser, portal, captu...s,access_steps:policy.access_steps,auto_values:policy.auto_values||[],\n    });\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'data-graph-field' in 'const assert = require("node:assert/strict");\n\n// 実際の全体設定・部署設定から継承した並列経路を文書で試行し、旧申請を別経路で確定させない。\nmodule.exports = a...   await policy(original.steps,original.access_steps,original.auto_values||[]);\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'test_parallel_access_graph' in 'import json\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.backend.src.api import app, principal\nfrom p... snapshot(tmp_path)\n    assert cast(0, "joint", old_version + 2)[0] == 409\n    assert snapshot(tmp_path) == before\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[graph-id-bound]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[graph-assignee-bound]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[graph-predecessor-duplicate]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[graph-predecessor-unknown]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[graph-condition-bound-' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[graph-corrected-input-still-unsaved]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[graph-stage-count-bound]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[graph-stage-count-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[graph-stage-count-restored]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'boundGroups,true' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function approvalGraph(browser, portal, captu...s,access_steps:policy.access_steps,auto_values:policy.auto_values||[],\n    });\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'page,panel,"read-order"' in 'const assert = require("node:assert/strict");\n\n// 実際の全体設定・部署設定から継承した並列経路を文書で試行し、旧申請を別経路で確定させない。\nmodule.exports = a...   await policy(original.steps,original.access_steps,original.auto_values||[]);\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'page,panel,"access-order"' in 'const assert = require("node:assert/strict");\n\n// 実際の全体設定・部署設定から継承した並列経路を文書で試行し、旧申請を別経路で確定させない。\nmodule.exports = a...   await policy(original.steps,original.access_steps,original.auto_values||[]);\n    await fixture.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[graph-disabled-retains-stored]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[graph-disabled-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function approvalGraph(browser, portal, captu...s,access_steps:policy.access_steps,auto_values:policy.auto_values||[],\n    });\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'test_joint_graph_native_off_transition' in 'import json\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.backend.src.api import app, principal\nfrom p... snapshot(tmp_path)\n    assert cast(0, "joint", old_version + 2)[0] == 409\n    assert snapshot(tmp_path) == before\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/votes', 'POST /api/access-requests/{key}/votes'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Vote', 'operationId': 'vote_api_documents__key__votes_post', 'parameters': [{'name': 'key', 'in'...estBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Vote'}}}}, ...}}
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Access Vote', 'operationId': 'access_vote_api_access_requests__key__votes_post', 'parameters': [...y': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/AccessVote'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('実行時に現在許可された段階IDから選ぶ。未選択や古い申請・許可外の段階は拒否。' and ['{key}（判断する承認段階）'] and '承認実行段階の選択')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or '投票可能な段階から候補を生成し実APIのstageに渡す。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/approval_graph105.cjs#stage', 'tests/test_approval_graph.py#test_parallel_access_graph', 'tests/e2e/..._selection_cancel115.cjs#[graph-stage-selection-cancelled]', 'tests/e2e/flows/approval_graph105.cjs#/access-requests/'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'stage' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function approvalGraph(browser, portal, captu...s,access_steps:policy.access_steps,auto_values:policy.auto_values||[],\n    });\n    await context.close();\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'test_parallel_access_graph' in 'import json\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.backend.src.api import app, principal\nfrom p... snapshot(tmp_path)\n    assert cast(0, "joint", old_version + 2)[0] == 409\n    assert snapshot(tmp_path) == before\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[graph-stage-selection-cancelled]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function stageSelectionCancel(page,selection,chos...pEqual(sends,[]);\n    await selection.selectOption(chosen);\n  }finally{\n    page.off("request",observe);\n  }\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '/access-requests/' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function approvalGraph(browser, portal, captu...s,access_steps:policy.access_steps,auto_values:policy.auto_values||[],\n    });\n    await context.close();\n  }\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('表名1–200、行1–1000、列1–100、文書に属する表ID、配置の整合、表計算全体100 KB以内。変換列の選択は候補表の現在内容に対応。本文と表を同一版/個人下書きに保存。 Markdown変換は行1–1000・列1–100・5,000セル・各値8,000コードポイントを検査。' and ['native-book（隠し正本）', 'native-name', 'native-rows', 'native-columns', 'native-candidate', 'native-numeric', ...] and '本文へのネイティブ表計算挿入・変換')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or '隠し正本と書出し欄・候補選択は生成契約外のローカル構造であり、APIではWorkbookと本文の整合を検証。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_tables.cjs#native-name', 'tests/test_native_spreadsheets.py#workbook', 'tests/e2e/native_grid189.cj...rid189.cjs#[native-create-axis-before-request]', 'tests/e2e/native_grid189.cjs#[native-boundaries-http-readback]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'native-name' in 'const assert=require("node:assert/strict");\nconst { chromium }=require("playwright");\n\nconst port=process.env.FUMI...ngth\n    }));\n  } finally {await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'workbook' in '"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""\n\nimport copy\nimport json\n\nimport pytest\nfrom fastapi.testclient...: latest["sequence"],\n            },\n        ).status_code\n        == 409\n    )\n    assert database() == before\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-name-codepoint-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-name-codepoint-boundary]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-create-axis-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-boundaries-http-readback]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'maximum = new_table' in '"""#188: 原文の指定表だけを安全に表計算へ置き換える。"""\n\nimport copy\n\nimport pytest\n\nfrom packages.frontend.src.web_app.native_table...\n    original = copy.deepcopy(table)\n    assert "|**日本語**|001|3|" in markdown(table)\n    assert table == original\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-max-axes-created]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-max-axes-http-readback]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '5,000セル' in '"""#188: 原文の指定表だけを安全に表計算へ置き換える。"""\n\nimport copy\n\nimport pytest\n\nfrom packages.frontend.src.web_app.native_table...\n    original = copy.deepcopy(table)\n    assert "|**日本語**|001|3|" in markdown(table)\n    assert table == original\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-markdown-axes-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-markdown-cell-bound-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-markdown-invalid-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-markdown-oversize-no-persist]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-markdown-oversize-undo]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-markdown-corrected-http-readback]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('入力型は文字列/数値。行列IDとシート参照の一意性・寸法1–2000px・固定範囲・最大件数を検証し、表計算正本と本文を同じ保存契約へ渡す。' and ['grid-sheet', 'grid-value', 'grid-value-kind', 'grid-size-row/column', 'grid-frozen-row/column'] and '表計算セル・行列・固定範囲編集')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or 'グリッドの編集欄はローカル編集操作、Workbookの型付き契約を利用。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_grid189.cjs#grid-value', 'tests/test_native_grid.py#grid', 'tests/e2e/native_grid189.cjs#[native-gr...e/native_grid189.cjs#[native-grid-number-boundary]', 'tests/e2e/native_grid189.cjs#[native-grid-freeze-retained]', ...])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'grid-value' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'grid' in '"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""\n\nimport copy\n\nimport pytest\n\nfrom packages.backend.src.spreadsheet impor...s"][1]["frozen"] = True\n    with pytest.raises(ValueError, match="先頭から"):\n        Workbook.model_validate(invalid)\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-grid-codepoint-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-grid-codepoint-boundary]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-grid-number-boundary]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-grid-freeze-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-boundaries-http-readback]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-max-axes-rejection-unchanged]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-max-axes-http-readback]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '5000セルは編集モデル' in '"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""\n\nimport copy\n\nimport pytest\n\nfrom packages.backend.src.spreadsheet impor...s"][1]["frozen"] = True\n    with pytest.raises(ValueError, match="先頭から"):\n        Workbook.model_validate(invalid)\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-markdown-oversize-no-persist]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-markdown-corrected-http-readback]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L153 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L156 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L156 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L157 entry["contract"] and entry["inputs"] and entry["screens"] → ('文字列または数値を選択し本文の同じセルIDへ反映。未確定時は保存・切替を拒否し、取消で元の値、行列位置を維持。' and ['動的セル入力', '入力の型'] and '本文内の表計算セル編集')
L158 entry["form_fields"] or entry["non_form_reason"] → ([] or 'DOMヘルパーで動的に作成する編集部品。Workbookの型付き契約を用いる。')
L159 isinstance(entry["remaining"], list) → True
L160 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_grid189.cjs#inlineInput', 'tests/e2e/native_grid189.cjs#inlineIme', 'tests/e2e/native_grid189.cjs#[.../native_grid189.cjs#[native-boundaries-http-readback]', 'tests/e2e/native_grid189.cjs#[native-inline-number-boundary]'])
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'inlineInput' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → 'inlineIme' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-inline-codepoint-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-inline-codepoint-boundary]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-boundaries-http-readback]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L163 path.startswith("tests/") → True
L164 observation in Path(path).read_text() → '[native-inline-number-boundary]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function nativeGrid189(browser, origin, width, ...ets[0].cells.length,100);\n    assert.deepEqual(writes,["PUT","PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L103 key is not None → Constant(value='example', kind=None) is not None
L103 key is not None → Constant(value='example', kind=None) is not None
L103 key is not None → Constant(value='another', kind=None) is not None
L103 key is not None → BinOp(left=Constant(value='period-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L103 key is not None → BinOp(left=Constant(value='period-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L103 key is not None → Constant(value='input', kind=None) is not None
L103 key is not None → Constant(value='contenteditable', kind=None) is not None
L103 key is not None → Constant(value='追加入力', kind=None) is not None
L186 sum(direct.values()) == 3 → 3 == 3
```
