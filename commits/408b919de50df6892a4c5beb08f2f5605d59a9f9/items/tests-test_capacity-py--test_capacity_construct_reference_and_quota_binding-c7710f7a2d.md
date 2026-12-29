# 構築パスの独立記録・資源種別・実参照・厳密な計測分母を照合し、既定枠を実アカウント残量に置き換えない。

検査項目 `tests/test_capacity.py::test_capacity_construct_reference_and_quota_binding`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L104 len(paths) == len(template["Resources"]) → 7 == 7
L105 paths["Api"] == "/Fumitsugi/ApiHandler/Resource" → '/Fumitsugi/A...dler/Resource' == '/Fumitsugi/A...dler/Resource'
期待した例外 ValueError → CDK構築パスの独立記録に欠落または不一致があります。
L114 capacity.ownership(api)[1] == "用途未登録" → '\u7528\u9014...a\u767b\u9332' == '\u7528\u9014...a\u767b\u9332'
期待した例外 ValueError → CDK構築パスと用途が未登録または資源種別と不一致です。
期待した例外 ValueError → CDK構築パスと用途が未登録または資源種別と不一致です。
期待した例外 ValueError → CDK構築パスと用途が未登録または資源種別と不一致です。
期待した例外 ValueError → 合成資源に解決できない依存先があります。
L131 "未解決参照1件" in rows and "unknown-private-reference" not in rows → ('未解決参照1件' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|Api|Fumitsugi/ApiHandler/Resource ・ 文書・承認・認可API|...カウント（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/s3.html)|3・9997|未取得・未取得・未判定|' and 'unknown-private-reference' not in '\n## 構成要素と参...未取得・未取得・未判定|'
期待した例外 ValueError → 合成資源に解決できない依存先があります。
L131 "未解決参照1件" in rows and "unknown-private-reference" not in rows → ('未解決参照1件' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|Api|Fumitsugi/ApiHandler/Resource ・ 文書・承認・認可API|...カウント（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/s3.html)|3・9997|未取得・未取得・未判定|' and 'unknown-private-reference' not in '\n## 構成要素と参...未取得・未取得・未判定|'
期待した例外 ValueError → CDK構築パスの独立記録に欠落または不一致があります。
期待した例外 ValueError → CDK構築パスの独立記録で論理IDが重複しています。
期待した例外 ValueError → CDK構築パスの独立記録に欠落または不一致があります。
期待した例外 ValueError → CDK構築パスの独立記録に未登録の論理IDがあります。
期待した例外 ValueError → CDK構築パスの独立記録で属性が重複しています。
期待した例外 ValueError → CDK構築パスの独立した合成記録がありません。
L153 capacity.verify_assembly_ownership(template, directory) == paths → {'SiteE53D775...esource', ...} == {'SiteE53D775...esource', ...}
L162 capacity.verify_assembly_ownership(generated, directory) == paths | {"CDKMetadata": generated_path} → {'SiteE53D775...esource', ...} == {'SiteE53D775...esource', ...}
L164 generated_report["observations"]["スタック資源数"] == 8 → 8 == 8
L165 capacity.ownership(generated["Resources"]["CDKMetadata"], strict=True) == (
        generated_path.removeprefix("/"),
        "CDK構成のメタデータ",
        "CDK補助",
    ) → ('Fumitsugi/C...データ', 'CDK補助') == ('Fumitsugi/C...データ', 'CDK補助')
期待した例外 ValueError → CDK構築パスの独立記録と生成メタデータのID・型・パスが不一致です。
期待した例外 ValueError → CDK構築パスの独立記録と生成メタデータのID・型・パスが不一致です。
期待した例外 ValueError → CDK構築パスの独立記録と生成メタデータのID・型・パスが不一致です。
期待した例外 ValueError → CDK構築パスの独立記録に欠落または不一致があります。
期待した例外 ValueError → CDK構築パスの独立記録に欠落または不一致があります。
期待した例外 ValueError → CDK構築パスの独立記録と照合する資源のパスがありません。
L191 capacity.verify_assembly_ownership(template, directory) == paths → {'SiteE53D775...esource', ...} == {'SiteE53D775...esource', ...}
期待した例外 ValueError → 容量証跡の合成元・配布サイズまたは取得元が一致しません。
期待した例外 ValueError → 容量証跡の合成元・配布サイズまたは取得元が一致しません。
期待した例外 ValueError → 測定対象の未登録または余剰があります。
期待した例外 ValueError → Lambdaの配布サイズ・レイヤー・上限が不正です。
L214 capacity.margin(11, default) is None and capacity.margin(1001, default) is None → (None is None and None is None)
L215 [capacity.margin(value, account) for value in (11, 12, 13)] == [1, 0, -1] → [1, 0, -1] == [1, 0, -1]
期待した例外 ValueError → 割当の出所か値が不正です。
期待した例外 ValueError → 割当の出所か値が不正です。
期待した例外 ValueError → 割当の出所か値が不正です。
L220 "|同時実行|11|公式|1000（リージョン既定割当・調整可能（アカウント実値ではない））|未判定|" in rows → '|同時実行|11|公式|1000（リージョン既定割当・調整可能（アカウント実値ではない））|未判定|' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|Api|Fumitsugi/ApiHandler/Resource ・ 文書・承認・認可API|...カウント（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/s3.html)|3・9997|未取得・未取得・未判定|'
L221 "|同時実行|11|アカウント|12|1|" in rows → '|同時実行|11|アカウント|12|1|' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|Api|Fumitsugi/ApiHandler/Resource ・ 文書・承認・認可API|...カウント（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/s3.html)|3・9997|未取得・未取得・未判定|'
L223 "|同時実行|未取得|アカウント|未取得|未判定|" in published → '|同時実行|未取得|アカウント|未取得|未判定|' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|Api|Fumitsugi/ApiHandler/Resource ・ 文書・承認・認可API|...カウント（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/s3.html)|3・9997|未取得・未取得・未判定|'
L224 capacity.validate_report(template, report, source, sha) == report → {'source': {'...', ...}], ...} == {'source': {'...', ...}], ...}
L226 set(scope) == {"CloudFormation", "Cognito", "DSQL", "Lambda", "S3"} → {'CloudFormat...Lambda', 'S3'} == {'CloudFormat...Lambda', 'S3'}
L227 scope["S3"]["resource_types"] == {"AWS::S3::Bucket": 3} → {'AWS::S3::Bucket': 3} == {'AWS::S3::Bucket': 3}
L228 scope["S3"]["official"][0]["stack_configured"] == 3 → 3 == 3
L229 scope["DSQL"]["official"][0]["stack_configured"] is None → None is None
L230 all(
        row["account"] == {"status": "未取得", "quota": None, "usage": None, "remaining": None}
        for row in scope.values()
    ) → True
L234 all(row["official"][0]["source"].startswith("https://docs.aws.amazon.com/") for row in scope.values()) → True
L235 "構成数はアカウント全体の使用量ではなく" in published → '構成数はアカウント全体の使用量ではなく' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|Api|Fumitsugi/ApiHandler/Resource ・ 文書・承認・認可API|...カウント（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/s3.html)|3・9997|未取得・未取得・未判定|'
期待した例外 ValueError → 容量証跡の合成元・配布サイズまたは取得元が一致しません。
期待した例外 ValueError → 容量証跡の合成元・配布サイズまたは取得元が一致しません。
期待した例外 ValueError → 容量証跡の合成元・配布サイズまたは取得元が一致しません。
期待した例外 ValueError → 容量証跡の合成元・配布サイズまたは取得元が一致しません。
L264 (
        added_scope["StepFunctions"]["explicit_iam_permission"]
        and not added_scope["StepFunctions"]["resource_types"]
    ) → (True and not {})
L268 added_scope["S3"]["explicit_iam_permission"] → True
L270 unknown["official_status"] == "未取得" and unknown["official"] == [] → ('\u672a\u53d6\u5f97' == '\u672a\u53d6\u5f97'
L271 unknown["account"]["remaining"] is None → None is None
L272 "unneeded" not in str(added_scope) → 'unneeded' not in "{'CloudForm...ng': None}}}"
```
