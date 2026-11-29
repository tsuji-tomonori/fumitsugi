# AWS構成

| 論理ID | リソース種別 |
| --- | --- |
| `AdminGroup` | `AWS::Cognito::UserPoolGroup` |
| `ApiANYapiproxy48D28B00` | `AWS::ApiGatewayV2::Route` |
| `ApiANYapiproxyBackend5D664226` | `AWS::ApiGatewayV2::Integration` |
| `ApiANYapiproxyBackendPermission5B12A57D` | `AWS::Lambda::Permission` |
| `ApiDefaultStage189A7074` | `AWS::ApiGatewayV2::Stage` |
| `ApiF70053CD` | `AWS::ApiGatewayV2::Api` |
| `ApiHandler5E7490E8` | `AWS::Lambda::Function` |
| `ApiIdentity8244F574` | `AWS::ApiGatewayV2::Authorizer` |
| `ApplicationRole90C00724` | `AWS::IAM::Role` |
| `ApplicationRoleDefaultPolicy2A2BCE7E` | `AWS::IAM::Policy` |
| `AuditGroup` | `AWS::Cognito::UserPoolGroup` |
| `CDKMetadata` | `AWS::CDK::Metadata` |
| `CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C81C01536` | `AWS::Lambda::Function` |
| `CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRole89A01265` | `AWS::IAM::Role` |
| `CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRoleDefaultPolicy88902FDF` | `AWS::IAM::Policy` |
| `Database` | `AWS::DSQL::Cluster` |
| `Documents7E5B2978` | `AWS::S3::Bucket` |
| `DocumentsPolicy2E972B69` | `AWS::S3::BucketPolicy` |
| `FailedIndex316FA9BF` | `AWS::SQS::Queue` |
| `FailedIndexPolicy63D35B10` | `AWS::SQS::QueuePolicy` |
| `IndexHandler384A1098` | `AWS::Lambda::Function` |
| `IndexHandlerSqsEventSourceFumitsugiPublication282F04D6A3565371` | `AWS::Lambda::EventSourceMapping` |
| `JapaneseEncoder65A25017` | `AWS::Lambda::Function` |
| `JapaneseEncoderServiceRole9C929D1E` | `AWS::IAM::Role` |
| `MigrateD5E6BFF0` | `AWS::Lambda::Function` |
| `MigrateServiceRoleDefaultPolicyD70BB8B0` | `AWS::IAM::Policy` |
| `MigrateServiceRoleF758B893` | `AWS::IAM::Role` |
| `OriginSecret5DDC59F1` | `AWS::SecretsManager::Secret` |
| `PortalDF61C365` | `AWS::CloudFront::Distribution` |
| `PortalOrigin1S3OriginAccessControl8908121C` | `AWS::CloudFront::OriginAccessControl` |
| `PublicationBB6C00E4` | `AWS::SQS::Queue` |
| `PublicationPolicyE08928F3` | `AWS::SQS::QueuePolicy` |
| `PublishSiteAwsCliLayerD4FFE3DF` | `AWS::Lambda::LayerVersion` |
| `PublishSiteCustomResourceBA8A8E93` | `Custom::CDKBucketDeployment` |
| `SiteE53D7754` | `AWS::S3::Bucket` |
| `SitePolicyC4000D7D` | `AWS::S3::BucketPolicy` |
| `Users0A0EEA89` | `AWS::Cognito::UserPool` |
| `UsersBrowser427D6876` | `AWS::Cognito::UserPoolClient` |
| `UsersLogin5F5F2B8C` | `AWS::Cognito::UserPoolDomain` |

## 主要な設定値

### ApiANYapiproxy48D28B00

```json
{
  "AuthorizationType": "JWT",
  "RouteKey": "ANY /api/{proxy+}"
}
```

### ApiF70053CD

```json
{
  "ProtocolType": "HTTP"
}
```

### ApiHandler5E7490E8

```json
{
  "Handler": "packages.backend.src.api.handler",
  "MemorySize": 1024,
  "Runtime": "python3.14",
  "Timeout": 30
}
```

### CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C81C01536

```json
{
  "Architectures": [
    "arm64"
  ],
  "Handler": "index.handler",
  "MemorySize": 1024,
  "Runtime": "python3.13",
  "Timeout": 900
}
```

### Database

```json
{
  "DeletionProtectionEnabled": true
}
```

### FailedIndex316FA9BF

```json
{
  "MessageRetentionPeriod": 1209600
}
```

### IndexHandler384A1098

```json
{
  "Handler": "packages.backend.src.worker.consume",
  "MemorySize": 1024,
  "Runtime": "python3.14",
  "Timeout": 30
}
```

### IndexHandlerSqsEventSourceFumitsugiPublication282F04D6A3565371

```json
{
  "BatchSize": 5
}
```

### JapaneseEncoder65A25017

```json
{
  "Handler": "handler.handler",
  "MemorySize": 2048,
  "Runtime": "python3.14",
  "Timeout": 25
}
```

### MigrateD5E6BFF0

```json
{
  "Handler": "packages.backend.src.worker.migrate",
  "MemorySize": 1024,
  "Runtime": "python3.14",
  "Timeout": 30
}
```

### PublicationBB6C00E4

```json
{
  "VisibilityTimeout": 180
}
```
