# 並列承認と表計算の設定ごとに変更前と同じHTTP操作、認証拒否、公開・承認と本人・他部署の文書・添付の結果を維持する。

検査項目 `tests/architecture/layout/test_boundaries.py::test_layout_http[False-False]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L54 new["schema"] == api.app.openapi() → {'components'...}}, ...}, ...} == {'openapi': '...}}, ...}, ...}
L57 set(baseline["paths"].pop(addition)) == {"post"} → {'post'} == {'post'}
L60 schemas.pop(name)["title"] == name → 'OfficeCommand' == 'OfficeCommand'
L60 schemas.pop(name)["title"] == name → 'OfficeBinding' == 'OfficeBinding'
L60 schemas.pop(name)["title"] == name → 'OfficeSource' == 'OfficeSource'
L60 schemas.pop(name)["title"] == name → 'OfficeChange' == 'OfficeChange'
L60 schemas.pop(name)["title"] == name → 'OfficeResult' == 'OfficeResult'
L62 binding == {"anyOf": [{"$ref": "#/components/schemas/OfficeBinding"}, {"type": "null"}]} → {'anyOf': [{'...pe': 'null'}]} == {'anyOf': [{'...pe': 'null'}]}
L63 baseline == old["schema"] → {'components'...}}, ...}, ...} == {'components'...}}, ...}, ...}
L64 len(new["operations"]) == 59 → 59 == 59
L66 [name for name in new["operations"] if name != operation] == old["operations"] → ['GET /api/me...-policy', ...] == ['GET /api/me...-policy', ...]
L67 new["denied"] == old["denied"] | {operation: [401, {"detail": "ログインが必要です。"}]} → {'GET /api/ac...必要です。'}], ...} == {'GET /api/ac...必要です。'}], ...}
L68 {status for status, _ in new["denied"].values()} == {401} → {401} == {401}
L69 new["roles"] == old["roles"] → {'author': {'...t': 404, ...}} == {'author': {'...t': 404, ...}}
L70 new["roles"]["before"] == [200, 200] → [200, 200] == [200, 200]
L73 me.get("approval_graph_enabled") is (True if graph else None) → None is None
L74 me.get("native_spreadsheets") is (True if native else None) → None is None
L73 me.get("approval_graph_enabled") is (True if graph else None) → None is None
L74 me.get("native_spreadsheets") is (True if native else None) → None is None
L73 me.get("approval_graph_enabled") is (True if graph else None) → None is None
L74 me.get("native_spreadsheets") is (True if native else None) → None is None
L77 row["me"]["subject"] == name → 'lead' == 'lead'
L78 row["document"] == row["attachment"] == row["directory"] == 200 → 200 == 200
L79 row["published"] and row["number"] == 2 and row["title"] == "手順1" → (True and 2 == 2 and '\u624b\u98061' == '\u624b\u98061'
L80 row["sections"] == [{"heading": "見出し", "text": "本文1"}] → [{'heading': ...text': '本文1'}] == [{'heading': ...text': '本文1'}]
L81 row["bytes"] == b"abc".hex() → '616263' == '616263'
L77 row["me"]["subject"] == name → 'author' == 'author'
L78 row["document"] == row["attachment"] == row["directory"] == 200 → 200 == 200
L79 row["published"] and row["number"] == 2 and row["title"] == "手順1" → (True and 2 == 2 and '\u624b\u98061' == '\u624b\u98061'
L80 row["sections"] == [{"heading": "見出し", "text": "本文1"}] → [{'heading': ...text': '本文1'}] == [{'heading': ...text': '本文1'}]
L81 row["bytes"] == b"abc".hex() → '616263' == '616263'
L83 stranger["document"] == stranger["attachment"] == 404 → 404 == 404
L84 stranger["sections"] is None and not stranger["published"] → (None is None and not False)
期待した例外 ValueError → 構成変更の前後の実行に失敗。import error
```
