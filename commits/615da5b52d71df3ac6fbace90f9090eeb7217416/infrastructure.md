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
| `ApiHandlerCurrentVersion5C7F0A60937ec09c087b9d21f1ae35f83593eeb8` | `AWS::Lambda::Version` |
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
| `IndexHandlerCurrentVersion16C6AA35a5bf272e931142243a6d89e142e46263` | `AWS::Lambda::Version` |
| `IndexHandlerSqsEventSourceFumitsugiPublication282F04D6A3565371` | `AWS::Lambda::EventSourceMapping` |
| `JapaneseEncoder65A25017` | `AWS::Lambda::Function` |
| `JapaneseEncoderCurrentVersion13C6196Fc91e7d1e7e357a540f2477f03c2e89a9` | `AWS::Lambda::Version` |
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

## 構成要素と参照先

|論理ID|構築パス・用途|管理タグ|依存先|
|---|---|---|---|
|AdminGroup|Fumitsugi/AdminGroup ・ AWS::Cognito::UserPoolGroup|タグ未観測|Users0A0EEA89|
|ApiANYapiproxy48D28B00|Fumitsugi/Api/ANY--api--{proxy+}/Resource ・ AWS::ApiGatewayV2::Route|タグ未観測|ApiANYapiproxyBackend5D664226、ApiF70053CD、ApiIdentity8244F574|
|ApiANYapiproxyBackend5D664226|Fumitsugi/Api/ANY--api--{proxy+}/Backend/Resource ・ AWS::ApiGatewayV2::Integration|タグ未観測|ApiF70053CD、ApiLiveBD57B0D2|
|ApiANYapiproxyBackendPermission5B12A57D|Fumitsugi/Api/ANY--api--{proxy+}/Backend-Permission ・ AWS::Lambda::Permission|タグ対象外|ApiF70053CD、ApiLiveBD57B0D2|
|ApiDELETEloginsession26323F05|Fumitsugi/Api/DELETE--login--session/Resource ・ AWS::ApiGatewayV2::Route|タグ未観測|ApiF70053CD、ApiPOSTloginsessionLoginSessionD5BE1A9B|
|ApiDELETEloginsessionLoginSessionPermission105449C1|Fumitsugi/Api/DELETE--login--session/LoginSession-Permission ・ AWS::Lambda::Permission|タグ対象外|ApiF70053CD、BrowserSession5D438D5E|
|ApiDefaultStage189A7074|Fumitsugi/Api/DefaultStage/Resource ・ AWS::ApiGatewayV2::Stage|設定済み|ApiF70053CD|
|ApiF70053CD|Fumitsugi/Api/Resource ・ AWS::ApiGatewayV2::Api|設定済み|なし|
|ApiHandler5E7490E8|Fumitsugi/ApiHandler/Resource ・ packages.backend.src.api.handler|設定済み|ApplicationRole90C00724、ApplicationRoleDefaultPolicy2A2BCE7E、Database、DatabaseDependencies5004E53B、DirectoryInvite3E028A08、Documents7E5B2978、EncoderLiveCFF13274、Operations993AC38D、OriginSecret5DDC59F1、PublicationBB6C00E4|
|ApiHandlerCurrentVersion5C7F0A60937ec09c087b9d21f1ae35f83593eeb8|Fumitsugi/ApiHandler/CurrentVersion/Resource ・ AWS::Lambda::Version|タグ未観測|ApiHandler5E7490E8|
|ApiIdentity8244F574|Fumitsugi/Api/Identity/Resource ・ AWS::ApiGatewayV2::Authorizer|タグ未観測|ApiF70053CD、Users0A0EEA89、UsersBrowser427D6876|
|ApiLiveBD57B0D2|Fumitsugi/ApiLive/Resource ・ AWS::Lambda::Alias|タグ未観測|ApiHandler5E7490E8、ApiHandlerCurrentVersion5C7F0A60937ec09c087b9d21f1ae35f83593eeb8|
|ApiPOSTloginsessionF087DED7|Fumitsugi/Api/POST--login--session/Resource ・ AWS::ApiGatewayV2::Route|タグ未観測|ApiF70053CD、ApiPOSTloginsessionLoginSessionD5BE1A9B|
|ApiPOSTloginsessionLoginSessionD5BE1A9B|Fumitsugi/Api/POST--login--session/LoginSession/Resource ・ AWS::ApiGatewayV2::Integration|タグ未観測|ApiF70053CD、BrowserSession5D438D5E|
|ApiPOSTloginsessionLoginSessionPermission5DAC6F6C|Fumitsugi/Api/POST--login--session/LoginSession-Permission ・ AWS::Lambda::Permission|タグ対象外|ApiF70053CD、BrowserSession5D438D5E|
|ApplicationRole90C00724|Fumitsugi/ApplicationRole/Resource ・ AWS::IAM::Role|設定済み|なし|
|ApplicationRoleDefaultPolicy2A2BCE7E|Fumitsugi/ApplicationRole/DefaultPolicy/Resource ・ AWS::IAM::Policy|タグ対象外|ApplicationRole90C00724、Database、DirectoryInvite3E028A08、Documents7E5B2978、EncoderLiveCFF13274、PublicationBB6C00E4|
|AuditGroup|Fumitsugi/AuditGroup ・ AWS::Cognito::UserPoolGroup|タグ未観測|Users0A0EEA89|
|BrowserSession5D438D5E|Fumitsugi/BrowserSession/Resource ・ packages.backend.src.browser_session.handler|設定済み|BrowserSessionServiceRoleE5283841、Operations993AC38D、OriginSecret5DDC59F1、PortalDF61C365、UsersBrowser427D6876、UsersLogin5F5F2B8C|
|BrowserSessionServiceRoleE5283841|Fumitsugi/BrowserSession/ServiceRole/Resource ・ AWS::IAM::Role|設定済み|なし|
|CDKMetadata|Fumitsugi/CDKMetadata/Default ・ AWS::CDK::Metadata|タグ未観測|なし|
|CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C81C01536|Fumitsugi/Custom::CDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C/Resource ・ index.handler|設定済み|CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRole89A01265、CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRoleDefaultPolicy88902FDF、PublishSiteAwsCliLayerD4FFE3DF|
|CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRole89A01265|Fumitsugi/Custom::CDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C/ServiceRole/Resource ・ AWS::IAM::Role|設定済み|なし|
|CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRoleDefaultPolicy88902FDF|Fumitsugi/Custom::CDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C/ServiceRole/DefaultPolicy/Resource ・ AWS::IAM::Policy|タグ対象外|CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRole89A01265、SiteE53D7754|
|Database|Fumitsugi/Database ・ AWS::DSQL::Cluster|設定済み|なし|
|DatabaseDependencies5004E53B|Fumitsugi/DatabaseDependencies/Resource ・ AWS::Lambda::LayerVersion|タグ未観測|なし|
|DirectoryInvite3E028A08|Fumitsugi/DirectoryInvite/Resource ・ packages.backend.src.directory.provision|設定済み|DirectoryInviteServiceRoleDefaultPolicy8FB4D183、DirectoryInviteServiceRoleFED062DB、Operations993AC38D、Users0A0EEA89|
|DirectoryInviteServiceRoleDefaultPolicy8FB4D183|Fumitsugi/DirectoryInvite/ServiceRole/DefaultPolicy/Resource ・ AWS::IAM::Policy|タグ対象外|DirectoryInviteServiceRoleFED062DB、Users0A0EEA89|
|DirectoryInviteServiceRoleFED062DB|Fumitsugi/DirectoryInvite/ServiceRole/Resource ・ AWS::IAM::Role|設定済み|なし|
|Documents7E5B2978|Fumitsugi/Documents/Resource ・ revisions|設定済み|なし|
|DocumentsPolicy2E972B69|Fumitsugi/Documents/Policy/Resource ・ AWS::S3::BucketPolicy|タグ対象外|Documents7E5B2978|
|EncoderLiveCFF13274|Fumitsugi/EncoderLive/Resource ・ AWS::Lambda::Alias|タグ未観測|JapaneseEncoder65A25017、JapaneseEncoderCurrentVersion13C6196Fc91e7d1e7e357a540f2477f03c2e89a9|
|ErrorReporterB18E7FA2|Fumitsugi/ErrorReporter/Resource ・ packages.backend.src.operations.notify|設定済み|ErrorReporterServiceRole04F2CF8E、ErrorReporterServiceRoleDefaultPolicy8EF0129A、FailureDelivery21E3CE4A|
|ErrorReporterServiceRole04F2CF8E|Fumitsugi/ErrorReporter/ServiceRole/Resource ・ AWS::IAM::Role|設定済み|なし|
|ErrorReporterServiceRoleDefaultPolicy8EF0129A|Fumitsugi/ErrorReporter/ServiceRole/DefaultPolicy/Resource ・ AWS::IAM::Policy|タグ対象外|ErrorReporterServiceRole04F2CF8E、FailureDelivery21E3CE4A|
|Evidence4CC26D68|Fumitsugi/Evidence/Resource ・ verification|設定済み|なし|
|EvidencePolicy94E40009|Fumitsugi/Evidence/Policy/Resource ・ AWS::S3::BucketPolicy|タグ対象外|Evidence4CC26D68|
|FailedIndex316FA9BF|Fumitsugi/FailedIndex/Resource ・ AWS::SQS::Queue|設定済み|なし|
|FailedIndexPolicy63D35B10|Fumitsugi/FailedIndex/Policy/Resource ・ AWS::SQS::QueuePolicy|タグ未観測|FailedIndex316FA9BF|
|FailureDelivery21E3CE4A|Fumitsugi/FailureDelivery/Resource ・ AWS::StepFunctions::StateMachine|設定済み|FailureDeliveryRoleDefaultPolicyF3C9908B、FailureDeliveryRoleE4265A9E、Failures8A3E1A2F|
|FailureDeliveryRoleDefaultPolicyF3C9908B|Fumitsugi/FailureDelivery/Role/DefaultPolicy/Resource ・ AWS::IAM::Policy|タグ対象外|FailureDeliveryRoleE4265A9E、Failures8A3E1A2F|
|FailureDeliveryRoleE4265A9E|Fumitsugi/FailureDelivery/Role/Resource ・ AWS::IAM::Role|設定済み|なし|
|Failures8A3E1A2F|Fumitsugi/Failures/Resource ・ AWS::SNS::Topic|設定済み|なし|
|IndexHandler384A1098|Fumitsugi/IndexHandler/Resource ・ packages.backend.src.worker.consume|設定済み|ApplicationRole90C00724、ApplicationRoleDefaultPolicy2A2BCE7E、Database、DatabaseDependencies5004E53B、Documents7E5B2978、EncoderLiveCFF13274、Operations993AC38D|
|IndexHandlerCurrentVersion16C6AA35a5bf272e931142243a6d89e142e46263|Fumitsugi/IndexHandler/CurrentVersion/Resource ・ AWS::Lambda::Version|タグ未観測|IndexHandler384A1098|
|IndexHandlerSqsEventSourceFumitsugiPublication282F04D6A3565371|Fumitsugi/IndexHandler/SqsEventSource:FumitsugiPublication282F04D6/Resource ・ AWS::Lambda::EventSourceMapping|設定済み|PublicationBB6C00E4、WorkerLive5169039E|
|JapaneseEncoder65A25017|Fumitsugi/JapaneseEncoder/Resource ・ handler.handler|設定済み|JapaneseEncoderServiceRole9C929D1E、Operations993AC38D|
|JapaneseEncoderCurrentVersion13C6196Fc91e7d1e7e357a540f2477f03c2e89a9|Fumitsugi/JapaneseEncoder/CurrentVersion/Resource ・ AWS::Lambda::Version|タグ未観測|JapaneseEncoder65A25017|
|JapaneseEncoderServiceRole9C929D1E|Fumitsugi/JapaneseEncoder/ServiceRole/Resource ・ AWS::IAM::Role|設定済み|なし|
|MigrateD5E6BFF0|Fumitsugi/Migrate/Resource ・ packages.backend.src.worker.migrate|設定済み|ApplicationRole90C00724、Database、DatabaseDependencies5004E53B、MigrateServiceRoleDefaultPolicyD70BB8B0、MigrateServiceRoleF758B893、Operations993AC38D、TestDataCleanupServiceRoleFACF5B73|
|MigrateServiceRoleDefaultPolicyD70BB8B0|Fumitsugi/Migrate/ServiceRole/DefaultPolicy/Resource ・ AWS::IAM::Policy|タグ対象外|Database、MigrateServiceRoleF758B893|
|MigrateServiceRoleF758B893|Fumitsugi/Migrate/ServiceRole/Resource ・ AWS::IAM::Role|設定済み|なし|
|Operations993AC38D|Fumitsugi/Operations/Resource ・ AWS::Logs::LogGroup|設定済み|なし|
|OperationsErrors092EDD5D|Fumitsugi/Operations/Errors/Resource ・ AWS::Logs::SubscriptionFilter|タグ未観測|ErrorReporterB18E7FA2、Operations993AC38D、OperationsErrorsCanInvokeLambda0E9C50CA|
|OperationsErrorsCanInvokeLambda0E9C50CA|Fumitsugi/Operations/Errors/CanInvokeLambda ・ AWS::Lambda::Permission|タグ対象外|ErrorReporterB18E7FA2、Operations993AC38D|
|OriginSecret5DDC59F1|Fumitsugi/OriginSecret/Resource ・ AWS::SecretsManager::Secret|設定済み|なし|
|PortalDF61C365|Fumitsugi/Portal/Resource ・ AWS::CloudFront::Distribution|設定済み|ApiF70053CD、OriginSecret5DDC59F1、PortalOrigin1S3OriginAccessControl8908121C、SiteE53D7754|
|PortalOrigin1S3OriginAccessControl8908121C|Fumitsugi/Portal/Origin1/S3OriginAccessControl/Resource ・ AWS::CloudFront::OriginAccessControl|タグ未観測|なし|
|PublicationBB6C00E4|Fumitsugi/Publication/Resource ・ AWS::SQS::Queue|設定済み|FailedIndex316FA9BF|
|PublicationPolicyE08928F3|Fumitsugi/Publication/Policy/Resource ・ AWS::SQS::QueuePolicy|タグ未観測|PublicationBB6C00E4|
|PublishSiteAwsCliLayerD4FFE3DF|Fumitsugi/PublishSite/AwsCliLayer/Resource ・ AWS::Lambda::LayerVersion|タグ未観測|なし|
|PublishSiteCustomResourceBA8A8E93|Fumitsugi/PublishSite/CustomResource/Default ・ Custom::CDKBucketDeployment|タグ未観測|CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C81C01536、PortalDF61C365、SiteE53D7754、UsersBrowser427D6876、UsersLogin5F5F2B8C|
|SiteE53D7754|Fumitsugi/Site/Resource ・ portal|設定済み|なし|
|SitePolicyC4000D7D|Fumitsugi/Site/Policy/Resource ・ AWS::S3::BucketPolicy|タグ対象外|PortalDF61C365、SiteE53D7754|
|TestDataCleanup345DE0C7|Fumitsugi/TestDataCleanup/Resource ・ packages.backend.src.verification_cleanup.handler|設定済み|Database、DatabaseDependencies5004E53B、Documents7E5B2978、TestDataCleanupServiceRoleDefaultPolicyD94809B0、TestDataCleanupServiceRoleFACF5B73、Users0A0EEA89|
|TestDataCleanupMainDeployment8D4A6405|Fumitsugi/TestDataCleanup/MainDeployment ・ AWS::Lambda::Permission|タグ対象外|TestDataCleanup345DE0C7|
|TestDataCleanupServiceRoleDefaultPolicyD94809B0|Fumitsugi/TestDataCleanup/ServiceRole/DefaultPolicy/Resource ・ AWS::IAM::Policy|タグ対象外|Database、Documents7E5B2978、TestDataCleanupServiceRoleFACF5B73、Users0A0EEA89|
|TestDataCleanupServiceRoleFACF5B73|Fumitsugi/TestDataCleanup/ServiceRole/Resource ・ AWS::IAM::Role|設定済み|なし|
|TestIdentity748DD340|Fumitsugi/TestIdentity/Resource ・ index.handler|設定済み|TestIdentityServiceRoleD1CD1CC6、TestIdentityServiceRoleDefaultPolicy9F1A478B、Users0A0EEA89|
|TestIdentityMainDeploymentB150B96F|Fumitsugi/TestIdentity/MainDeployment ・ AWS::Lambda::Permission|タグ対象外|TestIdentity748DD340|
|TestIdentityServiceRoleD1CD1CC6|Fumitsugi/TestIdentity/ServiceRole/Resource ・ AWS::IAM::Role|設定済み|なし|
|TestIdentityServiceRoleDefaultPolicy9F1A478B|Fumitsugi/TestIdentity/ServiceRole/DefaultPolicy/Resource ・ AWS::IAM::Policy|タグ対象外|TestIdentityServiceRoleD1CD1CC6、Users0A0EEA89|
|Users0A0EEA89|Fumitsugi/Users/Resource ・ AWS::Cognito::UserPool|タグ未観測|なし|
|UsersBrowser427D6876|Fumitsugi/Users/Browser/Resource ・ AWS::Cognito::UserPoolClient|タグ未観測|PortalDF61C365、Users0A0EEA89|
|UsersLogin5F5F2B8C|Fumitsugi/Users/Login/Resource ・ AWS::Cognito::UserPoolDomain|タグ未観測|Users0A0EEA89|
|WorkerLive5169039E|Fumitsugi/WorkerLive/Resource ・ AWS::Lambda::Alias|タグ未観測|IndexHandler384A1098、IndexHandlerCurrentVersion16C6AA35a5bf272e931142243a6d89e142e46263|

## 使用見込みと余裕

|項目|見込み|区分|上限|残量|取得元|取得日時|
|---|---|---|---|---|---|---|
|スタック資源数|76|公式|未取得|未判定|未取得|未取得|
|スタック資源数|76|アカウント|未取得|未判定|未取得|未取得|
|最大関数サイズ（バイト）|未取得|公式|未取得|未判定|未取得|未取得|
|最大関数サイズ（バイト）|未取得|アカウント|未取得|未判定|未取得|未取得|
|同時実行|未取得|公式|未取得|未判定|未取得|未取得|
|同時実行|未取得|アカウント|未取得|未判定|未取得|未取得|

## 関数と出力条件

|論理ID|呼び出し先|出力|確認先|
|---|---|---|---|
|ApiHandler5E7490E8|packages.backend.src.api.handler|api・publication|要求IDから応答と公開記録を確認|
|BrowserSession5D438D5E|packages.backend.src.browser_session.handler|実行基盤|実行IDから例外または時間切れを確認|
|CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C81C01536|index.handler|実行基盤|実行IDから例外または時間切れを確認|
|DirectoryInvite3E028A08|packages.backend.src.directory.provision|実行基盤|実行IDから例外または時間切れを確認|
|ErrorReporterB18E7FA2|packages.backend.src.operations.notify|実行基盤|実行IDから例外または時間切れを確認|
|IndexHandler384A1098|packages.backend.src.worker.consume|index|相関IDから再試行と失敗キューを確認|
|JapaneseEncoder65A25017|handler.handler|実行基盤|実行IDから例外または時間切れを確認|
|MigrateD5E6BFF0|packages.backend.src.worker.migrate|実行基盤|実行IDから例外または時間切れを確認|
|TestDataCleanup345DE0C7|packages.backend.src.verification_cleanup.handler|実行基盤|実行IDから例外または時間切れを確認|
|TestIdentity748DD340|index.handler|実行基盤|実行IDから例外または時間切れを確認|

業務ログは500以上をエラー、その他を情報として記録する。実行基盤のエラーは同じ実行IDで照合する。

- `POST /api/documents`　api（応答時）・PUB
- `PUT /api/documents/{key}/settings`　api（応答時）・PUB
- `GET /api/documents`　api（応答時）・PUB
- `GET /api/catalog`　api（応答時）・PUB
- `GET /api/shelf`　api（応答時）・PUB
- `PUT /api/shelf/{key}`　api（応答時）・PUB
- `GET /api/documents/{key}`　api（応答時）・PUB
- `POST /api/documents/{key}/revisions`　api（応答時）・PUB
- `POST /api/documents/{key}/withdrawal`　api（応答時）・PUB
- `POST /api/documents/{key}/votes`　api（応答時）・PUB
- `GET /api/notices`　api（応答時）・PUB
- `GET /api/documents/{key}/personal-draft`　api（応答時）・PUB
- `PUT /api/documents/{key}/personal-draft`　api（応答時）・PUB
- `GET /api/documents/{key}/versions`　api（応答時）・PUB
- `POST /api/documents/{key}/publication`　api（応答時）・PUB
- `GET /api/profile`　api（応答時）・PUB
- `PUT /api/profile`　api（応答時）・PUB
- `GET /api/usage`　api（応答時）・PUB
- `POST /api/audit-export`　api（応答時）・PUB
- `GET /api/messages`　api（応答時）・PUB
- `PUT /api/messages/{key}/read`　api（応答時）・PUB
- `POST /api/bulletins`　api（応答時）・PUB
- `GET /api/me`　api（応答時）・ACCESS
- `GET /api/metadata`　api（応答時）・ACCESS
- `PUT /api/metadata/{key}`　api（応答時）・ACCESS
- `GET /api/approval-policy`　api（応答時）・ACCESS
- `POST /api/documents/{key}/approval-preview`　api（応答時）・ACCESS
- `PUT /api/approval-policy`　api（応答時）・ACCESS
- `GET /api/access-requests`　api（応答時）・ACCESS
- `POST /api/documents/{key}/access-requests`　api（応答時）・ACCESS
- `POST /api/access-requests/{key}/withdrawal`　api（応答時）・ACCESS
- `POST /api/access-requests/{key}/votes`　api（応答時）・ACCESS
- `POST /api/access-requests/{key}/revocation`　api（応答時）・ACCESS
- `POST /api/organization-changes`　api（応答時）・ACCESS
- `POST /api/organization-changes/preview`　api（応答時）・ACCESS
- `POST /api/invitations`　api（応答時）・ACCESS
- `GET /api/groups/{key}/members`　api（応答時）・ACCESS
- `GET /api/groups`　api（応答時）・ACCESS
- `POST /api/groups`　api（応答時）・ACCESS
- `PUT /api/groups/{key}`　api（応答時）・ACCESS
- `GET /api/documents/{key}/attachments/{name}`　api（応答時）・ACCESS
- `POST /api/search`　api（応答時）・KNOW
- `POST /api/answers`　api（応答時）・KNOW
- `GET /api/rules`　api（応答時）・KNOW
- `POST /api/rules`　api（応答時）・KNOW
- `POST /api/rules/{key}/approve`　api（応答時）・KNOW
- `POST /api/rules/{key}/reviews`　api（応答時）・KNOW
- `GET /api/reviews/{key}`　api（応答時）・KNOW
- `GET /api/audit-records`　api（応答時）・OPS
- `GET /api/activity`　api（応答時）・OPS
- `GET /api/activity/{trace}`　api（応答時）・OPS
- `POST /api/activity/{trace}/inquiries`　api（応答時）・OPS
- `GET /api/inquiry-threads`　api（応答時）・OPS
- `POST /api/inquiry-threads/{key}`　api（応答時）・OPS
- `GET /api/inquiries`　api（応答時）・OPS
- `GET /api/documents/{key}/metrics`　api（応答時）・OPS
- `GET /api/documents/{key}/audit`　api（応答時）・OPS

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
      "ApiHandlerCurrentVersion5C7F0A60937ec09c087b9d21f1ae35f83593eeb8",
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
      "JapaneseEncoderCurrentVersion13C6196Fc91e7d1e7e357a540f2477f03c2e89a9",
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
      "IndexHandlerCurrentVersion16C6AA35a5bf272e931142243a6d89e142e46263",
      "Version"
    ]
  }
}
```
