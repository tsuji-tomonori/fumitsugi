# 保存用の節と表示要素を分離し、見出し・タイトルの入力エラーとプレビューの無害な表示を確かめる。

検査項目 `tests/architecture/test_portal.py::test_editor_preview_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1980 validate_title(" 題名 ", limit) == "題名" → '\u984c\u540d' == '\u984c\u540d'
期待した例外 ValueError → 文書名は1〜200文字で入力してください。
期待した例外 ValueError → 文書名は1〜200文字で入力してください。
期待した例外 ValueError → 各節に見出しと本文を入力してください。
L1987 blocks(old["text"]) == [("p", [("span", "本文")])] → [('p', [('span', '本文')])] == [('p', [('span', '本文')])]
L1988 blocks(new["text"]) == [
        ("ul", [[("strong", "確認"), ("span", "と"), ("code", "実行")]]),
        ("p", [("span", "<img src=x>")]),
    ] → [('ul', [[('s...mg src=x>')])] == [('ul', [[('s...mg src=x>')])]
```
