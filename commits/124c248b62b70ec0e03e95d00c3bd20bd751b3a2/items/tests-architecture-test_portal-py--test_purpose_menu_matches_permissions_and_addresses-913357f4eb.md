# 許可された画面だけを表示し、一覧の先頭・近傍・節目・最後に移動できる。一覧に戻ると検索条件・ページ・位置・焦点を復元し、共有URLを維持する。検索解除で表示範囲を変えない。最後のページが消えたら条件を保って戻る。閲覧失効後に棚を再取得すると古い題名や件数を残さない。

検査項目 `tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L169 'await require("./flows/list_return112.cjs")(browser, portal)' in script → 'await require("./flows/list_return112.cjs")(browser, portal)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L171 'await lifecycle(...users,"FT-ローカル検証",require("./flows/revocation145.cjs"))' in lifecycle → 'await lifecycle(...users,"FT-ローカル検証",require("./flows/revocation145.cjs"))' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {openSession} = require("./authe...イフサイクル検証に失敗しました。工程「${stage}」${responseStatus}`); process.exitCode=1;\n  });\n}\nmodule.exports = {api, writeResult};\n'
L175 set(choices) == {"文書を探す", "タスク", "組織・管理"} → {'タスク', '文書を探す', '組織・管理'} == {'タスク', '文書を探す', '組織・管理'}
L176 choices["組織・管理"] == ["組織"] → ['組織'] == ['組織']
L177 menu(reader, [], [{}], [])["編集・公開"] == ["編集・承認"] → ['編集・承認'] == ['編集・承認']
L178 menu(reader, [{}], [], [])["編集・公開"] == ["編集・承認", "レビュー"] → ['編集・承認', 'レビュー'] == ['編集・承認', 'レビュー']
L179 "閲覧状況" in menu(reader, [], [], [{"can_view_metrics": True}])["組織・管理"] → '閲覧状況' in ['組織', '閲覧状況']
L181 {page for section in admin.values() for page in section} == set(PATHS) → {'メタデータ・承認設定'...歴', '文書', ...} == {'メタデータ・承認設定'...歴', '文書', ...}
L183 decode(address(page)) == (page, "", {}) → ('文書', '', {}) == ('文書', '', {})
L183 decode(address(page)) == (page, "", {}) → ('質問', '', {}) == ('質問', '', {})
L183 decode(address(page)) == (page, "", {}) → ('操作ガイド', '', {}) == ('操作ガイド', '', {})
L183 decode(address(page)) == (page, "", {}) → ('編集・承認', '', {}) == ('編集・承認', '', {})
L183 decode(address(page)) == (page, "", {}) → ('レビュー', '', {}) == ('レビュー', '', {})
L183 decode(address(page)) == (page, "", {}) → ('閲覧申請', '', {}) == ('閲覧申請', '', {})
L183 decode(address(page)) == (page, "", {}) → ('公開通知', '', {}) == ('公開通知', '', {})
L183 decode(address(page)) == (page, "", {}) → ('操作履歴', '', {}) == ('操作履歴', '', {})
L183 decode(address(page)) == (page, "", {}) → ('組織', '', {}) == ('組織', '', {})
L183 decode(address(page)) == (page, "", {}) → ('閲覧状況', '', {}) == ('閲覧状況', '', {})
L183 decode(address(page)) == (page, "", {}) → ('メタデータ・承認設定', '', {}) == ('メタデータ・承認設定', '', {})
L185 decode(address("文書", **params)) == ("文書", "", params) → ('文書', '', {'...c', 'p': '2'}) == ('文書', '', {'...c', 'p': '2'})
L187 address("文書", key) == "#document/" + key → '#document/aa...aaaaaaaaaaaaa' == '#document/aa...aaaaaaaaaaaaa'
L188 decode(address("文書", key)) == ("文書", key, {}) → ('文書', 'aaaaa...aaaaaaaa', {}) == ('文書', 'aaaaa...aaaaaaaa', {})
```
