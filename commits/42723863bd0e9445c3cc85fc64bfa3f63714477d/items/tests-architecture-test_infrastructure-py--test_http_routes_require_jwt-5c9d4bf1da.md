# 業務APIの全経路はJWT認証とopenidスコープを要求し、コード交換とログアウトだけを別経路に置く。

検査項目 `tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L266 routes → {'ApiANYapiproxy48D28B00': {'Type': 'AWS::ApiGatewayV2::Route', 'Properties': {'ApiId': {'Ref': 'ApiF70053CD'}, 'Autho...['', ['integrations/', {...}]]}}, 'Metadata': {'FumitsugiConstruct': 'Fumitsugi/Api/DELETE--login--session/Resource'}}}
L272 properties["AuthorizationType"] == "JWT" → 'JWT' == 'JWT'
L273 "openid" in properties["AuthorizationScopes"] → 'openid' in ['openid']
L274 properties["AuthorizerId"]["Ref"] in template.find_resources("AWS::ApiGatewayV2::Authorizer") → 'ApiIdentity8244F574' in {'ApiIdentity8244F574': {'Type': 'AWS::ApiGatewayV2::Authorizer', 'Properties': {'ApiId': {'Ref': 'ApiF70053CD'}, 'Aut...Att': ['Users0A0EEA89', 'ProviderURL']}}, ...}, 'Metadata': {'FumitsugiConstruct': 'Fumitsugi/Api/Identity/Resource'}}}
L270 properties.get("AuthorizationType", "NONE") == "NONE" → 'NONE' == 'NONE'
L270 properties.get("AuthorizationType", "NONE") == "NONE" → 'NONE' == 'NONE'
```
