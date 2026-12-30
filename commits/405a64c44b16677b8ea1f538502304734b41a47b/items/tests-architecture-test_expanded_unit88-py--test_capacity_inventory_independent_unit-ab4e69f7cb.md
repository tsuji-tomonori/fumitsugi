# CDK用途・保持タグ・実ZIP展開量と資源上限を独立した合成資材で照合し、未取得実績と偽の余裕を区別する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_capacity_inventory_independent_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L8631 capacity.validate_report(template, record, source, capacity.sha_file(template_path)) == record → {'source': {'...', ...}], ...} == {'source': {'...', ...}], ...}
期待した例外 ValueError → 容量証跡の合成元・配布サイズまたは取得元が一致しません。
期待した例外 ValueError → 既存保持資源の論理IDまたは保持方針が変わりました。
期待した例外 ValueError → 既存保持資源の論理IDまたは保持方針が変わりました。
期待した例外 ValueError → 既存保持資源の論理IDまたは保持方針が変わりました。
L8639 capacity.ownership({"Type": "AWS::CDK::Metadata"})[2] == "CDK補助" → 'CDK\u88dc\u52a9' == 'CDK\u88dc\u52a9'
L8640 (
        capacity.ownership(
            {
                "Type": "AWS::Lambda::Function",
                "Metadata": {"FumitsugiConstruct": "Fumitsugi/Custom::CDKBucketDeployment1/Resource"},
            }
        )[2]
        == "CDK補助"
    ) → 'CDK\u88dc\u52a9' == 'CDK\u88dc\u52a9'
L8649 capacity.ownership({"Type": "Unknown"})[1] == "用途未登録" → '\u7528\u9014...a\u767b\u9332' == '\u7528\u9014...a\u767b\u9332'
期待した例外 ValueError → CDK構築パスと用途が未登録または資源種別と不一致です。
L8659 capacity.management(obj) == expected → '\u7ba1\u7406...f\u4e0d\u660e' == '\u7ba1\u7406...f\u4e0d\u660e'
期待した例外 ValueError → 管理タグの形式または対応項目が不正です。
L8659 capacity.management(obj) == expected → '\u7ba1\u7406...0\u91cd\u8907' == '\u7ba1\u7406...0\u91cd\u8907'
期待した例外 ValueError → 管理タグが重複しています。
L8659 capacity.management(obj) == expected → '\u7ba1\u7406...f\u4e0d\u660e' == '\u7ba1\u7406...f\u4e0d\u660e'
期待した例外 ValueError → 管理タグの形式または対応項目が不正です。
L8659 capacity.management(obj) == expected → '\u30bf\u30b0...a\u8a2d\u5b9a' == '\u30bf\u30b0...a\u8a2d\u5b9a'
期待した例外 ValueError → タグ対応資源の管理Applicationタグが未設定です。
L8664 "用途タグ不一致" in capacity.management(obj) → '用途タグ不一致' in 'Application=Fumitsugi、用途タグ不一致'
L8668 "その他1件" in result and "unpublished-secret" not in result → ('その他1件' in 'Application=Fumitsugi、FumitsugiPurpose=revisions、その他1件（値は非掲載）' and 'unpublished-secret' not in 'Application...その他1件（値は非掲載）'
L8669 capacity.management({"Type": "AWS::Lambda::Alias"}) == "タグ非対応" → '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L8670 capacity.management({"Type": "AWS::unknown"}) == "タグ対応未確認" → '\u30bf\u30b0...a\u78ba\u8a8d' == '\u30bf\u30b0...a\u78ba\u8a8d'
期待した例外 ValueError → タグの対応状況が未登録です。
L8675 (
        capacity.margin(11, limit) == -1
        and capacity.margin(None, limit) is None
        and capacity.margin(3, None) is None
    ) → (-1 == -1 and None is None and None is None)
期待した例外 ValueError → 割当の出所か値が不正です。
期待した例外 ValueError → 割当の出所か値が不正です。
期待した例外 ValueError → 割当の出所か値が不正です。
期待した例外 ValueError → 割当の出所か値が不正です。
期待した例外 ValueError → 割当の出所か値が不正です。
期待した例外 ValueError → 使用量が不正です。
期待した例外 ValueError → 使用量が不正です。
期待した例外 ValueError → 使用量が不正です。
L8702 set(capacity.references(refs)) == {"A", "B", "C", "D", "F", "G", "AWS::Region"} → {'A', 'AWS::R...'D', 'F', ...} == {'A', 'AWS::R...'D', 'F', ...}
期待した例外 ValueError → 割当が重複しています。
L8707 "同じ実行ID" in emitted and "GET /api/me" in emitted → ('同じ実行ID' in '\n## 関数と出力条件\n\n|論理ID|呼び出し先|出力|確認先|\n|---|---|---|---|\n|Api|未設定|実行基盤|実行IDから例外または時間切れを確認|\n\n業務ログは500以上をエラー、その他を情報として...応答時）・OPS\n- `GET /api/documents/{key}/metrics`\u3000api（応答時）・OPS\n- `GET /api/documents/{key}/audit`\u3000api（応答時）・OPS' and 'GET /api/me' in '\n## 関数と出力条件\n\n|論理ID|呼び出し先|出力|確認先|\n|---|---|---|---|\n|Api|未設定|実行基盤|実行IDから例外または時間切れを確認|\n\n業務ログは500以上をエラー、その他を情報として...応答時）
L8710 "要求IDから応答" in "\n".join(capacity.events(template2)) → '要求IDから応答' in '\n## 関数と出力条件\n\n|論理ID|呼び出し先|出力|確認先|\n|---|---|---|---|\n|Api|packages.backend.src.api.handler|api・publication|要求IDから応...応答時）・OPS\n- `GET /api/documents/{key}/metrics`\u3000api（応答時）・OPS\n- `GET /api/documents/{key}/audit`\u3000api（応答時）・OPS'
L8712 "相関IDから再試行" in "\n".join(capacity.events(template2)) → '相関IDから再試行' in '\n## 関数と出力条件\n\n|論理ID|呼び出し先|出力|確認先|\n|---|---|---|---|\n|Api|packages.backend.src.worker.consume|index|相関IDから再試行と失敗キュ...応答時）・OPS\n- `GET /api/documents/{key}/metrics`\u3000api（応答時）・OPS\n- `GET /api/documents/{key}/audit`\u3000api（応答時）・OPS'
期待した例外 ValueError → 配布資材にシンボリックリンクがあります。
期待した例外 ValueError → 配布資材が空かリンクを含みます。
期待した例外 ValueError → 配布ZIPの内容が不正です。
期待した例外 ValueError → 配布ZIPが空か重複しています。
期待した例外 ValueError → 配布ZIPの参照先またはリンクが不正です。
期待した例外 ValueError → 配布資材の展開方式が未確認です。
期待した例外 ValueError → 配布manifestの参照先が不正です。
期待した例外 ValueError → 配布オブジェクトの参照先が重複しています。
期待した例外 ValueError → Lambda配布資材をmanifestで特定できません。
期待した例外 ValueError → 付属Lambdaレイヤーの実サイズが未確認です。
期待した例外 ValueError → 予約同時実行数が未確認です。
期待した例外 ValueError → 配布資材が合成フォルダの外を参照しています。
期待した例外 ValueError → 全Lambdaとレイヤーの配布サイズが未確認です。
期待した例外 ValueError → 全Lambdaとレイヤーの配布サイズが未確認です。
期待した例外 ValueError → スタック資源上限または配布サイズが不正です。
期待した例外 ValueError → Lambdaの配布サイズ・レイヤー・上限が不正です。
期待した例外 ValueError → Lambdaの配布サイズ・レイヤー・上限が不正です。
期待した例外 ValueError → Lambdaの配布サイズ・レイヤー・上限が不正です。
期待した例外 ValueError → Lambdaの配布サイズ・レイヤー・上限が不正です。
期待した例外 ValueError → Lambdaの配布サイズ・レイヤー・上限が不正です。
期待した例外 ValueError → Lambdaの配布サイズ・レイヤー・上限が不正です。
期待した例外 ValueError → CDK構築パスが重複しています。
期待した例外 ValueError → 検証用CDKの合成先が固定したアカウント・リージョンと一致しません。
期待した例外 ValueError → 検証用CDKの合成先が固定したアカウント・リージョンと一致しません。
期待した例外 ValueError → 検証用CDKの合成先が固定したアカウント・リージョンと一致しません。
L8811 json.loads(capacity.REPORT.read_text()) == record → {'source': {'...', ...}], ...} == {'source': {'...', ...}], ...}
```
