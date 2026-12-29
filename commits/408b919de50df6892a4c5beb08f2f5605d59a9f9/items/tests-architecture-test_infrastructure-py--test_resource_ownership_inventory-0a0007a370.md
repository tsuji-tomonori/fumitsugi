# 合成した全資源の構築パス・用途と実管理タグを照合し、補助・タグ非対応、保持資源の論理IDを識別する。

検査項目 `tests/architecture/test_infrastructure.py::test_resource_ownership_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1605 retained_resources(data) == sorted(RETAINED) → ['Database', ...sers0A0EEA89'] == ['Database', ...sers0A0EEA89']
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Site/Resource' and 'ポータル配信資材とその保護' and '未登録' not in 'ポータル配信資材とその保護'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi、FumitsugiPurpose=portal、その他1件（値は非掲載）')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Site/Policy/Resource' and 'ポータル配信資材とその保護' and '未登録' not in 'ポータル配信資材とその保護'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Documents/Resource' and '承認済み本文・添付と版の保持' and '未登録' not in '承認済み本文・添付と版の保持'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi、FumitsugiPurpose=revisions')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Documents/Policy/Resource' and '承認済み本文・添付と版の保持' and '未登録' not in '承認済み本文・添付と版の保持'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Evidence/Resource' and '検証証跡の保存' and '未登録' not in '検証証跡の保存'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi、FumitsugiPurpose=verification')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Evidence/Policy/Resource' and '検証証跡の保存' and '未登録' not in '検証証跡の保存'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Database' and '業務状態の永続保存' and '未登録' not in '業務状態の永続保存'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/ApplicationRole/Resource' and 'APIと索引の最小権限' and '未登録' not in 'APIと索引の最小権限'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/ApplicationRole/DefaultPolicy/Resource' and 'APIと索引の最小権限' and '未登録' not in 'APIと索引の最小権限'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/OriginSecret/Resource' and 'CloudFront入口の信頼境界' and '未登録' not in 'CloudFront入口の信頼境界'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/FailedIndex/Resource' and '失敗した索引の再調査' and '未登録' not in '失敗した索引の再調査'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/FailedIndex/Policy/Resource' and '失敗した索引の再調査' and '未登録' not in '失敗した索引の再調査'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Publication/Resource' and '確定版の非同期索引' and '未登録' not in '確定版の非同期索引'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Publication/Policy/Resource' and '確定版の非同期索引' and '未登録' not in '確定版の非同期索引'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Operations/Resource' and '業務ログと障害購読' and '未登録' not in '業務ログと障害購読'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Operations/Errors/CanInvokeLambda' and '業務ログと障害購読' and '未登録' not in '業務ログと障害購読'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Operations/Errors/Resource' and '業務ログと障害購読' and '未登録' not in '業務ログと障害購読'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Failures/Resource' and '障害通知の配信先' and '未登録' not in '障害通知の配信先'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/FailureDelivery/Role/Resource' and '障害通知の再送' and '未登録' not in '障害通知の再送'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/FailureDelivery/Role/DefaultPolicy/Resource' and '障害通知の再送' and '未登録' not in '障害通知の再送'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/FailureDelivery/Resource' and '障害通知の再送' and '未登録' not in '障害通知の再送'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/ErrorReporter/ServiceRole/Resource' and '障害ログの匿名化と配送開始' and '未登録' not in '障害ログの匿名化と配送開始'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/ErrorReporter/ServiceRole/DefaultPolicy/Resource' and '障害ログの匿名化と配送開始' and '未登録' not in '障害ログの匿名化と配送開始'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/ErrorReporter/Resource' and '障害ログの匿名化と配送開始' and '未登録' not in '障害ログの匿名化と配送開始'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/JapaneseEncoder/ServiceRole/Resource' and '検索モデルの推論' and '未登録' not in '検索モデルの推論'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/JapaneseEncoder/Resource' and '検索モデルの推論' and '未登録' not in '検索モデルの推論'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/JapaneseEncoder/CurrentVersion/Resource' and '検索モデルの推論' and '未登録' not in '検索モデルの推論'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/EncoderLive/Resource' and '検索モデルの配備版' and '未登録' not in '検索モデルの配備版'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/DatabaseDependencies/Resource' and 'DBクライアントの依存ライブラリ' and '未登録' not in 'DBクライアントの依存ライブラリ'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/ApiHandler/Resource' and '文書・承認・認可API' and '未登録' not in '文書・承認・認可API'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/ApiHandler/CurrentVersion/Resource' and '文書・承認・認可API' and '未登録' not in '文書・承認・認可API'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/IndexHandler/Resource' and '公開版の非同期索引' and '未登録' not in '公開版の非同期索引'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/IndexHandler/CurrentVersion/Resource' and '公開版の非同期索引' and '未登録' not in '公開版の非同期索引'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/IndexHandler/SqsEventSource:FumitsugiPublication282F04D6/Resource' and '公開版の非同期索引' and '未登録' not in '公開版の非同期索引'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Migrate/ServiceRole/Resource' and 'スキーマと接続権限の移行' and '未登録' not in 'スキーマと接続権限の移行'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Migrate/ServiceRole/DefaultPolicy/Resource' and 'スキーマと接続権限の移行' and '未登録' not in 'スキーマと接続権限の移行'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Migrate/Resource' and 'スキーマと接続権限の移行' and '未登録' not in 'スキーマと接続権限の移行'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/ApiLive/Resource' and 'APIの配備版' and '未登録' not in 'APIの配備版'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/WorkerLive/Resource' and '索引の配備版' and '未登録' not in '索引の配備版'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Api/Resource' and 'HTTP入口とJWT認証・統合ルート' and '未登録' not in 'HTTP入口とJWT認証・統合ルート'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Api/DefaultStage/Resource' and 'HTTP入口とJWT認証・統合ルート' and '未登録' not in 'HTTP入口とJWT認証・統合ルート'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Api/ANY--api--{proxy+}/Backend/Resource' and 'HTTP入口とJWT認証・統合ルート' and '未登録' not in 'HTTP入口とJWT認証・統合ルート'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Api/ANY--api--{proxy+}/Backend-Permission' and 'HTTP入口とJWT認証・統合ルート' and '未登録' not in 'HTTP入口とJWT認証・統合ルート'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Api/ANY--api--{proxy+}/Resource' and 'HTTP入口とJWT認証・統合ルート' and '未登録' not in 'HTTP入口とJWT認証・統合ルート'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Api/Identity/Resource' and 'HTTP入口とJWT認証・統合ルート' and '未登録' not in 'HTTP入口とJWT認証・統合ルート'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Api/POST--login--session/LoginSession/Resource' and 'HTTP入口とJWT認証・統合ルート' and '未登録' not in 'HTTP入口とJWT認証・統合ルート'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Api/POST--login--session/LoginSession-Permission' and 'HTTP入口とJWT認証・統合ルート' and '未登録' not in 'HTTP入口とJWT認証・統合ルート'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Api/POST--login--session/Resource' and 'HTTP入口とJWT認証・統合ルート' and '未登録' not in 'HTTP入口とJWT認証・統合ルート'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Api/DELETE--login--session/LoginSession-Permission' and 'HTTP入口とJWT認証・統合ルート' and '未登録' not in 'HTTP入口とJWT認証・統合ルート'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Api/DELETE--login--session/Resource' and 'HTTP入口とJWT認証・統合ルート' and '未登録' not in 'HTTP入口とJWT認証・統合ルート'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Portal/Origin1/S3OriginAccessControl/Resource' and 'CloudFrontによる配信と入口制限' and '未登録' not in 'CloudFrontによる配信と入口制限'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Portal/Resource' and 'CloudFrontによる配信と入口制限' and '未登録' not in 'CloudFrontによる配信と入口制限'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Users/Resource' and '認証とユーザー管理' and '未登録' not in '認証とユーザー管理'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Users/Login/Resource' and '認証とユーザー管理' and '未登録' not in '認証とユーザー管理'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Users/Browser/Resource' and '認証とユーザー管理' and '未登録' not in '認証とユーザー管理'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/DirectoryInvite/ServiceRole/Resource' and '利用者の招待・所属確認' and '未登録' not in '利用者の招待・所属確認'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/DirectoryInvite/ServiceRole/DefaultPolicy/Resource' and '利用者の招待・所属確認' and '未登録' not in '利用者の招待・所属確認'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/DirectoryInvite/Resource' and '利用者の招待・所属確認' and '未登録' not in '利用者の招待・所属確認'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/TestIdentity/ServiceRole/Resource' and '隔離した検証利用者の管理' and '未登録' not in '隔離した検証利用者の管理'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/TestIdentity/ServiceRole/DefaultPolicy/Resource' and '隔離した検証利用者の管理' and '未登録' not in '隔離した検証利用者の管理'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/TestIdentity/Resource' and '隔離した検証利用者の管理' and '未登録' not in '隔離した検証利用者の管理'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/TestIdentity/MainDeployment' and '隔離した検証利用者の管理' and '未登録' not in '隔離した検証利用者の管理'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/TestDataCleanup/ServiceRole/Resource' and '検証資材だけの片付け' and '未登録' not in '検証資材だけの片付け'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/TestDataCleanup/ServiceRole/DefaultPolicy/Resource' and '検証資材だけの片付け' and '未登録' not in '検証資材だけの片付け'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/TestDataCleanup/Resource' and '検証資材だけの片付け' and '未登録' not in '検証資材だけの片付け'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/TestDataCleanup/MainDeployment' and '検証資材だけの片付け' and '未登録' not in '検証資材だけの片付け'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/AdminGroup' and '管理者の認証グループ' and '未登録' not in '管理者の認証グループ'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/AuditGroup' and '監査担当の認証グループ' and '未登録' not in '監査担当の認証グループ'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/BrowserSession/ServiceRole/Resource' and 'ブラウザー認証セッション' and '未登録' not in 'ブラウザー認証セッション'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/BrowserSession/Resource' and 'ブラウザー認証セッション' and '未登録' not in 'ブラウザー認証セッション'
L1611 classification in {"構成要素", "CDK補助"} → '構成要素' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/PublishSite/AwsCliLayer/Resource' and '配備済み画面資材の転送' and '未登録' not in '配備済み画面資材の転送'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/PublishSite/CustomResource/Default' and '配備済み画面資材の転送' and '未登録' not in '配備済み画面資材の転送'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Custom::CDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C/ServiceRole/Resource' and 'CDKが生成した画面配備の補助関数・権限' and '未登録' not in 'CDKが生成した画面配備の補助関数・権限'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Custom::CDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C/ServiceRole/DefaultPolicy/Resource' and 'CDKが生成した画面配備の補助関数・権限' and '未登録' not in 'CDKが生成した画面配備の補助関数・権限'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1610 path and purpose and "未登録" not in purpose → ('Fumitsugi/Custom::CDKBucketDeployment8693BB64968944B69AAFB0CC9EB8756C/Resource' and 'CDKが生成した画面配備の補助関数・権限' and '未登録' not in 'CDKが生成した画面配備の補助関数・権限'
L1611 classification in {"構成要素", "CDK補助"} → 'CDK補助' in {'CDK補助', '構成要素'}
L1612 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1614 len(paths) == len(set(paths)) == len(resources) → 75 == 75
L1616 pool["Properties"]["UserPoolTags"]["Application"] == "Fumitsugi" → 'Fumitsugi' == 'Fumitsugi'
L1618 "CDK補助" in report and "タグ非対応" in report and "FumitsugiPurpose=portal" in report → ('CDK補助' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|AdminGroup|Fumitsugi/AdminGroup ・ 管理者の認証グループ|構成要...能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/step-functions.html)|1・99999|未取得・未取得・未判定|' and 'タグ非対応' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|AdminGroup|Fumitsugi/AdminGroup ・ 管理者の認証グループ|構成要...能） [2026-12
L1619 "構築パス未確認" not in report and "用途未登録" not in report → ('構築パス未確認' not in '\n## 構成要素と参...未取得・未取得・未判定|'
L1623 set(quotas) == {
        "CloudFormation",
        "S3",
        "DSQL",
        "IAM",
        "SecretsManager",
        "SQS",
        "Logs",
        "SNS",
        "StepFunctions",
        "Lambda",
        "ApiGatewayV2",
        "CloudFront",
        "Cognito",
    } → {'ApiGatewayV...', 'IAM', ...} == {'ApiGatewayV...', 'IAM', ...}
L1638 sum(sum(row["resource_types"].values()) for row in quotas.values()) == len(resources) → 75 == 75
L1639 all(row["official"] and row["account"]["remaining"] is None for row in quotas.values()) → True
L1640 quotas["S3"]["official"][0]["stack_configured"] == 3 → 3 == 3
L1641 quotas["IAM"]["official"][0]["stack_configured"] == 10 → 10 == 10
L1642 quotas["StepFunctions"]["explicit_iam_permission"] → True
L1643 quotas["Lambda"]["explicit_iam_permission"] → True
期待した例外 ValueError → 既存保持資源の論理IDまたは保持方針が変わりました。
期待した例外 ValueError → 既存保持資源の論理IDまたは保持方針が変わりました。
期待した例外 ValueError → タグ対応資源の管理Applicationタグが未設定です。
期待した例外 ValueError → CDK構築パスと用途が未登録または資源種別と不一致です。
L1689 set(paths) == set(actual["Resources"]) → {'AdminGroup'...05449C1', ...} == {'AdminGroup'...05449C1', ...}
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi、FumitsugiPurpose=portal、その他1件（値は非掲載）')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi、FumitsugiPurpose=revisions')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi、FumitsugiPurpose=verification')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1700 "CDKMetadata" not in paths → 'CDKMetadata' not in {'Database': '/Fumitsugi/Database', 'AdminGroup': '/Fumitsugi/AdminGroup', 'AuditGroup': '/Fumitsugi/AuditGroup', 'SiteE53D7754': '/Fumitsugi/Site/Resource', ...}
L1689 set(paths) == set(actual["Resources"]) → {'AdminGroup'...05449C1', ...} == {'AdminGroup'...05449C1', ...}
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi、FumitsugiPurpose=portal、その他1件（値は非掲載）')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi、FumitsugiPurpose=revisions')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi、FumitsugiPurpose=verification')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'Application=Fumitsugi')
L1692 "Application=Fumitsugi" in tags or tags == "タグ非対応" → ('Application=Fumitsugi' in 'タグ非対応' or '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L1695 "Metadata" not in actual["Resources"]["CDKMetadata"] → 'Metadata' not in {'Type': 'AWS::CDK::Metadata', 'Properties': {'Analytics': 'v2:deflate64:H4sIAAAAAAAA/3VT0W4TMRD8lr67BpJK8JpeKCC1asgBr...ZUxTEqXZuUnDODwG7gKLJVAZifIDKa9ayCPcz+rK5KlaqQNpg3J2oMpgGTRRBWLXjrMnnMTiyDtn303lhxt5c/WbEK99sIwtyGVf/wKk0QJRMwQAAA=='}}
L1696 paths["CDKMetadata"] == "/Fumitsugi/CDKMetadata/Default" → '/Fumitsugi/C...adata/Default' == '/Fumitsugi/C...adata/Default'
L1698 tree["CDKMetadata"]["children"]["Default"]["path"] == "Fumitsugi/CDKMetadata/Default" → 'Fumitsugi/CD...adata/Default' == 'Fumitsugi/CD...adata/Default'
L1701 assembled[True] == assembled[False] | {"CDKMetadata": "/Fumitsugi/CDKMetadata/Default"} → {'Database': ...esource', ...} == {'Database': ...esource', ...}
```
