# 利用できる画面だけを表示し、一覧に戻ると検索条件・ページ・位置・焦点を復元し、共有URLを維持する。検索条件を解除しても表示範囲は変えない。最終ページがなくなった場合は検索条件を保ち、新しい最終ページへ戻る。

検査項目 `tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L169 'await require("./flows/list_return112.cjs")(browser, portal)' in script → 'await require("./flows/list_return112.cjs")(browser, portal)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L173 set(choices) == {"文書を探す", "タスク", "組織・管理"} → {'タスク', '文書を探す', '組織・管理'} == {'タスク', '文書を探す', '組織・管理'}
L174 choices["組織・管理"] == ["組織"] → ['組織'] == ['組織']
L175 menu(reader, [], [{}], [])["編集・公開"] == ["編集・承認"] → ['編集・承認'] == ['編集・承認']
L176 menu(reader, [{}], [], [])["編集・公開"] == ["編集・承認", "レビュー"] → ['編集・承認', 'レビュー'] == ['編集・承認', 'レビュー']
L177 "閲覧状況" in menu(reader, [], [], [{"can_view_metrics": True}])["組織・管理"] → '閲覧状況' in ['組織', '閲覧状況']
L179 {page for section in admin.values() for page in section} == set(PATHS) → {'メタデータ・承認設定'...歴', '文書', ...} == {'メタデータ・承認設定'...歴', '文書', ...}
L181 decode(address(page)) == (page, "", {}) → ('文書', '', {}) == ('文書', '', {})
L181 decode(address(page)) == (page, "", {}) → ('質問', '', {}) == ('質問', '', {})
L181 decode(address(page)) == (page, "", {}) → ('操作ガイド', '', {}) == ('操作ガイド', '', {})
L181 decode(address(page)) == (page, "", {}) → ('編集・承認', '', {}) == ('編集・承認', '', {})
L181 decode(address(page)) == (page, "", {}) → ('レビュー', '', {}) == ('レビュー', '', {})
L181 decode(address(page)) == (page, "", {}) → ('閲覧申請', '', {}) == ('閲覧申請', '', {})
L181 decode(address(page)) == (page, "", {}) → ('公開通知', '', {}) == ('公開通知', '', {})
L181 decode(address(page)) == (page, "", {}) → ('操作履歴', '', {}) == ('操作履歴', '', {})
L181 decode(address(page)) == (page, "", {}) → ('組織', '', {}) == ('組織', '', {})
L181 decode(address(page)) == (page, "", {}) → ('閲覧状況', '', {}) == ('閲覧状況', '', {})
L181 decode(address(page)) == (page, "", {}) → ('メタデータ・承認設定', '', {}) == ('メタデータ・承認設定', '', {})
L183 decode(address("文書", **params)) == ("文書", "", params) → ('文書', '', {'...c', 'p': '2'}) == ('文書', '', {'...c', 'p': '2'})
L185 address("文書", key) == "#document/" + key → '#document/aa...aaaaaaaaaaaaa' == '#document/aa...aaaaaaaaaaaaa'
L186 decode(address("文書", key)) == ("文書", key, {}) → ('文書', 'aaaaa...aaaaaaaa', {}) == ('文書', 'aaaaa...aaaaaaaa', {})
```
