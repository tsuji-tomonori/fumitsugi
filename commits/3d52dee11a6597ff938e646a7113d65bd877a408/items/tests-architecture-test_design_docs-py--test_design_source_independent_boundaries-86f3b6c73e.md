# 設計生成の配布・直接依存・保護・容量を独立の既知入力と実正本の双方で確認する。

検査項目 `tests/architecture/test_design_docs.py::test_design_source_independent_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L395 "backend --> database" in (out / "architecture.md").read_text() → 'backend --> database' in '# 業務パッケージ間の依存\n\nPythonのインポートから生成した参照関係。\n\n```mermaid\nflowchart TD\n    backend --> agent\n    backend --> database\n    backend --> model\n    frontend --> model\n```\n'
L396 "業務Lambda:packages/backend/src/api.py" in (out / "repository-layout.md").read_text() → '業務Lambda:packages/backend/src/api.py' in '# リポジトリの責務と実配置\n\n実ファイル、ビルドの配布選択、Pythonの静的直接importから生成した現状棚卸し。\n直接参照なしは未テストを意味しない。E2E・形式仕様・間接参照は個々の証跡で確認する。\n\n| パッケー...ng/tools_cli_coverage.py` | `tests/architecture/test_expanded_unit88.py`、`tests/architecture/test_verification.py` |\n'
L406 "GET /fixed" in (out / "api.md").read_text() → 'GET /fixed' in '# API一覧\n\n| 操作 | 入出力仕様 |\n| --- | --- |\n| `GET /fixed` | [固定](apis/fixed.md) |\n'
L407 "PARAMETERS" not in (out / "api.md").read_text() → 'PARAMETERS' not in '# API一覧\n\n...ixed.md) |\n'
期待した例外 ValueError → 形式仕様の先頭に対象業務を記入してください。/tmp/pytest-of-runner/pytest-0/test_design_source_independent0/formal/bad.qnt
L417 "合成の形式仕様" in report and "掲載しない" not in report → ('合成の形式仕様' in '# 形式仕様の検証条件\n\n## 合成の形式仕様\n\nQuintによる状態遷移の検査 · `bad.qnt`\n\n```quint\nmodule checked {}\n```\n' and '掲載しない' not in '# 形式仕様の検証条件...ed {}\n```\n'
L444 '"BlockPublicAcls": true' in protected and '"Ref": "Body"' in protected → ('"BlockPublicAcls": true' in '# S3の用途と保護条件\n\n添付はAPIで要求ごとに認可します。取消が確定した後の新規取得は拒否します。\n\n## Body\n\n```json\n{\n  "BucketEncryption": {\n    "rule":...icy\n\n```json\n{\n  "Bucket": {\n    "Ref": "Body"\n  },\n  "PolicyDocument": {\n    "Statement": []\n  }\n}\n```\n\n' and '"Ref": "Body"' in '# S3の用途と保護条件\n\n添付はAPIで要求ごとに認可します。取消が確定した後の新規取得は拒否します。\n\n## Body\n\n```json\n{\n  "BucketEncryption": {\
L445 "do-not-print" not in protected → 'do-not-print' not in '# S3の用途と保護条...\n}\n```\n\n'
L447 f"| `Worker` | 120 | 360 | 480 | {LAMBDA_LIMIT - 480} | 1 | {LAMBDA_LAYER_LIMIT - 1} |" in report → '| `Worker` | 120 | 360 | 480 | 262143520 | 1 | 4 |' in '# AWS構成\n\n| 論理ID | リソース種別 |\n| --- | --- |\n| `Body` | `AWS::S3::Bucket` |\n| `Policy` | `AWS::S3::BucketPolicy` |\n...時）・OPS\n\n## 主要な設定値\n設定値は合成したCloudFormationの選択した項目です。メモリ・タイムアウト・保持期間などは配備設定で、運用実績やアカウント割当を意味しません。管理タグは構成要素の一覧で確認します。\n'
L448 "実割当は未確認" in report and "同じ合成元の容量証跡" in report → ('実割当は未確認' in '# AWS構成\n\n| 論理ID | リソース種別 |\n| --- | --- |\n| `Body` | `AWS::S3::Bucket` |\n| `Policy` | `AWS::S3::BucketPolicy` |\n...時）・OPS\n\n## 主要な設定値\n設定値は合成したCloudFormationの選択した項目です。メモリ・タイムアウト・保持期間などは配備設定で、運用実績やアカウント割当を意味しません。管理タグは構成要素の一覧で確認します。\n' and '同じ合成元の容量証跡' in '# AWS構成\n\n| 論理ID | リソース種別 |\n| --- | --- |\n| `Body` | `AWS::S3::Bucket` |\n| `Policy` | `AWS::S3::BucketPolicy` |\n...時）・O
期待した例外 ValueError → 実体のないパッケージまたはソース欠落
L459 layout_imports(shadow, path, {"packages.backend.src.sub.sibling": sibling}, {}) == {sibling} → {PosixPath('p.../sibling.py')} == {PosixPath('p.../sibling.py')}
````
