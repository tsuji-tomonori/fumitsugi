"""合成したCloudFormationで配信経路と業務データの保持を検証する。"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from aws_cdk.assertions import Template


def synthesize(work, pins=None):
    for asset in ("build/lambda", "build/encoder", "packages/frontend/dist"):
        directory = work / asset
        directory.mkdir(parents=True)
        (directory / "asset.txt").write_text(asset, encoding="utf-8")
    (work / "build/dsql-layer.zip").write_bytes(b"fixture")
    env = {
        **os.environ,
        "CDK_OUTDIR": str(work / "cdk.out"),
        "CDK_DEFAULT_ACCOUNT": "111111111111",
        "CDK_DEFAULT_REGION": "ap-northeast-1",
    }
    script = Path(__file__).resolve().parents[2] / "packages/infra/app.py"
    if pins is not None:
        copied = work / "packages/infra/app.py"
        copied.parent.mkdir(parents=True)
        shutil.copyfile(script, copied)
        (work / "deploy").mkdir()
        (work / "deploy/rollback.json").write_text(json.dumps(pins), encoding="utf-8")
        script = copied
    subprocess.run([sys.executable, str(script)], cwd=work, env=env, check=True)
    output = work / "cdk.out/Fumitsugi.template.json"
    return Template.from_json(json.loads(output.read_text(encoding="utf-8")))


@pytest.fixture(scope="module")
def template(tmp_path_factory):
    return synthesize(tmp_path_factory.mktemp("synth"))


def test_individual_rollback(tmp_path):
    """索引処理を過去の版に固定しても、HTTP APIと推論は各自の最新公開版に追随する。"""
    template = synthesize(tmp_path, {"Worker": 3})
    aliases = template.find_resources("AWS::Lambda::Alias")
    for key, alias in aliases.items():
        version = alias["Properties"]["FunctionVersion"]
        if key.startswith("WorkerLive"):
            assert version == "3"
        else:
            assert "Fn::GetAtt" in version
    assert len(aliases) == 3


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
    """業務APIの全経路はJWT認証とopenidスコープを要求し、コード交換とログアウトだけを別経路に置く。"""
    routes = template.find_resources("AWS::ApiGatewayV2::Route")
    assert routes
    for route in routes.values():
        properties = route["Properties"]
        if properties["RouteKey"] in {"POST /login/session", "DELETE /login/session"}:
            assert properties.get("AuthorizationType", "NONE") == "NONE"
            continue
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


def test_releases_and_errors(template):
    """API・索引・推論の公開版を個別に保持し、業務関数の障害だけを専用通知先へ転送する。"""
    aliases = template.find_resources("AWS::Lambda::Alias")
    versions = template.find_resources("AWS::Lambda::Version")
    assert len(aliases) == len(versions) == 3
    assert all(value["DeletionPolicy"] == "Retain" for value in versions.values())
    assert all(item["Properties"]["Name"] == "live" for item in aliases.values())
    [mapping] = template.find_resources("AWS::Lambda::EventSourceMapping").values()
    assert mapping["Properties"]["FunctionName"]["Ref"] in aliases
    integrations = template.find_resources("AWS::ApiGatewayV2::Integration").values()
    assert any(item["Properties"]["IntegrationUri"].get("Ref") in aliases for item in integrations)
    [subscription] = template.find_resources("AWS::Logs::SubscriptionFilter").values()
    group = subscription["Properties"]["LogGroupName"]
    functions = [item["Properties"] for item in template.find_resources("AWS::Lambda::Function").values()]
    business = [f for f in functions if f.get("LoggingConfig", {}).get("LogGroup") == group]
    assert len(business) == 5 and all(f["LoggingConfig"]["LogFormat"] == "JSON" for f in business)
    assert template.find_resources("AWS::SNS::Topic")
    assert not any(f["Handler"].endswith(".notify") for f in business)
