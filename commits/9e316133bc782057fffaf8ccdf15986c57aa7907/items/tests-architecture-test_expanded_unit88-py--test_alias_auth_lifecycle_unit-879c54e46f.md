# 配備前後の公開版・切戻し床と検証利用者の一時作成・削除を隔離したSDKとHTTP境界で検査する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_alias_auth_lifecycle_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L5953 url == "https://fixture.cloudfront.net/release.json?run=12" and timeout == 20 → ('https://fixt...e.json?run=12' == 'https://fixt...e.json?run=12'
L5959 (
        current["release_sha"] == source
        and current["approval_graph_floor"] is current["native_spreadsheet_floor"] is None
    ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L5963 set(current["functions"]) == {"Api", "Worker", "Encoder"} → {'Api', 'Encoder', 'Worker'} == {'Api', 'Encoder', 'Worker'}
L5964 current["functions"]["Api"]["reader_contract"] == contract and "fixture-not-public" not in json.dumps(
        current
    ) → ('041f30abca9c...7640deae85d17' == '041f30abca9c...7640deae85d17'
L5970 alias_history.snapshot(first=True) == {"release_sha": None, "functions": {}} → {'release_sha...unctions': {}} == {'release_sha...unctions': {}}
期待した例外 ClientError → An error occurred (ValidationError) when calling the DescribeStacks operation: Stack does not exist
期待した例外 ClientError → An error occurred (AccessDenied) when calling the DescribeStacks operation: not permitted
期待した例外 ClientError → An error occurred (ValidationError) when calling the DescribeStacks operation: wrong input
期待した例外 ValueError → 公開入口を確認してください。
期待した例外 ValueError → 公開入口を確認してください。
期待した例外 ValueError → 公開入口を確認してください。
L5953 url == "https://fixture.cloudfront.net/release.json?run=12" and timeout == 20 → ('https://fixt...e.json?run=12' == 'https://fixt...e.json?run=12'
期待した例外 ValueError → 公開中の共同互換性床を特定できません。
L5953 url == "https://fixture.cloudfront.net/release.json?run=12" and timeout == 20 → ('https://fixt...e.json?run=12' == 'https://fixt...e.json?run=12'
L5998 alias_history.snapshot()["approval_graph_floor"] == {} → {} == {}
期待した例外 ValueError → 切戻し先の関数版を一意に特定できません。
期待した例外 ValueError → 公開版が一致しません。
期待した例外 ValueError → 公開中のapproval_graphの読取り形式を確認できません。
期待した例外 ValueError → 公開中のapproval_graphの有効化状態を確認できません。
期待した例外 ValueError → 公開中APIの共同読取り契約を確認できません。
期待した例外 ValueError → 公開中のnative_spreadsheetの有効化証跡を確認できません。
L6020 "approval_graph_format" not in alias_history.collect(cfn, functions, source)["functions"]["Api"] → 'approval_graph_format' not in {'version': '9', 'source_sha': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'code_sha256': 'fixture-hash', 'native_spreadsheet_format': 2, ...}
期待した例外 ValueError → 関数の配備元が一致しません。
期待した例外 ValueError → 関数の配備元が一致しません。
期待した例外 ValueError → 本番で検証した版が一致しません。
L6031 alias_history.verified(old, current, source, {"Api": 9}, "12")["verified"] == current → {'release_sha..._floor': None} == {'release_sha..._floor': None}
L5953 url == "https://fixture.cloudfront.net/release.json?run=12" and timeout == 20 → ('https://fixt...e.json?run=12' == 'https://fixt...e.json?run=12'
L6047 json.loads((storage / "previous.json").read_text()) == current → {'approval_gr...aaaaaaaaaaaa'} == {'release_sha..._floor': None}
L5953 url == "https://fixture.cloudfront.net/release.json?run=12" and timeout == 20 → ('https://fixt...e.json?run=12' == 'https://fixt...e.json?run=12'
L6051 saved["verified"] == saved["rollback"] == current and saved["production_run"] == "12" → ({'approval_gr...aaaaaaaaaaaa'} == {'release_sha..._floor': None}
L6052 all(name in (tmp_path / "summary").read_text() for name in function_names) → True
L5953 url == "https://fixture.cloudfront.net/release.json?run=12" and timeout == 20 → ('https://fixt...e.json?run=12' == 'https://fixt...e.json?run=12'
L6055 "初回" in (tmp_path / "summary").read_text() → '初回' in '直前の検証済み配備と関数別の切戻し先\n\n| 関数 | 直前の版 | 直前の配備SHA | 現在の版 |\n|---|---:|---|---:|\n| Api | 9 | aaaaaaaaaaaaaaaaaaaaaaaaaaaaa...備SHA | 現在の版 |\n|---|---:|---|---:|\n| Api | 初回 | None | 9 |\n| Worker | 初回 | None | 9 |\n| Encoder | 初回 | None | 9 |\n'
L5953 url == "https://fixture.cloudfront.net/release.json?run=12" and timeout == 20 → ('https://fixt...e.json?run=12' == 'https://fixt...e.json?run=12'
L6085 json.loads((storage / "verified.json").read_text())["lifecycle"] == receipt → {'checks': ['...s': None, ...} == {'sha': 'aaaa...d': True, ...}
L5953 url == "https://fixture.cloudfront.net/release.json?run=12" and timeout == 20 → ('https://fixt...e.json?run=12' == 'https://fixt...e.json?run=12'
期待した例外 ValueError → 表計算の本番検証が必要です。
L5953 url == "https://fixture.cloudfront.net/release.json?run=12" and timeout == 20 → ('https://fixt...e.json?run=12' == 'https://fixt...e.json?run=12'
期待した例外 ValueError → 実配備した表計算の有効化設定が異なります。
L5953 url == "https://fixture.cloudfront.net/release.json?run=12" and timeout == 20 → ('https://fixt...e.json?run=12' == 'https://fixt...e.json?run=12'
期待した例外 ValueError → 本番検証のSHAまたは検査集合が一致しません。
L5953 url == "https://fixture.cloudfront.net/release.json?run=12" and timeout == 20 → ('https://fixt...e.json?run=12' == 'https://fixt...e.json?run=12'
L6132 proof["native_grant"] == gate and proof["lifecycle"] == receipt → ({'deployment'...h', ...}, ...} == {'deployment'...e85d17'}, ...}
L6133 proof["verified"]["functions"]["Api"]["native_release_run"] == 12 → 12 == 12
L6141 kwargs["FunctionName"] == "identity-function" → 'identity-function' == 'identity-function'
L6156 args == ["node", "tests/e2e/authenticated.cjs", program["PortalUrl"]] → ['node', 'tes...oudfront.net'] == ['node', 'tes...oudfront.net']
L6157 (
            json.loads(kwargs["input"]) == identity
            and kwargs["text"]
            and kwargs["check"]
            and kwargs["timeout"] == 240
        ) → ({'username': ... 'fixture-id'} == {'username': ... 'fixture-id'}
L6141 kwargs["FunctionName"] == "identity-function" → 'identity-function' == 'identity-function'
L6148 payload["id"] == identity["id"] → 'fixture-id' == 'fixture-id'
L6169 [p["action"] for p in payloads] == ["create", "remove"] and payloads[0]["run"] == payloads[1]["run"] → (['create', 'remove'] == ['create', 'remove']
L6170 payloads[0]["run"].startswith("12-3-") and len(payloads[0]["run"]) == 37 → (True and 37 == 37)
L6141 kwargs["FunctionName"] == "identity-function" → 'identity-function' == 'identity-function'
L6156 args == ["node", "tests/e2e/authenticated.cjs", program["PortalUrl"]] → ['node', 'tes...oudfront.net'] == ['node', 'tes...oudfront.net']
L6157 (
            json.loads(kwargs["input"]) == identity
            and kwargs["text"]
            and kwargs["check"]
            and kwargs["timeout"] == 240
        ) → ({'username': ... 'fixture-id'} == {'username': ... 'fixture-id'}
L6141 kwargs["FunctionName"] == "identity-function" → 'identity-function' == 'identity-function'
L6148 payload["id"] == identity["id"] → 'fixture-id' == 'fixture-id'
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/authenticated.cjs', 'https://fixture.cloudfront.net']' returned non-zero exit status 1.
L6174 [p["action"] for p in payloads[-2:]] == ["create", "remove"] → ['create', 'remove'] == ['create', 'remove']
L6141 kwargs["FunctionName"] == "identity-function" → 'identity-function' == 'identity-function'
期待した例外 RuntimeError → 検証専用関数の処理に失敗しました。
L6179 payloads[-1]["action"] == "create" → 'create' == 'create'
L6141 kwargs["FunctionName"] == "identity-function" → 'identity-function' == 'identity-function'
L6156 args == ["node", "tests/e2e/authenticated.cjs", program["PortalUrl"]] → ['node', 'tes...oudfront.net'] == ['node', 'tes...oudfront.net']
L6157 (
            json.loads(kwargs["input"]) == identity
            and kwargs["text"]
            and kwargs["check"]
            and kwargs["timeout"] == 240
        ) → ({'username': ... 'fixture-id'} == {'username': ... 'fixture-id'}
L6141 kwargs["FunctionName"] == "identity-function" → 'identity-function' == 'identity-function'
L6148 payload["id"] == identity["id"] → 'fixture-id' == 'fixture-id'
L6184 [p["action"] for p in payloads[-2:]] == ["create", "remove"] and payloads[-2]["run"] == payloads[-1][
        "run"
    ] → (['create', 'remove'] == ['create', 'remove']
```
