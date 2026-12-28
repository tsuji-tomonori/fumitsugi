# 実CDK合成の関数・レイヤー資材をバケットとキーで照合し、保持用途・設定予約数と実アカウント割当を区別する。

検査項目 `tests/architecture/test_infrastructure.py::test_capacity_asset_bucket_scope`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L1871 len(functions) == sum(row["Type"] == "AWS::Lambda::Function" for row in template["Resources"].values()) → 10 == 10
L1872 len(layers) == sum(row["Type"] == "AWS::Lambda::LayerVersion" for row in template["Resources"].values()) → 2 == 2
L1873 all(row["total"] > 0 for row in functions.values()) and all(value > 0 for value in layers.values()) → (True and True)
L1874 set(report["retained"]) == set(capacity.RETAINED) → {'Database', ...sers0A0EEA89'} == {'Database', ...sers0A0EEA89'}
L1879 props["S3Bucket"] in assets[props["S3Key"]]["buckets"] → 'cdk-hnb659fds-assets-111111111111-ap-northeast-1' in ['cdk-hnb659fds-assets-111111111111-ap-northeast-1']
L1880 assets[props["S3Key"]]["source"]["path"] → 'asset.707fb73b3a1dc8c5a3b68381906116ee4295d65a35b74c90a606358fd82c8ceb'
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
L1879 props["S3Bucket"] in assets[props["S3Key"]]["buckets"] → 'cdk-hnb659fds-assets-111111111111-ap-northeast-1' in ['cdk-hnb659fds-assets-111111111111-ap-northeast-1']
L1880 assets[props["S3Key"]]["source"]["path"] → 'asset.2d5a07afbe9bf53e023395a94988bbc6142d78128c8b3a386a0ce6569380cb76'
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
L1879 props["S3Bucket"] in assets[props["S3Key"]]["buckets"] → 'cdk-hnb659fds-assets-111111111111-ap-northeast-1' in ['cdk-hnb659fds-assets-111111111111-ap-northeast-1']
L1880 assets[props["S3Key"]]["source"]["path"] → 'asset.707fb73b3a1dc8c5a3b68381906116ee4295d65a35b74c90a606358fd82c8ceb'
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
L1879 props["S3Bucket"] in assets[props["S3Key"]]["buckets"] → 'cdk-hnb659fds-assets-111111111111-ap-northeast-1' in ['cdk-hnb659fds-assets-111111111111-ap-northeast-1']
L1880 assets[props["S3Key"]]["source"]["path"] → 'asset.707fb73b3a1dc8c5a3b68381906116ee4295d65a35b74c90a606358fd82c8ceb'
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
L1879 props["S3Bucket"] in assets[props["S3Key"]]["buckets"] → 'cdk-hnb659fds-assets-111111111111-ap-northeast-1' in ['cdk-hnb659fds-assets-111111111111-ap-northeast-1']
L1880 assets[props["S3Key"]]["source"]["path"] → 'asset.707fb73b3a1dc8c5a3b68381906116ee4295d65a35b74c90a606358fd82c8ceb'
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
L1879 props["S3Bucket"] in assets[props["S3Key"]]["buckets"] → 'cdk-hnb659fds-assets-111111111111-ap-northeast-1' in ['cdk-hnb659fds-assets-111111111111-ap-northeast-1']
L1880 assets[props["S3Key"]]["source"]["path"] → 'asset.707fb73b3a1dc8c5a3b68381906116ee4295d65a35b74c90a606358fd82c8ceb'
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
L1879 props["S3Bucket"] in assets[props["S3Key"]]["buckets"] → 'cdk-hnb659fds-assets-111111111111-ap-northeast-1' in ['cdk-hnb659fds-assets-111111111111-ap-northeast-1']
L1880 assets[props["S3Key"]]["source"]["path"] → 'asset.265868a2c9ccf13e47d631f3ca51d6fb0441e9fdf5a386a7d95fc40ca1430767'
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
L1879 props["S3Bucket"] in assets[props["S3Key"]]["buckets"] → 'cdk-hnb659fds-assets-111111111111-ap-northeast-1' in ['cdk-hnb659fds-assets-111111111111-ap-northeast-1']
L1880 assets[props["S3Key"]]["source"]["path"] → 'asset.707fb73b3a1dc8c5a3b68381906116ee4295d65a35b74c90a606358fd82c8ceb'
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
L1879 props["S3Bucket"] in assets[props["S3Key"]]["buckets"] → 'cdk-hnb659fds-assets-111111111111-ap-northeast-1' in ['cdk-hnb659fds-assets-111111111111-ap-northeast-1']
L1880 assets[props["S3Key"]]["source"]["path"] → 'asset.707fb73b3a1dc8c5a3b68381906116ee4295d65a35b74c90a606358fd82c8ceb'
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
L1879 props["S3Bucket"] in assets[props["S3Key"]]["buckets"] → 'cdk-hnb659fds-assets-111111111111-ap-northeast-1' in ['cdk-hnb659fds-assets-111111111111-ap-northeast-1']
L1880 assets[props["S3Key"]]["source"]["path"] → 'asset.a12efc822af4855efaddc35cac5d42dfa7a132ded579c17dbca95a4a89d0db43'
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
L1879 props["S3Bucket"] in assets[props["S3Key"]]["buckets"] → 'cdk-hnb659fds-assets-111111111111-ap-northeast-1' in ['cdk-hnb659fds-assets-111111111111-ap-northeast-1']
L1880 assets[props["S3Key"]]["source"]["path"] → 'asset.d4de2c5f6120762d1bcfd4752b12ab41ea78848cc7ea93b8cd71b05c7564e7ae.zip'
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
L1879 props["S3Bucket"] in assets[props["S3Key"]]["buckets"] → 'cdk-hnb659fds-assets-111111111111-ap-northeast-1' in ['cdk-hnb659fds-assets-111111111111-ap-northeast-1']
L1880 assets[props["S3Key"]]["source"]["path"] → 'asset.fa8e14e761e0a29058a42409f160eea065c3dd13909951db47e4a0f1c44f01aa.zip'
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → Lambda配布資材のバケットまたは版をmanifestで特定できません。
期待した例外 ValueError → 既存保持資源の論理IDに対応する用途が変わりました。
期待した例外 ValueError → 既存保持資源の論理IDに対応する用途が変わりました。
L1906 [capacity.margin(used, known_account) for used in (11, 12, 13)] == [1, 0, -1] → [1, 0, -1] == [1, 0, -1]
L1915 observation["reserved_concurrency"] == reserved → 0 == 0
L1916 observation["observations"]["同時実行"] is None → None is None
L1917 observation["account"]["status"] == "未取得" → '\u672a\u53d6\u5f97' == '\u672a\u53d6\u5f97'
L1918 all(
            observation["account"][field] is None
            for field in ("quota", "usage", "remaining", "source", "at", "account", "region")
        ) → True
L1923 "|同時実行|未取得|公式|1000" in rows and "|同時実行|未取得|アカウント|未取得|未判定|" in rows → ('|同時実行|未取得|公式|1000' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|AdminGroup|Fumitsugi/AdminGroup ・ 管理者の認証グループ|構成要...既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/step-functions.html)|未取得・未取得・未判定|' and '|同時実行|未取得|アカウント|未取得|未判定|' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|AdminGroup|Fumitsugi/AdminGroup
L1915 observation["reserved_concurrency"] == reserved → 999 == 999
L1916 observation["observations"]["同時実行"] is None → None is None
L1917 observation["account"]["status"] == "未取得" → '\u672a\u53d6\u5f97' == '\u672a\u53d6\u5f97'
L1918 all(
            observation["account"][field] is None
            for field in ("quota", "usage", "remaining", "source", "at", "account", "region")
        ) → True
L1923 "|同時実行|未取得|公式|1000" in rows and "|同時実行|未取得|アカウント|未取得|未判定|" in rows → ('|同時実行|未取得|公式|1000' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|AdminGroup|Fumitsugi/AdminGroup ・ 管理者の認証グループ|構成要...既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/step-functions.html)|未取得・未取得・未判定|' and '|同時実行|未取得|アカウント|未取得|未判定|' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|AdminGroup|Fumitsugi/AdminGroup
L1915 observation["reserved_concurrency"] == reserved → 1000 == 1000
L1916 observation["observations"]["同時実行"] is None → None is None
L1917 observation["account"]["status"] == "未取得" → '\u672a\u53d6\u5f97' == '\u672a\u53d6\u5f97'
L1918 all(
            observation["account"][field] is None
            for field in ("quota", "usage", "remaining", "source", "at", "account", "region")
        ) → True
L1923 "|同時実行|未取得|公式|1000" in rows and "|同時実行|未取得|アカウント|未取得|未判定|" in rows → ('|同時実行|未取得|公式|1000' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|AdminGroup|Fumitsugi/AdminGroup ・ 管理者の認証グループ|構成要...既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/step-functions.html)|未取得・未取得・未判定|' and '|同時実行|未取得|アカウント|未取得|未判定|' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|AdminGroup|Fumitsugi/AdminGroup
L1915 observation["reserved_concurrency"] == reserved → 1001 == 1001
L1916 observation["observations"]["同時実行"] is None → None is None
L1917 observation["account"]["status"] == "未取得" → '\u672a\u53d6\u5f97' == '\u672a\u53d6\u5f97'
L1918 all(
            observation["account"][field] is None
            for field in ("quota", "usage", "remaining", "source", "at", "account", "region")
        ) → True
L1923 "|同時実行|未取得|公式|1000" in rows and "|同時実行|未取得|アカウント|未取得|未判定|" in rows → ('|同時実行|未取得|公式|1000' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|AdminGroup|Fumitsugi/AdminGroup ・ 管理者の認証グループ|構成要...既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/step-functions.html)|未取得・未取得・未判定|' and '|同時実行|未取得|アカウント|未取得|未判定|' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|AdminGroup|Fumitsugi/AdminGroup
L1934 (
        "synthetic-hidden-tag" not in public and "その他1件" in public and "FumitsugiPurpose=revisions" in public
    ) → ('synthetic-hidden-tag' not in '# AWS構成\n\n...\n}\n```\n\n'
````
