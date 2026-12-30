# 本文と添付欄で結果を共有する。一時障害は同じ版で再試行し、権限失効や古い版では一覧を開き直す。

検査項目 `tests/architecture/test_portal.py::test_attachment_failure_then_retry_uses_same_revision`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1817 'await require("./flows/attachment_feedback145.cjs")(browser, portal, undefined,' in portal → 'await require("./flows/attachment_feedback145.cjs")(browser, portal, undefined,' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1818 'await require("./flows/inline_attachment145.cjs")(browser, portal)' in portal → 'await require("./flows/inline_attachment145.cjs")(browser, portal)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
期待した例外 ValueError → 「旅費 精算書.xlsx」を取得できませんでした。同じ添付ファイルのボタンから再試行できます。一時的に取得できません。
L1852 events == [progress, "request"] → ['「旅費 精算書.xls...…', 'request'] == ['「旅費 精算書.xls...…', 'request']
L1833 tag == "a" → 'a' == 'a'
L1838 prefix == "data:application/octet-stream;base64" → 'data:applica...stream;base64' == 'data:applica...stream;base64'
L1858 requests == [(url, True), (url, True)] → [('documents/...11111', True)] == [('documents/...11111', True)]
L1859 events[2:] == [
        progress,
        "request",
        (name, b"PK\x03\x04\x00\xff"),
        f"「{name}」を取得し、ブラウザーでダウンロードを開始しました。",
    ] → ['「旅費 精算書.xls...ンロードを開始しました。'] == ['「旅費 精算書.xls...ンロードを開始しました。']
L1870 (path, binary) == (url, True) → ('documents/a...111111', True) == ('documents/a...111111', True)
期待した例外 Unavailable → 文書を取得できません。
L1881 events[before:] == [progress] → ['「旅費 精算書.xlsx」を取得しています…'] == ['「旅費 精算書.xlsx」を取得しています…']
```
