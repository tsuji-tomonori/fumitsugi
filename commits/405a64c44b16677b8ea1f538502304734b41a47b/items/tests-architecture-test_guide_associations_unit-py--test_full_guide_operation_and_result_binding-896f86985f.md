# 全受入条件から案内・撮影元・操作名・実行計画・結果原本への対応を照合し、誤結合と未実行を拒否する。

検査項目 `tests/architecture/test_guide_associations_unit.py::test_full_guide_operation_and_result_binding`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L75 set(active) == set(manifest["user"]) | set(manifest["outside"]) → {'ACCESS-001'...ESS-006', ...} == {'ACCESS-001'...ESS-006', ...}
L76 len(guides) == len(guide.load(Path("tests/e2e/guide_followups.json"))) → 172 == 172
L80 Path("tests/e2e/flows/operation_reader94.cjs") in related → PosixPath('tests/e2e/flows/operation_reader94.cjs') in {PosixPath('tests/e2e/flows/operation_reader94.cjs'): 'const assert = require("node:assert/strict");\nconst {questionF... exact: true }).waitFor();\n  await onStage("attachment");\n}\n\nmodule.exports = { questionFlow, attachmentFlow };\n'}
L81 Path("tests/e2e/flows/reader145.cjs") in related → PosixPath('tests/e2e/flows/reader145.cjs') in {PosixPath('tests/e2e/flows/operation_reader94.cjs'): 'const assert = require("node:assert/strict");\nconst {questionF... exact: true }).waitFor();\n  await onStage("attachment");\n}\n\nmodule.exports = { questionFlow, attachmentFlow };\n'}
L82 Path("tests/e2e/portal.cjs") not in related → PosixPath('tests/e2e/portal.cjs') not in {PosixPath('tests/e2e/flows/operation_reader94.cjs'): 'const assert = require("node:assert/strict");\nconst {questionF... exact: true }).waitFor();\n  await onStage("attachment");\n}\n\nmodule.exports = { questionFlow, attachmentFlow };\n'}
L85 any(f'"{wrong_label}"' in source for source in all_sources["portal"].values()) → True
L86 not any(f'"{wrong_label}"' in source for source in related.values()) → not False
期待した例外 ValueError → 操作案内の操作名を撮影元のブラウザー試験で確認できません。94-current-citation: メタデータ項目を追加
期待した例外 ValueError → 操作ガイドの撮影箇所に欠落または重複があります。94-current-citation
期待した例外 ValueError → 操作ガイドの撮影箇所に欠落または重複があります。94-current-citation
期待した例外 ValueError → 操作ガイドの撮影元の依存が不明です。94-current-citation: tests/e2e/flows/reader145.cjs
L147 set(guide.condition_items(tmp_path, active, source)) == set(active) → {'ACCESS-001'...ESS-006', ...} == {'ACCESS-001'...ESS-006', ...}
期待した例外 ValueError → 検査結果への対応が不正です。PUB-455
期待した例外 ValueError → 検査結果への対応が不正です。PUB-455
期待した例外 ValueError → 検査結果への対応が不正です。PUB-455
期待した例外 ValueError → 条件別の受入結果の版または登録が不一致です。
期待した例外 ValueError → 受入条件の全実行計画が不正です。
期待した例外 ValueError → 受入条件の実行元ケースに欠落があります。
期待した例外 ValueError → 受入条件に未実行または不合格のケースがあります。
期待した例外 ValueError → 受入条件に未実行または不合格のケースがあります。
期待した例外 ValueError → 受入条件に未実行または不合格のケースがあります。
期待した例外 ValueError → 受入条件の実行元ケースに欠落または重複があります。
期待した例外 ValueError → 検査結果への対応に実行済みケースの欠落があります。
L204 guide.condition_items(tmp_path, active, source)[cid] == [key, extra_key] → ['items/tests...edd9c6c09.md'] == ['items/tests...edd9c6c09.md']
```
