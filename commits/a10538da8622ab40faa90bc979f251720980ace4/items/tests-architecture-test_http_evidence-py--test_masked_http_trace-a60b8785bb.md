# 複数のHTTP応答を順序と検査式で照合し、添付のサイズと空の一覧と本文なしを区別する。拒否応答の本文や認証情報を掲載しない。

検査項目 `tests/architecture/test_http_evidence.py::test_masked_http_trace`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L900 "secret" not in body and "添付 6 bytes" in body and body.count("curl -i") == len(routes) → ('secret' not in '#### 通信記録 合...・対象を開示しない応答）'
L901 "実測 HTTP 200" in body and '"count": 4' in body → ('実測 HTTP 200' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '"count": 4' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...
L902 "実測 HTTP 409" in body and '"generation": 2' in body → ('実測 HTTP 409' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '"generation": 2' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を
L903 "実測 HTTP 204" in body and '"空"' in body → ('実測 HTTP 204' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '"空"' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments
L904 body.count("応答本文：非掲載") == 3 and "公開済み" not in body and "78421" not in body → (3 == 3 and '公開済み' not in '#### 通信記録 合...・対象を開示しない応答）'
期待した例外 ValueError → 添付の要約と操作が一致しません。
期待した例外 ValueError → 添付の要約と操作が一致しません。
期待した例外 ValueError → 本文なしの応答に値があります。
L916 f"実測 HTTP {status}" in body and entry["output"] == "本文非掲載" → ('実測 HTTP 401' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '\u672c\u6587...e\u63b2\u8f09' == '\u672c\u6587...e\u63b2\u8f09'
期待した例外 ValueError → 拒否応答の本文は掲載できません。
L916 f"実測 HTTP {status}" in body and entry["output"] == "本文非掲載" → ('実測 HTTP 403' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '\u672c\u6587...e\u63b2\u8f09' == '\u672c\u6587...e\u63b2\u8f09'
期待した例外 ValueError → 拒否応答の本文は掲載できません。
L916 f"実測 HTTP {status}" in body and entry["output"] == "本文非掲載" → ('実測 HTTP 404' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '\u672c\u6587...e\u63b2\u8f09' == '\u672c\u6587...e\u63b2\u8f09'
期待した例外 ValueError → 拒否応答の本文は掲載できません。
期待した例外 ValueError → 応答と操作の不一致です。
期待した例外 ValueError → 実行した検査式かHTTP実測がありません。
期待した例外 ValueError → 許可していない内容です。
期待した例外 ValueError → 実行した検査式かHTTP実測がありません。
L933 '"verdict": "OK"' in review_report and '"section": 1' in review_report → ('"verdict": "OK"' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...      "evidence": {\n        "revision": "非表示",\n        "section": 1\n      }\n    }\n  ],\n  "verdict": "OK"\n}\n```' and '"section": 1' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合
L934 "secret-id" not in review_report and "secret-text" not in review_report → ('secret-id' not in '#### 通信記録\n..."OK"\n}\n```'
期待した例外 ValueError → 許可していない内容です。
L1317 f'curl -i -X GET "$BASE_URL/api/usage{suffix}"' in body → 'curl -i -X GET "$BASE_URL/api/usage?end=2026-12-14&start=2026-12-01"' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...[]\n```\n操作 5\u3000GET /api/usage\u3000実測 HTTP 200\n```sh\ncurl -i -X GET "$BASE_URL/api/usage"\n```\n```json\n[]\n```'
L1318 f'curl -i -X POST "$BASE_URL/api/audit-export{suffix}"' in body → 'curl -i -X POST "$BASE_URL/api/audit-export?end=2026-12-14&start=2026-12-01"' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...[]\n```\n操作 5\u3000GET /api/usage\u3000実測 HTTP 200\n```sh\ncurl -i -X GET "$BASE_URL/api/usage"\n```\n```json\n[]\n```'
L1319 body.count(suffix) == 2 and body.count('curl -i -X GET "$BASE_URL/api/usage"') == 2 → (2 == 2 and 2 == 2)
L1320 "secret" not in body and all("secret" not in row for row in requests) → ('secret' not in '#### 通信記録\n...son\n[]\n```'
期待した例外 ValueError → HTTP証跡には許可した操作の期間だけを掲載できます。
期待した例外 ValueError → HTTP証跡には許可した操作の期間だけを掲載できます。
期待した例外 ValueError → HTTP証跡には許可した操作の期間だけを掲載できます。
L1220 summary in str(lines) and "synthetic-owner" not in str(lines) → ('取下げ（世代 2）' in '[\'#### 通信記録\', \'合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\', \'クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が...ponse.status_code == 200`）：期待 200 ／ 実測 200\', \'- 検査式 `assert seen == ("閲覧承認依頼", key, "運用手順", 1)`：期待 true ／ 実測 true\']' and 'synthetic-owner' not in "['#### 通信記録... ／ 実測 true']"
期待した例外 ValueError → 操作 12 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 閲覧申請の取下げ対象の世代が異なります。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
L1220 summary in str(lines) and "synthetic-owner" not in str(lines) → ('更新番号：期待 3 ／ 実測 3' in '[\'#### 通信記録\', \'合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\', \'クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が...）：期待 200 ／ 実測 200\', \'- 検査式 `assert response.json() == {"items": [], "unread": 0, "pending": 0}`：期待 true ／ 実測 true\']' and 'synthetic-owner' not in "['#### 通信記録... ／ 実測 true']"
期待した例外 ValueError → 公開取下げ後の版または更新番号が一致しません。
期待した例外 ValueError → 公開取下げ後の版または更新番号が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
L1238 len(case_operations(node)) == size → 18 == 18
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
L1238 len(case_operations(node)) == size → 19 == 19
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
L1238 len(case_operations(node)) == size → 29 == 29
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
L1238 len(case_operations(node)) == size → 18 == 18
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作 22 の状態と世代が検査式の期待値と一致しません。
L1250 len(case_operations(target)) == count → 32 == 32
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 監査出力の期間と検査した操作が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 監査出力の期間と検査した操作が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 監査出力の期間と検査した操作が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
L1250 len(case_operations(target)) == count → 21 == 21
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 監査出力の期間と検査した操作が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 監査出力の期間と検査した操作が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 監査出力の期間と検査した操作が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 監査出力の期間と検査した操作が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 照会結果の要約が期待値と一致しません。
期待した例外 ValueError → 照会結果の要約が期待値と一致しません。
期待した例外 ValueError → 照会結果の要約が期待値と一致しません。
期待した例外 ValueError → 監査出力の期間と検査した操作が一致しません。
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
L1296 {node, snapshot_node} <= response_matrix(spec, junit)[0][3]["200"] → {'tests/test_governance.py::test_audit_scope_snapshot', 'tests/test_governance.py::test_usage_and_audit_export'} <= {'tests/test_demo.py::test_only', 'tests/test_governance.py::test_audit_scope_snapshot', 'tests/test_governance.py::test_usage_and_audit_export'}
期待した例外 ValueError → POST の文書初期状態が違います。
期待した例外 ValueError → POST の文書初期状態が違います。
期待した例外 ValueError → POST の引用結果が違います。
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
L1160 "synthetic-name" not in str(render(sample, sample["observation"])) → 'synthetic-name' not in "['#### 通信記録... ／ 実測 true']"
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
L1177 node in response_matrix(spec, junit)[0][3]["201"] → 'tests/test_governance.py::test_directory_invitation' in {'tests/test_demo.py::test_only', 'tests/test_governance.py::test_directory_invitation', 'tests/test_http_contracts.py::test_directory_dependency_boundary'}
L1183 "secret" not in result and json.loads(result)["post_fact"] == (False if field == "sent" else 1) → ('secret' not in '{"input": "...tins", 200]}'
期待した例外 ValueError → 許可していない POST の実測値です。
L1183 "secret" not in result and json.loads(result)["post_fact"] == (False if field == "sent" else 1) → ('secret' not in '{"input": "...view", 200]}'
期待した例外 ValueError → 許可していない POST の実測値です。
L1384 text.count("目的：") == len(keys) and len(lines) == 2 * len(keys) → (12 == 12 and 24 == (2 * 12))
L1385 all("期待" in line and "実測" in line for line in lines) → True
L1386 "規程がない状態を照会する" in text and "curl -i -X GET" in text and "[]" in text → ('規程がない状態を照会する' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...e.status_code == 409`）：期待 409 ／ 実測 409\n- 検査式 `assert response.json() == {"detail": "承認状態が変わりました。"}`：期待 true ／ 実測 true' and 'curl -i -X GET' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成
L1387 text.index("規程を承認する") < text.index("再承認が競合で拒否されることを確認する") → 3169 < 3516
L1388 "synthetic-body" not in text → 'synthetic-body' not in '#### 通信記録\n...ue ／ 実測 true'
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
L1336 list(transfer_order(operations, traces)) == list(operations) → ['role-grant-...le-self', ...] == ['role-grant-...le-self', ...]
L1338 list(transfer_order(operations, reverse)) == [*list(operations)[:-2], "role-conflict", "role-moved"] → ['role-grant-...le-self', ...] == ['role-grant-...le-self', ...]
L1339 list(operations)[-2:] == ["role-moved", "role-conflict"] → ['role-moved'...ole-conflict'] == ['role-moved'...ole-conflict']
期待した例外 ValueError → 組織変更の操作数が一致しません。
期待した例外 ValueError → 並行移管の確定と競合が一件ずつ必要です。
期待した例外 ValueError → 並行移管の確定と競合が一件ずつ必要です。
期待した例外 ValueError → 並行移管の記録がありません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
L550 f"状態と世代：期待 {state} ／ 実測 {state}" in proof → '状態と世代：期待 承認待ち（世代 1） ／ 実測 承認待ち（世代 1）' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...dy.get("generation")) == ("承認待ち", revoked["generation"] + 1)`：期待 true ／ 実測 true\n- 状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）'
L550 f"状態と世代：期待 {state} ／ 実測 {state}" in proof → '状態と世代：期待 承認済み（世代 2） ／ 実測 承認済み（世代 2）' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...dy.get("generation")) == ("承認待ち", revoked["generation"] + 1)`：期待 true ／ 実測 true\n- 状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）'
L550 f"状態と世代：期待 {state} ／ 実測 {state}" in proof → '状態と世代：期待 取消済み（世代 3） ／ 実測 取消済み（世代 3）' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...dy.get("generation")) == ("承認待ち", revoked["generation"] + 1)`：期待 true ／ 実測 true\n- 状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）'
L550 f"状態と世代：期待 {state} ／ 実測 {state}" in proof → '状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...dy.get("generation")) == ("承認待ち", revoked["generation"] + 1)`：期待 true ／ 実測 true\n- 状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）'
L551 proof.count("応答本文：非掲載") == 3 → 3 == 3
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
L601 node in targets and len(case_operations(node)) == size → ('tests/test_governance.py::test_publication_control' in {'tests/test_governance.py::test_access_withdrawal', 'tests/test_governance.py::test_personal_draft_attachments', 'tes...ation.py::test_answer_candidate_boundary', 'tests/test_model_authorization.py::test_attachment_revocation_window', ...} and 32 == 32)
期待した例外 ValueError → 操作 32 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
L601 node in targets and len(case_operations(node)) == size → ('tests/test_governance.py::test_personal_draft_attachments' in {'tests/test_governance.py::test_access_withdrawal', 'tests/test_governance.py::test_personal_draft_attachments', 'tes...ation.py::test_answer_candidate_boundary', 'tests/test_model_authorization.py::test_attachment_revocation_window', ...} and 20 == 20)
期待した例外 ValueError → 照会結果の要約が期待値と一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
L611 WITHDRAW_CASE in targets → 'tests/test_governance.py::test_access_withdrawal' in {'tests/test_governance.py::test_access_withdrawal', 'tests/test_governance.py::test_personal_draft_attachments', 'tes...ation.py::test_answer_candidate_boundary', 'tests/test_model_authorization.py::test_attachment_revocation_window', ...}
L612 (
        response_matrix(spec, junit)[0][3]["201"]
        == {ACCESS_CASE, METADATA_CASE, SHELF_CASE, audit_case, SCOPE_BOUNDARY_CONTRACT} | targets
    ) → {'tests/test_...control', ...} == {'tests/test_...control', ...}
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
期待した例外 ValueError → 操作 5 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 5 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 5 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 5 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 6 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 6 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 14 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 14 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 19 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 19 の状態と世代が検査式の期待値と一致しません。
L1451 responses == traces == [409, 200] → [409, 200] == [409, 200]
L1453 result.index("実測 HTTP 409") < result.index("実測 HTTP 200") → 154 < 278
L1042 keys == [
        "setup-audience",
        "setup-editors",
        "setup-document",
        "setup-draft",
        "setup-publish",
        "setup-request",
        "setup-grant",
        "before-download",
        "window-revoke",
        "after-download",
    ] → ['setup-audie...request', ...] == ['setup-audie...request', ...]
L1054 len(render(data, data["observation"])) > 0 → 67 > 0
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
期待した例外 ValueError → 準備操作の結果が一致しません。
L1079 len(WINDOW_CASES) == 19 and sum(map(len, WINDOW_CASES.values())) == 39 → (19 == 19 and 39 == 39)
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 閲覧操作と公開用の応答要約が一致しません。
期待した例外 ValueError → 閲覧操作と公開用の応答要約が一致しません。
期待した例外 ValueError → 閲覧操作と公開用の応答要約が一致しません。
期待した例外 ValueError → 閲覧操作と公開用の応答要約が一致しません。
期待した例外 ValueError → 閲覧操作と公開用の応答要約が一致しません。
期待した例外 ValueError → 閲覧操作と公開用の応答要約が一致しません。
期待した例外 ValueError → 引用の状態が一致しません。
期待した例外 ValueError → 閲覧操作と公開用の応答要約が一致しません。
期待した例外 ValueError → 再送が確定した判断と一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 再送が確定した判断と一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 再送が確定した判断と一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 再送が確定した判断と一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 再送が確定した判断と一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 再送が確定した判断と一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
L1021 len(data["http_trace"]) == size → 10 == 10
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
L1021 len(data["http_trace"]) == size → 3 == 3
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
L1021 len(data["http_trace"]) == size → 20 == 20
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 契約の応答要約が操作と一致しません。
期待した例外 ValueError → 契約の応答要約が操作と一致しません。
期待した例外 ValueError → 契約の応答要約が操作と一致しません。
期待した例外 ValueError → 契約の応答要約が操作と一致しません。
L966 f"期待 {expected} ／ 実測 {expected}" in proof → '期待 添付 3 bytes ／ 実測 添付 3 bytes' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...）：期待 200 ／ 実測 200\n- 検査式 `assert seen == expected_attachment`：期待 true ／ 実測 true\n- 添付サイズ：期待 添付 3 bytes ／ 実測 添付 3 bytes'
期待した例外 ValueError → 操作 10 の添付サイズが検査式の期待値と一致しません。
期待した例外 ValueError → 操作 10 の添付サイズが検査式の期待値と一致しません。
L966 f"期待 {expected} ／ 実測 {expected}" in proof → '期待 添付 35 bytes ／ 実測 添付 35 bytes' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...dy.get("generation")) == ("承認待ち", revoked["generation"] + 1)`：期待 true ／ 実測 true\n- 状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）'
期待した例外 ValueError → 操作 9 の添付サイズが検査式の期待値と一致しません。
期待した例外 ValueError → 操作 9 の添付サイズが検査式の期待値と一致しません。
L966 f"期待 {expected} ／ 実測 {expected}" in proof → '期待 0 件 ／ 実測 0 件' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...dy.get("generation")) == ("承認待ち", revoked["generation"] + 1)`：期待 true ／ 実測 true\n- 状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）'
期待した例外 ValueError → 操作 18 の実測が空の一覧ではありません。
期待した例外 ValueError → 操作 18 の実測が空の一覧ではありません。
L966 f"期待 {expected} ／ 実測 {expected}" in proof → '期待 0 件 ／ 実測 0 件' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...e.status_code == 409`）：期待 409 ／ 実測 409\n- 検査式 `assert response.json() == {"detail": "承認状態が変わりました。"}`：期待 true ／ 実測 true'
期待した例外 ValueError → 操作 1 の実測が空の一覧ではありません。
期待した例外 ValueError → 操作 1 の実測が空の一覧ではありません。
````
