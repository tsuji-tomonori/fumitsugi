# 並列承認と表計算の設定ごとに変更前と同じHTTP操作、認証拒否、公開・承認と本人・他部署の文書・添付の結果を維持する。

検査項目 `tests/architecture/layout/test_boundaries.py::test_layout_http[False-False]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L52 new["schema"] == old["schema"] == api.app.openapi() → {'components'...}}, ...}, ...} == {'openapi': '...}}, ...}, ...}
L53 len(new["operations"]) == 58 → 58 == 58
L54 new["operations"] == old["operations"] → ['GET /api/me...-policy', ...] == ['GET /api/me...-policy', ...]
L55 new["denied"] == old["denied"] → {'GET /api/ac...必要です。'}], ...} == {'GET /api/ac...必要です。'}], ...}
L56 {status for status, _ in new["denied"].values()} == {401} → {401} == {401}
L57 new["roles"] == old["roles"] → {'author': {'...t': 404, ...}} == {'author': {'...t': 404, ...}}
L58 new["roles"]["before"] == [200, 200] → [200, 200] == [200, 200]
L61 me.get("approval_graph_enabled") is (True if graph else None) → None is None
L62 me.get("native_spreadsheets") is (True if native else None) → None is None
L61 me.get("approval_graph_enabled") is (True if graph else None) → None is None
L62 me.get("native_spreadsheets") is (True if native else None) → None is None
L61 me.get("approval_graph_enabled") is (True if graph else None) → None is None
L62 me.get("native_spreadsheets") is (True if native else None) → None is None
L65 row["me"]["subject"] == name → 'lead' == 'lead'
L66 row["document"] == row["attachment"] == row["directory"] == 200 → 200 == 200
L67 row["published"] and row["number"] == 2 and row["title"] == "手順1" → (True and 2 == 2 and '\u624b\u98061' == '\u624b\u98061'
L68 row["sections"] == [{"heading": "見出し", "text": "本文1"}] → [{'heading': ...text': '本文1'}] == [{'heading': ...text': '本文1'}]
L69 row["bytes"] == b"abc".hex() → '616263' == '616263'
L65 row["me"]["subject"] == name → 'author' == 'author'
L66 row["document"] == row["attachment"] == row["directory"] == 200 → 200 == 200
L67 row["published"] and row["number"] == 2 and row["title"] == "手順1" → (True and 2 == 2 and '\u624b\u98061' == '\u624b\u98061'
L68 row["sections"] == [{"heading": "見出し", "text": "本文1"}] → [{'heading': ...text': '本文1'}] == [{'heading': ...text': '本文1'}]
L69 row["bytes"] == b"abc".hex() → '616263' == '616263'
L71 stranger["document"] == stranger["attachment"] == 404 → 404 == 404
L72 stranger["sections"] is None and not stranger["published"] → (None is None and not False)
期待した例外 ValueError → 構成変更の前後の実行に失敗。import error
```
