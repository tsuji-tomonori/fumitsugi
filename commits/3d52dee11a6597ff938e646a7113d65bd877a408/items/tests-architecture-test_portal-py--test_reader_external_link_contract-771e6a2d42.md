# 編集時の安全なHTTPリンクだけを原文と対応づけて表示し、認証情報・危険形式・コード・画像は文字として保つ。

検査項目 `tests/architecture/test_portal.py::test_reader_external_link_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2586 external_href(href) == href → 'https://exam...ide?mode=read' == 'https://exam...ide?mode=read'
L2587 inline_link("参照", href) == f"[参照]({href})" → '[\u53c2\u716...de?mode=read)' == '[\u53c2\u716...de?mode=read)'
L2586 external_href(href) == href → 'http://examp...est:8443/path' == 'http://examp...est:8443/path'
L2587 inline_link("参照", href) == f"[参照]({href})" → '[\u53c2\u716...st:8443/path)' == '[\u53c2\u716...st:8443/path)'
L2586 external_href(href) == href → 'https://\u4f8b.example/a' == 'https://\u4f8b.example/a'
L2587 inline_link("参照", href) == f"[参照]({href})" → '[\u53c2\u716...8b.example/a)' == '[\u53c2\u716...8b.example/a)'
L2603 external_href(href) is None → None is None
L2604 inline_link("参照", href) is None → None is None
L2603 external_href(href) is None → None is None
L2604 inline_link("参照", href) is None → None is None
L2603 external_href(href) is None → None is None
L2604 inline_link("参照", href) is None → None is None
L2603 external_href(href) is None → None is None
L2604 inline_link("参照", href) is None → None is None
L2603 external_href(href) is None → None is None
L2604 inline_link("参照", href) is None → None is None
L2603 external_href(href) is None → None is None
L2604 inline_link("参照", href) is None → None is None
L2603 external_href(href) is None → None is None
L2604 inline_link("参照", href) is None → None is None
L2603 external_href(href) is None → None is None
L2604 inline_link("参照", href) is None → None is None
L2603 external_href(href) is None → None is None
L2604 inline_link("参照", href) is None → None is None
L2603 external_href(href) is None → None is None
L2604 inline_link("参照", href) is None → None is None
L2603 external_href(href) is None → None is None
L2604 inline_link("参照", href) is None → None is None
L2603 external_href(href) is None → None is None
L2604 inline_link("参照", href) is None → None is None
L2607 [(label, kind, href) for label, kind, href, _ in ranges] == [
        ("前", None, None),
        ("参照", "external", allowed[0]),
        ("後", None, None),
        ("添付", "attachment", "資料.xlsx"),
    ] → [('前', None, ...', '資料.xlsx')] == [('前', None, ...', '資料.xlsx')]
L2614 source[start:end] == label → '\u524d' == '\u524d'
L2614 source[start:end] == label → '\u53c2\u7167' == '\u53c2\u7167'
L2614 source[start:end] == label → '\u5f8c' == '\u5f8c'
L2614 source[start:end] == label → '\u6dfb\u4ed8' == '\u6dfb\u4ed8'
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('[参照](javas...one, (0, 22))] == [('[参照](javas...one, (0, 22))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('[参照](ftp:/...one, (0, 26))] == [('[参照](ftp:/...one, (0, 26))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('[参照](data:...one, (0, 22))] == [('[参照](data:...one, (0, 22))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('[参照](//exa...one, (0, 20))] == [('[参照](//exa...one, (0, 20))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('[参照](https...one, (0, 33))] == [('[参照](https...one, (0, 33))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('[参照](https...one, (0, 42))] == [('[参照](https...one, (0, 42))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('[参照](https...one, (0, 34))] == [('[参照](https...one, (0, 34))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('[参照](https...one, (0, 23))] == [('[参照](https...one, (0, 23))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('[参照](https...one, (0, 28))] == [('[参照](https...one, (0, 28))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('[参照](https...one, (0, 32))] == [('[参照](https...one, (0, 32))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('[参照](https...one, (0, 32))] == [('[参照](https...one, (0, 32))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('[参照](https...one, (0, 28))] == [('[参照](https...one, (0, 28))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('`[コード](htt...one, (0, 34))] == [('`[コード](htt...one, (0, 34))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('![画像](http...one, (0, 33))] == [('![画像](http...one, (0, 33))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('\\[エスケープ](...one, (0, 32))] == [('\\[エスケープ](...one, (0, 32))]
L2622 list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ] → [('[存在しない添付](...one, (0, 22))] == [('[存在しない添付](...one, (0, 22))]
L2627 entry.count('require("./flows/reader_external_link160.cjs")') == 1 → 1 == 1
L2628 all(
        marker in flow
        for marker in (
            "[external-link-safe-only]",
            "[external-link-no-embed]",
            "[external-link-no-automatic-fetch]",
            "[external-link-citation]",
            "[external-link-explicit-popup]",
        )
    ) → True
```
