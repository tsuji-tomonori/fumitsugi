# /// script
# requires-python = ">=3.14,<3.15"
# dependencies = ["moto[s3,sqs]==5.2.1", "fastapi==0.165.0", "mangum==0.22.0", "pydantic==2.14.4", "boto3==1.44.17", "freezegun>=1.5,<2", "lxml==6.2.1", "regex==2026.12.31", "pypdf==7.4.2", "resvg-py==0.6.0"]
# ///
"""合成構成に結び付いたS3・SQSの模擬経路を、本番とは分離して実行する。"""

import argparse
import base64
import hashlib
import json
import os
import re
import tempfile
from collections import Counter
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from urllib.parse import urlsplit
from uuid import uuid4

CHECKS = (
    "入口の直接呼出し拒否・合成認証",
    "承認前の本文・索引・通知の非公開",
    "確定公開版とS3本文・添付の一致",
    "キュー権限不足の注入・確定済み送信待ちの再送",
    "合成キューの受信・実索引処理・通知の一意性",
    "本文の非公開・キューの設定を模擬サービスから読み戻す",
    "索引のS3読取拒否・可視性待ち・同一メッセージ再受信",
    "閲覧承認後の本文・添付・通知・検索",
    "取消後の本文・添付・通知・検索の拒否",
    "取消後も所有者の本文・通知を保持",
    "同一キューの公開2件で部分失敗を分離し、再受信上限まで失敗した原本だけを隔離キューへ移送",
)
MEASUREMENTS = {
    "before_publication": {"outbox": 0, "notice": 0, "index": 0},
    "after_denied_delivery": {"outbox": 1, "notice": 0, "index": 0},
    "retry_interval_seconds": 300,
    "queue_messages": 1,
    "worker_failures_by_delivery": [1, 0, 0],
    "after_denied_worker": {"outbox": 1, "notice": 0, "index": 0},
    "queue_receive_counts": [1, 2],
    "same_message_redelivered": True,
    "public_access_block": {
        "BlockPublicAcls": True,
        "BlockPublicPolicy": True,
        "IgnorePublicAcls": True,
        "RestrictPublicBuckets": True,
    },
    "queue_settings": {"visibility": 180, "receive_limit": 5, "dead_retention": 1209600},
    "bucket_versioning": "Enabled",
    "after_worker": {"outbox": 0, "notice": 1, "index": 1},
    "object_versions": 1,
    "attachment_bytes": 20,
    "after_revocation": {"outbox": 0, "notice": 1, "index": 1},
    "mixed_batch": {
        "initial_messages": 2,
        "failure_counts": [1, 1, 1, 1, 1],
        "failed_receive_counts": [1, 2, 3, 4, 5],
        "dead_messages": 1,
        "same_failed_identity": True,
        "source_empty": True,
        "successful_index_and_notice": True,
        "failed_retained_outbox_only": True,
        "after_redrive": {"outbox": 1, "notice": 2, "index": 2},
    },
    "http_methods": {"GET": 21, "POST": 17},
    "http_status": {"403": 1, "401": 1, "200": 23, "201": 9, "404": 4},
}

UNSUPPORTED = {
    "CloudFront・API Gateway・Cognito": "構成参照とHTTPイベントで代替。実配信、JWT署名、ネットワークは未実行",
    "Aurora DSQL": "sqliteの独立DBで代替。DSQLの並行性・認証・実移行は未実行",
    "Lambda実行環境・イベントソースマッピング": "模擬SQSの可視性・再受信・隔離移送と直接ハンドラー実行。実関数の起動・配信・再配信・隔離移送は未実行",
    "IAM・Secrets Manager": "ロールの必要な構成権限と合成秘密値を照合。AWSの実効権限・秘密解決は未実行",
    "埋め込み推論": "推論を明示的に未設定とした語彙検索。実推論は未実行",
    "障害メール・SNS": "別の障害通知模擬試験の対象。ここでの通知は業務内の公開通知",
}


def require(condition, label):
    if not condition:
        raise ValueError(f"合成構成の不一致: {label}")


def plan(template, sha, *, local_unbound=False):
    """実テンプレートの参照を解決し、別のリソースへの誤結合や欠落を拒む。"""
    resources = template["Resources"]

    def by_type(kind):
        return {k: row["Properties"] for k, row in resources.items() if row["Type"] == kind}

    def one(kind, predicate=lambda _: True):
        selected = [(k, p) for k, p in by_type(kind).items() if predicate(p)]
        require(len(selected) == 1, kind)
        return selected[0]

    def ref(key):
        return {"Ref": key}

    def attr(key, name):
        return {"Fn::GetAtt": [key, name]}

    def join(*parts):
        return {"Fn::Join": ["", list(parts)]}

    def target(value, kind):
        key = value.get("Ref") if isinstance(value, dict) else None
        require(key in resources and resources[key]["Type"] == kind, kind + "への参照")
        return key

    backend, api = one("AWS::Lambda::Function", lambda p: p["Handler"] == "packages.backend.src.api.handler")
    worker, index = one("AWS::Lambda::Function", lambda p: p["Handler"] == "packages.backend.src.worker.consume")
    api_env, worker_env = (row["Environment"]["Variables"] for row in (api, index))
    require(
        (
            isinstance(sha, str)
            and re.fullmatch(r"[a-f0-9]{40}", sha)
            and all(e.get("FUMITSUGI_SOURCE_SHA") == sha for e in (api_env, worker_env))
        )
        or (
            local_unbound is True
            and sha is None
            and all("FUMITSUGI_SOURCE_SHA" not in e for e in (api_env, worker_env))
        ),
        "関数の配備元SHA",
    )
    # APIと索引は同じ配布資材を使う。合成用のダミー資材と実配布のハッシュ自体は別々に検査する。
    asset = api.get("Code")
    require(
        isinstance(asset, dict)
        and set(asset) == {"S3Bucket", "S3Key"}
        and asset == index.get("Code")
        and isinstance(asset["S3Bucket"], str)
        and isinstance(asset["S3Key"], str)
        and re.fullmatch(r"[a-f0-9]{64}\.zip", asset["S3Key"]),
        "API・索引の同じ配布資材",
    )
    location = re.fullmatch(r"cdk-hnb659fds-assets-(\d{12})-([a-z0-9-]+)", asset["S3Bucket"])
    require(location is not None, "配布資材のアカウント・リージョン")
    account, region = location.groups()
    bucket = target(api_env["BODY_BUCKET"], "AWS::S3::Bucket")
    require(worker_env["BODY_BUCKET"] == ref(bucket), "本文バケットの共有")
    b = resources[bucket]["Properties"]
    require(b.get("VersioningConfiguration") == {"Status": "Enabled"}, "本文の版管理")
    require(
        all(
            b.get("PublicAccessBlockConfiguration", {}).get(k) is True
            for k in ("BlockPublicAcls", "BlockPublicPolicy", "IgnorePublicAcls", "RestrictPublicBuckets")
        ),
        "本文バケットの非公開",
    )
    database, _ = one("AWS::DSQL::Cluster")
    require(all(e.get("DSQL_HOST") == attr(database, "Endpoint") for e in (api_env, worker_env)), "DB参照")
    queue = target(api_env["QUEUE_URL"], "AWS::SQS::Queue")
    q = resources[queue]["Properties"]
    dead, d = one("AWS::SQS::Queue", lambda p: p.get("MessageRetentionPeriod") == 1209600)
    require(
        q.get("RedrivePolicy") == {"deadLetterTargetArn": attr(dead, "Arn"), "maxReceiveCount": 5}
        and q.get("VisibilityTimeout") == 180,
        "再配信・隔離キュー",
    )

    # TLS拒否と参照先を実合成の資源ポリシーで照合する。模擬IAMの実効判定とは区別する。
    _, body_policy = one("AWS::S3::BucketPolicy", lambda p: p.get("Bucket") == ref(bucket))
    require(
        body_policy["PolicyDocument"]["Statement"]
        == [
            {
                "Action": "s3:*",
                "Effect": "Deny",
                "Principal": {"AWS": "*"},
                "Condition": {"Bool": {"aws:SecureTransport": "false"}},
                "Resource": [attr(bucket, "Arn"), join(attr(bucket, "Arn"), "/*")],
            }
        ],
        "本文のTLS限定資源ポリシー",
    )
    for key in (queue, dead):
        _, queue_policy = one("AWS::SQS::QueuePolicy", lambda p: p.get("Queues") == [ref(key)])
        require(
            queue_policy["PolicyDocument"]["Statement"]
            == [
                {
                    "Action": "sqs:*",
                    "Effect": "Deny",
                    "Principal": {"AWS": "*"},
                    "Condition": {"Bool": {"aws:SecureTransport": "false"}},
                    "Resource": attr(key, "Arn"),
                }
            ],
            "キューのTLS限定資源ポリシー",
        )

    def live_alias(function):
        key, props = one(
            "AWS::Lambda::Alias", lambda p: p["FunctionName"] == ref(function) and p["Name"] == "live"
        )
        value = props.get("FunctionVersion")
        link = value.get("Fn::GetAtt") if isinstance(value, dict) else None
        versions = by_type("AWS::Lambda::Version")
        require(
            isinstance(link, list)
            and len(link) == 2
            and link[1] == "Version"
            and link[0] in versions
            and [name for name, props in versions.items() if props.get("FunctionName") == ref(function)]
            == [link[0]],
            "現行関数版を参照しないalias（旧版pinを含む）",
        )
        # 合成用ダミー資材と配布資材ではVersionの論理IDが異なるため、参照整合性だけを検査する。
        return key

    api_alias = live_alias(backend)
    worker_alias = live_alias(worker)
    _, mapping = one("AWS::Lambda::EventSourceMapping")
    require(
        mapping.get("FunctionName") == ref(worker_alias)
        and mapping.get("EventSourceArn") == attr(queue, "Arn")
        and mapping.get("FunctionResponseTypes") == ["ReportBatchItemFailures"]
        and mapping.get("BatchSize") == 5
        and mapping.get("Enabled", True) is True,
        "キューの索引先・部分失敗",
    )
    _, route = one("AWS::ApiGatewayV2::Route", lambda p: p["RouteKey"] == "ANY /api/{proxy+}")
    require(
        route.get("AuthorizationType") == "JWT" and route.get("AuthorizationScopes") == ["openid"],
        "入口のJWT・スコープ",
    )
    auth_key = target(route["AuthorizerId"], "AWS::ApiGatewayV2::Authorizer")
    auth = resources[auth_key]["Properties"]
    pool, _ = one("AWS::Cognito::UserPool")
    client, client_props = one("AWS::Cognito::UserPoolClient", lambda p: p.get("UserPoolId") == ref(pool))
    require(
        auth.get("ApiId") == route["ApiId"]
        and auth.get("AuthorizerType") == "JWT"
        and auth.get("IdentitySource") == ["$request.header.Authorization"]
        and auth.get("JwtConfiguration") == {"Audience": [ref(client)], "Issuer": attr(pool, "ProviderURL")}
        and "openid" in client_props.get("AllowedOAuthScopes", []),
        "JWTの発行者・対象クライアント",
    )
    integration, destination = one(
        "AWS::ApiGatewayV2::Integration", lambda p: p.get("IntegrationUri") == ref(api_alias)
    )
    require(
        route.get("Target") == join("integrations/", ref(integration))
        and destination.get("PayloadFormatVersion") == "2.0"
        and destination.get("IntegrationType") == "AWS_PROXY"
        and route["ApiId"] == destination["ApiId"],
        "入口のAPI統合",
    )
    gateway = target(route["ApiId"], "AWS::ApiGatewayV2::Api")
    _, stage = one("AWS::ApiGatewayV2::Stage", lambda props: props.get("ApiId") == ref(gateway))
    require(stage.get("StageName") == "$default" and stage.get("AutoDeploy") is True, "入口の配備ステージ")
    # ルートが正しくても起動許可の欠落・別API・過剰対象では全経路が実行できない。
    invoke = [
        p
        for p in by_type("AWS::Lambda::Permission").values()
        if p.get("FunctionName") in (ref(api_alias), ref(backend), attr(backend, "Arn"), attr(api_alias, "Arn"))
    ]
    require(
        invoke
        == [
            {
                "Action": "lambda:InvokeFunction",
                "FunctionName": ref(api_alias),
                "Principal": "apigateway.amazonaws.com",
                "SourceArn": join(
                    "arn:",
                    ref("AWS::Partition"),
                    f":execute-api:{region}:{account}:",
                    ref(gateway),
                    "/*/*/api/{proxy+}",
                ),
            }
        ],
        "入口の限定されたLambda起動許可",
    )
    _, distribution = one("AWS::CloudFront::Distribution")
    config = distribution["DistributionConfig"]
    [behavior] = [b for b in config["CacheBehaviors"] if b["PathPattern"] == "api/*"]
    [origin] = [o for o in config["Origins"] if o["Id"] == behavior["TargetOriginId"]]
    require(
        behavior.get("ViewerProtocolPolicy") == "https-only"
        and origin["CustomOriginConfig"]["OriginProtocolPolicy"] == "https-only",
        "入口HTTPS",
    )
    require(
        set(behavior.get("AllowedMethods", [])) == {"GET", "HEAD", "OPTIONS", "POST", "PUT", "PATCH", "DELETE"}
        and behavior.get("CachePolicyId") == "4135ea2d-6df8-44a3-9df3-4b5a84be39ad"
        and behavior.get("OriginRequestPolicyId") == "b689b0a8-53d0-40ab-baf2-68738e2966ac",
        "APIの非キャッシュ・認証ヘッダー転送",
    )
    [header] = [h for h in origin["OriginCustomHeaders"] if h["HeaderName"].lower() == "x-fumitsugi-origin"]
    # 同じ空欄や固定文字列は入口の秘密値ではない。実際に生成する単一の
    # Secrets Manager資源を指し、API・ログイン・CloudFrontで同じ参照を使う。
    origin_secret = api_env.get("ORIGIN_SECRET")
    expression = origin_secret.get("Fn::Join") if isinstance(origin_secret, dict) else None
    require(
        isinstance(expression, list)
        and len(expression) == 2
        and expression[0] == ""
        and isinstance(expression[1], list)
        and len(expression[1]) == 3
        and expression[1][0] == "{{resolve:secretsmanager:"
        and isinstance(expression[1][1], dict)
        and set(expression[1][1]) == {"Ref"}
        and isinstance(expression[1][1]["Ref"], str)
        and expression[1][2] == ":SecretString:::}}",
        "入口秘密値の動的参照",
    )
    secret = target(expression[1][1], "AWS::SecretsManager::Secret")
    require(
        origin_secret == join("{{resolve:secretsmanager:", ref(secret), ":SecretString:::}}")
        and resources[secret]["Properties"].get("GenerateSecretString") == {"ExcludePunctuation": True}
        and "SecretString" not in resources[secret]["Properties"],
        "入口秘密値の生成設定",
    )
    login, login_function = one(
        "AWS::Lambda::Function", lambda p: p["Handler"] == "packages.backend.src.browser_session.handler"
    )
    require(
        login_function.get("Environment", {}).get("Variables", {}).get("ORIGIN_SECRET") == origin_secret
        and header["HeaderValue"] == origin_secret,
        "入口の専用ヘッダーとログインの秘密値参照",
    )
    require(
        origin.get("DomainName") == join(ref(gateway), f".execute-api.{region}.", ref("AWS::URLSuffix")),
        "CloudFrontのAPI転送先",
    )

    # 全部を模擬してIAMの実効権限と称さず、実テンプレートから必要な許可を厳密に検出する。
    def role(props):
        key, name = props["Role"]["Fn::GetAtt"]
        roles = by_type("AWS::IAM::Role")
        require(name == "Arn" and key in roles, "Lambdaロール")
        role_props = roles[key]
        require(
            role_props.get("AssumeRolePolicyDocument")
            == {
                "Version": "2012-10-17",
                "Statement": [
                    {
                        "Action": "sts:AssumeRole",
                        "Effect": "Allow",
                        "Principal": {"Service": "lambda.amazonaws.com"},
                    }
                ],
            },
            "Lambdaロールの信頼関係",
        )
        require(
            not role_props.get("Policies")
            and role_props.get("ManagedPolicyArns")
            == [join("arn:", ref("AWS::Partition"), ":iam::aws:policy/service-role/AWSLambdaBasicExecutionRole")],
            "未評価の追加IAMポリシー",
        )
        return key

    def permits(role_id, resource, *actions):
        statements = [
            s
            for p in by_type("AWS::IAM::Policy").values()
            if ref(role_id) in p["Roles"]
            for s in p["PolicyDocument"]["Statement"]
        ]
        # 未評価の明示Denyや権限境界がある場合は許可と推定しない。
        require(not by_type("AWS::IAM::Role")[role_id].get("PermissionsBoundary"), "権限境界の別検証")
        require(not any(s.get("Effect") == "Deny" for s in statements), "明示拒否の別検証")
        allowed = set()
        for statement in statements:
            if (
                statement.get("Effect") == "Allow"
                and statement.get("Resource") == resource
                and not statement.get("Condition")
            ):
                action = statement["Action"]
                allowed.update([action] if isinstance(action, str) else action)
        require(set(actions) <= allowed, "必要な構成権限 " + ",".join(actions))

    for actor in (role(api), role(index)):
        permits(actor, join(attr(bucket, "Arn"), "/revisions/*"), "s3:GetObject", "s3:PutObject")
        permits(actor, attr(database, "ResourceArn"), "dsql:DbConnect")
    permits(role(api), attr(queue, "Arn"), "sqs:SendMessage")
    permits(
        role(index),
        attr(queue, "Arn"),
        "sqs:ReceiveMessage",
        "sqs:DeleteMessage",
        "sqs:ChangeMessageVisibility",
        "sqs:GetQueueAttributes",
    )
    return {
        "body": bucket,
        "queue": queue,
        "dead": dead,
        "backend": backend,
        "worker": worker,
        "gateway": gateway,
        "login": login,
        "origin_secret": secret,
        "batch": mapping["BatchSize"],
        "visibility": q["VisibilityTimeout"],
        "receive_limit": q["RedrivePolicy"]["maxReceiveCount"],
        "dead_retention": d["MessageRetentionPeriod"],
        "versioning": b["VersioningConfiguration"]["Status"],
        "public_access_block": b["PublicAccessBlockConfiguration"],
    }


def handler_event(actor, path, method="GET", body=None, *, entry=True, session=True):
    """API Gateway v2の合成イベント。JWT署名はこの境界の試験対象外とする。"""
    from packages.backend.src.api import handler
    from packages.backend.src.browser_session import COOKIE, proof

    token = "synthetic-" + actor
    url = urlsplit(path)
    headers = {"authorization": "Bearer " + token, "content-type": "application/json"}
    if entry:
        headers["x-fumitsugi-origin"] = os.environ["ORIGIN_SECRET"]
    event = {
        "version": "2.0",
        "routeKey": "ANY /api/{proxy+}",
        "rawPath": url.path,
        "rawQueryString": url.query,
        "headers": headers,
        "requestContext": {
            "http": {"method": method, "path": url.path, "sourceIp": "127.0.0.1"},
            "authorizer": {"jwt": {"claims": {"sub": actor, "token_use": "access"}}},
        },
        "isBase64Encoded": False,
    }
    if session:
        event["cookies"] = [COOKIE + "=" + proof(token)]
    if body is not None:
        event["body"] = json.dumps(body, ensure_ascii=False)
    return handler(event, SimpleNamespace(aws_request_id=str(uuid4())))


def exercise(configuration):
    """実HTTPハンドラーと実S3/SQS SDKの模擬配送を独立DBで最後まで接続する。"""
    import boto3
    from botocore.stub import ANY, Stubber
    from freezegun import freeze_time
    from moto import mock_aws

    from packages.backend.src.worker import consume
    from packages.database.src.store import transaction

    def forbidden(*args, **kwargs):
        raise AssertionError("模擬サービス外への通信は禁止")

    methods, statuses, measurements = Counter(), Counter(), {}
    with tempfile.TemporaryDirectory(prefix="fumitsugi-synthetic124-") as directory:
        env = {
            "AWS_DEFAULT_REGION": "us-east-1",
            "AWS_REGION": "us-east-1",
            "AWS_EC2_METADATA_DISABLED": "true",
            "AWS_CONFIG_FILE": directory + "/no-config",
            "AWS_SHARED_CREDENTIALS_FILE": directory + "/no-credentials",
            "AWS_ACCESS_KEY_ID": "synthetic",
            "AWS_SECRET_ACCESS_KEY": "synthetic",
            "WIKI_DB": directory + "/db.sqlite",
            "ORIGIN_SECRET": "synthetic-origin",
        }
        with (
            patch.dict(os.environ, env, clear=True),
            mock_aws(config={"core": {"service_whitelist": ["s3", "sqs"]}}),
            patch("botocore.httpsession.URLLib3Session.send", forbidden),
        ):
            s3, sqs = boto3.client("s3"), boto3.client("sqs")
            bucket = configuration["body"].lower()
            s3.create_bucket(Bucket=bucket)
            s3.put_bucket_versioning(
                Bucket=bucket, VersioningConfiguration={"Status": configuration["versioning"]}
            )
            measurements["bucket_versioning"] = s3.get_bucket_versioning(Bucket=bucket).get("Status")
            assert measurements["bucket_versioning"] == configuration["versioning"]
            s3.put_public_access_block(
                Bucket=bucket, PublicAccessBlockConfiguration=configuration["public_access_block"]
            )
            measurements["public_access_block"] = s3.get_public_access_block(Bucket=bucket)[
                "PublicAccessBlockConfiguration"
            ]
            assert measurements["public_access_block"] == configuration["public_access_block"]
            dead = sqs.create_queue(
                QueueName=configuration["dead"],
                Attributes={"MessageRetentionPeriod": str(configuration["dead_retention"])},
            )["QueueUrl"]
            dead_arn = sqs.get_queue_attributes(QueueUrl=dead, AttributeNames=["QueueArn"])["Attributes"][
                "QueueArn"
            ]
            queue = sqs.create_queue(
                QueueName=configuration["queue"],
                Attributes={
                    "VisibilityTimeout": str(configuration["visibility"]),
                    "RedrivePolicy": json.dumps(
                        {"deadLetterTargetArn": dead_arn, "maxReceiveCount": configuration["receive_limit"]}
                    ),
                },
            )["QueueUrl"]
            actual_queue = sqs.get_queue_attributes(
                QueueUrl=queue, AttributeNames=["VisibilityTimeout", "RedrivePolicy"]
            )["Attributes"]
            actual_dead = sqs.get_queue_attributes(QueueUrl=dead, AttributeNames=["MessageRetentionPeriod"])[
                "Attributes"
            ]
            redrive = json.loads(actual_queue["RedrivePolicy"])
            assert redrive["deadLetterTargetArn"] == dead_arn
            measurements["queue_settings"] = {
                "visibility": int(actual_queue["VisibilityTimeout"]),
                "receive_limit": int(redrive["maxReceiveCount"]),
                "dead_retention": int(actual_dead["MessageRetentionPeriod"]),
            }
            assert measurements["queue_settings"] == {
                k: configuration[k] for k in ("visibility", "receive_limit", "dead_retention")
            }
            os.environ.update(BODY_BUCKET=bucket, QUEUE_URL=queue)

            def call(actor, path, status=200, method="GET", body=None):
                result = handler_event(actor, "/api/" + path, method, body)
                methods[method] += 1
                statuses[str(result["statusCode"])] += 1
                assert result["statusCode"] == status, (
                    method,
                    path,
                    status,
                    result["statusCode"],
                    result.get("body"),
                )
                if result.get("isBase64Encoded"):
                    return base64.b64decode(result["body"])
                return json.loads(result["body"])

            def count(kind):
                with transaction() as db:
                    return len(db.rows(kind))

            owner, lead, reader = "owner", "lead", "reader"
            for condition, options in ((403, {"entry": False}), (401, {"session": False})):
                actual = handler_event(owner, "/api/me", **options)["statusCode"]
                assert actual == condition
                methods["GET"] += 1
                statuses[str(actual)] += 1
            assert call(owner, "me")["subject"] == owner
            assert call(lead, "me")["subject"] == lead and call(reader, "me")["subject"] == reader
            audience = call(
                owner,
                "groups",
                201,
                "POST",
                {"kind": "プロジェクト", "name": "合成閲覧", "leaders": [owner], "members": [lead, reader]},
            )
            project = call(
                owner,
                "groups",
                201,
                "POST",
                {
                    "kind": "プロジェクト",
                    "name": "合成執筆",
                    "leaders": [owner, lead],
                    "viewers": [audience["id"]],
                },
            )
            doc = call(
                owner,
                "documents",
                201,
                "POST",
                {
                    "project": project["id"],
                    "steps": ["project_leader"],
                    "access_steps": ["project_leader"],
                    "viewers": [audience["id"]],
                },
            )
            path = "documents/" + doc["id"]
            text, title, attached = "出張手順は合成検証専用です。", "合成公開文書", b"synthetic attachment"
            draft = call(
                owner,
                path + "/revisions",
                201,
                "POST",
                {
                    "expected": doc["sequence"],
                    "title": title,
                    "sections": [{"heading": "確認", "text": text}],
                    "attachments": [{"name": "proof.bin", "data": base64.b64encode(attached).decode()}],
                },
            )
            revision = draft["draft"]
            call(reader, path, 404)
            assert (
                call(reader, "notices") == [] and call(reader, "search", 200, "POST", {"query": "出張手順"}) == []
            )
            measurements["before_publication"] = {kind: count(kind) for kind in ("outbox", "notice", "index")}
            assert measurements["before_publication"] == {"outbox": 0, "notice": 0, "index": 0}
            assert not sqs.receive_message(QueueUrl=queue).get("Messages")
            with freeze_time(tick=True) as clock:
                # 実AWSの権限判定ではなく、SDKのAccessDeniedを一度注入する。
                denied = boto3.client("sqs")
                factory = boto3.client
                with Stubber(denied) as failure:
                    failure.add_client_error(
                        "send_message",
                        service_error_code="AccessDenied",
                        http_status_code=403,
                        expected_params={
                            "QueueUrl": queue,
                            "DelaySeconds": 60,
                            "MessageBody": revision,
                            "MessageAttributes": {"trace": {"DataType": "String", "StringValue": ANY}},
                        },
                    )
                    with patch(
                        "boto3.client",
                        side_effect=lambda service, *a, **kw: (
                            denied if service == "sqs" else factory(service, *a, **kw)
                        ),
                    ):
                        published = call(
                            lead,
                            path + "/votes",
                            200,
                            "POST",
                            {"revision": revision, "accept": True, "expected": draft["sequence"]},
                        )
                    failure.assert_no_pending_responses()
                measurements["after_denied_delivery"] = {
                    kind: count(kind) for kind in ("outbox", "notice", "index")
                }
                assert measurements["after_denied_delivery"] == {"outbox": 1, "notice": 0, "index": 0}
                assert not sqs.receive_message(QueueUrl=queue).get("Messages")
                # HTTPワーカースレッドではfreezegunが実時刻を返す場合があるため、
                # 永続化されたretry_atの境界をoutboxの時計だけに注入する。
                with transaction() as db:
                    retry_at = db.get("outbox", revision)["retry_at"]
                with patch("packages.backend.src.outbox.time", SimpleNamespace(time=lambda: retry_at - 1)):
                    assert call(owner, "me")["subject"] == owner
                with transaction() as db:
                    assert db.get("outbox", revision)["retry_at"] == retry_at
                assert not sqs.receive_message(QueueUrl=queue).get("Messages")
                with patch("packages.backend.src.outbox.time", SimpleNamespace(time=lambda: retry_at)):
                    assert call(owner, "me")["subject"] == owner
                with transaction() as db:
                    measurements["retry_interval_seconds"] = db.get("outbox", revision)["retry_at"] - retry_at
                    assert measurements["retry_interval_seconds"] == 300
                assert (
                    sqs.get_queue_attributes(
                        QueueUrl=queue, AttributeNames=["ApproximateNumberOfMessagesDelayed"]
                    )["Attributes"]["ApproximateNumberOfMessagesDelayed"]
                    == "1"
                )
                assert published["published"] == revision
                assert count("outbox") == 1 and count("notice") == count("index") == 0
                obj = s3.get_object(Bucket=bucket, Key="revisions/" + revision)
                with obj["Body"] as body:
                    saved = json.load(body)
                assert saved["sections"] == [{"heading": "確認", "text": text}]
                assert saved["attachments"] == [{"name": "proof.bin", "data": base64.b64encode(attached).decode()}]
                assert not sqs.receive_message(QueueUrl=queue).get("Messages")
                clock.tick(61)
                delivered = sqs.receive_message(
                    QueueUrl=queue,
                    MaxNumberOfMessages=configuration["batch"],
                    MessageAttributeNames=["All"],
                    AttributeNames=["ApproximateReceiveCount"],
                )["Messages"]
                measurements["queue_messages"] = len(delivered)
                [message] = delivered
                assert message["Body"] == revision
                trace = message["MessageAttributes"]["trace"]["StringValue"]
                record = {
                    "body": message["Body"],
                    "messageId": message["MessageId"],
                    "messageAttributes": {"trace": {"stringValue": trace}},
                }
                denied_s3 = boto3.client("s3")
                with Stubber(denied_s3) as read_denied:
                    read_denied.add_client_error(
                        "get_object",
                        service_error_code="AccessDenied",
                        http_status_code=403,
                        expected_params={"Bucket": bucket, "Key": "revisions/" + revision},
                    )
                    with patch(
                        "boto3.client",
                        side_effect=lambda service, *a, **kw: (
                            denied_s3 if service == "s3" else factory(service, *a, **kw)
                        ),
                    ):
                        outcome = consume({"Records": [record]}, SimpleNamespace(aws_request_id=str(uuid4())))
                    read_denied.assert_no_pending_responses()
                assert outcome == {"batchItemFailures": [{"itemIdentifier": record["messageId"]}]}
                failures = [len(outcome["batchItemFailures"])]
                measurements["after_denied_worker"] = {kind: count(kind) for kind in ("outbox", "notice", "index")}
                assert measurements["after_denied_worker"] == {"outbox": 1, "notice": 0, "index": 0}
                # Lambdaマッピング自体は模擬しない。失敗IDを実workerから取得し、実SQS SDKで未削除・再可視を検査する。
                clock.tick(configuration["visibility"] // 2)
                assert not sqs.receive_message(QueueUrl=queue).get("Messages")
                clock.tick(configuration["visibility"])
                [redelivered] = sqs.receive_message(
                    QueueUrl=queue,
                    MaxNumberOfMessages=configuration["batch"],
                    MessageAttributeNames=["All"],
                    AttributeNames=["ApproximateReceiveCount"],
                )["Messages"]
                measurements["queue_receive_counts"] = [
                    int(item["Attributes"]["ApproximateReceiveCount"]) for item in (message, redelivered)
                ]
                measurements["same_message_redelivered"] = (
                    redelivered["MessageId"] == message["MessageId"]
                    and redelivered["Body"] == message["Body"]
                    and redelivered["MessageAttributes"] == message["MessageAttributes"]
                )
                assert measurements["queue_receive_counts"] == [1, 2] and measurements["same_message_redelivered"]
                for trial in range(2):
                    outcome = consume({"Records": [record]}, SimpleNamespace(aws_request_id=str(uuid4())))
                    assert outcome == {"batchItemFailures": []}
                    failures.append(len(outcome["batchItemFailures"]))
                    if trial == 0:
                        sqs.delete_message(QueueUrl=queue, ReceiptHandle=redelivered["ReceiptHandle"])
                measurements["worker_failures_by_delivery"] = failures
                measurements["after_worker"] = {kind: count(kind) for kind in ("outbox", "notice", "index")}
                assert measurements["after_worker"] == {"outbox": 0, "notice": 1, "index": 1}
                assert not sqs.receive_message(QueueUrl=queue).get("Messages")
            assert [row["id"] for row in call(owner, "notices")] == [doc["id"]]
            assert call(reader, "notices") == []
            request = call(reader, path + "/access-requests", 201, "POST")
            call(reader, path, 404)
            access = "access-requests/" + request["id"]
            granted = call(
                lead, access + "/votes", 200, "POST", {"expected": request["generation"], "accept": True}
            )
            assert granted["status"] == "承認済み"
            assert call(reader, path)["id"] == revision
            assert call(reader, path + "/attachments/proof.bin") == attached
            assert [row["id"] for row in call(reader, "notices")] == [doc["id"]]
            assert any(
                row["revision"] == revision for row in call(reader, "search", 200, "POST", {"query": "出張手順"})
            )
            revoked = call(owner, access + "/revocation", 200, "POST", {"expected": granted["generation"]})
            assert revoked["status"] == "取消済み"
            call(reader, path, 404)
            call(reader, path + "/attachments/proof.bin", 404)
            assert (
                call(reader, "notices") == [] and call(reader, "search", 200, "POST", {"query": "出張手順"}) == []
            )
            assert call(owner, path)["id"] == revision and call(owner, path + "/attachments/proof.bin") == attached
            assert [row["id"] for row in call(owner, "notices")] == [doc["id"]]
            assert count("notice") == count("index") == 1
            versions = s3.list_object_versions(Bucket=bucket, Prefix="revisions/" + revision)["Versions"]
            assert len(versions) == 1 and versions[0]["IsLatest"]
            measurements["object_versions"] = len(versions)
            measurements["attachment_bytes"] = len(base64.b64decode(saved["attachments"][0]["data"]))
            measurements["after_revocation"] = {kind: count(kind) for kind in ("outbox", "notice", "index")}

            # 実公開から2件を同一バッチに入れ、一方の本文読取だけを継続して拒否する。
            # SDKのエラー注入であり、実IAM判定やLambdaイベントソースマッピングの模擬ではない。
            from botocore.exceptions import ClientError

            revisions = []
            with freeze_time(tick=True) as clock:
                for label in ("成功側", "継続失敗側"):
                    second_doc = call(
                        owner,
                        "documents",
                        201,
                        "POST",
                        {"project": project["id"], "steps": ["project_leader"], "viewers": [audience["id"]]},
                    )
                    second_path = "documents/" + second_doc["id"]
                    second_draft = call(
                        owner,
                        second_path + "/revisions",
                        201,
                        "POST",
                        {
                            "expected": second_doc["sequence"],
                            "title": label,
                            "sections": [{"heading": "確認", "text": "合成の混在バッチ"}],
                        },
                    )
                    second_published = call(
                        lead,
                        second_path + "/votes",
                        200,
                        "POST",
                        {"revision": second_draft["draft"], "accept": True, "expected": second_draft["sequence"]},
                    )
                    assert second_published["published"] == second_draft["draft"]
                    revisions.append(second_published["published"])
                good_revision, denied_revision = revisions
                assert good_revision != denied_revision and count("outbox") == 2
                assert count("notice") == count("index") == 1
                clock.tick(61)

                def receive(url):
                    return sqs.receive_message(
                        QueueUrl=url,
                        MaxNumberOfMessages=configuration["batch"],
                        MessageAttributeNames=["All"],
                        AttributeNames=["ApproximateReceiveCount"],
                    ).get("Messages", [])

                def worker_records(items):
                    return [
                        {
                            "body": item["Body"],
                            "messageId": item["MessageId"],
                            "messageAttributes": {
                                "trace": {"stringValue": item["MessageAttributes"]["trace"]["StringValue"]}
                            },
                        }
                        for item in items
                    ]

                def read_object(params, **_):
                    if params.get("Key") == "revisions/" + denied_revision:
                        raise ClientError({"Error": {"Code": "AccessDenied", "Message": "synthetic"}}, "GetObject")

                restricted = boto3.client("s3")
                restricted.meta.events.register("before-parameter-build.s3.GetObject", read_object)
                initial = receive(queue)
                assert len(initial) == 2 and {item["Body"] for item in initial} == set(revisions)
                [bad] = [item for item in initial if item["Body"] == denied_revision]
                [good] = [item for item in initial if item["Body"] == good_revision]
                assert bad["MessageId"] != good["MessageId"]
                failure_counts, received_counts = [], []
                same = True
                factory = boto3.client
                with patch(
                    "boto3.client",
                    side_effect=lambda service, *a, **kw: (
                        restricted if service == "s3" else factory(service, *a, **kw)
                    ),
                ):
                    for attempt in range(1, configuration["receive_limit"] + 1):
                        batch = initial if attempt == 1 else receive(queue)
                        assert len(batch) == (2 if attempt == 1 else 1)
                        [current] = [item for item in batch if item["Body"] == denied_revision]
                        received_counts.append(int(current["Attributes"]["ApproximateReceiveCount"]))
                        same = same and all(
                            current[k] == bad[k] for k in ("Body", "MessageId", "MessageAttributes")
                        )
                        outcome = consume(
                            {"Records": worker_records(batch)}, SimpleNamespace(aws_request_id=str(uuid4()))
                        )
                        assert outcome == {"batchItemFailures": [{"itemIdentifier": bad["MessageId"]}]}
                        failure_counts.append(len(outcome["batchItemFailures"]))
                        if attempt == 1:
                            # 実workerが返した失敗ID以外だけをアプリ側で明示削除する。
                            sqs.delete_message(QueueUrl=queue, ReceiptHandle=good["ReceiptHandle"])
                        with transaction() as db:
                            assert db.get("index", good_revision) and db.get("notice", good_revision)
                            assert not db.get("outbox", good_revision)
                            assert db.get("outbox", denied_revision)
                            assert not db.get("index", denied_revision) and not db.get("notice", denied_revision)
                        assert not receive(queue)
                        clock.tick(configuration["visibility"] + 1)
                # redriveは模擬SQSの実処理。手作業でDLQへ送らない。
                source_empty = not receive(queue)
                isolated = receive(dead)
                assert source_empty and len(isolated) == 1
                assert isolated[0]["Body"] == bad["Body"]
                assert isolated[0]["MessageAttributes"] == bad["MessageAttributes"]
                assert same and received_counts == list(range(1, configuration["receive_limit"] + 1))
                with transaction() as db:
                    good_kept = bool(
                        db.get("index", good_revision)
                        and db.get("notice", good_revision)
                        and not db.get("outbox", good_revision)
                    )
                    bad_kept = bool(
                        db.get("outbox", denied_revision)
                        and not db.get("index", denied_revision)
                        and not db.get("notice", denied_revision)
                    )
                measurements["mixed_batch"] = {
                    "initial_messages": len(initial),
                    "failure_counts": failure_counts,
                    "failed_receive_counts": received_counts,
                    "dead_messages": len(isolated),
                    "same_failed_identity": same,
                    "source_empty": source_empty,
                    "successful_index_and_notice": good_kept,
                    "failed_retained_outbox_only": bad_kept,
                    "after_redrive": {kind: count(kind) for kind in ("outbox", "notice", "index")},
                }
    measurements["http_methods"] = dict(methods)
    measurements["http_status"] = dict(statuses)
    return {"checks": list(CHECKS), "measurements": measurements}


REPORT = "synthetic-lifecycle.json"
TEMPLATE = "synthetic-lifecycle-template.json"


def expected(template, source, attempt):
    if type(attempt) is not int or attempt < 1:
        raise ValueError("模擬経路の試行番号が不正です。")
    data = template.read_bytes()
    return {
        "source": source,
        "attempt": attempt,
        "template_sha256": hashlib.sha256(data).hexdigest(),
        "scope": "synthetic only; production G6 not evaluated",
        "conditions": ["OPS-064", "QA-146", "QA-206"],
        "configuration": plan(json.loads(data), source["sha"]),
        "checks": list(CHECKS),
        "measurements": MEASUREMENTS,
        "not_executed": UNSUPPORTED,
    }


def receipt(template, source, attempt):
    if not __debug__:
        raise RuntimeError("業務経路の検査を省略できません。")
    result = expected(template, source, attempt)
    result.update(exercise(result["configuration"]))
    return verify(result, template, source, attempt)


def verify(report, template, source, attempt, distribution=None):
    required = expected(template, source, attempt)
    if json.dumps(report, sort_keys=True) != json.dumps(required, sort_keys=True):
        raise ValueError("模擬経路の版・構成・検査集合・未実行の記録が不一致です。")
    if (
        distribution is not None
        and plan(json.loads(distribution.read_bytes()), source["sha"]) != required["configuration"]
    ):
        raise ValueError("合成試験と配布構成の参照が不一致です。")
    return report


if __name__ == "__main__":
    from packages.tools.ci.provenance import identity

    parser = argparse.ArgumentParser()
    parser.add_argument("template", type=Path)
    parser.add_argument("report", type=Path)
    parser.add_argument("--check-attempt", type=int)
    parser.add_argument("--distribution", type=Path)
    args = parser.parse_args()
    source = identity()
    attempt = int(os.environ["GITHUB_RUN_ATTEMPT"])
    if args.check_attempt is not None:
        if args.check_attempt > attempt:
            raise ValueError("模擬経路の試行番号が不正です。")
        verify(json.loads(args.report.read_bytes()), args.template, source, args.check_attempt, args.distribution)
    else:
        result = receipt(args.template, source, attempt)
        with args.report.open("x", encoding="utf-8") as out:
            json.dump(result, out, ensure_ascii=False, indent=2)
            out.write("\n")
        print("合成AWS経路：" + str(len(result["checks"])) + "検査成功。本番G6は未実行。")
