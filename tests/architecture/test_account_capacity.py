"""割当照会の設定・原本と合成境界を検査する。"""

import json
import runpy
import subprocess
from datetime import datetime
from pathlib import Path
from unittest.mock import Mock

import yaml

from packages.tools.ci import account_capacity as quota
from packages.tools.ci.capacity import REPORT, TEMPLATE, sha_file
from tests.distribution_fixtures import capacity_evidence

ACCOUNT = "111111111111"
REGION = "ap-northeast-1"


def packaged(root, sha):
    source = dict(repository="tsuji-tomonori/fumitsugi", event="push", pr="", run="21", sha=sha)
    capacity = capacity_evidence(root, source)
    path = root / REPORT
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps(capacity))
    files = {key.as_posix(): sha_file(root / key) for key in (REPORT, TEMPLATE)}
    data = dict(source=source, attempt=2, files=files)
    (root / "distribution-core.json").write_text(json.dumps(data))
    return data


def test_capacity_account_source(tmp_path, expected_error):
    """配布した容量記録と合成結果を同じ統合版に固定し、予約同時実行の残量ゼロと超過を分ける。"""
    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text())["jobs"]
    steps = jobs["distribution-core"]["steps"]
    (step,) = [item for item in steps if "synth --quiet --app" in item.get("run", "")]
    assert step["env"]["CDK_DEFAULT_ACCOUNT"] == ACCOUNT
    assert (
        step["env"]["AWS_REGION"]
        == step["env"]["AWS_DEFAULT_REGION"]
        == step["env"]["CDK_DEFAULT_REGION"]
        == REGION
    )
    assert step["run"].index("--verify-only") < step["run"].index("packages.tools.ci.capacity")
    sha = "a" * 40
    data = packaged(tmp_path, sha)
    config = quota.read_artifact(tmp_path, sha)
    assert config == dict(sha=sha, run="21", attempt=2, template_sha256=sha_file(tmp_path / TEMPLATE), planned=0)
    with expected_error(ValueError, match="統合版"):
        quota.read_artifact(tmp_path, "b" * 40)
    manifest = tmp_path / "distribution-core.json"
    for different in [
        dict(attempt=True),
        dict(source=data["source"] | {"event": "pull_request"}),
        dict(source=data["source"] | {"pr": "4"}),
    ]:
        manifest.write_text(json.dumps(data | different))
        with expected_error(ValueError, match="統合版"):
            quota.read_artifact(tmp_path, sha)
    manifest.write_text(json.dumps(data))
    for name in (REPORT, TEMPLATE):
        path = tmp_path / name
        before = path.read_bytes()
        path.write_bytes(before + b" ")
        with expected_error(ValueError, match="合成結果に差"):
            quota.read_artifact(tmp_path, sha)
        path.write_bytes(before)
    for extra, left in [(4, 1), (5, 0), (6, -1)]:
        result = quota.projection(800, 105, extra)
        assert result["remaining"] == left and result["fits"] == (left >= 0)
        assert result["already_reserved"] == 695 and result["available_for_new_reservations"] == 5
    assert quota.projection(10, 10, 0)["remaining"] == 0
    assert quota.projection(90, 80, 1)["fits"] is False
    for bounds in [(10, 11, 0), (False, 0, 0), (10, None, 1), (12, 10, -1)]:
        with expected_error(ValueError, match="割当"):
            quota.projection(*bounds)


def test_capacity_account_observation(monkeypatch, expected_error, tmp_path):
    """公式SDKの合成応答で対象アカウントとリージョンを照合し、未予約枠を実行中の関数数と取り違えない。"""
    import boto3
    from botocore.stub import Stubber

    for name in (
        "AWS_PROFILE",
        "AWS_DEFAULT_PROFILE",
        "AWS_ENDPOINT_URL",
        "AWS_ENDPOINT_URL_STS",
        "AWS_ENDPOINT_URL_LAMBDA",
    ):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("AWS_EC2_METADATA_DISABLED", "true")
    monkeypatch.setenv("AWS_CONFIG_FILE", str(tmp_path / "empty-config"))
    monkeypatch.setenv("AWS_SHARED_CREDENTIALS_FILE", str(tmp_path / "empty-credentials"))
    monkeypatch.setenv("AWS_STS_REGIONAL_ENDPOINTS", "regional")
    sdk = boto3.Session(region_name=REGION)
    clients = {name: sdk.client(name) for name in ("sts", "lambda")}
    session = Mock()

    def select(service, region_name, config):
        assert region_name == REGION and config.connect_timeout == 5 and config.read_timeout == 10
        assert config.retries["total_max_attempts"] == 2
        return clients[service]

    session.client.side_effect = select
    with Stubber(clients["sts"]) as role, Stubber(clients["lambda"]) as service:
        for code in (200, 500):
            role.add_response("get_caller_identity", {"Account": ACCOUNT}, {})
            service.add_response(
                "get_account_settings",
                {
                    "AccountLimit": {"ConcurrentExecutions": 1000, "UnreservedConcurrentExecutions": 295},
                    "ResponseMetadata": {"HTTPStatusCode": code},
                },
                {},
            )
        role.add_response("get_caller_identity", {"Account": "222222222222"}, {})
        result = quota.observe(session, ACCOUNT, REGION, 25)
        assert result["remaining"] == 170 and result["quota"] == 1000 and result["already_reserved"] == 705
        with expected_error(ValueError, match="確認できません"):
            quota.observe(session, ACCOUNT, REGION, 25)
        with expected_error(ValueError, match="認証先"):
            quota.observe(session, ACCOUNT, REGION, 25)
        role.assert_no_pending_responses()
        service.assert_no_pending_responses()
    assert session.client.call_count == 5
    for args in (("", REGION), (ACCOUNT, "us/test")):
        with expected_error(ValueError, match="明示"):
            quota.observe(session, *args, 0)
    with expected_error(ValueError, match="エンドポイント"):
        quota.regional_client(Mock(), "sts", "cn-north-1", None)


def test_capacity_account_local_record(tmp_path, monkeypatch, expected_error, capsys):
    """明示的な照会だけで非公開の割当記録を保存し、失敗時は前回の残量・認証情報・生のエラーを残さない。"""
    import boto3
    from botocore.exceptions import ClientError

    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    root = tmp_path / "delivery"
    packaged(root, sha)
    monkeypatch.setenv("FUMITSUGI_DISTRIBUTION", str(root))
    monkeypatch.setenv("AWS_REGION", REGION)
    monkeypatch.setenv("FUMITSUGI_QUOTA_ACCOUNT", ACCOUNT)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(subprocess, "check_output", lambda args, text: sha)
    session = Mock()
    clients = {}
    for name in ("sts", "lambda"):
        client = Mock()
        client.meta.endpoint_url = f"https://{name}.{REGION}.amazonaws.com"
        client.meta.region_name = REGION
        clients[name] = client
    clients["sts"].get_caller_identity.return_value = {"Account": ACCOUNT}
    clients["lambda"].get_account_settings.return_value = {
        "AccountLimit": {"ConcurrentExecutions": 300, "UnreservedConcurrentExecutions": 120},
        "ResponseMetadata": {"HTTPStatusCode": 200},
    }
    session.client.side_effect = lambda name, **kwargs: clients[name]
    monkeypatch.setattr(boto3, "Session", lambda: session)
    runpy.run_path(quota.__file__, run_name="__main__")
    output = quota.DESTINATION
    data = json.loads(output.read_text())
    assert data["status"] == "取得済" and data["region"] == REGION and data["account_checked"]
    assert data["source"]["sha"] == sha and data["reservation"]["remaining"] == 20
    assert data["endpoint"] == quota.RESOURCE and data["policy"] == quota.RESERVE
    assert datetime.fromisoformat(data["at"]).tzinfo and output.stat().st_mode & 0o777 == 0o600
    assert not output.is_relative_to(REPORT.parent) and not Path("build/evidence").exists()
    assert ACCOUNT not in output.read_text() + capsys.readouterr().out
    monkeypatch.setattr(quota, "read_artifact", lambda path, sha: data["source"] | {"planned": 21})
    with expected_error(SystemExit, match="超えています"):
        quota.main()
    assert json.loads(output.read_text())["reservation"]["remaining"] == -1
    clients["lambda"].get_account_settings.side_effect = ClientError(
        {"Error": {"Code": "AccessDenied", "Message": ACCOUNT}}, "GetAccountSettings"
    )
    with expected_error(SystemExit, match="未取得"):
        quota.main()
    latest = json.loads(output.read_text())
    assert latest["status"] == "未取得" and latest["reservation"] is None
    assert ACCOUNT not in output.read_text() + capsys.readouterr().err


def test_capacity_service_estimates():
    """合成結果の公開割当との差を対象ごとの最大数で算出し、条件分岐や不明な参照先は未判定にする。"""
    from packages.tools.ci.capacity import inventory

    def row(kind, **props):
        return {"Type": "AWS::" + kind, "Properties": props}

    def result(service, resources):
        lines = inventory({"Resources": resources})
        actual = [line for line in lines if line.startswith(f"|{service}|")]
        (line,) = actual
        return tuple(line.split("|")[-3:-1])

    group = row("Logs::LogGroup")
    stream = row("Logs::SubscriptionFilter", LogGroupName={"Ref": "A"})
    for count, delta in [(0, 5), (4, 1), (5, 0), (6, -1)]:
        assert result("Logs", {"A": group, **{f"Child{i}": stream for i in range(count)}}) == (
            f"{count}・{delta}",
            "未取得・未取得・未判定",
        )
    assert result(
        "Logs",
        {
            "A": group,
            "B": group,
            "One": stream,
            "Two": stream,
            "Three": row("Logs::SubscriptionFilter", LogGroupName={"Ref": "B"}),
        },
    ) == ("2・3", "未取得・未取得・未判定")
    assert result("Logs", {"Child": stream}) == ("未判定", "未取得・未取得・未判定")
    assert result("Logs", {"A": group, "Child": stream | {"Condition": "Conditional"}}) == (
        "未判定",
        "未取得・未取得・未判定",
    )
    for foreign in ["A", {"Ref": "Else"}, {"Fn::If": []}, {"Ref": []}]:
        assert result("Logs", {"A": group, "Child": row("Logs::SubscriptionFilter", LogGroupName=foreign)}) == (
            "未判定",
            "未取得・未取得・未判定",
        )
    route = row("ApiGatewayV2::Route", ApiId={"Ref": "A"})

    def api(**props):
        return row("ApiGatewayV2::Api", ProtocolType="HTTP", **props)

    assert result(
        "ApiGatewayV2", {"A": api(), "B": api(), "R": route, "U": row("ApiGatewayV2::Route", ApiId={"Ref": "B"})}
    ) == ("1・299", "未取得・未取得・未判定")
    for unknown in [
        api(Body={}),
        api(BodyS3Location={}),
        api(Target="x"),
        api(RouteKey="x"),
        row("ApiGatewayV2::Api", ProtocolType="WEBSOCKET"),
    ]:
        assert result("ApiGatewayV2", {"A": unknown, "R": route}) == ("未判定", "未取得・未取得・未判定")
    for flags in [{"Fn::If": []}, "false", 0]:
        assert result("SNS", {"A": row("SNS::Topic", FifoTopic=flags)}) == ("未判定", "未取得・未取得・未判定")
    assert result(
        "SNS",
        {"A": row("SNS::Topic"), "B": row("SNS::Topic", FifoTopic=True), "C": row("SNS::Topic", FifoTopic=False)},
    ) == ("2・99998", "未取得・未取得・未判定")
    assert result("SNS", {"A": row("SNS::Subscription")}) == ("未判定", "未取得・未取得・未判定")

    def distribution(config):
        return row("CloudFront::Distribution", DistributionConfig=config)

    default = {"DefaultCacheBehavior": {}}
    assert result(
        "CloudFront", {"A": distribution(default), "B": distribution(default | {"CacheBehaviors": [{}, {}]})}
    ) == ("3・72", "未取得・未取得・未判定")
    for dynamic in [
        None,
        {},
        default | {"CacheBehaviors": {"Fn::If": []}},
        default | {"CacheBehaviors": [{"Fn::If": []}]},
    ]:
        assert result("CloudFront", {"A": distribution(dynamic)}) == ("未判定", "未取得・未取得・未判定")
    assert result("CloudFront", {"A": row("CloudFront::OriginAccessControl")}) == (
        "未判定",
        "未取得・未取得・未判定",
    )
    assert result("DSQL", {"Db": row("DSQL::Cluster")}) == ("未判定", "未取得・未取得・未判定")
    assert result("SQS", {"Q": row("SQS::Queue")}) == ("未判定", "未取得・未取得・未判定")
    assert result("S3", {"A": row("S3::Bucket"), "B": row("S3::Bucket")}) == ("2・9998", "未取得・未取得・未判定")
    assert result(
        "S3",
        {
            "Role": row(
                "IAM::Policy", PolicyDocument={"Statement": [{"Effect": "Allow", "Action": "s3:GetObject"}]}
            )
        },
    ) == ("未判定", "未取得・未取得・未判定")
    assert result("Other", {"X": row("Other::Unknown")}) == ("未判定", "未取得・未取得・未判定")
    assert result("Lambda", {"X": row("Lambda::Function")}) == ("上表参照", "未取得・未取得・未判定")
    assert result("CloudFormation", {}) == ("上表参照", "未取得・未取得・未判定")
