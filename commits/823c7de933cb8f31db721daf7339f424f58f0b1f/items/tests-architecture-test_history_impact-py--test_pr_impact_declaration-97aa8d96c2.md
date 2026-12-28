# 機能追加・変更を要件・検査先に結び付け、影響なしの根拠欠落や受入IDの付け漏れを拒否する。

検査項目 `tests/architecture/test_history_impact.py::test_pr_impact_declaration`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L485 validate_impact_declaration(changed + first + second, current, tests, previous, old_tests)["links"] == {
        "PUB-001": "tests/test_flow.py::test_save",
        "PUB-002": "tests/test_flow.py::test_delete",
    } → {'PUB-001': '...:test_delete'} == {'PUB-001': '...:test_delete'}
L489 (
        validate_impact_declaration(
            "要件への影響なし：CIに独立した検査を追加し既存業務処理を変更しない",
            previous,
            old_tests,
            previous,
            old_tests,
        )["classification"]
        == "影響なし"
    ) → '\u5f71\u97ff\u306a\u3057' == '\u5f71\u97ff\u306a\u3057'
期待した例外 ValueError → 機能追加には新しい受入IDが必要です。
L501 (
        validate_impact_declaration(
            changed.replace("機能変更", "機能追加") + first + second, current, tests, previous, old_tests
        )["classification"]
        == "機能追加"
    ) → '\u6a5f\u80fd\u8ffd\u52a0' == '\u6a5f\u80fd\u8ffd\u52a0'
L511 old_bodies.keys() == new_bodies.keys() → dict_keys(['t...::test_save']) == dict_keys(['t...::test_save'])
L513 not {
        name
        for name, syntax in acceptance_bodies("\n" + old_source, "tests/test_flow.py").items()
        if old_bodies.get(name) != syntax
    } → not set()
期待した例外 ValueError → 新規・変更受入IDの要件対応が不足: ['PUB-001']
期待した例外 ValueError → 要件の目的・前提などの変更を影響なしと記載できません。
期待した例外 ValueError → PR本文の要件への影響宣言は一つだけ必要です。
期待した例外 ValueError → 要件への影響なしの具体的な根拠が必要です。
期待した例外 ValueError → 要件への影響なしの具体的な根拠が必要です。
期待した例外 ValueError → 公開操作の追加・廃止・変更を影響なしと記載できません。
期待した例外 ValueError → 公開操作の追加・廃止・変更を影響なしと記載できません。
期待した例外 ValueError → 機能追加・変更には要件対応と検査先が必要です。
期待した例外 ValueError → 新規・変更受入IDの要件対応が不足: ['PUB-002']
期待した例外 ValueError → 新規・変更受入IDの要件対応が不足: ['PUB-001']
期待した例外 ValueError → PR本文の要件対応と登録された検査先が不一致: PUB-001
期待した例外 ValueError → PR本文の要件対応と登録された検査先が不一致: PUB-999
期待した例外 ValueError → PR本文の要件対応と登録された検査先が不一致: PUB-001
期待した例外 ValueError → PR本文の要件への影響宣言は一つだけ必要です。
L547 "edited" in workflow.split("pull_request:", 1)[1].split("branches:", 1)[0] → 'edited' in '\n    types: [opened, synchronize, reopened, edited]\n    '
L551 any(
        step.get("run") == "uv run --locked python -m packages.tools.ci.gates references"
        for step in jobs["references"]["steps"]
    ) → True
L562 {"reason_changed", "dependency_reason_changed", "validate_impact_declaration"} <= calls → {'dependency_reason_changed', 'reason_changed', 'validate_impact_declaration'} <= {'Path', 'acceptance', 'acceptance_bodies', 'catalog', 'check', 'dependency_changed_tests', ...}
L563 "要件対応：" in Path(".github/pull_request_template.md").read_text() → '要件対応：' in '# プルリクエストの説明\n\n## 背景と目的\n\n<!-- 誰がどんな場面で困っているか、この変更で何を解決するかを書く。関連する要件ファイルやIssueがあればリンクする。 -->\n\n## 変更内容\n\n<!-- 次の宣...検証結果\n\n<!-- 確認した動作と結果を、実行コマンドまたはCIジョブ名とともに書く。画面変更はスクリーンショット、E2Eはレポートなど、確認できる証跡があればリンクする。実行待ち・未実施の検証は理由とともに明記する。 -->\n'
```
