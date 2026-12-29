# 入口の生成秘密値への参照と、設定不良時も認証入口で拒否する実HTTP境界を独立照合する。

検査項目 `tests/architecture/test_infrastructure.py::test_synthetic_origin_secret_binding`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2169 resources[secret]["Type"] == "AWS::SecretsManager::Secret" → 'AWS::SecretsManager::Secret' == 'AWS::SecretsManager::Secret'
L2170 resources[secret]["Properties"]["GenerateSecretString"] == {"ExcludePunctuation": True} → {'ExcludePunctuation': True} == {'ExcludePunctuation': True}
L2191 env(resources, api)["ORIGIN_SECRET"] == env(resources, login)["ORIGIN_SECRET"] == canonical → {'Fn::Join': ...tring:::}}']]} == {'Fn::Join': ...tring:::}}']]}
L2192 header(resources)["HeaderValue"] == canonical → {'Fn::Join': ...tring:::}}']]} == {'Fn::Join': ...tring:::}}']]}
L2196 verify(known, original, source, 1, original) == known → {'source': {'...aluated', ...} == {'source': {'...aluated', ...}
期待した例外 ValueError → 合成構成の不一致: 入口秘密値の動的参照
期待した例外 ValueError → 合成構成の不一致: 入口秘密値の動的参照
期待した例外 ValueError → 合成構成の不一致: 入口秘密値の動的参照
期待した例外 ValueError → 合成構成の不一致: 入口秘密値の動的参照
期待した例外 ValueError → 合成構成の不一致: AWS::SecretsManager::Secretへの参照
期待した例外 ValueError → 合成構成の不一致: AWS::SecretsManager::Secretへの参照
期待した例外 ValueError → 合成構成の不一致: 入口秘密値の動的参照
期待した例外 ValueError → 合成構成の不一致: 入口秘密値の動的参照
期待した例外 ValueError → 合成構成の不一致: AWS::SecretsManager::Secretへの参照
期待した例外 ValueError → 合成構成の不一致: AWS::SecretsManager::Secretへの参照
期待した例外 ValueError → 合成構成の不一致: AWS::SecretsManager::Secretへの参照
期待した例外 ValueError → 合成構成の不一致: AWS::SecretsManager::Secretへの参照
期待した例外 ValueError → 合成構成の不一致: 入口秘密値の生成設定
期待した例外 ValueError → 合成構成の不一致: 入口秘密値の生成設定
期待した例外 ValueError → 合成構成の不一致: 入口秘密値の生成設定
期待した例外 ValueError → 合成構成の不一致: 入口秘密値の生成設定
期待した例外 ValueError → 合成構成の不一致: 入口の専用ヘッダーとログインの秘密値参照
期待した例外 ValueError → 合成構成の不一致: 入口の専用ヘッダーとログインの秘密値参照
期待した例外 ValueError → 合成構成の不一致: 入口の専用ヘッダーとログインの秘密値参照
期待した例外 ValueError → 合成構成の不一致: 入口の専用ヘッダーとログインの秘密値参照
L2244 plan(other, source["sha"])["origin_secret"] == "OtherGeneratedSecret" → 'OtherGeneratedSecret' == 'OtherGeneratedSecret'
期待した例外 ValueError → 合成試験と配布構成の参照が不一致です。
L2248 known["scope"] == "synthetic only; production G6 not evaluated" → 'synthetic on...not evaluated' == 'synthetic on...not evaluated'
L2249 "IAM・Secrets Manager" in known["not_executed"] → 'IAM・Secrets Manager' in {'CloudFront・API Gateway・Cognito': '構成参照とHTTPイベントで代替。実配信、JWT署名、ネットワークは未実行', 'Aurora DSQL': 'sqliteの独立DBで代替。DSQLの並行性・認証...Sの可視性・再受信・隔離移送と直接ハンドラー実行。実関数の起動・配信・再配信・隔離移送は未実行', 'IAM・Secrets Manager': 'ロールの必要な構成権限と合成秘密値を照合。AWSの実効権限・秘密解決は未実行', ...}
L477 self._host_task is not None → <Task pending name='Task-125' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-125' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-125' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-125' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-125' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-125' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-125' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-125' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-125' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-125' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-125' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L2265 handler_event("actor", "/api/me")["statusCode"] == 200 → 200 == 200
L2266 handler_event("actor", "/api/me", entry=False)["statusCode"] == 403 → 403 == 403
L2267 db_snapshot() == baseline → [] == []
L2280 api_result == writing == {"statusCode": 403, "body": ""} → {'statusCode'...3, 'body': ''} == {'statusCode'...3, 'body': ''}
L2293 reply["statusCode"] == 403 and "cookies" not in reply → (403 == 403 and 'cookies' not in {'statusCode': 403, 'headers': {'content-type': 'application/json', 'cache-control': 'no-store'}, 'body': '{"detail": "\\u63a5\\u7d9a\\u5143\\u3092\\u78ba\\u8a8d\\u3057\\u3066\\u304f\\u3060\\u3055\\u3044\\u3002"}'})
L2293 reply["statusCode"] == 403 and "cookies" not in reply → (403 == 403 and 'cookies' not in {'statusCode': 403, 'headers': {'content-type': 'application/json', 'cache-control': 'no-store'}, 'body': '{"detail": "\\u63a5\\u7d9a\\u5143\\u3092\\u78ba\\u8a8d\\u3057\\u3066\\u304f\\u3060\\u3055\\u3044\\u3002"}'})
L2294 db_snapshot() == baseline → [] == []
L2280 api_result == writing == {"statusCode": 403, "body": ""} → {'statusCode'...3, 'body': ''} == {'statusCode'...3, 'body': ''}
L2293 reply["statusCode"] == 403 and "cookies" not in reply → (403 == 403 and 'cookies' not in {'statusCode': 403, 'headers': {'content-type': 'application/json', 'cache-control': 'no-store'}, 'body': '{"detail": "\\u63a5\\u7d9a\\u5143\\u3092\\u78ba\\u8a8d\\u3057\\u3066\\u304f\\u3060\\u3055\\u3044\\u3002"}'})
L2293 reply["statusCode"] == 403 and "cookies" not in reply → (403 == 403 and 'cookies' not in {'statusCode': 403, 'headers': {'content-type': 'application/json', 'cache-control': 'no-store'}, 'body': '{"detail": "\\u63a5\\u7d9a\\u5143\\u3092\\u78ba\\u8a8d\\u3057\\u3066\\u304f\\u3060\\u3055\\u3044\\u3002"}'})
L2294 db_snapshot() == baseline → [] == []
L2280 api_result == writing == {"statusCode": 403, "body": ""} → {'statusCode'...3, 'body': ''} == {'statusCode'...3, 'body': ''}
L2293 reply["statusCode"] == 403 and "cookies" not in reply → (403 == 403 and 'cookies' not in {'statusCode': 403, 'headers': {'content-type': 'application/json', 'cache-control': 'no-store'}, 'body': '{"detail": "\\u63a5\\u7d9a\\u5143\\u3092\\u78ba\\u8a8d\\u3057\\u3066\\u304f\\u3060\\u3055\\u3044\\u3002"}'})
L2293 reply["statusCode"] == 403 and "cookies" not in reply → (403 == 403 and 'cookies' not in {'statusCode': 403, 'headers': {'content-type': 'application/json', 'cache-control': 'no-store'}, 'body': '{"detail": "\\u63a5\\u7d9a\\u5143\\u3092\\u78ba\\u8a8d\\u3057\\u3066\\u304f\\u3060\\u3055\\u3044\\u3002"}'})
L2294 db_snapshot() == baseline → [] == []
L2280 api_result == writing == {"statusCode": 403, "body": ""} → {'statusCode'...3, 'body': ''} == {'statusCode'...3, 'body': ''}
L2293 reply["statusCode"] == 403 and "cookies" not in reply → (403 == 403 and 'cookies' not in {'statusCode': 403, 'headers': {'content-type': 'application/json', 'cache-control': 'no-store'}, 'body': '{"detail": "\\u63a5\\u7d9a\\u5143\\u3092\\u78ba\\u8a8d\\u3057\\u3066\\u304f\\u3060\\u3055\\u3044\\u3002"}'})
L2293 reply["statusCode"] == 403 and "cookies" not in reply → (403 == 403 and 'cookies' not in {'statusCode': 403, 'headers': {'content-type': 'application/json', 'cache-control': 'no-store'}, 'body': '{"detail": "\\u63a5\\u7d9a\\u5143\\u3092\\u78ba\\u8a8d\\u3057\\u3066\\u304f\\u3060\\u3055\\u3044\\u3002"}'})
L2294 db_snapshot() == baseline → [] == []
L2297 handler({"headers": {}}, None) == {"statusCode": 403, "body": ""} → {'statusCode'...3, 'body': ''} == {'statusCode'...3, 'body': ''}
L2299 reply["statusCode"] == 403 and "cookies" not in reply → (403 == 403 and 'cookies' not in {'statusCode': 403, 'headers': {'content-type': 'application/json', 'cache-control': 'no-store'}, 'body': '{"detail": "\\u63a5\\u7d9a\\u5143\\u3092\\u78ba\\u8a8d\\u3057\\u3066\\u304f\\u3060\\u3055\\u3044\\u3002"}'})
L2301 handler({"headers": {"x-fumitsugi-origin": None}}, None) == {"statusCode": 403, "body": ""} → {'statusCode'...3, 'body': ''} == {'statusCode'...3, 'body': ''}
L477 self._host_task is not None → <Task pending name='Task-126' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3...-packages/mangum/protocols/http.py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181]> is not None
L477 self._host_task is not None → <Task pending name='Task-126' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-126' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-126' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-126' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-126' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-126' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-126' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-126' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-126' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L477 self._host_task is not None → <Task pending name='Task-126' coro=<HTTPCycle.run() running at /home/runner/work/fumitsugi/fumitsugi/.venv/lib/python3....py:58> cb=[_run_until_complete_cb() at /usr/lib/python3.14/asyncio/base_events.py:181, <1 more>, WorkerThread.stop()]> is not None
L2302 handler_event("actor", "/api/me")["statusCode"] == 200 → 200 == 200
L2303 db_snapshot() == baseline → [] == []
```
