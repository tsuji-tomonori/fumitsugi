# 機能追加・変更を要件・検査先に結び付け、影響なしの根拠欠落や受入IDの付け漏れを拒否する。

検査項目 `tests/architecture/test_history_impact.py::test_pr_impact_declaration`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L841 validate_impact_declaration(changed + first + second, current, tests, previous, old_tests)["links"] == {
        "PUB-001": "tests/test_flow.py::test_save",
        "PUB-002": "tests/test_flow.py::test_delete",
    } → {'PUB-001': '...:test_delete'} == {'PUB-001': '...:test_delete'}
L845 (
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
L857 (
        validate_impact_declaration(
            changed.replace("機能変更", "機能追加") + first + second, current, tests, previous, old_tests
        )["classification"]
        == "機能追加"
    ) → '\u6a5f\u80fd\u8ffd\u52a0' == '\u6a5f\u80fd\u8ffd\u52a0'
L867 old_bodies.keys() == new_bodies.keys() → dict_keys(['t...::test_save']) == dict_keys(['t...::test_save'])
L869 not {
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
L904 review[True]["pull_request"] == {"types": ["edited"], "branches": ["main"]} → {'types': ['e...es': ['main']} == {'types': ['e...es': ['main']}
L905 "edited" not in yaml.safe_load(workflow)[True]["pull_request"]["types"] → 'edited' not in ['opened', 'synchronize', 'reopened']
L906 any(
        step.get("run") == "uv run --locked python -m packages.tools.ci.review_check"
        for step in review["jobs"]["review"]["steps"]
    ) → True
L912 any(
        isinstance(statement, ast.Expr)
        and isinstance(statement.value, ast.Call)
        and ast.unparse(statement.value.func) == "gates.references"
        for statement in main.body
    ) → True
L919 any(
        step.get("run") == "uv run --locked python -m packages.tools.ci.gates references"
        for step in jobs["references"]["steps"]
    ) → True
L930 {"reason_changed", "dependency_reason_changed", "validate_impact_declaration"} <= calls → {'dependency_reason_changed', 'reason_changed', 'validate_impact_declaration'} <= {'Path', 'acceptance', 'acceptance_bodies', 'catalog', 'check', 'dependency_changed_tests', ...}
L931 "要件対応：" in Path(".github/pull_request_template.md").read_text() → '要件対応：' in '# プルリクエストの説明\n\n## 背景と目的\n\n<!-- 誰がどんな場面で困っているか、この変更で何を解決するかを書く。関連する要件ファイルやIssueがあればリンクする。 -->\n\n## 変更内容\n\n<!-- 次の宣...検証結果\n\n<!-- 確認した動作と結果を、実行コマンドまたはCIジョブ名とともに書く。画面変更はスクリーンショット、E2Eはレポートなど、確認できる証跡があればリンクする。実行待ち・未実施の検証は理由とともに明記する。 -->\n'
L932 "validate_direct_impact" in calls and "pr_impact" in calls → ('validate_direct_impact' in {'Path', 'acceptance', 'acceptance_bodies', 'catalog', 'check', 'dependency_changed_tests', ...} and 'pr_impact' in {'Path', 'acceptance', 'acceptance_bodies', 'catalog', 'check', 'dependency_changed_tests', ...})
L652 report["source"] == after and report["base"] == before → ('9b9e32947f27...15dcf8b4f1ea3' == '9b9e32947f27...15dcf8b4f1ea3'
L653 report["required"] == {"QA-001": first} → {'QA-001': 't...:test_actual'} == {'QA-001': 't...:test_actual'}
L654 report["direct"]["QA-001"]["symbols"] == ["packages.backend.src.helper.actual"] → ['packages.ba...elper.actual'] == ['packages.ba...elper.actual']
L655 set(report["full"]["untraced"]) == {
        "packages.backend.src.helper.unused",
        "packages/frontend/public/generated.js",
    } → {'packages.ba...generated.js'} == {'packages.ba...generated.js'}
L659 report["full"]["changes"]["packages/frontend/public/generated.js"] == "追加" → '\u8ffd\u52a0' == '\u8ffd\u52a0'
L660 report["full"]["unparsed"] == [] and report["direct_not_required"] == [] → ([] == []
L661 report["paths"] == [file, "packages/frontend/public/generated.js"] → ['packages/ba...generated.js'] == ['packages/ba...generated.js']
期待した例外 ValueError → PR影響候補の分母・未追跡・宣言対象の分類が不一致です。
期待した例外 ValueError → PR影響候補の分母・未追跡・宣言対象の分類が不一致です。
期待した例外 ValueError → 製品の明示呼出に対応する受入IDが不足: ['QA-001']
期待した例外 ValueError → 製品の明示呼出候補の維持理由が不足: ['QA-001']
期待した例外 ValueError → 影響候補維持理由と製品の明示呼出候補が不一致: QA-002
L689 gates.impact_base(before, producer) == (after, before) → ('9b9e32947f2...dc5fd3aa3365') == ('9b9e32947f2...dc5fd3aa3365')
L691 gates.impact_base(None, producer | {"event": kind}) == (after, before) → ('9b9e32947f2...dc5fd3aa3365') == ('9b9e32947f2...dc5fd3aa3365')
L691 gates.impact_base(None, producer | {"event": kind}) == (after, before) → ('9b9e32947f2...dc5fd3aa3365') == ('9b9e32947f2...dc5fd3aa3365')
L692 gates.impact_base(None, None) == (after, before) → ('9b9e32947f2...dc5fd3aa3365') == ('9b9e32947f2...dc5fd3aa3365')
期待した例外 ValueError → PR影響証跡の基準と実行種別が不一致です。
期待した例外 ValueError → PR影響証跡の基準と実行種別が不一致です。
期待した例外 ValueError → PR影響証跡の実行種別が不正です。
期待した例外 ValueError → PR影響証跡の検査対象に未確定変更があります。
期待した例外 ValueError → PR影響証跡の検査対象に未確定変更があります。
期待した例外 ValueError → PR影響証跡には完全なGit履歴が必要です。
L718 gates.impact_body(after, before) == good → '\u8981\u4ef6...::test_actual' == '\u8981\u4ef6...::test_actual'
期待した例外 ValueError → PR影響証跡の本文と比較版が不一致です。
期待した例外 ValueError → PR影響証跡の本文と比較版が不一致です。
L725 gates.impact_body(after, before) == "" → '' == ''
期待した例外 ValueError → PR影響証跡の本文が不正です。
L752 out != directory → PosixPath('/tmp/tmpjpe2tbe3') != PosixPath('/tmp/pytest-of-runner/pytest-0/test_pr_impact_declaration0/pr-impact-artifact')
L752 out != directory → PosixPath('/tmp/tmp8e423q7c') != PosixPath('/tmp/pytest-of-runner/pytest-0/test_pr_impact_declaration0/pr-impact-artifact')
期待した例外 ValueError → PR影響証跡の検証元・本文・候補全量が独立再計算と一致しません。
L752 out != directory → PosixPath('/tmp/tmp0ahla8hk') != PosixPath('/tmp/pytest-of-runner/pytest-0/test_pr_impact_declaration0/pr-impact-artifact')
期待した例外 ValueError → PR影響証跡の検証元・本文・候補全量が独立再計算と一致しません。
L752 out != directory → PosixPath('/tmp/tmpt7zmwqab') != PosixPath('/tmp/pytest-of-runner/pytest-0/test_pr_impact_declaration0/pr-impact-artifact')
期待した例外 ValueError → PR影響証跡の検証元・本文・候補全量が独立再計算と一致しません。
L752 out != directory → PosixPath('/tmp/tmpo0kxzv7e') != PosixPath('/tmp/pytest-of-runner/pytest-0/test_pr_impact_declaration0/pr-impact-artifact')
期待した例外 ValueError → PR影響証跡の検証元・本文・候補全量が独立再計算と一致しません。
L752 out != directory → PosixPath('/tmp/tmpksvrnv0i') != PosixPath('/tmp/pytest-of-runner/pytest-0/test_pr_impact_declaration0/pr-impact-artifact')
期待した例外 ValueError → PR影響証跡の検証元・本文・候補全量が独立再計算と一致しません。
L752 out != directory → PosixPath('/tmp/tmpup65co9f') != PosixPath('/tmp/pytest-of-runner/pytest-0/test_pr_impact_declaration0/pr-impact-artifact')
期待した例外 ValueError → PR影響証跡の検証元・本文・候補全量が独立再計算と一致しません。
L752 out != directory → PosixPath('/tmp/tmp1qyje8al') != PosixPath('/tmp/pytest-of-runner/pytest-0/test_pr_impact_declaration0/pr-impact-artifact')
期待した例外 ValueError → PR影響証跡の検証元・本文・候補全量が独立再計算と一致しません。
L752 out != directory → PosixPath('/tmp/tmp00ll53tn') != PosixPath('/tmp/pytest-of-runner/pytest-0/test_pr_impact_declaration0/pr-impact-artifact')
期待した例外 ValueError → PR影響証跡の検証元・本文・候補全量が独立再計算と一致しません。
期待した例外 ValueError → PR影響証跡の欠落・余剰・試行が不一致です。
期待した例外 ValueError → PR影響証跡の欠落・余剰・試行が不一致です。
期待した例外 ValueError → PR影響証跡の欠落・余剰・試行が不一致です。
期待した例外 ValueError → PR影響証跡の欠落・余剰・試行が不一致です。
期待した例外 ValueError → PR影響証跡の欠落・余剰・試行が不一致です。
期待した例外 ValueError → PR影響証跡の欠落・余剰・試行が不一致です。
期待した例外 ValueError → PR影響証跡の欠落・余剰・試行が不一致です。
期待した例外 ValueError → PR影響証跡の欠落・余剰・試行が不一致です。
期待した例外 ValueError → PR影響証跡の欠落・余剰・試行が不一致です。
L821 not clean["required"] and not clean["full"]["changes"] → (not {} and not {})
L824 pr_impact(moved, broken)["full"]["unparsed"] == ["packages/backend/src/broken.py: SyntaxError"] → ['packages/ba... SyntaxError'] == ['packages/ba... SyntaxError']
```
