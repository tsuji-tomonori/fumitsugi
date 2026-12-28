# HTTP証跡の掲載範囲と業務観測の型を、実アプリから独立した入力で検査する。

検査項目 `tests/architecture/test_http_evidence.py::test_http_trace_independent_scope`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1728 h.payload(b"not json") == "非JSON" → '\u975eJSON' == '\u975eJSON'
L1729 h.payload(b"\xff") == "非JSON" → '\u975eJSON' == '\u975eJSON'
L1730 h.payload(b"") == "空" → '\u7a7a' == '\u7a7a'
L1731 h.payload(b'{"body":"private-text","generation":true,"password":"[非表示]","count":100000000}') == {
        "generation": True,
        "count": "非表示",
    } → {'generation'...count': '非表示'} == {'generation'...count': '非表示'}
L1736 h.period_query(target, b"start=2026-12-01&end=2026-12-31&query=secret") == {
        "start": "2026-12-01",
        "end": "2026-12-31",
    } → {'start': '20... '2026-12-31'} == {'start': '20... '2026-12-31'}
L1741 h.period_query(target, raw) == {} → {} == {}
L1741 h.period_query(target, raw) == {} → {} == {}
L1741 h.period_query(target, raw) == {} → {} == {}
L1741 h.period_query(target, raw) == {} → {} == {}
L1742 h.period_query(("GET", "/api/usage", 403), b"start=2026-12-01") == {} → {} == {}
L1743 h.period_query(("GET", "/api/search", 200), b"start=2026-12-01") == {} → {} == {}
L1745 h.check_readout(audit, {"output": [{}, {}, {}, {}], "measurement": 6}) == "- 件数：期待 6 ／ 実測 6" → '- \u4ef6\u65...u5b9f\u6e2c 6' == '- \u4ef6\u65...u5b9f\u6e2c 6'
期待した例外 ValueError → 一覧の形式が違います。
期待した例外 ValueError → 一覧の件数と掲載した項目が一致しません。
期待した例外 ValueError → 一覧の件数と掲載した項目が一致しません。
期待した例外 ValueError → 照会結果の要約が期待値と一致しません。
L1755 json.loads(raw) == {
        "number": 1,
        "route": ["GET", h.DOCUMENT + "/versions", 200],
        "input": "空",
        "output": [],
    } → {'input': '空'...rsions', 200]} == {'number': 1,... 'output': []}
L1762 h.check_post_summary(
        "publish", publication, {"input": {"expected": 1}, "output": {"sequence": 2, "published": "非表示"}}
    ) == ["- 更新番号：期待 2 ／ 実測 2"] → ['- 更新番号：期待 2 ／ 実測 2'] == ['- 更新番号：期待 2 ／ 実測 2']
期待した例外 ValueError → POST の版と更新番号が違います。
期待した例外 ValueError → POST の版と更新番号が違います。
期待した例外 ValueError → POST の版と更新番号が違います。
期待した例外 ValueError → POST の実測応答が不正です。
期待した例外 ValueError → 契約の操作数と実測数が違います。
```
