# CloudFrontは画面を非公開S3から配信し、APIは専用オリジンにHTTPSで転送する。

検査項目 `tests/architecture/test_infrastructure.py::test_portal_origins`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L38 site["OriginAccessControlId"] and "S3OriginConfig" in site → ({'Fn::GetAtt': ['PortalOrigin1S3OriginAccessControl8908121C', 'Id']} and 'S3OriginConfig' in {'DomainName': {'Fn::GetAtt': ['SiteE53D7754', 'RegionalDomainName']}, 'Id': 'FumitsugiPortalOrigin193C144D2', 'Origin...: {'Fn::GetAtt': ['PortalOrigin1S3OriginAccessControl8908121C', 'Id']}, 'S3OriginConfig': {'OriginAccessIdentity': ''}})
L39 config["DefaultCacheBehavior"]["ViewerProtocolPolicy"] == "redirect-to-https" → 'redirect-to-https' == 'redirect-to-https'
L41 api["ViewerProtocolPolicy"] == "https-only" → 'https-only' == 'https-only'
L43 origin["CustomOriginConfig"]["OriginProtocolPolicy"] == "https-only" → 'https-only' == 'https-only'
L48 header["HeaderValue"] == backend["Properties"]["Environment"]["Variables"]["ORIGIN_SECRET"] → {'Fn::Join': ...tring:::}}']]} == {'Fn::Join': ...tring:::}}']]}
```
