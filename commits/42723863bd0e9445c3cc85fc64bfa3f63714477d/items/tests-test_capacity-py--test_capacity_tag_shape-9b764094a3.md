# 実資源種別ごとのタグ構造・項目を区別し、不正な形状やタグ非対応資源を管理済みとしない。

検査項目 `tests/test_capacity.py::test_capacity_tag_shape`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L284 capacity_report(template, report["measurements"], source, report["template_sha256"]) == report → {'source': {'...', ...}], ...} == {'source': {'...', ...}], ...}
L285 (
        management(resources["Documents7E5B2978"], strict=True)
        == "Application=Fumitsugi、FumitsugiPurpose=revisions"
    ) → 'Application=...ose=revisions' == 'Application=...ose=revisions'
期待した例外 ValueError → 管理タグの形式または対応項目が不正です。
期待した例外 ValueError → 管理タグの形式または対応項目が不正です。
L302 observed == "Application=Fumitsugi、その他1件（値は非掲載）" → 'Application=...2\u8f09\uff09' == 'Application=...2\u8f09\uff09'
L303 "非掲載の合成値" not in observed → '非掲載の合成値' not in 'Application...その他1件（値は非掲載）'
期待した例外 ValueError → 管理タグの形式または対応項目が不正です。
L302 observed == "Application=Fumitsugi、その他1件（値は非掲載）" → 'Application=...2\u8f09\uff09' == 'Application=...2\u8f09\uff09'
L303 "非掲載の合成値" not in observed → '非掲載の合成値' not in 'Application...その他1件（値は非掲載）'
期待した例外 ValueError → 管理タグの形式または対応項目が不正です。
期待した例外 ValueError → 管理タグの形式または対応項目が不正です。
L323 management(obj) == "管理タグ形式不明" → '\u7ba1\u7406...f\u4e0d\u660e' == '\u7ba1\u7406...f\u4e0d\u660e'
期待した例外 ValueError → 管理タグの形式または対応項目が不正です。
L323 management(obj) == "管理タグ形式不明" → '\u7ba1\u7406...f\u4e0d\u660e' == '\u7ba1\u7406...f\u4e0d\u660e'
期待した例外 ValueError → 管理タグの形式または対応項目が不正です。
L323 management(obj) == "管理タグ形式不明" → '\u7ba1\u7406...f\u4e0d\u660e' == '\u7ba1\u7406...f\u4e0d\u660e'
期待した例外 ValueError → 管理タグの形式または対応項目が不正です。
L323 management(obj) == "管理タグ形式不明" → '\u7ba1\u7406...f\u4e0d\u660e' == '\u7ba1\u7406...f\u4e0d\u660e'
L324 management({"Type": "AWS::Lambda::Alias"}, strict=True) == "タグ非対応" → '\u30bf\u30b0...e\u5bfe\u5fdc' == '\u30bf\u30b0...e\u5bfe\u5fdc'
L325 management({"Type": "AWS::S3::Bucket"}) == "タグ対応・管理タグ未設定" → '\u30bf\u30b0...a\u8a2d\u5b9a' == '\u30bf\u30b0...a\u8a2d\u5b9a'
```
