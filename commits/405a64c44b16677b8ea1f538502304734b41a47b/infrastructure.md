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
| `ApiHandlerCurrentVersion5C7F0A60ffeea9eb1061c2dbee43e0d63b4afebb` | `AWS::Lambda::Version` |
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
| `IndexHandlerCurrentVersion16C6AA351928606b89199fc4ecf362df845799a0` | `AWS::Lambda::Version` |
| `IndexHandlerSqsEventSourceFumitsugiPublication282F04D6A3565371` | `AWS::Lambda::EventSourceMapping` |
| `JapaneseEncoder65A25017` | `AWS::Lambda::Function` |
| `JapaneseEncoderCurrentVersion13C6196F3c75dad7dc23c5fe03dce48139d750ad` | `AWS::Lambda::Version` |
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

|論理ID|構築パス・用途|種別|管理タグ|依存先|
|---|---|---|---|---|
|AdminGroup|Fumitsugi/AdminGroup ・ 管理者の認証グループ|構成要素|タグ非対応|Users0A0EEA89|
|ApiANYapiproxy48D28B00|Fumitsugi/Api/ANY--api--{proxy+}/Resource ・ HTTP入口とJWT認証・統合ルート|CDK補助|タグ非対応|ApiANYapiproxyBackend5D664226、ApiF70053CD、ApiIdentity8244F574|
|ApiANYapiproxyBackend5D664226|Fumitsugi/Api/ANY--api--{proxy+}/Backend/Resource ・ HTTP入口とJWT認証・統合ルート|CDK補助|タグ非対応|ApiF70053CD、ApiLiveBD57B0D2|
|ApiANYapiproxyBackendPermission5B12A57D|Fumitsugi/Api/ANY--api--{proxy+}/Backend-Permission ・ HTTP入口とJWT認証・統合ルート|CDK補助|タグ非対応|ApiF70053CD、ApiLiveBD57B0D2|
|ApiDELETEloginsession26323F05|Fumitsugi/Api/DELETE--login--session/Resource ・ HTTP入口とJWT認証・統合ルート|CDK補助|タグ非対応|ApiF70053CD、ApiPOSTloginsessionLoginSessionD5BE1A9B|
|ApiDELETEloginsessionLoginSessionPermission105449C1|Fumitsugi/Api/DELETE--login--session/LoginSession-Permission ・ HTTP入口とJWT認証・統合ルート|CDK補助|タグ非対応|ApiF70053CD、BrowserSession5D438D5E|
|ApiDefaultStage189A7074|Fumitsugi/Api/DefaultStage/Resource ・ HTTP入口とJWT認証・統合ルート|CDK補助|Application=Fumitsugi|ApiF70053CD|
|ApiF70053CD|Fumitsugi/Api/Resource ・ HTTP入口とJWT認証・統合ルート|構成要素|Application=Fumitsugi|なし|
|ApiHandler5E7490E8|Fumitsugi/ApiHandler/Resource ・ 文書・承認・認可API|構成要素|Application=Fumitsugi|ApplicationRole90C00724、ApplicationRoleDefaultPolicy2A2BCE7E、Database、DatabaseDependencies5004E53B、DirectoryInvite3E028A08、Documents7E5B2978、EncoderLiveCFF13274、Operations993AC38D、OriginSecret5DDC59F1、PublicationBB6C00E4|
|ApiHandlerCurrentVersion5C7F0A60ffeea9eb1061c2dbee43e0d63b4afebb|Fumitsugi/ApiHandler/CurrentVersion/Resource ・ 文書・承認・認可API|CDK補助|タグ非対応|ApiHandler5E7490E8|
|ApiIdentity8244F574|Fumitsugi/Api/Identity/Resource ・ HTTP入口とJWT認証・統合ルート|CDK補助|タグ非対応|ApiF70053CD、Users0A0EEA89、UsersBrowser427D6876|
|ApiLiveBD57B0D2|Fumitsugi/ApiLive/Resource ・ APIの配備版|構成要素|タグ非対応|ApiHandler5E7490E8、ApiHandlerCurrentVersion5C7F0A60ffeea9eb1061c2dbee43e0d63b4afebb|
|ApiPOSTloginsessionF087DED7|Fumitsugi/Api/POST--login--session/Resource ・ HTTP入口とJWT認証・統合ルート|CDK補助|タグ非対応|ApiF70053CD、ApiPOSTloginsessionLoginSessionD5BE1A9B|
|ApiPOSTloginsessionLoginSessionD5BE1A9B|Fumitsugi/Api/POST--login--session/LoginSession/Resource ・ HTTP入口とJWT認証・統合ルート|CDK補助|タグ非対応|ApiF70053CD、BrowserSession5D438D5E|
|ApiPOSTloginsessionLoginSessionPermission5DAC6F6C|Fumitsugi/Api/POST--login--session/LoginSession-Permission ・ HTTP入口とJWT認証・統合ルート|CDK補助|タグ非対応|ApiF70053CD、BrowserSession5D438D5E|
|ApplicationRole90C00724|Fumitsugi/ApplicationRole/Resource ・ APIと索引の最小権限|構成要素|Application=Fumitsugi|なし|
|ApplicationRoleDefaultPolicy2A2BCE7E|Fumitsugi/ApplicationRole/DefaultPolicy/Resource ・ APIと索引の最小権限|CDK補助|タグ非対応|ApplicationRole90C00724、Database、DirectoryInvite3E028A08、Documents7E5B2978、EncoderLiveCFF13274、PublicationBB6C00E4|
|AuditGroup|Fumitsugi/AuditGroup ・ 監査担当の認証グループ|構成要素|タグ非対応|Users0A0EEA89|
|BrowserSession5D438D5E|Fumitsugi/BrowserSession/Resource ・ ブラウザー認証セッション|構成要素|Application=Fumitsugi|BrowserSessionServiceRoleE5283841、Operations993AC38D、OriginSecret5DDC59F1、PortalDF61C365、UsersBrowser427D6876、UsersLogin5F5F2B8C|
|BrowserSessionServiceRoleE5283841|Fumitsugi/BrowserSession/ServiceRole/Resource ・ ブラウザー認証セッション|CDK補助|Application=Fumitsugi|なし|
|CDKMetadata|Fumitsugi/CDKMetadata/Default ・ CDK構成のメタデータ|CDK補助|タグ非対応|なし|
|CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C81C01536|Fumitsugi/Custom::CDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C/Resource ・ CDKが生成した画面配備の補助関数・権限|CDK補助|Application=Fumitsugi|CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRole89A01265、CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRoleDefaultPolicy88902FDF、PublishSiteAwsCliLayerD4FFE3DF|
|CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRole89A01265|Fumitsugi/Custom::CDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C/ServiceRole/Resource ・ CDKが生成した画面配備の補助関数・権限|CDK補助|Application=Fumitsugi|なし|
|CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRoleDefaultPolicy88902FDF|Fumitsugi/Custom::CDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C/ServiceRole/DefaultPolicy/Resource ・ CDKが生成した画面配備の補助関数・権限|CDK補助|タグ非対応|CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756CServiceRole89A01265、SiteE53D7754|
|Database|Fumitsugi/Database ・ 業務状態の永続保存|構成要素|Application=Fumitsugi|なし|
|DatabaseDependencies5004E53B|Fumitsugi/DatabaseDependencies/Resource ・ DBクライアントの依存ライブラリ|構成要素|タグ非対応|なし|
|DirectoryInvite3E028A08|Fumitsugi/DirectoryInvite/Resource ・ 利用者の招待・所属確認|構成要素|Application=Fumitsugi|DirectoryInviteServiceRoleDefaultPolicy8FB4D183、DirectoryInviteServiceRoleFED062DB、Operations993AC38D、Users0A0EEA89|
|DirectoryInviteServiceRoleDefaultPolicy8FB4D183|Fumitsugi/DirectoryInvite/ServiceRole/DefaultPolicy/Resource ・ 利用者の招待・所属確認|CDK補助|タグ非対応|DirectoryInviteServiceRoleFED062DB、Users0A0EEA89|
|DirectoryInviteServiceRoleFED062DB|Fumitsugi/DirectoryInvite/ServiceRole/Resource ・ 利用者の招待・所属確認|CDK補助|Application=Fumitsugi|なし|
|Documents7E5B2978|Fumitsugi/Documents/Resource ・ 承認済み本文・添付と版の保持|構成要素|Application=Fumitsugi、FumitsugiPurpose=revisions|なし|
|DocumentsPolicy2E972B69|Fumitsugi/Documents/Policy/Resource ・ 承認済み本文・添付と版の保持|CDK補助|タグ非対応|Documents7E5B2978|
|EncoderLiveCFF13274|Fumitsugi/EncoderLive/Resource ・ 検索モデルの配備版|構成要素|タグ非対応|JapaneseEncoder65A25017、JapaneseEncoderCurrentVersion13C6196F3c75dad7dc23c5fe03dce48139d750ad|
|ErrorReporterB18E7FA2|Fumitsugi/ErrorReporter/Resource ・ 障害ログの匿名化と配送開始|構成要素|Application=Fumitsugi|ErrorReporterServiceRole04F2CF8E、ErrorReporterServiceRoleDefaultPolicy8EF0129A、FailureDelivery21E3CE4A、Operations993AC38D|
|ErrorReporterServiceRole04F2CF8E|Fumitsugi/ErrorReporter/ServiceRole/Resource ・ 障害ログの匿名化と配送開始|CDK補助|Application=Fumitsugi|なし|
|ErrorReporterServiceRoleDefaultPolicy8EF0129A|Fumitsugi/ErrorReporter/ServiceRole/DefaultPolicy/Resource ・ 障害ログの匿名化と配送開始|CDK補助|タグ非対応|ErrorReporterServiceRole04F2CF8E、FailureDelivery21E3CE4A|
|Evidence4CC26D68|Fumitsugi/Evidence/Resource ・ 検証証跡の保存|構成要素|Application=Fumitsugi、FumitsugiPurpose=verification|なし|
|EvidencePolicy94E40009|Fumitsugi/Evidence/Policy/Resource ・ 検証証跡の保存|CDK補助|タグ非対応|Evidence4CC26D68|
|FailedIndex316FA9BF|Fumitsugi/FailedIndex/Resource ・ 失敗した索引の再調査|構成要素|Application=Fumitsugi|なし|
|FailedIndexPolicy63D35B10|Fumitsugi/FailedIndex/Policy/Resource ・ 失敗した索引の再調査|CDK補助|タグ非対応|FailedIndex316FA9BF|
|FailureDelivery21E3CE4A|Fumitsugi/FailureDelivery/Resource ・ 障害通知の再送|構成要素|Application=Fumitsugi|FailureDeliveryRoleDefaultPolicyF3C9908B、FailureDeliveryRoleE4265A9E、Failures8A3E1A2F|
|FailureDeliveryRoleDefaultPolicyF3C9908B|Fumitsugi/FailureDelivery/Role/DefaultPolicy/Resource ・ 障害通知の再送|CDK補助|タグ非対応|FailureDeliveryRoleE4265A9E、Failures8A3E1A2F|
|FailureDeliveryRoleE4265A9E|Fumitsugi/FailureDelivery/Role/Resource ・ 障害通知の再送|CDK補助|Application=Fumitsugi|なし|
|Failures8A3E1A2F|Fumitsugi/Failures/Resource ・ 障害通知の配信先|構成要素|Application=Fumitsugi|なし|
|IndexHandler384A1098|Fumitsugi/IndexHandler/Resource ・ 公開版の非同期索引|構成要素|Application=Fumitsugi|ApplicationRole90C00724、ApplicationRoleDefaultPolicy2A2BCE7E、Database、DatabaseDependencies5004E53B、Documents7E5B2978、EncoderLiveCFF13274、Operations993AC38D|
|IndexHandlerCurrentVersion16C6AA351928606b89199fc4ecf362df845799a0|Fumitsugi/IndexHandler/CurrentVersion/Resource ・ 公開版の非同期索引|CDK補助|タグ非対応|IndexHandler384A1098|
|IndexHandlerSqsEventSourceFumitsugiPublication282F04D6A3565371|Fumitsugi/IndexHandler/SqsEventSource:FumitsugiPublication282F04D6/Resource ・ 公開版の非同期索引|CDK補助|Application=Fumitsugi|PublicationBB6C00E4、WorkerLive5169039E|
|JapaneseEncoder65A25017|Fumitsugi/JapaneseEncoder/Resource ・ 検索モデルの推論|構成要素|Application=Fumitsugi|JapaneseEncoderServiceRole9C929D1E、Operations993AC38D|
|JapaneseEncoderCurrentVersion13C6196F3c75dad7dc23c5fe03dce48139d750ad|Fumitsugi/JapaneseEncoder/CurrentVersion/Resource ・ 検索モデルの推論|CDK補助|タグ非対応|JapaneseEncoder65A25017|
|JapaneseEncoderServiceRole9C929D1E|Fumitsugi/JapaneseEncoder/ServiceRole/Resource ・ 検索モデルの推論|CDK補助|Application=Fumitsugi|なし|
|MigrateD5E6BFF0|Fumitsugi/Migrate/Resource ・ スキーマと接続権限の移行|構成要素|Application=Fumitsugi|ApplicationRole90C00724、Database、DatabaseDependencies5004E53B、MigrateServiceRoleDefaultPolicyD70BB8B0、MigrateServiceRoleF758B893、Operations993AC38D、TestDataCleanupServiceRoleFACF5B73|
|MigrateServiceRoleDefaultPolicyD70BB8B0|Fumitsugi/Migrate/ServiceRole/DefaultPolicy/Resource ・ スキーマと接続権限の移行|CDK補助|タグ非対応|Database、MigrateServiceRoleF758B893|
|MigrateServiceRoleF758B893|Fumitsugi/Migrate/ServiceRole/Resource ・ スキーマと接続権限の移行|CDK補助|Application=Fumitsugi|なし|
|Operations993AC38D|Fumitsugi/Operations/Resource ・ 業務ログと障害購読|構成要素|Application=Fumitsugi|なし|
|OperationsErrors092EDD5D|Fumitsugi/Operations/Errors/Resource ・ 業務ログと障害購読|CDK補助|タグ非対応|ErrorReporterB18E7FA2、Operations993AC38D、OperationsErrorsCanInvokeLambda0E9C50CA|
|OperationsErrorsCanInvokeLambda0E9C50CA|Fumitsugi/Operations/Errors/CanInvokeLambda ・ 業務ログと障害購読|CDK補助|タグ非対応|ErrorReporterB18E7FA2、Operations993AC38D|
|OriginSecret5DDC59F1|Fumitsugi/OriginSecret/Resource ・ CloudFront入口の信頼境界|構成要素|Application=Fumitsugi|なし|
|PortalDF61C365|Fumitsugi/Portal/Resource ・ CloudFrontによる配信と入口制限|構成要素|Application=Fumitsugi|ApiF70053CD、OriginSecret5DDC59F1、PortalOrigin1S3OriginAccessControl8908121C、SiteE53D7754|
|PortalOrigin1S3OriginAccessControl8908121C|Fumitsugi/Portal/Origin1/S3OriginAccessControl/Resource ・ CloudFrontによる配信と入口制限|CDK補助|タグ非対応|なし|
|PublicationBB6C00E4|Fumitsugi/Publication/Resource ・ 確定版の非同期索引|構成要素|Application=Fumitsugi|FailedIndex316FA9BF|
|PublicationPolicyE08928F3|Fumitsugi/Publication/Policy/Resource ・ 確定版の非同期索引|CDK補助|タグ非対応|PublicationBB6C00E4|
|PublishSiteAwsCliLayerD4FFE3DF|Fumitsugi/PublishSite/AwsCliLayer/Resource ・ 配備済み画面資材の転送|CDK補助|タグ非対応|なし|
|PublishSiteCustomResourceBA8A8E93|Fumitsugi/PublishSite/CustomResource/Default ・ 配備済み画面資材の転送|CDK補助|タグ非対応|CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C81C01536、PortalDF61C365、SiteE53D7754、UsersBrowser427D6876、UsersLogin5F5F2B8C|
|SiteE53D7754|Fumitsugi/Site/Resource ・ ポータル配信資材とその保護|構成要素|Application=Fumitsugi、FumitsugiPurpose=portal、その他1件（値は非掲載）|なし|
|SitePolicyC4000D7D|Fumitsugi/Site/Policy/Resource ・ ポータル配信資材とその保護|CDK補助|タグ非対応|PortalDF61C365、SiteE53D7754|
|TestDataCleanup345DE0C7|Fumitsugi/TestDataCleanup/Resource ・ 検証資材だけの片付け|構成要素|Application=Fumitsugi|Database、DatabaseDependencies5004E53B、Documents7E5B2978、TestDataCleanupServiceRoleDefaultPolicyD94809B0、TestDataCleanupServiceRoleFACF5B73、Users0A0EEA89|
|TestDataCleanupMainDeployment8D4A6405|Fumitsugi/TestDataCleanup/MainDeployment ・ 検証資材だけの片付け|CDK補助|タグ非対応|TestDataCleanup345DE0C7|
|TestDataCleanupServiceRoleDefaultPolicyD94809B0|Fumitsugi/TestDataCleanup/ServiceRole/DefaultPolicy/Resource ・ 検証資材だけの片付け|CDK補助|タグ非対応|Database、Documents7E5B2978、TestDataCleanupServiceRoleFACF5B73、Users0A0EEA89|
|TestDataCleanupServiceRoleFACF5B73|Fumitsugi/TestDataCleanup/ServiceRole/Resource ・ 検証資材だけの片付け|CDK補助|Application=Fumitsugi|なし|
|TestIdentity748DD340|Fumitsugi/TestIdentity/Resource ・ 隔離した検証利用者の管理|構成要素|Application=Fumitsugi|TestIdentityServiceRoleD1CD1CC6、TestIdentityServiceRoleDefaultPolicy9F1A478B、Users0A0EEA89|
|TestIdentityMainDeploymentB150B96F|Fumitsugi/TestIdentity/MainDeployment ・ 隔離した検証利用者の管理|CDK補助|タグ非対応|TestIdentity748DD340|
|TestIdentityServiceRoleD1CD1CC6|Fumitsugi/TestIdentity/ServiceRole/Resource ・ 隔離した検証利用者の管理|CDK補助|Application=Fumitsugi|なし|
|TestIdentityServiceRoleDefaultPolicy9F1A478B|Fumitsugi/TestIdentity/ServiceRole/DefaultPolicy/Resource ・ 隔離した検証利用者の管理|CDK補助|タグ非対応|TestIdentityServiceRoleD1CD1CC6、Users0A0EEA89|
|Users0A0EEA89|Fumitsugi/Users/Resource ・ 認証とユーザー管理|構成要素|Application=Fumitsugi|なし|
|UsersBrowser427D6876|Fumitsugi/Users/Browser/Resource ・ 認証とユーザー管理|CDK補助|タグ非対応|PortalDF61C365、Users0A0EEA89|
|UsersLogin5F5F2B8C|Fumitsugi/Users/Login/Resource ・ 認証とユーザー管理|CDK補助|タグ非対応|Users0A0EEA89|
|WorkerLive5169039E|Fumitsugi/WorkerLive/Resource ・ 索引の配備版|構成要素|タグ非対応|IndexHandler384A1098、IndexHandlerCurrentVersion16C6AA351928606b89199fc4ecf362df845799a0|

## 使用見込みと余裕

|項目|見込み|区分|上限|残量|取得元|取得日時|
|---|---|---|---|---|---|---|
|スタック資源数|76|公式|500（固定上限）|424|https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-limits.html|2026-12-24T16:50:31+00:00|
|スタック資源数|76|アカウント|未取得|未判定|未取得|未取得|
|最大関数サイズ（バイト）|211890127|公式|262144000（展開後・レイヤー込み・固定上限）|50253873|https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html|2026-12-24T16:50:31+00:00|
|最大関数サイズ（バイト）|211890127|アカウント|未取得|未判定|未取得|未取得|
|最大付属レイヤー数|1|公式|5（関数当たりの固定上限）|4|https://docs.aws.amazon.com/general/latest/gr/lambda-service.html|2026-12-24T18:58:30+00:00|
|最大付属レイヤー数|1|アカウント|未取得|未判定|未取得|未取得|
|同時実行|未取得|公式|1000（リージョン既定割当・調整可能（アカウント実値ではない））|未判定|https://docs.aws.amazon.com/general/latest/gr/lambda-service.html|2026-12-24T16:50:31+00:00|
|同時実行|未取得|アカウント|未取得|未判定|未取得|未取得|

## サービス別の割当対象

合成資源数と明示IAM許可の対象を列挙する。代表公開割当であり、全APIの割当一覧ではない。
構成数はアカウント全体の使用量ではなく、使用量・余裕は実照会まで未判定。

構成分の見込みと公開値との差は同じ単位で示す。負数は公開値の超過を表す。
[HTTP APIごとのルート](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-quotas.html)と[ロググループごとのフィルター](https://docs.aws.amazon.com/general/latest/gr/cwl_region.html)は最大数、CloudFrontは既定の動作1件を含めた配信ごとの最大数を使う。動的な割当先や接続需要などは未判定。

|サービス|合成種別と構成数|明示IAM許可|代表公開割当|構成分の見込み・公開値との差|実割当・使用量・残量|
|---|---|---|---|---|---|
|ApiGatewayV2|AWS::ApiGatewayV2::Api: 1、AWS::ApiGatewayV2::Authorizer: 1、AWS::ApiGatewayV2::Integration: 2、AWS::ApiGatewayV2::Route: 3、AWS::ApiGatewayV2::Stage: 1|明示許可なし|HTTP APIルート数: 300 個/HTTP API（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/apigateway.html)|3・297|未取得・未取得・未判定|
|CloudFormation|AWS::CDK::Metadata: 1、Custom::CDKBucketDeployment: 1|明示許可なし|スタック資源数: 500 （固定上限） [2026-12-24T16:50:31+00:00](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-limits.html)|上表参照|未取得・未取得・未判定|
|CloudFront|AWS::CloudFront::Distribution: 1、AWS::CloudFront::OriginAccessControl: 1|あり|キャッシュ動作数: 75 個/ディストリビューション（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/cf_region.html)|3・72|未取得・未取得・未判定|
|Cognito|AWS::Cognito::UserPool: 1、AWS::Cognito::UserPoolClient: 1、AWS::Cognito::UserPoolDomain: 1、AWS::Cognito::UserPoolGroup: 2|あり|東京のユーザープール数: 1000 個/アカウント・東京リージョン（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/cognito.html)|1・999|未取得・未取得・未判定|
|DSQL|AWS::DSQL::Cluster: 1|あり|接続数: 10000 接続/クラスタ（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/dsql.html)|未判定|未取得・未取得・未判定|
|IAM|AWS::IAM::Policy: 8、AWS::IAM::Role: 10|明示許可なし|ロール数: 1000 個/アカウント（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/iam-service.html)|10・990|未取得・未取得・未判定|
|Lambda|AWS::Lambda::Alias: 3、AWS::Lambda::EventSourceMapping: 1、AWS::Lambda::Function: 10、AWS::Lambda::LayerVersion: 2、AWS::Lambda::Permission: 6、AWS::Lambda::Version: 3|あり|最大関数サイズ（バイト）: 262144000 （展開後・レイヤー込み・固定上限） [2026-12-24T16:50:31+00:00](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html)、最大付属レイヤー数: 5 （関数当たりの固定上限） [2026-12-24T18:58:30+00:00](https://docs.aws.amazon.com/general/latest/gr/lambda-service.html)、同時実行: 1000 （リージョン既定割当・調整可能（アカウント実値ではない）） [2026-12-24T16:50:31+00:00](https://docs.aws.amazon.com/general/latest/gr/lambda-service.html)|上表参照|未取得・未取得・未判定|
|Logs|AWS::Logs::LogGroup: 1、AWS::Logs::SubscriptionFilter: 1|明示許可なし|サブスクリプションフィルター数: 5 個/ロググループ（固定上限） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/cwl_region.html)|1・4|未取得・未取得・未判定|
|S3|AWS::S3::Bucket: 3、AWS::S3::BucketPolicy: 3|あり|汎用バケット数: 10000 個/アカウント（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/s3.html)|3・9997|未取得・未取得・未判定|
|SNS|AWS::SNS::Topic: 1|あり|標準トピック数: 100000 個/アカウント（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/sns.html)|1・99999|未取得・未取得・未判定|
|SQS|AWS::SQS::Queue: 2、AWS::SQS::QueuePolicy: 2|あり|キューポリシーサイズ: 8192 バイト/キュー（固定上限） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/sqs-service.html)|未判定|未取得・未取得・未判定|
|SecretsManager|AWS::SecretsManager::Secret: 1|明示許可なし|シークレット数: 500000 個/アカウント・リージョン（固定上限） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/asm.html)|1・499999|未取得・未取得・未判定|
|StepFunctions|AWS::StepFunctions::StateMachine: 1|あり|ステートマシン数: 100000 個/アカウント・リージョン（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/step-functions.html)|1・99999|未取得・未取得・未判定|

## 配布した関数・レイヤーの展開後サイズ

| 論理ID | 関数（バイト） | レイヤー（バイト） | 合計（バイト） | サイズ余裕 | 付属レイヤー数 | レイヤー数余裕 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `ApiHandler5E7490E8` | 33097669 | 11790944 | 44888613 | 217255387 | 1 | 4 |
| `BrowserSession5D438D5E` | 33097669 | 0 | 33097669 | 229046331 | 0 | 5 |
| `CustomCDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C81C01536` | 20278 | 136694876 | 136715154 | 125428846 | 1 | 4 |
| `DirectoryInvite3E028A08` | 33097669 | 0 | 33097669 | 229046331 | 0 | 5 |
| `ErrorReporterB18E7FA2` | 33097669 | 0 | 33097669 | 229046331 | 0 | 5 |
| `IndexHandler384A1098` | 33097669 | 11790944 | 44888613 | 217255387 | 1 | 4 |
| `JapaneseEncoder65A25017` | 211890127 | 0 | 211890127 | 50253873 | 0 | 5 |
| `MigrateD5E6BFF0` | 33097669 | 11790944 | 44888613 | 217255387 | 1 | 4 |
| `TestDataCleanup345DE0C7` | 33097669 | 11790944 | 44888613 | 217255387 | 1 | 4 |
| `TestIdentity748DD340` | 1295 | 0 | 1295 | 262142705 | 0 | 5 |

予約同時実行の設定合計：0。需要やアカウント固有の実測ではありません。
CIは隔離合成。アカウント固有の割当と使用中の同時実行は未観測。

## 予約同時実行の確認方法

[アカウントの設定](https://docs.aws.amazon.com/lambda/latest/api/API_GetAccountSettings.html)から未予約枠を読み、[共用する100枠](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html)を引いてから今回の予約設定を追加する。既存の予約の解放は見込まない。
合成例では割当1000、予約済み700、追加可能数200、設定追加後の残量200。この例の数値はアカウントの実測欄には使用しない。
手動照会の入力と保存先は開発者向け手順に掲載する。

[同じ合成元の容量証跡](capacity.json)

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
- `POST /api/documents/{key}/office`　api（応答時）・PUB
- `POST /api/documents/{key}/withdrawal`　api（応答時）・PUB
- `POST /api/documents/{key}/votes`　api（応答時）・PUB
- `GET /api/notices`　api（応答時）・PUB
- `GET /api/documents/{key}/personal-draft`　api（応答時）・PUB
- `PUT /api/documents/{key}/personal-draft`　api（応答時）・PUB
- `GET /api/documents/{key}/versions`　api（応答時）・PUB
- `GET /api/documents/{key}/versions/{revision}`　api（応答時）・PUB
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
設定値は合成したCloudFormationの選択した項目です。メモリ・タイムアウト・保持期間などは配備設定で、運用実績やアカウント割当を意味しません。管理タグは構成要素の一覧で確認します。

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
  "LoggingConfig": {
    "LogFormat": "JSON",
    "LogGroup": {
      "Ref": "Operations993AC38D"
    }
  },
  "MemorySize": 1024,
  "Runtime": "python3.14",
  "Timeout": 30
}
```

### ApiLiveBD57B0D2

```json
{
  "FunctionVersion": {
    "Fn::GetAtt": [
      "ApiHandlerCurrentVersion5C7F0A60ffeea9eb1061c2dbee43e0d63b4afebb",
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
  "Timeout": 30
}
```

### EncoderLiveCFF13274

```json
{
  "FunctionVersion": {
    "Fn::GetAtt": [
      "JapaneseEncoderCurrentVersion13C6196F3c75dad7dc23c5fe03dce48139d750ad",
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
  "Timeout": 20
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
  "LoggingConfig": {
    "LogFormat": "JSON",
    "LogGroup": {
      "Ref": "Operations993AC38D"
    }
  },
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
  "LoggingConfig": {
    "LogFormat": "JSON",
    "LogGroup": {
      "Ref": "Operations993AC38D"
    }
  },
  "MemorySize": 2048,
  "Runtime": "python3.14",
  "Timeout": 25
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
  "Timeout": 30
}
```

### Operations993AC38D

```json
{
  "RetentionInDays": 30
}
```

### PublicationBB6C00E4

```json
{
  "VisibilityTimeout": 180
}
```

### TestDataCleanup345DE0C7

```json
{
  "Handler": "packages.backend.src.verification_cleanup.handler",
  "Runtime": "python3.14",
  "Timeout": 60
}
```

### TestIdentity748DD340

```json
{
  "Handler": "index.handler",
  "Runtime": "python3.14",
  "Timeout": 15
}
```

### WorkerLive5169039E

```json
{
  "FunctionVersion": {
    "Fn::GetAtt": [
      "IndexHandlerCurrentVersion16C6AA351928606b89199fc4ecf362df845799a0",
      "Version"
    ]
  }
}
```
