# 添付のそばで取得状況を確認し、焦点と版を保って同じファイルを再取得できる。

検査項目 `tests/architecture/test_portal.py::test_attachment_failure_then_retry_uses_same_revision`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L125 'await require("./flows/attachment_feedback145.cjs")(browser, portal)' in portal → 'await require("./flows/attachment_feedback145.cjs")(browser, portal)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L148 events == [progress, "request"] → ['「旅費 精算書.xls...…', 'request'] == ['「旅費 精算書.xls...…', 'request']
L154 requests == [(url, True), (url, True)] → [('documents/...11111', True)] == [('documents/...11111', True)]
L155 events[2:] == [
        progress,
        "request",
        (name, b"original attachment"),
        f"「{name}」を取得し、ブラウザーでダウンロードを開始しました。",
    ] → ['「旅費 精算書.xls...ンロードを開始しました。'] == ['「旅費 精算書.xls...ンロードを開始しました。']
```
