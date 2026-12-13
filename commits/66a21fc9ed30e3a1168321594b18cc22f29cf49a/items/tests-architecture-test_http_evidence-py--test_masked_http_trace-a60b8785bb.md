# 複数のHTTP応答を順序と検査式で照合し、拒否応答の本文や認証情報を掲載しない。

検査項目 `tests/architecture/test_http_evidence.py::test_masked_http_trace`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L175 "secret" not in body and "添付 6 bytes" in body and body.count("curl -i") == len(routes) → ('secret' not in '#### 通信記録 合...・対象を開示しない応答）'
L176 "実測 HTTP 200" in body and '"count": 4' in body → ('実測 HTTP 200' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。 操作 1\u3000P...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '"count": 4' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。 操作 1\u3000P...
L177 "実測 HTTP 409" in body and '"generation": 2' in body → ('実測 HTTP 409' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。 操作 1\u3000P...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '"generation": 2' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。 操作 1\u300
L178 "実測 HTTP 204" in body and '"空"' in body → ('実測 HTTP 204' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。 操作 1\u3000P...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '"空"' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。 操作 1\u3000P...cuments
L179 body.count("応答本文：非掲載") == 3 and "公開済み" not in body and "78421" not in body → (3 == 3 and '公開済み' not in '#### 通信記録 合...・対象を開示しない応答）'
L182 f"実測 HTTP {status}" in body and entry["output"] == "本文非掲載" → ('実測 HTTP 401' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。 操作 1\u3000P...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '\u672c\u6587...e\u63b2\u8f09' == '\u672c\u6587...e\u63b2\u8f09'
期待した例外 ValueError → 拒否応答の本文は掲載できません。
L182 f"実測 HTTP {status}" in body and entry["output"] == "本文非掲載" → ('実測 HTTP 403' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。 操作 1\u3000P...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '\u672c\u6587...e\u63b2\u8f09' == '\u672c\u6587...e\u63b2\u8f09'
期待した例外 ValueError → 拒否応答の本文は掲載できません。
L182 f"実測 HTTP {status}" in body and entry["output"] == "本文非掲載" → ('実測 HTTP 404' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。 操作 1\u3000P...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '\u672c\u6587...e\u63b2\u8f09' == '\u672c\u6587...e\u63b2\u8f09'
期待した例外 ValueError → 拒否応答の本文は掲載できません。
期待した例外 ValueError → 応答と操作の不一致です。
期待した例外 ValueError → 実行した検査式かHTTP実測がありません。
期待した例外 ValueError → 許可していない内容です。
期待した例外 ValueError → 実行した検査式かHTTP実測がありません。
L199 '"verdict": "OK"' in review_report and '"section": 1' in review_report → ('"verdict": "OK"' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。\n操作 1\u30...      "evidence": {\n        "revision": "非表示",\n        "section": 1\n      }\n    }\n  ],\n  "verdict": "OK"\n}\n```' and '"section": 1' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。\n操作 1\
L200 "secret-id" not in review_report and "secret-text" not in review_report → ('secret-id' not in '#### 通信記録\n..."OK"\n}\n```'
期待した例外 ValueError → 許可していない内容です。
L227 f'curl -i -X GET "$BASE_URL/api/usage{suffix}"' in body → 'curl -i -X GET "$BASE_URL/api/usage?end=2026-12-14&start=2026-12-01"' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。\n操作 1\u30...[]\n```\n操作 5\u3000GET /api/usage\u3000実測 HTTP 200\n```sh\ncurl -i -X GET "$BASE_URL/api/usage"\n```\n```json\n[]\n```'
L228 f'curl -i -X POST "$BASE_URL/api/audit-export{suffix}"' in body → 'curl -i -X POST "$BASE_URL/api/audit-export?end=2026-12-14&start=2026-12-01"' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。\n操作 1\u30...[]\n```\n操作 5\u3000GET /api/usage\u3000実測 HTTP 200\n```sh\ncurl -i -X GET "$BASE_URL/api/usage"\n```\n```json\n[]\n```'
L229 body.count(suffix) == 2 and body.count('curl -i -X GET "$BASE_URL/api/usage"') == 2 → (2 == 2 and 2 == 2)
L230 "secret" not in body and all("secret" not in row for row in requests) → ('secret' not in '#### 通信記録\n...son\n[]\n```'
期待した例外 ValueError → HTTP証跡には許可した操作の期間だけを掲載できます。
期待した例外 ValueError → HTTP証跡には許可した操作の期間だけを掲載できます。
期待した例外 ValueError → HTTP証跡には許可した操作の期間だけを掲載できます。
L273 text.count("目的：") == 3 and text.count("期待") == 6 → (3 == 3 and 6 == 6)
L274 "規程がない状態を照会する" in text and "curl -i -X GET" in text and "[]" in text → ('規程がない状態を照会する' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。\n操作 1\u30..._code == 409`）：期待 409 ／ 実測 409\n- 検査式 `assert predicate`（`isinstance(detail, str) and bool(detail)`）：期待 true ／ 実測 true' and 'curl -i -X GET' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付だけを掲載する。他の条件が必要な操作には合成値を補う。\n操作 1\u
L275 text.index("規程を承認する") < text.index("再承認が競合で拒否されることを確認する") → 426 < 919
L276 "synthetic-lead" not in text and "synthetic-body" not in text → ('synthetic-lead' not in '#### 通信記録\n...ue ／ 実測 true'
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別に実行した検査式と応答の数が一致しません。
期待した例外 ValueError → 操作別の検査を別ケースに掲載できません。
L339 responses == traces == [409, 200] → [409, 200] == [409, 200]
L341 result.index("実測 HTTP 409") < result.index("実測 HTTP 200") → 141 < 265
````
