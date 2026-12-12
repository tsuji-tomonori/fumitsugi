# 公開版・作業版・承認の旧新URLと件名を復元し、種類・長さが不正な識別子を拒否する。

検査項目 `tests/architecture/test_portal.py::test_task_share_routes`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L120 decode(href) == (page, key, params) and valid_detail(*decode(href)) → (('文書', 'aaaaa...aaaaaaaa', {}) == ('文書', 'aaaaa...aaaaaaaa', {})
L121 (
            share_text("https://example.invalid/", " 題名 ", page, key, **params)
            == subject + "\nhttps://example.invalid/" + href
        ) → '\u984c\u540d...aaaaaaaaaaaaa' == '\u984c\u540d...aaaaaaaaaaaaa'
L120 decode(href) == (page, key, params) and valid_detail(*decode(href)) → (('編集・承認', 'aa...bbbbbbbbbbb'}) == ('編集・承認', 'aa...bbbbbbbbbbb'})
L121 (
            share_text("https://example.invalid/", " 題名 ", page, key, **params)
            == subject + "\nhttps://example.invalid/" + href
        ) → '\u516c\u958b...bbbbbbbbbbbbb' == '\u516c\u958b...bbbbbbbbbbbbb'
L120 decode(href) == (page, key, params) and valid_detail(*decode(href)) → (('閲覧申請', 'ccc...cccccccc', {}) == ('閲覧申請', 'ccc...cccccccc', {})
L121 (
            share_text("https://example.invalid/", " 題名 ", page, key, **params)
            == subject + "\nhttps://example.invalid/" + href
        ) → '\u95b2\u89a7...ccccccccccccc' == '\u95b2\u89a7...ccccccccccccc'
L125 decode("#document/" + doc) == decode("#/documents/" + doc) → ('文書', 'aaaaa...aaaaaaaa', {}) == ('文書', 'aaaaa...aaaaaaaa', {})
L127 not valid_detail(page, key, params) → not False
期待した例外 ValueError → 共有先が不正です。
L127 not valid_detail(page, key, params) → not False
期待した例外 ValueError → 共有先が不正です。
L127 not valid_detail(page, key, params) → not False
期待した例外 ValueError → 共有先が不正です。
```
