# 添付の取得状況を区別し、失敗しても同じ版から同じ名前のファイルを再取得できる。

検査項目 `tests/architecture/test_portal.py::test_attachment_failure_then_retry_uses_same_revision`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L141 events == [progress, "request"] → ['「旅費 精算書.xls...…', 'request'] == ['「旅費 精算書.xls...…', 'request']
L147 requests == [(url, True), (url, True)] → [('documents/...11111', True)] == [('documents/...11111', True)]
L148 events[2:] == [
        progress,
        "request",
        (name, b"original attachment"),
        f"「{name}」を取得し、ブラウザーでダウンロードを開始しました。",
    ] → ['「旅費 精算書.xls...ンロードを開始しました。'] == ['「旅費 精算書.xls...ンロードを開始しました。']
```
