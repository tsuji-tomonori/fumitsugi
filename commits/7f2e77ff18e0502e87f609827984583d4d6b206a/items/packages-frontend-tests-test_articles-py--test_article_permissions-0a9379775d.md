# 許可が変わると案内、開始手順と検索結果から対象の画面を取り除き、別の条件で操作できる手順を残す。

検査項目 `packages/frontend/tests/test_articles.py::test_article_permissions`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L15 screen_names({"文書": ["検索", "質問"], "操作": ["申請"]}) == ("検索", "質問", "申請") → ('検索', '質問', '申請') == ('検索', '質問', '申請')
期待した例外 ValueError → メニューの区分が不正です。
期待した例外 ValueError → メニューの区分が不正です。
期待した例外 ValueError → メニューの画面名が不正です。
期待した例外 ValueError → メニューの画面名が不正です。
L42 admin == steps → {'閲覧する人': [('...題名を設定')], ...} == {'閲覧する人': [('...題名を設定')], ...}
L44 set(writer) == {"閲覧する人", "執筆する人", "承認する人"} → {'執筆する人', '承認する人', '閲覧する人'} == {'執筆する人', '承認する人', '閲覧する人'}
L46 set(allowed) == {"閲覧する人"} → {'閲覧する人'} == {'閲覧する人'}
L47 "監査担当" in allowed_guides(steps, user | {"auditor": True}, {"組織"}) → '監査担当' in {'監査担当': [('組織', '100-activity-org', '所属監査')]}
L48 "管理者" not in allowed_guides(steps, user | {"admin": True}, {"組織"}) → '管理者' not in {'監査担当': [('組織', '100-activity-org', '所属監査')]}
L50 set(filtered) == {"KNOW-003", "UI-001", "UI-003"} → {'KNOW-003', ...01', 'UI-003'} == {'KNOW-003', ...01', 'UI-003'}
L51 [s["page"] for s in filtered["UI-003"]["steps"]] == ["文書"] → ['文書'] == ['文書']
L52 matches(filtered, "  know-003  引用 質問 ") == ["KNOW-003"] → ['KNOW-003'] == ['KNOW-003']
L53 matches(filtered, "送信 引用") == ["KNOW-003"] → ['KNOW-003'] == ['KNOW-003']
L54 not matches(filtered, "設定を確定") and not matches(filtered, "公開範囲") → (not [] and not [])
L55 matches(articles(catalog, admin), "設定を確定") == ["ACCESS-004"] → ['ACCESS-004'] == ['ACCESS-004']
L56 not matches(filtered, "題名") and not matches(filtered, "ACCESS-004") → (not [] and not [])
L57 matches(filtered, "") == list(filtered) → ['KNOW-003', ...03', 'UI-001'] == ['KNOW-003', ...03', 'UI-001']
L58 related(filtered, "UI-003") == ["UI-001"] → ['UI-001'] == ['UI-001']
L59 list(quick_start(filtered, allowed)) == [("閲覧する人", [("UI-003", "検索"), ("KNOW-003", "質問する")])] → [('閲覧する人', [(...3', '質問する')])] == [('閲覧する人', [(...3', '質問する')])]
L60 list(quick_start({}, admin)) == [] → [] == []
```
