# 検査の相対・関数内importとfixtureの間接変更をPRに対応付け、歴史的未追跡を現況と混同しない。

検査項目 `tests/architecture/test_history_impact.py::test_pr_dependency_change_and_current_history_scope`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1252 affected == {f"tests/test_flow.py::{name}" for name in names} → {'tests/test_...::test_local'} == {'tests/test_...::test_local'}
期待した例外 ValueError → PR本文に「受入変更理由：」と変更内容の根拠を記載してください。
期待した例外 ValueError → PR本文に「受入変更理由：」と変更内容の根拠を記載してください。
L1260 not dependency_changed_tests(source, source | {"tests/helper.py": "\n" + source["tests/helper.py"]}) → not set()
L1261 not dependency_changed_tests(
        source, source | {"tests/helper.py": source["tests/helper.py"].replace("return 2", "return 3")}
    ) → not set()
L1269 len(validate_impact_declaration(declaration, records, tests, records, tests, affected)["links"]) == 4 → 4 == 4
期待した例外 ValueError → 新規・変更受入IDの要件対応が不足: ['QA-004']
L1275 (
        validate_impact_declaration(
            "要件への影響なし：検査の補助実装だけを変更", records, tests, records, tests, affected
        )["classification"]
        == "影響なし"
    ) → '\u5f71\u97ff\u306a\u3057' == '\u5f71\u97ff\u306a\u3057'
L1305 set(links) == {"QA-001", "PUB-001"} and tracked == {"pkg.changed"} → ({'PUB-001', 'QA-001'} == {'PUB-001', 'QA-001'}
L1306 operations == {"GET /one": {"pkg.changed"}, "POST /two": {"pkg.changed"}} → defaultdict(<...kg.changed'}}) == {'GET /one': ...pkg.changed'}}
L1327 scope == {
        "linked": ["pkg.changed"],
        "unlinked": ["pkg.unlinked"],
        "unresolved": [],
        "not_identified": ["pkg.removed"],
    } → {'linked': ['...pkg.removed']} == {'linked': ['...pkg.removed']}
L1334 unknown_scope["unresolved"] == ["pkg.changed", "pkg.unlinked"] → ['pkg.changed...pkg.unlinked'] == ['pkg.changed...pkg.unlinked']
L1335 unknown_scope["not_identified"] == ["pkg.removed"] → ['pkg.removed'] == ['pkg.removed']
L1337 "静的未追跡：延べ4件（異なる識別子3件）" in text → '静的未追跡：延べ4件（異なる識別子3件）' in '## 全第一親履歴の集計\n\n- 対象：全2版、最初のSHA `a`、検証対象SHA `b`。\n- 状態：受入テスト定義の変更なし 1版、変更あり 1版。\n- 変更理由：Gitに明記なし（件名のみ） 2版。\n- 静的未追跡：延...じ現行識別子に静的対応候補あり\n\n`pkg.changed`\n\n#### 現行定義あり・静的対応候補未特定\n\n`pkg.unlinked`\n\n#### 現行に同じ識別子を確認できない\n\n`pkg.removed`\n'
L1338 "現行定義あり・静的対応候補未特定：1件" in text → '現行定義あり・静的対応候補未特定：1件' in '## 全第一親履歴の集計\n\n- 対象：全2版、最初のSHA `a`、検証対象SHA `b`。\n- 状態：受入テスト定義の変更なし 1版、変更あり 1版。\n- 変更理由：Gitに明記なし（件名のみ） 2版。\n- 静的未追跡：延...じ現行識別子に静的対応候補あり\n\n`pkg.changed`\n\n#### 現行定義あり・静的対応候補未特定\n\n`pkg.unlinked`\n\n#### 現行に同じ識別子を確認できない\n\n`pkg.removed`\n'
L1339 "Gitに明記なし（件名のみ） 2版" in text → 'Gitに明記なし（件名のみ） 2版' in '## 全第一親履歴の集計\n\n- 対象：全2版、最初のSHA `a`、検証対象SHA `b`。\n- 状態：受入テスト定義の変更なし 1版、変更あり 1版。\n- 変更理由：Gitに明記なし（件名のみ） 2版。\n- 静的未追跡：延...じ現行識別子に静的対応候補あり\n\n`pkg.changed`\n\n#### 現行定義あり・静的対応候補未特定\n\n`pkg.unlinked`\n\n#### 現行に同じ識別子を確認できない\n\n`pkg.removed`\n'
L1340 rows == before → [{'sha': 'a',...s': []}, ...}] == [{'sha': 'a',...s': []}, ...}]
期待した例外 ValueError → 歴史的未追跡と現行照合の分類が不一致です。
```
