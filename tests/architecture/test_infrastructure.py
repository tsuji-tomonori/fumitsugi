"""合成したCloudFormationで配信経路と業務データの保持を検証する。"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from aws_cdk.assertions import Template


def prepare_synthesis(work):
    from packages.infra.approval_graph_floor import reader_sources

    root = Path(__file__).resolve().parents[2]
    for asset in ("build/lambda", "build/encoder", "packages/frontend/dist"):
        directory = work / asset
        directory.mkdir(parents=True)
        (directory / "asset.txt").write_text(asset, encoding="utf-8")
    (work / "build/dsql-layer.zip").write_bytes(b"fixture")
    for filename in reader_sources(root):
        destination = work / "build/lambda" / filename
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / filename, destination)


def synthesize(work, pins=None):
    prepare_synthesis(work)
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
        shutil.copytree(script.parents[1] / "tools/ci/cognito", work / "packages/tools/ci/cognito")
        shutil.copyfile(script, copied)
        shutil.copyfile(script.with_name("approval_graph_floor.py"), copied.with_name("approval_graph_floor.py"))
        (work / "deploy").mkdir()
        shutil.copyfile(script.parents[2] / "deploy/approval-graph.json", work / "deploy/approval-graph.json")
        shutil.copyfile(
            script.parents[2] / "deploy/native-spreadsheet.json", work / "deploy/native-spreadsheet.json"
        )
        (work / "deploy/rollback.json").write_text(json.dumps(pins), encoding="utf-8")
        script = copied
    subprocess.run([sys.executable, str(script)], cwd=work, env=env, check=True)
    output = work / "cdk.out/Fumitsugi.template.json"
    return Template.from_json(json.loads(output.read_text(encoding="utf-8")))


def test_infra_in_process(tmp_path, monkeypatch, expected_error):
    """合成した実テンプレートから固定版・配備元を確かめ、不正な指定では合成を拒否する。"""
    from aws_cdk import App, Environment

    from packages.infra.app import PortalStack
    from packages.infra.approval_graph_floor import reader_contract

    prepare_synthesis(tmp_path)
    monkeypatch.delenv("GITHUB_SHA", raising=False)
    monkeypatch.delenv("VERIFIED_COMMIT", raising=False)
    scope = Environment(account="111111111111", region="ap-northeast-1")
    pins = tmp_path / "pins.json"
    pins.write_text(json.dumps({"Worker": 3}), encoding="utf-8")

    def stack(index, **options):
        app = App(outdir=str(tmp_path / f"assembly-{index}"))
        return PortalStack(app, "Fumitsugi", env=scope, asset_root=tmp_path, **options)

    graph_default = tmp_path / "graph-default.json"
    graph_default.write_text(json.dumps({"enabled": False, "floor": None, "activation_run": None}))
    native_default = tmp_path / "native-default.json"
    native_default.write_text(json.dumps({"enabled": False, "floor": None, "activation_run": None}))
    default = Template.from_stack(stack("default", graph_file=graph_default, native_file=native_default))
    assert len(default.find_resources("AWS::Lambda::Version")) == 3
    [api_default] = [
        row["Properties"]["Environment"]["Variables"]
        for row in default.find_resources("AWS::Lambda::Function").values()
        if row["Properties"]["Handler"] == "packages.backend.src.api.handler"
    ]
    assert api_default["FUMITSUGI_APPROVAL_GRAPH_FORMAT"] == "1"
    assert api_default["FUMITSUGI_APPROVAL_GRAPH_ENABLED"] == "0"
    assert default.to_json()["Outputs"]["ApprovalGraphFloor"]["Value"] == "null"
    assert default.to_json()["Outputs"]["NativeSpreadsheetFloor"]["Value"] == "null"
    assert api_default["FUMITSUGI_NATIVE_SPREADSHEET_FORMAT"] == "2"
    assert api_default["FUMITSUGI_SHARED_READER_SHA256"] == reader_contract(tmp_path / "build/lambda")
    assert api_default["FUMITSUGI_NATIVE_SPREADSHEETS"] == "0"
    assert (
        api_default["FUMITSUGI_APPROVAL_GRAPH_ACTIVATION_RUN"]
        == api_default["FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN"]
        == "0"
    )
    graph_file = tmp_path / "graph.json"
    floor = {
        "version": 9,
        "source_sha": "c" * 40,
        "production_run": 17,
        "reader_contract": reader_contract(tmp_path / "build/lambda"),
    }
    graph_file.write_text(json.dumps({"floor": floor, "enabled": True, "activation_run": 18}))
    native_file = tmp_path / "native.json"
    native_file.write_text(json.dumps({"floor": floor, "enabled": False, "activation_run": None}))
    active = Template.from_stack(stack("graph", graph_file=graph_file, native_file=native_file))
    [api_active] = [
        row["Properties"]["Environment"]["Variables"]
        for row in active.find_resources("AWS::Lambda::Function").values()
        if row["Properties"]["Handler"] == "packages.backend.src.api.handler"
    ]
    assert api_active["FUMITSUGI_APPROVAL_GRAPH_ENABLED"] == "1"
    assert api_active["FUMITSUGI_APPROVAL_GRAPH_ACTIVATION_RUN"] == "18"
    assert json.loads(active.to_json()["Outputs"]["ApprovalGraphFloor"]["Value"]) == floor
    assert json.loads(active.to_json()["Outputs"]["NativeSpreadsheetFloor"]["Value"]) == floor
    assert api_active["FUMITSUGI_NATIVE_SPREADSHEETS"] == "0"
    native_file.write_text(json.dumps({"floor": floor, "enabled": True, "activation_run": 18}))
    with expected_error(ValueError, match="本番編集"):
        stack("native-not-ready", graph_file=graph_file, native_file=native_file)
    native_file.write_text(json.dumps({"floor": floor, "enabled": False, "activation_run": None}))
    graph_file.write_text(json.dumps({"floor": floor, "enabled": False, "activation_run": None}))
    graph_pins = tmp_path / "graph-pins.json"
    graph_pins.write_text(json.dumps({"Api": 9}))
    fallback = Template.from_stack(
        stack("graph-pin", graph_file=graph_file, native_file=native_file, pins_file=graph_pins)
    )
    assert json.loads(fallback.to_json()["Outputs"]["ApprovalGraphFloor"]["Value"]) == floor
    assert json.loads(fallback.to_json()["Outputs"]["NativeSpreadsheetFloor"]["Value"]) == floor
    [pinned_api] = [
        row["Properties"]
        for key, row in fallback.find_resources("AWS::Lambda::Alias").items()
        if key.startswith("ApiLive")
    ]
    assert pinned_api["FunctionVersion"] == "9"
    graph_pins.write_text(json.dumps({"Api": 8}))
    with expected_error(ValueError, match="互換性床"):
        stack("graph-pin-too-old", graph_file=graph_file, native_file=native_file, pins_file=graph_pins)
    source = "a" * 40
    monkeypatch.setenv("VERIFIED_COMMIT", source)
    template = Template.from_stack(stack("pinned", pins_file=pins))
    aliases = template.find_resources("AWS::Lambda::Alias")
    pinned = [alias for name, alias in aliases.items() if name.startswith("WorkerLive")]
    assert len(pinned) == 1 and pinned[0]["Properties"]["FunctionVersion"] == "3"
    functions = template.find_resources("AWS::Lambda::Function")
    sources = [
        r["Properties"].get("Environment", {}).get("Variables", {}).get("FUMITSUGI_SOURCE_SHA")
        for r in functions.values()
    ]
    assert sources.count(source) == 3

    monkeypatch.setenv("VERIFIED_COMMIT", "invalid")
    with expected_error(ValueError, match="配備元SHA"):
        stack("invalid-sha", pins_file=pins)
    monkeypatch.delenv("VERIFIED_COMMIT")
    for index, data in enumerate(([], {"Other": 3}, {"Worker": True}, {"Worker": 0}, {"Worker": 1, "Api": 2})):
        pins.write_text(json.dumps(data), encoding="utf-8")
        with expected_error(ValueError, match="版番号"):
            stack(f"invalid-pins-{index}", pins_file=pins)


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
    [layer] = [
        key
        for key, value in template.find_resources("AWS::Lambda::LayerVersion").items()
        if "python3.14" in value["Properties"].get("CompatibleRuntimes", [])
        and value.get("DeletionPolicy") == "Retain"
    ]
    for fn in template.find_resources("AWS::Lambda::Function").values():
        props = fn["Properties"]
        connects = "DSQL_HOST" in props.get("Environment", {}).get("Variables", {})
        assert ({"Ref": layer} in props.get("Layers", [])) == connects, props["Handler"]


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
    assert any(f["Handler"] == "packages.backend.src.directory.provision" for f in business)
    assert len(business) == 6 and all(f["LoggingConfig"]["LogFormat"] == "JSON" for f in business)
    assert template.find_resources("AWS::SNS::Topic")
    assert not any(f["Handler"].endswith(".notify") for f in business)


def test_log_inventory_routes(template, tmp_path, expected_error, monkeypatch):
    """APIの全操作と配備先のログ経路を照合し、通知漏れ・再帰と配備設定の転載を防ぐ。"""
    from copy import deepcopy

    from fastapi.routing import APIRoute

    from packages.backend.src.api import app
    from packages.tools.log_inventory import gateway_functions, operation_functions, write_log_inventory

    source = template.to_json()
    spec = app.openapi()
    functions = {
        key: record["Properties"] for key, record in template.find_resources("AWS::Lambda::Function").items()
    }
    by_handler = {props["Handler"]: name for name, props in functions.items()}
    backend = by_handler["packages.backend.src.api.handler"]
    browser = by_handler["packages.backend.src.browser_session.handler"]
    reporter = by_handler["packages.backend.src.operations.notify"]
    routes = gateway_functions(source, functions)
    api = operation_functions(spec, routes)
    expected = {
        f"{method} {route.path}"
        for route in app.routes
        if isinstance(route, APIRoute) and route.include_in_schema
        for method in route.methods
    }
    assert set(api) == expected and len(api) >= 50
    assert set(api.values()) == {backend}
    assert routes == {
        "ANY /api/{proxy+}": backend,
        "POST /login/session": browser,
        "DELETE /login/session": browser,
    }
    assert operation_functions({"paths": {"/login/session": {"post": {}}}}, routes) == {
        "POST /login/session": browser
    }

    write_log_inventory(tmp_path, source, spec)
    file = tmp_path / "log-inventory.md"
    report = file.read_text(encoding="utf-8")
    assert all(f"| `{key}` | `{backend}` |" in report for key in expected)
    assert all(f"| `{name}` | `{props['Handler']}` |" in report for name, props in functions.items())
    assert (
        f"| `{reporter}` | `packages.backend.src.operations.notify` | 明示なし | 業務イベントなし | 対象外 |"
        in report
    )
    assert f"| `{backend}` | `packages.backend.src.api.handler` | JSON | `api`、`publication` | 対象 |" in report
    assert "| `POST /login/session` | `" + browser + "` |" in report
    assert all(term in report for term in ('$.level = "ERROR"', '$.record.status = "timeout"', "実環境"))
    clone = deepcopy(source)
    clone["Resources"][backend]["Properties"]["Environment"]["Variables"]["FIXTURE"] = "INTERNAL-TEST-ONLY"
    write_log_inventory(tmp_path, clone, spec)
    assert file.read_text(encoding="utf-8") == report and "INTERNAL-TEST-ONLY" not in report

    with expected_error(ValueError, match="ログ経路が不明"):
        operation_functions({"paths": {"/orphan": {"get": {}}}}, routes)
    with expected_error(ValueError, match="ログ経路が不明または重複"):
        operation_functions(spec, routes | {"GET /api/{proxy+}": backend})
    router = next(iter(template.find_resources("AWS::ApiGatewayV2::Route")))
    missing = deepcopy(source)
    missing["Resources"][router]["Properties"]["Target"] = {"Ref": "missing"}
    with expected_error(ValueError, match="統合先を解決"):
        write_log_inventory(tmp_path, missing, spec)
    unlogged = deepcopy(source)
    del unlogged["Resources"][backend]["Properties"]["LoggingConfig"]
    with expected_error(ValueError, match="通知対象から外れ"):
        write_log_inventory(tmp_path, unlogged, spec)
    invalid_format = deepcopy(source)
    invalid_format["Resources"][backend]["Properties"]["LoggingConfig"]["LogFormat"] = "Text"
    with expected_error(ValueError, match="形式はJSON"):
        write_log_inventory(tmp_path, invalid_format, spec)
    recursive = deepcopy(source)
    recursive["Resources"][reporter]["Properties"]["LoggingConfig"] = functions[backend]["LoggingConfig"]
    with expected_error(ValueError, match="配送関数を通知元"):
        write_log_inventory(tmp_path, recursive, spec)

    # 型には残るが購読対象の辞書からだけ消えたイベントを、一覧の生成前に拒否する。
    from packages.tools.log_inventory import API_LOGS

    with monkeypatch.context() as catalog:
        catalog.delitem(API_LOGS, "packages.backend.src.worker.consume")
        with expected_error(ValueError, match="業務イベントの掲載先がありません。index"):
            write_log_inventory(tmp_path, source, spec)
    assert file.read_text(encoding="utf-8") == report

    # 配送開始が拒否された後、配送関数自身が出力したエラーを合成の購読経路に戻す。
    from base64 import b64encode
    from gzip import compress
    from unittest.mock import Mock

    import boto3
    from botocore.exceptions import ClientError

    from packages.backend.src.operations import notify

    subscriptions = [
        item["Properties"] for item in template.find_resources("AWS::Logs::SubscriptionFilter").values()
    ]
    operations_group = functions[backend]["LoggingConfig"]["LogGroup"]
    reporter_group = functions[reporter].get("LoggingConfig", {}).get("LogGroup") or {"default": reporter}
    delivery_client = Mock()
    delivery_client.start_execution.side_effect = ClientError(
        {"Error": {"Code": "ThrottlingException"}}, "StartExecution"
    )
    monkeypatch.setattr(boto3, "client", lambda *_args, **_kwargs: delivery_client)
    monkeypatch.setenv("AWS_REGION", "ap-northeast-1")
    monkeypatch.setenv("DELIVERY_ARN", "fixture-delivery")

    def route_error(group, item):
        # エラー種別は両方とも購読条件を満たす。違いは合成で解決したロググループだけ。
        notified = 0
        for subscription in subscriptions:
            if subscription["LogGroupName"] != group:
                continue
            assert subscription["DestinationArn"] == {"Fn::GetAtt": [reporter, "Arn"]}
            notified += 1
            body = {
                "messageType": "DATA_MESSAGE",
                "logGroup": json.dumps(group),
                "logStream": "fixture-stream",
                "logEvents": [
                    {
                        "id": item,
                        "timestamp": 1_000_000,
                        "message": json.dumps({"level": "ERROR", "requestId": item}),
                    }
                ],
            }
            notify({"awslogs": {"data": b64encode(compress(json.dumps(body).encode())).decode()}}, None)
        return notified

    with expected_error(ClientError, match="ThrottlingException"):
        route_error(operations_group, "00000000-0000-4000-a000-000000000001")
    assert delivery_client.start_execution.call_count == 1
    assert route_error(reporter_group, "00000000-0000-4000-a000-000000000002") == 0
    assert delivery_client.start_execution.call_count == 1


def test_smoke_identities(monkeypatch, expected_error):
    """環境に閉じた専用利用者を通知なしで作成し、この実行が作った本人だけを削除する。"""
    from unittest.mock import Mock

    from packages.tools.ci.cognito import index

    client = Mock()
    client.admin_create_user.return_value = {"User": {"Username": "subject"}}
    client.admin_get_user.return_value = {"Username": "subject"}
    monkeypatch.setenv("POOL", "test-pool")
    monkeypatch.setattr(index.boto3, "client", lambda _: client)
    event = {"run": "12-1-" + "a" * 32}
    result = index.handler({**event, "action": "create"}, None)
    args = client.admin_create_user.call_args.kwargs
    assert args["MessageAction"] == "SUPPRESS" and args["UserPoolId"] == "test-pool"
    assert args["Username"] == result["username"] and args["Username"].endswith("@example.invalid")
    with expected_error(ValueError):
        index.handler({**event, "action": "remove", "id": "other"}, None)
    with expected_error(ValueError):
        index.handler({"run": "other", "action": "remove"}, None)
    client.admin_delete_user.assert_not_called()
    assert index.handler({**event, "action": "remove", "id": result["id"]}, None) == {"removed": True}
    client.admin_delete_user.assert_called_once_with(UserPoolId="test-pool", Username=result["username"])


def test_smoke_authentication_wait():
    """未設定と本人確認失敗を区別し、本人確認成功後も初期描画を待ってから画面操作を許可する。"""
    program = """
    const assert = require("node:assert/strict");
    const {registered,totp} = require("./tests/e2e/authenticated.cjs");
    const url = "https://test.invalid/";
    (async () => {
      let status = 401, ready;
      const page = {waitForResponse: async match => {
        assert.ok(match({url:()=>url+"api/me"})); return {status:()=>status}; },
        locator: () => ({waitFor: () => new Promise(resolve=>{ready=resolve;})})};
      await assert.rejects(registered(page,url,async()=>{}), /本人確認/);
      assert.equal(ready, undefined);
      status = 200;
      let done = false;
      const result = registered(page,url,async()=>{}).then(()=>{ done = true; });
      await new Promise(resolve=>setImmediate(resolve));
      assert.equal(done, false);
      ready(); await result;
      assert.equal(done,true);
      assert.equal(totp("GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ",59000),"287082");
    })().catch(e=>{console.error(e);process.exitCode=1;});
    """
    assert subprocess.run(["node", "-e", program], check=True).returncode == 0
    missing = subprocess.run(["node", "tests/e2e/authenticated.cjs"], input="", capture_output=True, text=True)
    assert missing.returncode == 1 and "設定が不足" in missing.stderr


def test_smoke_cleanup(monkeypatch, expected_error):
    """認証の失敗時も一時利用者を片付け、実行情報や設定が欠けたときは利用者を作らない。"""
    import io
    from unittest.mock import Mock

    from packages.tools.ci.auth_smoke import check

    client = Mock()
    outputs = {"PortalUrl": "https://example.invalid/", "TestIdentityFunction": "fixture"}
    monkeypatch.delenv("GITHUB_RUN_ID", raising=False)
    with expected_error(KeyError):
        check(outputs, client)
    client.invoke.assert_not_called()
    monkeypatch.setenv("GITHUB_RUN_ID", "12")
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "1")
    client.invoke.side_effect = [
        {"Payload": io.BytesIO(b'{"id":"subject"}')},
        {"Payload": io.BytesIO(b'{"removed":true}')},
    ]
    monkeypatch.setattr(subprocess, "run", Mock(side_effect=subprocess.TimeoutExpired("browser", 240)))
    with expected_error(subprocess.TimeoutExpired):
        check(outputs, client)
    create, remove = [json.loads(c.kwargs["Payload"]) for c in client.invoke.call_args_list]
    assert create["action"] == "create" and remove == {"action": "remove", "id": "subject", "run": create["run"]}


def test_bucket_protection(template, expected_error):
    """全バケットで用途・暗号化・TLSを検査し、公開入口・版・配備記録の権限混在を拒否する。"""
    from copy import deepcopy

    def inspect(resources):
        buckets = {k: v["Properties"] for k, v in resources.items() if v["Type"] == "AWS::S3::Bucket"}
        roles = {}
        for key, props in buckets.items():
            tags = {tag["Key"]: tag["Value"] for tag in props.get("Tags", [])}
            purpose = tags.get("FumitsugiPurpose")
            assert purpose in {"portal", "revisions", "verification"} and purpose not in roles
            roles[purpose] = key
            assert all(props["PublicAccessBlockConfiguration"].values())
            encryption = props["BucketEncryption"]["ServerSideEncryptionConfiguration"]
            assert encryption[0]["ServerSideEncryptionByDefault"]["SSEAlgorithm"] == "AES256"
        assert set(roles) == {"portal", "revisions", "verification"}
        policies = {
            r["Properties"]["Bucket"]["Ref"]: r["Properties"]["PolicyDocument"]["Statement"]
            for r in resources.values()
            if r["Type"] == "AWS::S3::BucketPolicy"
        }
        for purpose, key in roles.items():
            statements = policies[key]
            assert any(
                s["Effect"] == "Deny"
                and s.get("Condition", {}).get("Bool", {}).get("aws:SecureTransport") == "false"
                and s["Action"] == "s3:*"
                for s in statements
            )
            allowed = [s for s in statements if s["Effect"] == "Allow"]
            assert all(s["Principal"] not in ("*", {"AWS": "*"}) for s in allowed)
            edge = [s for s in allowed if s["Principal"] == {"Service": "cloudfront.amazonaws.com"}]
            assert bool(edge) == (purpose == "portal")
            if edge:
                assert all("AWS:SourceArn" in s["Condition"]["StringEquals"] for s in edge)
            if purpose == "verification":
                assert len(allowed) == 1 and allowed[0]["Principal"] == {"AWS": {"Ref": "E2EInvoker"}}
                assert set(allowed[0]["Action"]) == {"s3:GetObject", "s3:PutObject"}
                assert "/commits/*/production.json" in json.dumps(allowed[0]["Resource"])
        statements = [
            statement
            for resource in resources.values()
            if resource["Type"] == "AWS::IAM::Policy"
            and any("ApplicationRole" in str(role) for role in resource["Properties"].get("Roles", []))
            for statement in resource["Properties"]["PolicyDocument"]["Statement"]
            if "s3:" in str(statement["Action"])
        ]
        assert len(statements) == 1 and set(statements[0]["Action"]) == {"s3:GetObject", "s3:PutObject"}
        scope = json.dumps(statements[0]["Resource"])
        assert roles["revisions"] in scope and "/revisions/*" in scope
        return roles

    resources = template.to_json()["Resources"]
    roles = inspect(resources)
    for mutate in ("unclassified", "public", "encryption", "tls"):
        bad = deepcopy(resources)
        props = bad[roles["revisions"]]["Properties"]
        if mutate == "unclassified":
            props.pop("Tags")
        elif mutate == "public":
            props["PublicAccessBlockConfiguration"]["IgnorePublicAcls"] = False
        elif mutate == "encryption":
            props["BucketEncryption"]["ServerSideEncryptionConfiguration"][0]["ServerSideEncryptionByDefault"][
                "SSEAlgorithm"
            ] = "unknown"
        else:
            policy = next(
                r
                for r in bad.values()
                if r["Type"] == "AWS::S3::BucketPolicy"
                and r["Properties"]["Bucket"] == {"Ref": roles["revisions"]}
            )
            policy["Properties"]["PolicyDocument"]["Statement"].clear()
        with expected_error(AssertionError):
            inspect(bad)


def test_crypto_inventory(template, tmp_path, expected_error):
    """合成設定とソースを並べ替えても台帳が一致し、変更した方式を反映し未知の方式と秘密値を除外する。"""
    from copy import deepcopy

    from packages.tools.testing.crypto_inventory import generate, inventory, source_algorithms

    root = Path(__file__).resolve().parents[2]
    original = template.to_json()
    changed = deepcopy(original)
    changed["Resources"] = dict(reversed(changed["Resources"].items()))
    secret = "private-example-secret-value"
    changed["Resources"]["SyntheticSecret"] = {
        "Type": "AWS::SecretsManager::Secret",
        "Properties": {"SecretString": secret},
    }
    left, right = tmp_path / "first", tmp_path / "second"
    left.mkdir()
    right.mkdir()
    generate(left, original, root)
    generate(right, changed, root)
    for name in ("crypto-inventory.json", "crypto-inventory.md"):
        content = (left / name).read_text()
        assert (right / name).read_text() == content and secret not in content
        assert all(
            value in content
            for value in ("RS256", "HMAC-SHA-256", "PKCE / S256", "verify-full", "sigv4", "AES256")
        )
    issuer_test = deepcopy(changed)
    auth = next(r for r in issuer_test["Resources"].values() if r["Type"] == "AWS::ApiGatewayV2::Authorizer")
    auth["Properties"]["JwtConfiguration"]["Issuer"] = "https://example.invalid/" + secret
    with expected_error(ValueError, match="認証構成"):
        inventory(issuer_test, root)
    edge = next(r for r in changed["Resources"].values() if r["Type"] == "AWS::CloudFront::Distribution")
    cert = {"MinimumProtocolVersion": "TLSv1.2_2025", "AcmCertificateArn": secret}
    edge["Properties"]["DistributionConfig"]["ViewerCertificate"] = cert
    result = json.dumps(inventory(changed, root), ensure_ascii=False)
    assert "TLSv1.2_2025" in result and secret not in result
    cert["MinimumProtocolVersion"] = secret
    with expected_error(ValueError, match="未分類"):
        inventory(changed, root)
    fixture = tmp_path / "sample.py"
    fixture.write_text("from hashlib import sha384 as digest\nvalue = digest(b'x').hexdigest()\n")
    assert source_algorithms(fixture) == {"SHA-384"}
    fixture.write_text("import hmac\nvalue=hmac.digest(key, data, dynamic_algorithm)\n")
    with expected_error(ValueError, match="未分類"):
        source_algorithms(fixture)


def test_stack_capacity(template, expected_error):
    """合成した全資源の用途と関数をたどり、割当の境界・超過・未取得を区別する。"""
    from packages.tools.ci.capacity import events, inventory, margin

    data = template.to_json()
    rows = "\n".join(inventory(data))
    assert all(key in rows for key in data["Resources"])
    assert "未判定" in rows
    report = "\n".join(events(data))
    assert all(key in report for key in template.find_resources("AWS::Lambda::Function"))
    assert "GET /api/me" in report and "相関ID" in report
    for name in ("スタック資源数", "最大関数サイズ（バイト）", "同時実行"):
        limit = dict(name=name, scope="アカウント", value=10, source="合成", at="2026-01-01T00:00:00+09:00")
        assert [margin(n, limit) for n in (9, 10, 11)] == [1, 0, -1]
        assert margin(10, None) is None
        with expected_error(ValueError):
            margin(1, limit | {"source": ""})


def test_capacity_substitution_dependencies():
    """合成テンプレートの文字列置換から実資源の依存をたどり、エスケープと別名を依存に含めない。"""
    from packages.tools.ci.capacity import inventory

    template = {
        "Resources": {
            **{
                name: {"Type": "AWS::S3::Bucket"}
                for name in ("Bucket", "Mapped", "Explicit", "Conditional", "Escaped", "Shadow", "Plain")
            },
            "Reader": {
                "Type": "AWS::Lambda::Function",
                "DependsOn": "Explicit",
                "Properties": {
                    "Direct": {"Fn::Sub": "${Bucket.Arn}/${!Escaped}/${AWS::Region}"},
                    "Aliased": {
                        "Fn::Sub": [
                            "${Reference}/${Shadow}",
                            {"Reference": {"Fn::GetAtt": ["Mapped", "Arn"]}, "Shadow": "固定値"},
                        ]
                    },
                    "Nested": {"Fn::Join": ["", [{"Fn::Sub": "value:${Conditional}"}]]},
                    "Plain": "value:${Plain}",
                },
            },
        },
    }
    (row,) = [line for line in inventory(template) if line.startswith("|Reader|")]
    dependencies = row.split("|")[-2].split("、")
    assert dependencies == ["Bucket", "Conditional", "Explicit", "Mapped"]
    assert "固定値" not in row and "AWS::Region" not in row


def test_isolated_recovery(template, expected_error, monkeypatch, tmp_path, request):
    """合成の隔離先・時点・費用を照合し、誤指定、古い復元点による権限復活、DBと原本不一致を拒否し、実HTTPとRPO/RTOの局所実測を確認する。"""
    from packages.tools.testing.recovery import drill, source_identity, validate_receipt

    data = template.to_json()
    with expected_error(ValueError):
        drill(data, "123456789012")
    with expected_error(ValueError):
        drill(data, budget=1)
    with expected_error(ValueError):
        drill(data, target="../production")
    with expected_error(ValueError):
        drill(data, restore="unknown-checkpoint")
    with expected_error(ValueError):
        drill(data, budget=False)
    with monkeypatch.context() as env:
        env.setenv("BODY_BUCKET", "production-test-do-not-touch")
        with expected_error(ValueError):
            drill(data)
    sentinel = tmp_path / "existing.sqlite"
    sentinel.write_bytes(b"must not overwrite")
    with monkeypatch.context() as env:
        env.setenv("WIKI_DB", str(sentinel))
        result = drill(data)
    assert sentinel.read_bytes() == b"must not overwrite"
    assert result["mode"] == "合成・ローカル" and result["budget_yen"] == 0
    assert (
        result["begin"]
        <= result["point"]
        <= result["latest_acknowledged"]
        <= result["start"]
        <= result["resumed"]
        <= result["deleted"]
    )
    assert "取消済みの閲覧・添付を実HTTPで拒否" in result["observations"]
    assert "復元先既存・異時点・本文欠落・異なるDBを拒否" in result["observations"]
    assert len(result["checkpoint_fingerprint"]) == 64
    assert "実災害時の独立した失効台帳・RPO/RTO" in result["unavailable"]
    assert not result["production"] and result["rto_ns"] > 0 and result["rpo_ns"] >= 0
    assert result["deleted"] >= result["resumed"]
    source = {"sha": "a" * 40, "run": "1", "event": "workflow_dispatch"}
    receipt = result | {"source": source}
    validate_receipt(receipt, source, data)
    for key, value in (
        ("source", {"sha": "b" * 40}),
        ("production", True),
        ("real_rpo_ns", 0),
        ("budget_yen", 1),
        ("target", "production"),
        ("observations", result["observations"][:-1]),
        ("checkpoint_fingerprint", "bad"),
        ("template_fingerprint", "0" * 64),
        ("configuration_fingerprint", "0" * 64),
        ("monotonic_ticks", {}),
        ("deleted", result["start"] - 1),
        ("rto_ns", 0),
    ):
        with expected_error(ValueError):
            validate_receipt(receipt | {key: value}, source, data)
    import yaml

    workflow = yaml.safe_load(Path(".github/workflows/recovery.yml").read_text())
    assert set(workflow.get("on", workflow.get(True))) == {"workflow_dispatch"}
    assert workflow["permissions"] == {"contents": "read"}
    steps = workflow["jobs"]["recovery"]["steps"]
    preflight = next(step["run"] for step in steps if "uv sync" in step.get("run", ""))
    assert preflight.index('test "$ISOLATE"') < preflight.index("uv sync")
    assert "--restore-point" in preflight and "--output" in preflight
    assert all("configure-aws-credentials" not in step.get("uses", "") for step in steps)
    from copy import deepcopy

    wrong = deepcopy(data)
    [mapping] = [
        r["Properties"] for r in wrong["Resources"].values() if r["Type"] == "AWS::Lambda::EventSourceMapping"
    ]
    mapping["FunctionName"] = {"Ref": "WrongAlias"}
    with expected_error(ValueError, match="キューの索引先"):
        drill(wrong)
    wrong = deepcopy(data)
    [policy] = [
        r["Properties"]
        for r in wrong["Resources"].values()
        if r["Type"] == "AWS::IAM::Policy"
        and any(
            "s3:GetObject" in s.get("Action", []) and "s3:PutObject" in s.get("Action", [])
            for s in r["Properties"]["PolicyDocument"]["Statement"]
        )
    ]
    [grant] = [s for s in policy["PolicyDocument"]["Statement"] if s["Action"] == ["s3:GetObject", "s3:PutObject"]]
    grant["Resource"] = "arn:aws:s3:::wrong-bucket/*"
    with expected_error(ValueError, match="必要な構成権限"):
        drill(wrong)
    execution = result | {"source": source_identity()}
    assert validate_receipt(execution, source_identity(), data) is None
    request.node.user_properties.append(("isolated_recovery122", json.dumps(execution, ensure_ascii=False)))
    from packages.tools.testing.recovery_evidence import KEY, NODE, assertion_line, render

    values = {KEY: [json.dumps(execution)], "assertion_line": [str(assertion_line())]}
    assert render(values, NODE)
    with expected_error(ValueError, match="欠落"):
        render({}, NODE)
    with expected_error(ValueError, match="未実行"):
        render(values | {"assertion_line": []}, NODE)
    with expected_error(ValueError, match="単調時計"):
        render(values | {KEY: [json.dumps(execution | {"rto_ns": execution["rto_ns"] + 1})]}, NODE)
    for resource in data["Resources"].values():
        if resource["Type"] == "AWS::IAM::Policy":
            resource["Properties"]["PolicyDocument"]["Statement"].clear()
    with expected_error(ValueError, match="必要な構成権限"):
        drill(data)


def test_synthetic_lifecycle_plan(template, tmp_path, expected_error):
    """合成したAWSの入口・本文・索引・ロールを実際の参照と照合し、欠落・誤接続・古い証跡を拒む。"""
    from copy import deepcopy

    from packages.tools.testing.synthetic_lifecycle import expected, plan, verify

    source = {"sha": "a" * 40, "repository": "fixture/fumitsugi", "run": "1", "pr": "", "event": "test"}
    tree = template.to_json()
    resources = tree["Resources"]
    for r in resources.values():
        if r["Type"] == "AWS::Lambda::Function" and r["Properties"]["Handler"] in (
            "packages.backend.src.api.handler",
            "packages.backend.src.worker.consume",
        ):
            r["Properties"]["Environment"]["Variables"]["FUMITSUGI_SOURCE_SHA"] = source["sha"]
    config = plan(tree, source["sha"])
    assert resources[config["body"]]["Type"] == "AWS::S3::Bucket"
    assert resources[config["queue"]]["Type"] == "AWS::SQS::Queue"
    assert config["batch"] == 5 and config["visibility"] == 180
    original = tmp_path / "template.json"
    original.write_text(json.dumps(tree))
    good = expected(original, source, 1)
    assert verify(good, original, source, 1, original) == good
    for key, value in (
        ("attempt", 2),
        ("checks", []),
        ("not_executed", {}),
        ("template_sha256", "0" * 64),
        ("measurements", {}),
        ("measurements", good["measurements"] | {"queue_messages": 2}),
        ("measurements", good["measurements"] | {"http_status": {"200": 32}}),
    ):
        with expected_error(ValueError, match="記録が不一致"):
            verify(good | {key: value}, original, source, 1)
    with expected_error(ValueError, match="記録が不一致"):
        verify(good, original, source | {"run": "2"}, 1)
    with expected_error(ValueError, match="配備元SHA"):
        plan(tree, "b" * 40)
    with expected_error(ValueError, match="配備元SHA"):
        plan(tree, None, local_unbound=True)
    # ロールの許可を落とした構成は、単に合成資材が生成できても通さない。
    missing = deepcopy(tree)
    [policy] = [
        r["Properties"]
        for r in missing["Resources"].values()
        if r["Type"] == "AWS::IAM::Policy"
        and any(
            "s3:GetObject" in s.get("Action", []) and "s3:PutObject" in s.get("Action", [])
            for s in r["Properties"]["PolicyDocument"]["Statement"]
        )
    ]
    [grant] = [s for s in policy["PolicyDocument"]["Statement"] if s["Action"] == ["s3:GetObject", "s3:PutObject"]]
    grant["Action"].remove("s3:GetObject")
    with expected_error(ValueError, match="必要な構成権限"):
        plan(missing, source["sha"])
    wrong = deepcopy(tree)
    [mapping] = [
        r["Properties"] for r in wrong["Resources"].values() if r["Type"] == "AWS::Lambda::EventSourceMapping"
    ]
    mapping["EventSourceArn"] = {"Fn::GetAtt": [config["dead"], "Arn"]}
    with expected_error(ValueError, match="キューの索引先"):
        plan(wrong, source["sha"])
    altered = tmp_path / "altered.json"
    altered.write_text(json.dumps(wrong))
    with expected_error(ValueError, match="キューの索引先"):
        verify(good, original, source, 1, altered)
    wrong = deepcopy(tree)
    [route] = [
        r["Properties"]
        for r in wrong["Resources"].values()
        if r["Type"] == "AWS::ApiGatewayV2::Route" and r["Properties"]["RouteKey"] == "ANY /api/{proxy+}"
    ]
    route["AuthorizationType"] = "NONE"
    with expected_error(ValueError, match="入口のJWT"):
        plan(wrong, source["sha"])


def test_synthetic_redelivery_contract(template, tmp_path, expected_error):
    """合成の本文保護・キュー再受信の実測が欠けたり旧版関数を指したりした場合を拒否し、本番G6を代用しない。"""
    from copy import deepcopy
    from pathlib import Path

    import yaml

    from packages.tools.testing.synthetic_lifecycle import expected, plan, verify

    source = {"sha": "a" * 40, "repository": "fixture/fumitsugi", "run": "1", "pr": "", "event": "test"}
    tree = template.to_json()
    resources = tree["Resources"]
    for r in resources.values():
        if r["Type"] == "AWS::Lambda::Function" and r["Properties"]["Handler"] in (
            "packages.backend.src.api.handler",
            "packages.backend.src.worker.consume",
        ):
            r["Properties"]["Environment"]["Variables"]["FUMITSUGI_SOURCE_SHA"] = source["sha"]
    config = plan(tree, source["sha"])
    aliases = {
        row["Properties"]["FunctionName"]["Ref"]: name
        for name, row in resources.items()
        if row["Type"] == "AWS::Lambda::Alias"
    }
    api_alias, worker_alias = (aliases[config[kind]] for kind in ("backend", "worker"))
    api_version = resources[api_alias]["Properties"]["FunctionVersion"]
    worker_version = resources[worker_alias]["Properties"]["FunctionVersion"]
    assert api_version != worker_version
    assert all(
        resources[value["Fn::GetAtt"][0]]["Properties"]["FunctionName"] == {"Ref": config[kind]}
        for value, kind in ((api_version, "backend"), (worker_version, "worker"))
    )
    for alias, wrong in (
        (api_alias, worker_version),
        (worker_alias, api_version),
        (api_alias, "1"),
        (worker_alias, {"Fn::GetAtt": [worker_version["Fn::GetAtt"][0], "Arn"]}),
    ):
        bad = deepcopy(tree)
        bad["Resources"][alias]["Properties"]["FunctionVersion"] = wrong
        with expected_error(ValueError, match="現行関数版"):
            plan(bad, source["sha"])
    ambiguous = deepcopy(tree)
    ambiguous["Resources"]["AnotherApiVersion"] = deepcopy(resources[api_version["Fn::GetAtt"][0]])
    ambiguous["Resources"][api_alias]["Properties"]["FunctionVersion"] = {
        "Fn::GetAtt": ["AnotherApiVersion", "Version"]
    }
    with expected_error(ValueError, match="現行関数版"):
        plan(ambiguous, source["sha"])

    broken = deepcopy(tree)
    broken["Resources"][config["body"]]["Properties"]["PublicAccessBlockConfiguration"]["BlockPublicPolicy"] = (
        False
    )
    with expected_error(ValueError, match="本文バケットの非公開"):
        plan(broken, source["sha"])

    local = tmp_path / "synthetic-template.json"
    local.write_text(json.dumps(tree))
    receipt = expected(local, source, 1)  # 期待する記録の形だけを検査。実測はarchitectureの別工程。
    assert receipt["conditions"] == ["OPS-064", "QA-146"]
    measured = receipt["measurements"]
    assert measured["queue_receive_counts"] == [1, 2] and measured["worker_failures_by_delivery"] == [1, 0, 0]
    assert measured["after_denied_worker"] == {"outbox": 1, "notice": 0, "index": 0}
    assert measured["after_worker"] == {"outbox": 0, "notice": 1, "index": 1}
    assert measured["bucket_versioning"] == "Enabled" and all(measured["public_access_block"].values())
    assert measured["http_methods"] == {"GET": 21, "POST": 11}
    for key, value in (
        ("same_message_redelivered", False),
        ("worker_failures_by_delivery", [0, 0]),
        ("queue_receive_counts", [1, 1]),
        ("queue_settings", {"visibility": 0, "receive_limit": 5, "dead_retention": 1209600}),
        ("bucket_versioning", "Suspended"),
        ("public_access_block", {}),
        ("after_denied_worker", {"outbox": 0, "notice": 1, "index": 1}),
    ):
        with expected_error(ValueError, match="記録が不一致"):
            verify(receipt | {"measurements": measured | {key: value}}, local, source, 1)
    assert verify(receipt, local, source, 1) == receipt
    assert receipt["scope"] == "synthetic only; production G6 not evaluated"
    assert "Aurora DSQL" in receipt["not_executed"] and "IAM・Secrets Manager" in receipt["not_executed"]

    deploy = yaml.safe_load(Path(".github/workflows/deploy.yml").read_text())
    smoke = next(step for step in deploy["jobs"]["deploy"]["steps"] if step.get("id") == "smoke")
    gate = deploy["jobs"]["release"]
    assert "node tests/e2e/deployed.cjs" in smoke["run"] and "packages.tools.ci.lifecycle" in smoke["run"]
    assert gate["name"] == "G6 配備・本番確認・証跡" and "deploy" in gate["needs"]
    gate_script = "\n".join(step.get("run", "") for step in gate["steps"])
    assert 'test "$LIFECYCLE_SHA" = "$GITHUB_SHA"' in gate_script
    assert 'test "$DEPLOYED_SHA" = "$GITHUB_SHA"' in gate_script


def test_log_writer_runbook(template, tmp_path, expected_error):
    """型・実装出力式・APIとCDKの受け口を照合し、運用台帳から出力箇所・条件・重要度・対応が漏れない。"""
    from copy import deepcopy
    from pathlib import Path
    from shutil import copytree

    from packages.backend.src.api import app
    from packages.backend.src.event_log import Operation
    from packages.tools.log_inventory import WRITERS, write_log_inventory, writer_sites

    root = Path.cwd()
    source = template.to_json()
    spec = app.openapi()
    sites = writer_sites(root)
    assert set(sites) == set(WRITERS) and sum(map(len, sites.values())) == 10
    assert {key[2] for key in sites} == {op.value for op in Operation}
    output = tmp_path / "output"
    output.mkdir()
    write_log_inventory(output, source, spec)
    report = (output / "log-inventory.md").read_text(encoding="utf-8")
    for key, lines in sites.items():
        path, function, op, status, _ = key
        _, condition, level, advice = WRITERS[key]
        assert all(f"`{path}:{line}`" in report for line in lines)
        assert all(s in report for s in (function, op, status, condition, level, advice))
    resources = source["Resources"]
    receiver = next(
        name
        for name, row in resources.items()
        if row.get("Properties", {}).get("Handler") == "packages.backend.src.operations.notify"
    )
    sub = next(row["Properties"] for row in resources.values() if row["Type"] == "AWS::Logs::SubscriptionFilter")
    env = resources[receiver]["Properties"]["Environment"]["Variables"]
    assert env["FAILURE_LOG_GROUP"] == sub["LogGroupName"]
    broken = deepcopy(source)
    broken["Resources"][receiver]["Properties"]["Environment"]["Variables"]["FAILURE_LOG_GROUP"] = {
        "Ref": "reporter"
    }
    with expected_error(ValueError, match="通知元グループ"):
        write_log_inventory(output, broken, spec)

    # 実合成された購読条件の欠落・過剰・AND化を生成前に拒否する。
    sub_id = next(name for name, row in resources.items() if row["Type"] == "AWS::Logs::SubscriptionFilter")
    for pattern in (
        sub["FilterPattern"].replace(' || ($.record.status = "timeout")', ""),
        sub["FilterPattern"].replace('$.level = "ERROR"', '$.level = "INFO"'),
        sub["FilterPattern"].replace(" || ", " && "),
    ):
        invalid = deepcopy(source)
        invalid["Resources"][sub_id]["Properties"]["FilterPattern"] = pattern
        with expected_error(ValueError, match="障害購読条件"):
            write_log_inventory(output, invalid, spec)
        assert (output / "log-inventory.md").read_text(encoding="utf-8") == report

    fixture = tmp_path / "source"
    backend = fixture / "packages/backend/src"
    copytree(root / "packages/backend/src", backend, ignore=lambda *_: ["__pycache__"])
    assert writer_sites(fixture) == sites
    worker = backend / "worker.py"
    original = worker.read_text(encoding="utf-8")
    for edit in (
        original.replace("emit(Operation.INDEX, 500, Failure.ASYNC)", "emit(Operation.INDEX, 503, Failure.ASYNC)"),
        original.replace("emit(Operation.INDEX, 200)", "pass"),
        original + "\n\ndef new_writer():\n    emit(Operation.INDEX, 200)\n",
    ):
        worker.write_text(edit, encoding="utf-8")
        with expected_error(ValueError, match="実出力箇所"):
            write_log_inventory(output, source, spec, source_root=fixture)
        assert (output / "log-inventory.md").read_text(encoding="utf-8") == report
    worker.write_text(original, encoding="utf-8")
    write_log_inventory(output, source, spec, source_root=fixture)
    assert (output / "log-inventory.md").read_text(encoding="utf-8") == report, (
        "[log-runbook] 未変更の生成結果は一致"
    )


def test_resource_ownership_inventory(template, expected_error):
    """合成した全資源の構築パス・用途と実管理タグを照合し、補助・タグ非対応、保持資源の論理IDを識別する。"""
    from copy import deepcopy

    from packages.tools.ci.capacity import RETAINED, inventory, management, ownership, retained_resources

    data = template.to_json()
    resources = data["Resources"]
    assert retained_resources(data) == sorted(RETAINED)
    paths = []
    for key, value in resources.items():
        path, purpose, classification = ownership(value, strict=True)
        tags = management(value, strict=True)
        assert path and purpose and "未登録" not in purpose
        assert classification in {"構成要素", "CDK補助"}
        assert "Application=Fumitsugi" in tags or tags == "タグ非対応"
        paths.append(path)
    assert len(paths) == len(set(paths)) == len(resources)
    pool = resources["Users0A0EEA89"]
    assert pool["Properties"]["UserPoolTags"]["Application"] == "Fumitsugi"
    report = "\n".join(inventory(data))
    assert "CDK補助" in report and "タグ非対応" in report and "FumitsugiPurpose=portal" in report
    assert "構築パス未確認" not in report and "用途未登録" not in report
    # 分割や改名で新しい物理資源へ置換することを、未証明の移行として拒否する。
    changed = deepcopy(data)
    changed["Resources"]["NewSite"] = changed["Resources"].pop("SiteE53D7754")
    with expected_error(ValueError, match="論理ID"):
        retained_resources(changed)
    changed = deepcopy(data)
    changed["Resources"]["Database"]["UpdateReplacePolicy"] = "Delete"
    with expected_error(ValueError, match="保持方針"):
        retained_resources(changed)
    changed = deepcopy(pool)
    changed["Properties"]["UserPoolTags"] = {}
    with expected_error(ValueError, match="管理Application"):
        management(changed, strict=True)
    changed = deepcopy(pool)
    changed["Metadata"]["FumitsugiConstruct"] = "Fumitsugi/Unknown/Resource"
    with expected_error(ValueError, match="用途"):
        ownership(changed, strict=True)


def test_capacity_asset_manifest(tmp_path, expected_error):
    """実配布フォルダとZIPの展開サイズをLambdaと付属レイヤーへ結び、未観測・版ずれ・未登録を合格扱いしない。"""
    from copy import deepcopy
    from zipfile import ZipFile

    from packages.tools.ci.capacity import (
        LAMBDA_LIMIT,
        RETAINED,
        asset_index,
        capacity_report,
        measure,
        validate_report,
    )

    assets = tmp_path / "assets"
    assets.mkdir()
    code = assets / "code"
    code.mkdir()
    (code / "module.py").write_bytes(b"xyz")
    with ZipFile(assets / "layer.zip", "w") as layer:
        layer.writestr("python/example.py", b"abcde")
    (assets / "manifest.json").write_text(
        json.dumps({"artifacts": {"asset": {"type": "cdk:asset-manifest", "properties": {"file": "files.json"}}}})
    )
    (assets / "files.json").write_text(
        json.dumps(
            {
                "files": {
                    "code": {
                        "source": {"path": "code", "packaging": "zip"},
                        "destinations": {"test": {"objectKey": "code.zip"}},
                    },
                    "layer": {
                        "source": {"path": "layer.zip", "packaging": "file"},
                        "destinations": {"test": {"objectKey": "layer.zip"}},
                    },
                }
            }
        )
    )

    def resource(kind, owner, props=None):
        tags = [{"Key": "Application", "Value": "Fumitsugi"}]
        if kind == "AWS::S3::Bucket":
            purpose = {"Site": "portal", "Documents": "revisions", "Evidence": "verification"}
            tags.append({"Key": "FumitsugiPurpose", "Value": purpose[owner]})
        return {
            "Type": kind,
            "Metadata": {"FumitsugiConstruct": "Fumitsugi/" + owner + "/Resource"},
            "Properties": props
            or (
                {"UserPoolTags": {"Application": "Fumitsugi"}}
                if kind == "AWS::Cognito::UserPool"
                else {"Tags": tags}
            ),
        }

    owners = dict(zip(RETAINED, ("Site", "Documents", "Evidence", "Database", "Users"), strict=True))
    template = {
        "Resources": {
            key: resource(kind, owners[key]) | {"DeletionPolicy": "Retain", "UpdateReplacePolicy": "Retain"}
            for key, kind in RETAINED.items()
        }
    }
    template["Resources"]["Layer"] = resource(
        "AWS::Lambda::LayerVersion", "DatabaseDependencies", {"Content": {"S3Key": "layer.zip"}}
    )
    template["Resources"]["Api"] = resource(
        "AWS::Lambda::Function",
        "ApiHandler",
        {
            "Code": {"S3Key": "code.zip"},
            "Layers": [{"Ref": "Layer"}],
            "Tags": [{"Key": "Application", "Value": "Fumitsugi"}],
        },
    )
    index = asset_index(assets)
    result = measure(template, assets, index)
    assert result == {
        "layers": {"Layer": 5},
        "functions": {"Api": {"code": 3, "layers": ["Layer"], "total": 8, "reserved": None}},
    }
    source, sha = {"sha": "a" * 40}, "b" * 64
    report = capacity_report(template, result, source, sha)
    assert report["observations"] == {
        "スタック資源数": 7,
        "最大関数サイズ（バイト）": 8,
        "最大付属レイヤー数": 1,
        "同時実行": None,
    }
    assert report["account"]["status"] == "未取得" and report["reserved_concurrency"] == 0
    assert validate_report(template, report, source, sha) == report
    for bad in (
        report | {"template_sha256": "c" * 64},
        report | {"source": {"sha": "d" * 40}},
        report | {"account": {"status": "合格"}},
    ):
        with expected_error(ValueError, match="容量証跡"):
            validate_report(template, bad, source, sha)
    for bad in (
        {"code.zip": index["code.zip"]},
        index | {"layer.zip": {"path": "../escape.zip", "packaging": "file"}},
    ):
        with expected_error(ValueError):
            measure(template, assets, bad)
    unknown = deepcopy(template)
    unknown["Resources"]["Api"]["Properties"]["Layers"] = [{"Ref": "unmeasured"}]
    with expected_error(ValueError, match="レイヤー"):
        measure(unknown, assets, index)
    for size in (LAMBDA_LIMIT - 1, LAMBDA_LIMIT, LAMBDA_LIMIT + 1):
        measured = deepcopy(result)
        measured["functions"]["Api"].update(code=size - 5, total=size)
        if size > LAMBDA_LIMIT:
            with expected_error(ValueError, match="上限"):
                capacity_report(template, measured, source, sha)
        else:
            assert (
                capacity_report(template, measured, source, sha)["observations"]["最大関数サイズ（バイト）"]
                == size
            )

    expanded = deepcopy(template)
    for number in range(493):
        expanded["Resources"][f"Policy{number}"] = {
            "Type": "AWS::IAM::Policy",
            "Metadata": {"FumitsugiConstruct": f"Fumitsugi/ApplicationRole/Aux{number}/Resource"},
        }
    assert capacity_report(expanded, result, source, sha)["observations"]["スタック資源数"] == 500
    expanded["Resources"]["Overflow"] = {
        "Type": "AWS::IAM::Policy",
        "Metadata": {"FumitsugiConstruct": "Fumitsugi/ApplicationRole/Overflow/Resource"},
    }
    with expected_error(ValueError, match="上限"):
        capacity_report(expanded, result, source, sha)


def test_capacity_quota_boundaries(expected_error):
    """公式固定上限とアカウント固有割当を混同せず、境界値・超過・未取得・計測元不明を別々に扱う。"""
    from packages.tools.ci.capacity import CFN_LIMIT, LAMBDA_LIMIT, OFFICIAL_LIMITS, margin

    assert CFN_LIMIT == 500 and LAMBDA_LIMIT == 250 * 1024**2
    by_name = {item["name"]: item for item in OFFICIAL_LIMITS}
    stack = by_name["スタック資源数"]
    assert [margin(value, stack) for value in (499, 500, 501)] == [1, 0, -1]
    default = by_name["同時実行"]
    assert "既定割当" in default["kind"] and margin(None, default) is None
    account = {
        "name": "同時実行",
        "scope": "アカウント",
        "value": 12,
        "source": "合成の割当記録",
        "at": "2026-12-24T16:50:31+00:00",
    }
    assert [margin(value, account) for value in (11, 12, 13)] == [1, 0, -1]
    assert margin(1, None) is None and margin(None, account) is None
    with expected_error(ValueError, match="割当"):
        margin(None, account | {"source": ""})
    with expected_error(ValueError, match="割当"):
        margin(1, account | {"at": "2026-12-24T16:50:31"})
    with expected_error(ValueError, match="使用量"):
        margin(-1, account)
