# CloudFrontは画面を非公開S3から配信し、APIは専用オリジンにHTTPSで転送する。

検査項目 `tests/architecture/test_infrastructure.py::test_portal_origins`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L250 site["OriginAccessControlId"] and "S3OriginConfig" in site → ({'Fn::GetAtt': ['PortalOrigin1S3OriginAccessControl8908121C', 'Id']} and 'S3OriginConfig' in {'DomainName': {'Fn::GetAtt': ['SiteE53D7754', 'RegionalDomainName']}, 'Id': 'FumitsugiPortalOrigin193C144D2', 'Origin...: {'Fn::GetAtt': ['PortalOrigin1S3OriginAccessControl8908121C', 'Id']}, 'S3OriginConfig': {'OriginAccessIdentity': ''}})
L251 config["DefaultCacheBehavior"]["ViewerProtocolPolicy"] == "redirect-to-https" → 'redirect-to-https' == 'redirect-to-https'
L253 api["ViewerProtocolPolicy"] == "https-only" → 'https-only' == 'https-only'
L255 origin["CustomOriginConfig"]["OriginProtocolPolicy"] == "https-only" → 'https-only' == 'https-only'
L260 header["HeaderValue"] == backend["Properties"]["Environment"]["Variables"]["ORIGIN_SECRET"] → {'Fn::Join': ...tring:::}}']]} == {'Fn::Join': ...tring:::}}']]}
```
