"""配備構成。

入出力：CDKの設定から文継のCloudFormationテンプレートを生成する。
副作用：合成した配備資材を出力する。
"""

import argparse
import json
import os
import re
from pathlib import Path

from aws_cdk import (
    App,
    CfnOutput,
    CfnParameter,
    CfnResource,
    Duration,
    Environment,
    RemovalPolicy,
    Stack,
    Tags,
)
from aws_cdk import (
    aws_apigatewayv2 as gw,
)
from aws_cdk import (
    aws_apigatewayv2_authorizers as auth,
)
from aws_cdk import (
    aws_apigatewayv2_integrations as integrations,
)
from aws_cdk import (
    aws_cloudfront as cf,
)
from aws_cdk import (
    aws_cloudfront_origins as origins,
)
from aws_cdk import (
    aws_cognito as cognito,
)
from aws_cdk import (
    aws_dsql as dsql,
)
from aws_cdk import (
    aws_iam as iam,
)
from aws_cdk import (
    aws_lambda as fn,
)
from aws_cdk import (
    aws_lambda_event_sources as events,
)
from aws_cdk import aws_logs as logs
from aws_cdk import aws_logs_destinations as destinations
from aws_cdk import (
    aws_s3 as s3,
)
from aws_cdk import (
    aws_s3_deployment as deployment,
)
from aws_cdk import (
    aws_secretsmanager as sm,
)
from aws_cdk import aws_sns as sns
from aws_cdk import (
    aws_sqs as sqs,
)
from aws_cdk import aws_stepfunctions as sfn
from aws_cdk import aws_stepfunctions_tasks as tasks

if __package__:
    from .approval_graph_floor import (
        GRAPH_FORMAT,
        NATIVE_ACTIVATION_ASSET,
        NATIVE_READER_FORMAT,
        deployment_configuration,
        native_activation_payload,
        reader_contract,
    )
else:
    from approval_graph_floor import (
        GRAPH_FORMAT,
        NATIVE_ACTIVATION_ASSET,
        NATIVE_READER_FORMAT,
        deployment_configuration,
        native_activation_payload,
        reader_contract,
    )


class PortalStack(Stack):
    def __init__(
        self,
        scope,
        name,
        *,
        asset_root=Path("."),
        pins_file=None,
        graph_file=None,
        native_file=None,
        verify_only=False,
        **kwargs,
    ):
        super().__init__(scope, name, **kwargs)
        site, body, evidence = [
            s3.Bucket(
                self,
                key,
                enforce_ssl=True,
                block_public_access=s3.BlockPublicAccess.BLOCK_ALL,
                encryption=s3.BucketEncryption.S3_MANAGED,
                versioned=True,
                removal_policy=RemovalPolicy.RETAIN,
            )
            for key in ("Site", "Documents", "Evidence")
        ]
        for bucket, purpose in ((site, "portal"), (body, "revisions"), (evidence, "verification")):
            Tags.of(bucket).add("FumitsugiPurpose", purpose)
        Tags.of(self).add("Application", "Fumitsugi")
        cluster = dsql.CfnCluster(self, "Database", deletion_protection_enabled=True)
        cluster.apply_removal_policy(RemovalPolicy.RETAIN)
        code = fn.Code.from_asset(str(asset_root / "build/lambda"))
        role = iam.Role(
            self,
            "ApplicationRole",
            assumed_by=iam.ServicePrincipal("lambda.amazonaws.com"),
            managed_policies=[
                iam.ManagedPolicy.from_aws_managed_policy_name("service-role/AWSLambdaBasicExecutionRole")
            ],
        )
        role.add_to_policy(iam.PolicyStatement(actions=["dsql:DbConnect"], resources=[cluster.attr_resource_arn]))
        secret = sm.Secret(
            self, "OriginSecret", generate_secret_string=sm.SecretStringGenerator(exclude_punctuation=True)
        )
        origin_key = secret.secret_value.unsafe_unwrap()
        queue, operations, topic = self.notifications(code)

        def release(function, key):
            if source := os.environ.get("VERIFIED_COMMIT") or os.environ.get("GITHUB_SHA"):
                if not re.fullmatch("[0-9a-f]{40}", source):
                    raise ValueError("関数の配備元SHAが不正です。")
                function.add_environment("FUMITSUGI_SOURCE_SHA", source)
            version = function.current_version
            version.apply_removal_policy(RemovalPolicy.RETAIN)
            alias = fn.Alias(self, key + "Live", alias_name="live", version=version)
            if pin := pins.get(key):
                alias.node.default_child.function_version = str(pin)
            CfnOutput(self, key + "Version", value=version.version)
            return alias

        pins_file = (
            pins_file if pins_file is not None else Path(__file__).resolve().parents[2] / "deploy/rollback.json"
        )
        pins = json.loads(pins_file.read_text(encoding="utf-8"))
        if (
            not isinstance(pins, dict)
            or len(pins) > 1
            or pins.keys() - {"Api", "Worker", "Encoder"}
            or any(type(v) is not int or v < 1 for v in pins.values())
        ):
            raise ValueError("切り戻す関数と公開済みの正の版番号を1組指定してください。")
        graph_file = (
            graph_file
            if graph_file is not None
            else Path(__file__).resolve().parents[2] / "deploy/approval-graph.json"
        )
        native_file = (
            native_file
            if native_file is not None
            else Path(__file__).resolve().parents[2] / "deploy/native-spreadsheet.json"
        )
        formats = deployment_configuration(graph_file, native_file, pins)
        approval_graph = formats["approval_graph"]
        native = formats["native_spreadsheet"]
        CfnOutput(self, "ApprovalGraphFloor", value=json.dumps(approval_graph["floor"], sort_keys=True))
        CfnOutput(self, "NativeSpreadsheetFloor", value=json.dumps(native["floor"], sort_keys=True))
        encoder = fn.Function(
            self,
            "JapaneseEncoder",
            runtime=fn.Runtime.PYTHON_3_14,
            code=fn.Code.from_asset(str(asset_root / "build/encoder")),
            handler="handler.handler",
            memory_size=2048,
            log_group=operations,
            logging_format=fn.LoggingFormat.JSON,
            timeout=Duration.seconds(25),
        )
        encoder_live = release(encoder, "Encoder")
        encoder_live.grant_invoke(role)
        env = {
            "ENCODER": encoder_live.function_arn,
            "DSQL_HOST": cluster.attr_endpoint,
            "BODY_BUCKET": body.bucket_name,
        }

        database_layer = fn.LayerVersion(
            self,
            "DatabaseDependencies",
            code=fn.Code.from_asset(str(asset_root / "build/dsql-layer.zip")),
            compatible_runtimes=[fn.Runtime.PYTHON_3_14],
            compatible_architectures=[fn.Architecture.X86_64],
            removal_policy=RemovalPolicy.RETAIN,
        )

        def function(key, handler, **options):
            return fn.Function(
                self,
                key,
                code=code,
                runtime=fn.Runtime.PYTHON_3_14,
                handler=handler,
                timeout=Duration.seconds(30),
                memory_size=1024,
                log_group=operations,
                logging_format=fn.LoggingFormat.JSON,
                **options,
            )

        contract = reader_contract(asset_root / "build/lambda")
        if approval_graph["floor"] is not None and approval_graph["floor"]["reader_contract"] != contract:
            raise ValueError("共同床の読取り契約と配備するAPIの保存形式が一致しません。")
        if verify_only and (self.account != "111111111111" or "FUMITSUGI_NATIVE_DEPLOYMENT_GATE" in os.environ):
            raise ValueError("検査用の合成は隔離アカウントに限定します。")
        # 検査用の合成では書込許可を発行しない。実際の配備には既存のG6と不変資材が必要。
        native_activation = (
            None if verify_only else native_activation_payload(formats, pins, asset_root / "build/lambda")
        )
        activation_asset = asset_root / "build/lambda" / NATIVE_ACTIVATION_ASSET
        if native_activation is not None:
            expected_asset = json.dumps(native_activation, sort_keys=True, separators=(",", ":")).encode("utf-8")
            if (
                not activation_asset.is_file()
                or activation_asset.is_symlink()
                or activation_asset.read_bytes() != expected_asset
            ):
                raise ValueError("本番編集のG6証跡と同一配布資材が一致しません。")
        elif activation_asset.exists():
            raise ValueError("無効化中の配布資材に本番編集のG6証跡を含められません。")
        backend = function(
            "ApiHandler",
            "packages.backend.src.api.handler",
            role=role,
            layers=[database_layer],
            environment={
                **env,
                "QUEUE_URL": queue.queue_url,
                "ORIGIN_SECRET": origin_key,
                "FUMITSUGI_APPROVAL_GRAPH_FORMAT": str(GRAPH_FORMAT),
                "FUMITSUGI_APPROVAL_GRAPH_ENABLED": "1" if approval_graph["enabled"] else "0",
                "FUMITSUGI_APPROVAL_GRAPH_ACTIVATION_RUN": str(approval_graph["activation_run"] or 0),
                "FUMITSUGI_NATIVE_SPREADSHEET_FORMAT": str(NATIVE_READER_FORMAT),
                "FUMITSUGI_SHARED_READER_SHA256": contract,
                "FUMITSUGI_NATIVE_SPREADSHEETS": "1" if native_activation is not None else "0",
                "FUMITSUGI_NATIVE_SPREADSHEET_FLOOR_RUN": str(
                    native["floor"]["production_run"] if native["floor"] else 0
                ),
                "FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN": str(
                    native["activation_run"] if native_activation else 0
                ),
                **(
                    {
                        "FUMITSUGI_NATIVE_RELEASE_RUN": str(native_activation["deployment"]["run"]),
                        "FUMITSUGI_NATIVE_RELEASE_ATTEMPT": str(native_activation["deployment"]["attempt"]),
                    }
                    if native_activation
                    else {}
                ),
            },
        )
        worker = function(
            "IndexHandler",
            "packages.backend.src.worker.consume",
            role=role,
            layers=[database_layer],
            environment=env,
        )
        migration = function(
            "Migrate",
            "packages.backend.src.worker.migrate",
            function_name="Fumitsugi-Migrate",
            layers=[database_layer],
            environment={"DSQL_HOST": cluster.attr_endpoint, "APP_ROLE": role.role_arn},
        )
        migration.add_to_role_policy(
            iam.PolicyStatement(actions=["dsql:DbConnectAdmin"], resources=[cluster.attr_resource_arn])
        )
        role.add_to_policy(
            iam.PolicyStatement(
                actions=["s3:GetObject", "s3:PutObject"], resources=[body.arn_for_objects("revisions/*")]
            )
        )
        queue.grant_send_messages(role)
        backend_live = release(backend, "Api")
        worker_live = release(worker, "Worker")
        worker.add_event_source(events.SqsEventSource(queue, batch_size=5, report_batch_item_failures=True))
        [mapping] = [child for child in worker.node.find_all() if isinstance(child, fn.CfnEventSourceMapping)]
        mapping.function_name = worker_live.function_arn
        api = gw.HttpApi(self, "Api")
        host = f"{api.api_id}.execute-api.{self.region}.{self.url_suffix}"
        secure = cf.ViewerProtocolPolicy.REDIRECT_TO_HTTPS
        api_behavior = cf.BehaviorOptions(
            origin=origins.HttpOrigin(host, custom_headers={"X-Fumitsugi-Origin": origin_key}),
            allowed_methods=cf.AllowedMethods.ALLOW_ALL,
            cache_policy=cf.CachePolicy.CACHING_DISABLED,
            origin_request_policy=cf.OriginRequestPolicy.ALL_VIEWER_EXCEPT_HOST_HEADER,
            viewer_protocol_policy=cf.ViewerProtocolPolicy.HTTPS_ONLY,
        )
        edge = cf.Distribution(
            self,
            "Portal",
            default_root_object="index.html",
            default_behavior=cf.BehaviorOptions(
                origin=origins.S3BucketOrigin.with_origin_access_control(site),
                viewer_protocol_policy=secure,
                response_headers_policy=cf.ResponseHeadersPolicy.SECURITY_HEADERS,
            ),
            additional_behaviors={"api/*": api_behavior, "login/session": api_behavior},
        )
        url = f"https://{edge.distribution_domain_name}/"
        pool = cognito.UserPool(
            self,
            "Users",
            self_sign_up_enabled=False,
            sign_in_aliases=cognito.SignInAliases(email=True),
            mfa=cognito.Mfa.REQUIRED,
            mfa_second_factor=cognito.MfaSecondFactor(otp=True, sms=False),
            removal_policy=RemovalPolicy.RETAIN,
        )
        pool.node.default_child.user_pool_tags = {"Application": "Fumitsugi"}
        invitation = function(
            "DirectoryInvite", "packages.backend.src.directory.provision", environment={"POOL": pool.user_pool_id}
        )
        invitation.add_to_role_policy(
            iam.PolicyStatement(
                actions=["cognito-idp:AdminCreateUser", "cognito-idp:AdminGetUser"], resources=[pool.user_pool_arn]
            )
        )
        invitation.grant_invoke(role)
        backend.add_environment("INVITE_FUNCTION", invitation.function_name)
        self.verification(evidence, pool, code, database_layer, body, cluster, migration)
        domain = pool.add_domain(
            "Login",
            cognito_domain=cognito.CognitoDomainOptions(domain_prefix=f"fumitsugi-{self.account}-{self.region}"),
        )
        client = pool.add_client(
            "Browser",
            generate_secret=False,
            prevent_user_existence_errors=True,
            o_auth=cognito.OAuthSettings(
                flows=cognito.OAuthFlows(authorization_code_grant=True),
                scopes=[cognito.OAuthScope.OPENID],
                callback_urls=[url],
                logout_urls=[url],
            ),
        )
        cognito.CfnUserPoolGroup(self, "AdminGroup", user_pool_id=pool.user_pool_id, group_name="admins")
        cognito.CfnUserPoolGroup(self, "AuditGroup", user_pool_id=pool.user_pool_id, group_name="auditors")
        api.add_routes(
            path="/api/{proxy+}",
            methods=[gw.HttpMethod.ANY],
            integration=integrations.HttpLambdaIntegration("Backend", backend_live),
            authorizer=auth.HttpJwtAuthorizer(
                "Identity", pool.user_pool_provider_url, jwt_audience=[client.user_pool_client_id]
            ),
            authorization_scopes=["openid"],
        )
        login = function(
            "BrowserSession",
            "packages.backend.src.browser_session.handler",
            environment={
                "PORTAL_URL": url,
                "BROWSER_CLIENT": client.user_pool_client_id,
                "TOKEN_ENDPOINT": domain.base_url() + "/oauth2/token",
                "ORIGIN_SECRET": origin_key,
            },
        )
        api.add_routes(
            path="/login/session",
            methods=[gw.HttpMethod.POST, gw.HttpMethod.DELETE],
            integration=integrations.HttpLambdaIntegration("LoginSession", login),
        )
        deployment.BucketDeployment(
            self,
            "PublishSite",
            destination_bucket=site,
            distribution=edge,
            sources=[
                deployment.Source.asset(str(asset_root / "packages/frontend/dist")),
                deployment.Source.json_data(
                    "auth.json", {"domain": domain.base_url(), "client": client.user_pool_client_id}
                ),
            ],
        )
        for key, value in {
            "FailureTopic": topic.topic_arn,
            "FailureLogGroup": operations.log_group_name,
            "PortalUrl": url,
            "Migration": migration.function_name,
            "OriginUrl": api.api_endpoint,
            "UserPool": pool.user_pool_id,
        }.items():
            CfnOutput(self, key, value=value)
        for resource in self.node.find_all():
            if isinstance(resource, CfnResource):
                resource.add_metadata("FumitsugiConstruct", resource.node.path)

    def notifications(self, code):
        dead = sqs.Queue(self, "FailedIndex", enforce_ssl=True, retention_period=Duration.days(14))
        queue = sqs.Queue(
            self,
            "Publication",
            enforce_ssl=True,
            visibility_timeout=Duration.minutes(3),
            dead_letter_queue=sqs.DeadLetterQueue(queue=dead, max_receive_count=5),
        )
        operations = logs.LogGroup(self, "Operations", retention=logs.RetentionDays.ONE_MONTH)
        topic = sns.Topic(self, "Failures")
        delivery = sfn.StateMachine(
            self,
            "FailureDelivery",
            definition_body=sfn.DefinitionBody.from_chainable(
                tasks.SnsPublish(
                    self,
                    "SendFailure",
                    topic=topic,
                    subject="文継の処理で障害が発生しました",
                    message=sfn.TaskInput.from_json_path_at("$.message"),
                ).add_retry(errors=["SNS.InternalError", "SNS.Throttled"], max_attempts=3)
            ),
        )
        reporter = fn.Function(
            self,
            "ErrorReporter",
            code=code,
            runtime=fn.Runtime.PYTHON_3_14,
            handler="packages.backend.src.operations.notify",
            environment={
                "DELIVERY_ARN": delivery.state_machine_arn,
                "FAILURE_LOG_GROUP": operations.log_group_name,
            },
            timeout=Duration.seconds(20),
        )
        delivery.grant_start_execution(reporter)
        operations.add_subscription_filter(
            "Errors",
            destination=destinations.LambdaDestination(reporter),
            filter_pattern=logs.FilterPattern.any(
                logs.FilterPattern.string_value("$.level", "=", "ERROR"),
                logs.FilterPattern.string_value("$.record.status", "=", "error"),
                logs.FilterPattern.string_value("$.record.status", "=", "timeout"),
            ),
        )
        return queue, operations, topic

    def verification(self, evidence, pool, code, database_layer, body, cluster, migration):
        invoker = CfnParameter(
            self, "E2EInvoker", type="String", allowed_pattern=r"arn:[^:]+:iam::[0-9]{12}:role/.+"
        )
        evidence.add_to_resource_policy(
            iam.PolicyStatement(
                principals=[iam.ArnPrincipal(invoker.value_as_string)],
                actions=["s3:GetObject", "s3:PutObject"],
                resources=[evidence.arn_for_objects("commits/*/production.json")],
            )
        )
        CfnOutput(self, "VerificationBucket", value=evidence.bucket_name)
        fixture = fn.Function(
            self,
            "TestIdentity",
            code=fn.Code.from_asset(
                str(Path(__file__).resolve().parents[1] / "tools/ci/cognito"), exclude=["__pycache__", "*.pyc"]
            ),
            runtime=fn.Runtime.PYTHON_3_14,
            handler="index.handler",
            environment={"POOL": pool.user_pool_id},
            timeout=Duration.seconds(15),
        )
        fixture.add_to_role_policy(
            iam.PolicyStatement(
                actions=["cognito-idp:AdminCreateUser", "cognito-idp:AdminGetUser", "cognito-idp:AdminDeleteUser"],
                resources=[pool.user_pool_arn],
            )
        )
        fixture.add_permission("MainDeployment", principal=iam.ArnPrincipal(invoker.value_as_string))
        CfnOutput(self, "TestIdentityFunction", value=fixture.function_name)
        cleanup = fn.Function(
            self,
            "TestDataCleanup",
            code=code,
            layers=[database_layer],
            runtime=fn.Runtime.PYTHON_3_14,
            handler="packages.backend.src.verification_cleanup.handler",
            environment={
                "POOL": pool.user_pool_id,
                "BODY_BUCKET": body.bucket_name,
                "DSQL_HOST": cluster.attr_endpoint,
            },
            timeout=Duration.seconds(60),
        )
        cleanup.add_to_role_policy(
            iam.PolicyStatement(actions=["dsql:DbConnect"], resources=[cluster.attr_resource_arn])
        )
        cleanup.add_to_role_policy(
            iam.PolicyStatement(actions=["cognito-idp:AdminGetUser"], resources=[pool.user_pool_arn])
        )
        cleanup.add_to_role_policy(
            iam.PolicyStatement(
                actions=["s3:ListBucketVersions"],
                resources=[body.bucket_arn],
                conditions={"StringLike": {"s3:prefix": "revisions/*"}},
            )
        )
        cleanup.add_to_role_policy(
            iam.PolicyStatement(
                actions=["s3:DeleteObjectVersion"], resources=[body.arn_for_objects("revisions/*")]
            )
        )
        cleanup.add_permission("MainDeployment", principal=iam.ArnPrincipal(invoker.value_as_string))
        migration.add_environment("CLEANUP_ROLE", cleanup.role.role_arn)
        CfnOutput(self, "TestDataCleanupFunction", value=cleanup.function_name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    app = App()
    PortalStack(
        app,
        "Fumitsugi",
        verify_only=args.verify_only,
        env=Environment(
            account=os.environ.get("CDK_DEFAULT_ACCOUNT"), region=os.environ.get("CDK_DEFAULT_REGION")
        ),
    )
    app.synth()
