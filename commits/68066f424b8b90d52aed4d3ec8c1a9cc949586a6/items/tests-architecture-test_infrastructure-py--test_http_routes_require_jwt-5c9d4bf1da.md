# HTTP APIの全経路はJWT認証とopenidスコープを要求する。

検査項目 `tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L54 routes → {'ApiANYapiproxy48D28B00': {'Type': 'AWS::ApiGatewayV2::Route', 'Properties': {'ApiId': {'Ref': 'ApiF70053CD'}, 'AuthorizationScopes': ['openid'], 'AuthorizationType': 'JWT', 'AuthorizerId': {'Ref': 'ApiIdentity8244F574'}, ...}}}
L57 properties["AuthorizationType"] == "JWT" → 'JWT' == 'JWT'
L58 "openid" in properties["AuthorizationScopes"] → 'openid' in ['openid']
L59 properties["AuthorizerId"]["Ref"] in template.find_resources("AWS::ApiGatewayV2::Authorizer") → 'ApiIdentity8244F574' in {'ApiIdentity8244F574': {'Type': 'AWS::ApiGatewayV2::Authorizer', 'Properties': {'ApiId': {'Ref': 'ApiF70053CD'}, 'Aut...n': {'Audience': [{'Ref': 'UsersBrowser427D6876'}], 'Issuer': {'Fn::GetAtt': ['Users0A0EEA89', 'ProviderURL']}}, ...}}}
```
