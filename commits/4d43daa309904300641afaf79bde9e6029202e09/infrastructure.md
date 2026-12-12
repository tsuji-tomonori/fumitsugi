# AWS構成

| 論理ID | リソース種別 |
| --- | --- |
| `AdminGroup` | `AWS::Cognito::UserPoolGroup` |
| `ApiANYapiproxy48D28B00` | `AWS::ApiGatewayV2::Route` |
| `ApiANYapiproxyBackend5D664226` | `AWS::ApiGatewayV2::Integration` |
| `ApiANYapiproxyBackendPermission5B12A57D` | `AWS::Lambda::Permission` |
| `ApiDELETEloginsession26323F05` | `AWS::ApiGatewayV2::Route` |
| `ApiDELETEloginsessionLoginSessionPermission105449C1` | `AWS::Lambda::Permission` |
| `ApiDefaultStage189A7074` | `AWS::ApiGatewayV2::Stage` |
| `ApiF70053CD` | `AWS::ApiGatewayV2::Api` |
| `ApiHandler5E7490E8` | `AWS::Lambda::Function` |
| `ApiHandlerCurrentVersion5C7F0A6079aa3eb714421a0099220698449f65bb` | `AWS::Lambda::Version` |
| `ApiIdentity8244F574` | `AWS::ApiGatewayV2::Authorizer` |
| `ApiLiveBD57B0D2` | `AWS::Lambda::Alias` |
| `ApiPOSTloginsessionF087DED7` | `AWS::ApiGatewayV2::Route` |
| `ApiPOSTloginsessionLoginSessionD5BE1A9B` | `AWS::ApiGatewayV2::Integration` |
| `ApiPOSTloginsessionLoginSessionPermission5DAC6F6C` | `AWS::Lambda::Permission` |
| `ApplicationRole90C00724` | `AWS::IAM::Role` |
| `ApplicationRoleDefaultPolicy2A2BCE7E` | `AWS::IAM::Policy` |
| `AuditGroup` | `AWS::Cognito::UserPoolGroup` |
| `BrowserSession5D438D5E` | `AWS::Lambda::Function` |
| `BrowserSessionServiceRoleE5283841` | `AWS::IAM::Role` |
| `CDKMetadata` | `AWS::CDK::Metadata` |
| `CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C81C01536` | `AWS::Lambda::Function` |
| `CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRole89A01265` | `AWS::IAM::Role` |
| `CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRoleDefaultPolicy88902FDF` | `AWS::IAM::Policy` |
| `Database` | `AWS::DSQL::Cluster` |
| `DatabaseDependencies5004E53B` | `AWS::Lambda::LayerVersion` |
| `DirectoryInvite3E028A08` | `AWS::Lambda::Function` |
| `DirectoryInviteServiceRoleDefaultPolicy8FB4D183` | `AWS::IAM::Policy` |
| `DirectoryInviteServiceRoleFED062DB` | `AWS::IAM::Role` |
| `Documents7E5B2978` | `AWS::S3::Bucket` |
| `DocumentsPolicy2E972B69` | `AWS::S3::BucketPolicy` |
| `EncoderLiveCFF13274` | `AWS::Lambda::Alias` |
| `ErrorReporterB18E7FA2` | `AWS::Lambda::Function` |
| `ErrorReporterServiceRole04F2CF8E` | `AWS::IAM::Role` |
| `ErrorReporterServiceRoleDefaultPolicy8EF0129A` | `AWS::IAM::Policy` |
| `Evidence4CC26D68` | `AWS::S3::Bucket` |
| `EvidencePolicy94E40009` | `AWS::S3::BucketPolicy` |
| `FailedIndex316FA9BF` | `AWS::SQS::Queue` |
| `FailedIndexPolicy63D35B10` | `AWS::SQS::QueuePolicy` |
| `FailureDelivery21E3CE4A` | `AWS::StepFunctions::StateMachine` |
| `FailureDeliveryRoleDefaultPolicyF3C9908B` | `AWS::IAM::Policy` |
| `FailureDeliveryRoleE4265A9E` | `AWS::IAM::Role` |
| `Failures8A3E1A2F` | `AWS::SNS::Topic` |
| `IndexHandler384A1098` | `AWS::Lambda::Function` |
| `IndexHandlerCurrentVersion16C6AA355f992a1108308caf9c6d423e7792489b` | `AWS::Lambda::Version` |
| `IndexHandlerSqsEventSourceFumitsugiPublication282F04D6A3565371` | `AWS::Lambda::EventSourceMapping` |
| `JapaneseEncoder65A25017` | `AWS::Lambda::Function` |
| `JapaneseEncoderCurrentVersion13C6196F3db0123c6ab9acf12d45e69afc75ba00` | `AWS::Lambda::Version` |
| `JapaneseEncoderServiceRole9C929D1E` | `AWS::IAM::Role` |
| `MigrateD5E6BFF0` | `AWS::Lambda::Function` |
| `MigrateServiceRoleDefaultPolicyD70BB8B0` | `AWS::IAM::Policy` |
| `MigrateServiceRoleF758B893` | `AWS::IAM::Role` |
| `Operations993AC38D` | `AWS::Logs::LogGroup` |
| `OperationsErrors092EDD5D` | `AWS::Logs::SubscriptionFilter` |
| `OperationsErrorsCanInvokeLambda0E9C50CA` | `AWS::Lambda::Permission` |
| `OriginSecret5DDC59F1` | `AWS::SecretsManager::Secret` |
| `PortalDF61C365` | `AWS::CloudFront::Distribution` |
| `PortalOrigin1S3OriginAccessControl8908121C` | `AWS::CloudFront::OriginAccessControl` |
| `PublicationBB6C00E4` | `AWS::SQS::Queue` |
| `PublicationPolicyE08928F3` | `AWS::SQS::QueuePolicy` |
| `PublishSiteAwsCliLayerD4FFE3DF` | `AWS::Lambda::LayerVersion` |
| `PublishSiteCustomResourceBA8A8E93` | `Custom::CDKBucketDeployment` |
| `SiteE53D7754` | `AWS::S3::Bucket` |
| `SitePolicyC4000D7D` | `AWS::S3::BucketPolicy` |
| `TestDataCleanup345DE0C7` | `AWS::Lambda::Function` |
| `TestDataCleanupMainDeployment8D4A6405` | `AWS::Lambda::Permission` |
| `TestDataCleanupServiceRoleDefaultPolicyD94809B0` | `AWS::IAM::Policy` |
| `TestDataCleanupServiceRoleFACF5B73` | `AWS::IAM::Role` |
| `TestIdentity748DD340` | `AWS::Lambda::Function` |
| `TestIdentityMainDeploymentB150B96F` | `AWS::Lambda::Permission` |
| `TestIdentityServiceRoleD1CD1CC6` | `AWS::IAM::Role` |
| `TestIdentityServiceRoleDefaultPolicy9F1A478B` | `AWS::IAM::Policy` |
| `Users0A0EEA89` | `AWS::Cognito::UserPool` |
| `UsersBrowser427D6876` | `AWS::Cognito::UserPoolClient` |
| `UsersLogin5F5F2B8C` | `AWS::Cognito::UserPoolDomain` |
| `WorkerLive5169039E` | `AWS::Lambda::Alias` |

## 主要な設定値

### ApiANYapiproxy48D28B00

```json
{
  "AuthorizationType": "JWT",
  "RouteKey": "ANY /api/{proxy+}"
}
```

### ApiDELETEloginsession26323F05

```json
{
  "AuthorizationType": "NONE",
  "RouteKey": "DELETE /login/session"
}
```

### ApiDefaultStage189A7074

```json
{
  "Tags": {
    "Application": "Fumitsugi"
  }
}
```

### ApiF70053CD

```json
{
  "ProtocolType": "HTTP",
  "Tags": {
    "Application": "Fumitsugi"
  }
}
```

### ApiHandler5E7490E8

```json
{
  "Handler": "packages.backend.src.api.handler",
  "LoggingConfig": {
    "LogFormat": "JSON",
    "LogGroup": {
      "Ref": "Operations993AC38D"
    }
  },
  "MemorySize": 1024,
  "Runtime": "python3.14",
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ],
  "Timeout": 30
}
```

### ApiLiveBD57B0D2

```json
{
  "FunctionVersion": {
    "Fn::GetAtt": [
      "ApiHandlerCurrentVersion5C7F0A6079aa3eb714421a0099220698449f65bb",
      "Version"
    ]
  }
}
```

### ApiPOSTloginsessionF087DED7

```json
{
  "AuthorizationType": "NONE",
  "RouteKey": "POST /login/session"
}
```

### ApplicationRole90C00724

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### BrowserSession5D438D5E

```json
{
  "Handler": "packages.backend.src.browser_session.handler",
  "LoggingConfig": {
    "LogFormat": "JSON",
    "LogGroup": {
      "Ref": "Operations993AC38D"
    }
  },
  "MemorySize": 1024,
  "Runtime": "python3.14",
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ],
  "Timeout": 30
}
```

### BrowserSessionServiceRoleE5283841

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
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
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ],
  "Timeout": 900
}
```

### CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRole89A01265

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### Database

```json
{
  "DeletionProtectionEnabled": true,
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### DirectoryInvite3E028A08

```json
{
  "Handler": "packages.backend.src.directory.provision",
  "LoggingConfig": {
    "LogFormat": "JSON",
    "LogGroup": {
      "Ref": "Operations993AC38D"
    }
  },
  "MemorySize": 1024,
  "Runtime": "python3.14",
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ],
  "Timeout": 30
}
```

### DirectoryInviteServiceRoleFED062DB

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### Documents7E5B2978

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    },
    {
      "Key": "FumitsugiPurpose",
      "Value": "revisions"
    }
  ]
}
```

### EncoderLiveCFF13274

```json
{
  "FunctionVersion": {
    "Fn::GetAtt": [
      "JapaneseEncoderCurrentVersion13C6196F3db0123c6ab9acf12d45e69afc75ba00",
      "Version"
    ]
  }
}
```

### ErrorReporterB18E7FA2

```json
{
  "Handler": "packages.backend.src.operations.notify",
  "Runtime": "python3.14",
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ],
  "Timeout": 20
}
```

### ErrorReporterServiceRole04F2CF8E

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### Evidence4CC26D68

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    },
    {
      "Key": "FumitsugiPurpose",
      "Value": "verification"
    }
  ]
}
```

### FailedIndex316FA9BF

```json
{
  "MessageRetentionPeriod": 1209600,
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### FailureDelivery21E3CE4A

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### FailureDeliveryRoleE4265A9E

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### Failures8A3E1A2F

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### IndexHandler384A1098

```json
{
  "Handler": "packages.backend.src.worker.consume",
  "LoggingConfig": {
    "LogFormat": "JSON",
    "LogGroup": {
      "Ref": "Operations993AC38D"
    }
  },
  "MemorySize": 1024,
  "Runtime": "python3.14",
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ],
  "Timeout": 30
}
```

### IndexHandlerSqsEventSourceFumitsugiPublication282F04D6A3565371

```json
{
  "BatchSize": 5,
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### JapaneseEncoder65A25017

```json
{
  "Handler": "handler.handler",
  "LoggingConfig": {
    "LogFormat": "JSON",
    "LogGroup": {
      "Ref": "Operations993AC38D"
    }
  },
  "MemorySize": 2048,
  "Runtime": "python3.14",
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ],
  "Timeout": 25
}
```

### JapaneseEncoderServiceRole9C929D1E

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### MigrateD5E6BFF0

```json
{
  "Handler": "packages.backend.src.worker.migrate",
  "LoggingConfig": {
    "LogFormat": "JSON",
    "LogGroup": {
      "Ref": "Operations993AC38D"
    }
  },
  "MemorySize": 1024,
  "Runtime": "python3.14",
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ],
  "Timeout": 30
}
```

### MigrateServiceRoleF758B893

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### Operations993AC38D

```json
{
  "RetentionInDays": 30,
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### OriginSecret5DDC59F1

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### PortalDF61C365

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### PublicationBB6C00E4

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ],
  "VisibilityTimeout": 180
}
```

### SiteE53D7754

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    },
    {
      "Key": "aws-cdk:cr-owned:b5f5b556",
      "Value": "true"
    },
    {
      "Key": "FumitsugiPurpose",
      "Value": "portal"
    }
  ]
}
```

### TestDataCleanup345DE0C7

```json
{
  "Handler": "packages.backend.src.verification_cleanup.handler",
  "Runtime": "python3.14",
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ],
  "Timeout": 60
}
```

### TestDataCleanupServiceRoleFACF5B73

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### TestIdentity748DD340

```json
{
  "Handler": "index.handler",
  "Runtime": "python3.14",
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ],
  "Timeout": 15
}
```

### TestIdentityServiceRoleD1CD1CC6

```json
{
  "Tags": [
    {
      "Key": "Application",
      "Value": "Fumitsugi"
    }
  ]
}
```

### WorkerLive5169039E

```json
{
  "FunctionVersion": {
    "Fn::GetAtt": [
      "IndexHandlerCurrentVersion16C6AA355f992a1108308caf9c6d423e7792489b",
      "Version"
    ]
  }
}
```
