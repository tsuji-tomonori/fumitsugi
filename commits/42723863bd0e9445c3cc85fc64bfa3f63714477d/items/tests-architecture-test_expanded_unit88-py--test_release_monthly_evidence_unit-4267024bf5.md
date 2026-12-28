# 配布版の再確認・月次実績の未確定・隔離印刷の漏えい・検証利用者の限定削除を独立単体で拒否する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_release_monthly_evidence_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L5320 json.loads(path.read_text()) == {"sha": sha} → {'sha': 'aaaa...aaaaaaaaaaaa'} == {'sha': 'aaaa...aaaaaaaaaaaa'}
期待した例外 ValueError → 配備SHAが不正です。
L5328 url == f"https://example.invalid/release.json?sha={sha}" and timeout == 15 → ('https://exam...aaaaaaaaaaaaa' == 'https://exam...aaaaaaaaaaaaa'
L5328 url == f"https://example.invalid/release.json?sha={sha}" and timeout == 15 → ('https://exam...aaaaaaaaaaaaa' == 'https://exam...aaaaaaaaaaaaa'
L5328 url == f"https://example.invalid/release.json?sha={sha}" and timeout == 15 → ('https://exam...aaaaaaaaaaaaa' == 'https://exam...aaaaaaaaaaaaa'
L5340 len(calls) == 3 and sleep.call_count == 2 and not outcomes → (3 == 3 and 2 == 2 and not [])
L5328 url == f"https://example.invalid/release.json?sha={sha}" and timeout == 15 → ('https://exam...aaaaaaaaaaaaa' == 'https://exam...aaaaaaaaaaaaa'
L5328 url == f"https://example.invalid/release.json?sha={sha}" and timeout == 15 → ('https://exam...aaaaaaaaaaaaa' == 'https://exam...aaaaaaaaaaaaa'
L5328 url == f"https://example.invalid/release.json?sha={sha}" and timeout == 15 → ('https://exam...aaaaaaaaaaaaa' == 'https://exam...aaaaaaaaaaaaa'
L5328 url == f"https://example.invalid/release.json?sha={sha}" and timeout == 15 → ('https://exam...aaaaaaaaaaaaa' == 'https://exam...aaaaaaaaaaaaa'
L5328 url == f"https://example.invalid/release.json?sha={sha}" and timeout == 15 → ('https://exam...aaaaaaaaaaaaa' == 'https://exam...aaaaaaaaaaaaa'
L5328 url == f"https://example.invalid/release.json?sha={sha}" and timeout == 15 → ('https://exam...aaaaaaaaaaaaa' == 'https://exam...aaaaaaaaaaaaa'
期待した例外 ValueError → 実サイトの配備SHAが不一致です。
L5344 len(calls) == 9 and sleep.call_count == 7 and not outcomes → (9 == 9 and 7 == 7 and not [])
L5328 url == f"https://example.invalid/release.json?sha={sha}" and timeout == 15 → ('https://exam...aaaaaaaaaaaaa' == 'https://exam...aaaaaaaaaaaaa'
L5347 not outcomes → not []
L5374 (
        result["kind"] == "合成" and result["routes"]["検索"]["passed"] is True and result["within_budget"] is True
    ) → ('\u5408\u6210' == '\u5408\u6210'
期待した例外 ValueError → 対象月を確認してください。
期待した例外 ValueError → Invalid isoformat string: '2026-1-01'
期待した例外 ValueError → 要求の分類か重複を確認してください。
期待した例外 ValueError → 要求の分類か重複を確認してください。
期待した例外 ValueError → 費用の値を確認してください。
期待した例外 ValueError → 費用の値を確認してください。
期待した例外 ValueError → 費用の値を確認してください。
期待した例外 ValueError → 費用の内訳が不足しています。
L5388 calculate(invoice=invoice | {"month": "2025-12"})["within_budget"] is None → None is None
L5389 calculate(invoice=invoice | {"synthetic": False})["within_budget"] is None → None is None
L5390 calculate(invoice=None)["cost"] == {} → {} == {}
L5405 json.loads(capsys.readouterr().out) == result → {'month': '20...細を同月で照合', ...} == {'month': '20...細を同月で照合', ...}
期待した例外 ValueError → 隔離印刷のPDFまたは抽出内容が不足・余剰です。
L5412 (
        set(expected)
        == {
            f"{kind}-{width}.{extension}"
            for kind in ("export", "export-chart", "emphasis-print")
            for width in (1280, 320)
            for extension in ("pdf", "txt")
        }
        and printing.hashes(directory) == expected
    ) → ({'emphasis-pr...280.txt', ...} == {'emphasis-pr...280.txt', ...}
期待した例外 ValueError → 隔離印刷のPDFまたは抽出内容が不足・余剰です。
期待した例外 ValueError → 隔離印刷のPDFまたは抽出内容が不足・余剰です。
期待した例外 ValueError → 隔離印刷の証跡が通常ファイルではありません。
期待した例外 ValueError → 隔離印刷の証跡が通常ファイルではありません。
期待した例外 ValueError → 隔離印刷のPDF形式が不正です。
期待した例外 ValueError → 隔離印刷のPDF形式が不正です。
期待した例外 ValueError → 隔離印刷の非表示範囲が抽出証跡に混入しました。
期待した例外 ValueError → 隔離印刷の非表示範囲が抽出証跡に混入しました。
期待した例外 ValueError → 隔離印刷の複数ページ・見出し・範囲の抽出証跡が不正です。
期待した例外 ValueError → 隔離印刷の複数ページ・見出し・範囲の抽出証跡が不正です。
期待した例外 ValueError → 隔離印刷の複数ページ・見出し・範囲の抽出証跡が不正です。
期待した例外 ValueError → 隔離印刷の複数ページ・見出し・範囲の抽出証跡が不正です。
期待した例外 ValueError → 隔離印刷のグラフと集計の抽出証跡が不正です。
期待した例外 ValueError → 隔離印刷のグラフと集計の抽出証跡が不正です。
期待した例外 ValueError → 隔離印刷のグラフと集計の抽出証跡が不正です。
L5465 printing.hashes(directory) == expected → {'emphasis-pr...e56c360', ...} == {'export-1280...b1703dc', ...}
期待した例外 ValueError → 検証実行IDが不正です。
L5480 result["username"] == name and result["id"] == "created-id" → ('fumitsugi-e2...ample.invalid' == 'fumitsugi-e2...ample.invalid'
L5481 result["password"].startswith("F1!") and result["password"].endswith("a") → (True and True)
期待した例外 ValueError → 検証利用者が一致しません。
L5493 index.handler(event | {"action": "remove", "id": "created-id"}, None) == {"removed": True} → {'removed': True} == {'removed': True}
期待した例外 ValueError → 未定義の検証操作です。
L5497 client.admin_delete_user.call_count == 1 → 1 == 1
```
