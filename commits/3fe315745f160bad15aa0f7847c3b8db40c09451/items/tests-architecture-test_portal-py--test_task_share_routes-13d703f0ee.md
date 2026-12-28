# 公開版・作業版・承認の旧新URLと件名を復元し、種類・長さが不正な識別子を拒否する。

検査項目 `tests/architecture/test_portal.py::test_task_share_routes`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1911 decode(href) == (page, key, params) and valid_detail(*decode(href)) → (('文書', 'aaaaa...aaaaaaaa', {}) == ('文書', 'aaaaa...aaaaaaaa', {})
L1912 (
            share_text("https://example.invalid/", " 題名 ", page, key, **params)
            == subject + "\nhttps://example.invalid/" + href
        ) → '\u984c\u540d...aaaaaaaaaaaaa' == '\u984c\u540d...aaaaaaaaaaaaa'
L1911 decode(href) == (page, key, params) and valid_detail(*decode(href)) → (('編集・承認', 'aa...bbbbbbbbbbb'}) == ('編集・承認', 'aa...bbbbbbbbbbb'})
L1912 (
            share_text("https://example.invalid/", " 題名 ", page, key, **params)
            == subject + "\nhttps://example.invalid/" + href
        ) → '\u516c\u958b...bbbbbbbbbbbbb' == '\u516c\u958b...bbbbbbbbbbbbb'
L1911 decode(href) == (page, key, params) and valid_detail(*decode(href)) → (('閲覧申請', 'ccc...cccccccc', {}) == ('閲覧申請', 'ccc...cccccccc', {})
L1912 (
            share_text("https://example.invalid/", " 題名 ", page, key, **params)
            == subject + "\nhttps://example.invalid/" + href
        ) → '\u95b2\u89a7...ccccccccccccc' == '\u95b2\u89a7...ccccccccccccc'
L1916 decode("#document/" + doc) == decode("#/documents/" + doc) → ('文書', 'aaaaa...aaaaaaaa', {}) == ('文書', 'aaaaa...aaaaaaaa', {})
L1918 not valid_detail(page, key, params) → not False
期待した例外 ValueError → 共有先が不正です。
L1918 not valid_detail(page, key, params) → not False
期待した例外 ValueError → 共有先が不正です。
L1918 not valid_detail(page, key, params) → not False
期待した例外 ValueError → 共有先が不正です。
```
