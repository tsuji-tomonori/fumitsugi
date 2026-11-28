"""合成したCloudFormationで配信経路と業務データの保持を検証する。"""

import pytest
from aws_cdk import App, Environment
from aws_cdk.assertions import Template

from packages.infra.app import PortalStack


@pytest.fixture(scope="module")
def template(tmp_path_factory):
    work = tmp_path_factory.mktemp("synth")
    for asset in ("build/lambda", "build/encoder", "packages/frontend/dist"):
        directory = work / asset
        directory.mkdir(parents=True)
        (directory / "asset.txt").write_text(asset, encoding="utf-8")
    with pytest.MonkeyPatch.context() as patch:
        patch.chdir(work)
        app = App(outdir=str(work / "cdk.out"))
        stack = PortalStack(app, "PortalTest", env=Environment(account="111111111111", region="ap-northeast-1"))
        return Template.from_stack(stack)


def test_portal_origins(template):
    """CloudFrontは画面を非公開S3から配信し、APIは専用オリジンにHTTPSで転送する。"""
    [distribution] = template.find_resources("AWS::CloudFront::Distribution").values()
    config = distribution["Properties"]["DistributionConfig"]
    origins = {o["Id"]: o for o in config["Origins"]}
    site = origins[config["DefaultCacheBehavior"]["TargetOriginId"]]
    assert site["OriginAccessControlId"] and "S3OriginConfig" in site
    assert config["DefaultCacheBehavior"]["ViewerProtocolPolicy"] == "redirect-to-https"
    [api] = [b for b in config["CacheBehaviors"] if b["PathPattern"] == "api/*"]
    assert api["ViewerProtocolPolicy"] == "https-only"
    origin = origins[api["TargetOriginId"]]
    assert origin["CustomOriginConfig"]["OriginProtocolPolicy"] == "https-only"
    [header] = [h for h in origin["OriginCustomHeaders"] if h["HeaderName"].lower() == "x-fumitsugi-origin"]
    [backend] = template.find_resources(
        "AWS::Lambda::Function", {"Properties": {"Handler": "packages.backend.src.api.handler"}}
    ).values()
    assert header["HeaderValue"] == backend["Properties"]["Environment"]["Variables"]["ORIGIN_SECRET"]


def test_http_routes_require_jwt(template):
    """HTTP APIの全経路はJWT認証とopenidスコープを要求する。"""
    routes = template.find_resources("AWS::ApiGatewayV2::Route")
    assert routes
    for route in routes.values():
        properties = route["Properties"]
        assert properties["AuthorizationType"] == "JWT", properties["RouteKey"]
        assert "openid" in properties["AuthorizationScopes"], properties["RouteKey"]
        assert properties["AuthorizerId"]["Ref"] in template.find_resources("AWS::ApiGatewayV2::Authorizer")


def test_durable_storage(template):
    """文書とサイトのバケットを非公開かつ世代管理付きに保ち、削除時もデータを保持する。"""
    buckets = template.find_resources("AWS::S3::Bucket")
    assert len(buckets) >= 2
    for bucket in buckets.values():
        props = bucket["Properties"]
        assert bucket["DeletionPolicy"] == "Retain"
        assert props["VersioningConfiguration"]["Status"] == "Enabled"
        assert props["PublicAccessBlockConfiguration"] == dict.fromkeys(
            ("BlockPublicAcls", "BlockPublicPolicy", "IgnorePublicAcls", "RestrictPublicBuckets"), True
        )
    [cluster] = template.find_resources("AWS::DSQL::Cluster").values()
    assert cluster["DeletionPolicy"] == "Retain"
    assert cluster["Properties"]["DeletionProtectionEnabled"] is True
