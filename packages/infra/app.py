import os

from aws_cdk import (
    App,
    CfnOutput,
    Duration,
    Environment,
    RemovalPolicy,
    Stack,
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
from aws_cdk import (
    aws_s3 as s3,
)
from aws_cdk import (
    aws_s3_deployment as deployment,
)
from aws_cdk import (
    aws_secretsmanager as sm,
)
from aws_cdk import (
    aws_sqs as sqs,
)


class PortalStack(Stack):
    def __init__(self, scope, name, **kwargs):
        super().__init__(scope, name, **kwargs)
        site, body = [
            s3.Bucket(
                self,
                key,
                enforce_ssl=True,
                block_public_access=s3.BlockPublicAccess.BLOCK_ALL,
                encryption=s3.BucketEncryption.S3_MANAGED,
                versioned=True,
                removal_policy=RemovalPolicy.RETAIN,
            )
            for key in ("Site", "Documents")
        ]
        cluster = dsql.CfnCluster(self, "Database", deletion_protection_enabled=True)
        cluster.apply_removal_policy(RemovalPolicy.RETAIN)
        code = fn.Code.from_asset("build/lambda")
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
        dead = sqs.Queue(self, "FailedIndex", enforce_ssl=True, retention_period=Duration.days(14))
        queue = sqs.Queue(
            self,
            "Publication",
            enforce_ssl=True,
            visibility_timeout=Duration.minutes(3),
            dead_letter_queue=sqs.DeadLetterQueue(queue=dead, max_receive_count=5),
        )
        encoder = fn.Function(
            self,
            "JapaneseEncoder",
            runtime=fn.Runtime.PYTHON_3_14,
            code=fn.Code.from_asset("build/encoder"),
            handler="handler.handler",
            memory_size=2048,
            timeout=Duration.seconds(25),
        )
        encoder.grant_invoke(role)
        env = {
            "ENCODER": encoder.function_name,
            "DSQL_HOST": cluster.attr_endpoint,
            "BODY_BUCKET": body.bucket_name,
        }

        def function(key, handler, **options):
            return fn.Function(
                self,
                key,
                code=code,
                runtime=fn.Runtime.PYTHON_3_14,
                handler=handler,
                timeout=Duration.seconds(30),
                memory_size=1024,
                **options,
            )

        backend = function(
            "ApiHandler",
            "packages.backend.src.api.handler",
            role=role,
            environment={**env, "QUEUE_URL": queue.queue_url, "ORIGIN_SECRET": origin_key},
        )
        worker = function("IndexHandler", "packages.backend.src.worker.consume", role=role, environment=env)
        migration = function(
            "Migrate",
            "packages.backend.src.worker.migrate",
            function_name="Fumitsugi-Migrate",
            environment={"DSQL_HOST": cluster.attr_endpoint, "APP_ROLE": role.role_arn},
        )
        migration.add_to_role_policy(
            iam.PolicyStatement(actions=["dsql:DbConnectAdmin"], resources=[cluster.attr_resource_arn])
        )
        body.grant_read(role)
        body.grant_put(role)
        queue.grant_send_messages(role)
        worker.add_event_source(events.SqsEventSource(queue, batch_size=5, report_batch_item_failures=True))
        api = gw.HttpApi(self, "Api")
        host = f"{api.api_id}.execute-api.{self.region}.{self.url_suffix}"
        secure = cf.ViewerProtocolPolicy.REDIRECT_TO_HTTPS
        edge = cf.Distribution(
            self,
            "Portal",
            default_root_object="index.html",
            default_behavior=cf.BehaviorOptions(
                origin=origins.S3BucketOrigin.with_origin_access_control(site),
                viewer_protocol_policy=secure,
                response_headers_policy=cf.ResponseHeadersPolicy.SECURITY_HEADERS,
            ),
            additional_behaviors={
                "api/*": cf.BehaviorOptions(
                    origin=origins.HttpOrigin(host, custom_headers={"X-Fumitsugi-Origin": origin_key}),
                    allowed_methods=cf.AllowedMethods.ALLOW_ALL,
                    cache_policy=cf.CachePolicy.CACHING_DISABLED,
                    origin_request_policy=cf.OriginRequestPolicy.ALL_VIEWER_EXCEPT_HOST_HEADER,
                    viewer_protocol_policy=cf.ViewerProtocolPolicy.HTTPS_ONLY,
                )
            },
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
            integration=integrations.HttpLambdaIntegration("Backend", backend),
            authorizer=auth.HttpJwtAuthorizer(
                "Identity", pool.user_pool_provider_url, jwt_audience=[client.user_pool_client_id]
            ),
            authorization_scopes=["openid"],
        )
        deployment.BucketDeployment(
            self,
            "PublishSite",
            destination_bucket=site,
            distribution=edge,
            sources=[
                deployment.Source.asset("packages/frontend/dist"),
                deployment.Source.json_data(
                    "auth.json", {"domain": domain.base_url(), "client": client.user_pool_client_id}
                ),
            ],
        )
        for key, value in {
            "PortalUrl": url,
            "Migration": migration.function_name,
            "OriginUrl": api.api_endpoint,
            "UserPool": pool.user_pool_id,
        }.items():
            CfnOutput(self, key, value=value)


if __name__ == "__main__":
    app = App()
    PortalStack(
        app,
        "Fumitsugi",
        env=Environment(
            account=os.environ.get("CDK_DEFAULT_ACCOUNT"), region=os.environ.get("CDK_DEFAULT_REGION")
        ),
    )
    app.synth()
