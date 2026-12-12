# 業務APIの全経路はJWT認証とopenidスコープを要求し、コード交換とログアウトだけを別経路に置く。

検査項目 `tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L126 routes → {'ApiANYapiproxy48D28B00': {'Type': 'AWS::ApiGatewayV2::Route', 'Properties': {'ApiId': {'Ref': 'ApiF70053CD'}, 'Autho...horizationType': 'NONE', 'RouteKey': 'DELETE /login/session', 'Target': {'Fn::Join': ['', ['integrations/', {...}]]}}}}
L132 properties["AuthorizationType"] == "JWT" → 'JWT' == 'JWT'
L133 "openid" in properties["AuthorizationScopes"] → 'openid' in ['openid']
L134 properties["AuthorizerId"]["Ref"] in template.find_resources("AWS::ApiGatewayV2::Authorizer") → 'ApiIdentity8244F574' in {'ApiIdentity8244F574': {'Type': 'AWS::ApiGatewayV2::Authorizer', 'Properties': {'ApiId': {'Ref': 'ApiF70053CD'}, 'Aut...n': {'Audience': [{'Ref': 'UsersBrowser427D6876'}], 'Issuer': {'Fn::GetAtt': ['Users0A0EEA89', 'ProviderURL']}}, ...}}}
L130 properties.get("AuthorizationType", "NONE") == "NONE" → 'NONE' == 'NONE'
L130 properties.get("AuthorizationType", "NONE") == "NONE" → 'NONE' == 'NONE'
```
