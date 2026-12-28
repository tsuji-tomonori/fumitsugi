# ログイン元でコードを交換したときだけ画面専用Cookieを発行し、更新資格はブラウザーに返さない。

検査項目 `tests/test_operations.py::test_browser_session_exchange`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L168 result["statusCode"] == 200 and json.loads(result["body"]) == {"access_token": "[非表示]"} → (200 == 200 and {'access_token': '[非表示]'} == {'access_token': '[非表示]'}
L169 (
        sessions.proof("sample") in result["cookies"][0]
        and "Secure; HttpOnly; SameSite=Strict" in result["cookies"][0]
    ) → ('d9863f2b41a8913a483e5d6449e7ee8da7bd0a6a011ff31b5c9e6f22b340bcc0' in '__Host-fumitsugi-session=d9863f2b41a8913a483e5d6449e7ee8da7bd0a6a011ff31b5c9e6f22b340bcc0; Path=/; Secure; HttpOnly; SameSite=Strict' and 'Secure; HttpOnly; SameSite=Strict' in '__Host-fumitsugi-session=d9863f2b41a8913a483e5d6449e7ee8da7bd0a6a011ff31b5c9e6f22b340bcc0; Path=/; Secure; HttpOnly; SameSite=Strict')
L173 parse_qs(response.call_args.args[0].data.decode())["redirect_uri"] == ["https://wiki.example/"] → ['https://wiki.example/'] == ['https://wiki.example/']
L174 sessions.handler({**event, "headers": {}}, None)["statusCode"] == 403 → 403 == 403
L176 sessions.handler({**event, "body": body}, None)["statusCode"] == 400 → 400 == 400
L176 sessions.handler({**event, "body": body}, None)["statusCode"] == 400 → 400 == 400
L176 sessions.handler({**event, "body": body}, None)["statusCode"] == 400 → 400 == 400
L178 sessions.handler(event, None)["statusCode"] == 503 → 503 == 503
L185 sessions.handler(event, None)["statusCode"] == status → 401 == 401
L185 sessions.handler(event, None)["statusCode"] == status → 503 == 503
L185 sessions.handler(event, None)["statusCode"] == status → 503 == 503
L187 "Max-Age=0" in sessions.handler(event, None)["cookies"][0] → 'Max-Age=0' in '__Host-fumitsugi-session=; Path=/; Secure; HttpOnly; SameSite=Strict; Max-Age=0'
L189 sessions.handler(event, None)["statusCode"] == 405 → 405 == 405
```
