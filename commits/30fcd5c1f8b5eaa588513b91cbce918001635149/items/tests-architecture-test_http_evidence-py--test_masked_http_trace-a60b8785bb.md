# 複数のHTTP応答を順序と検査式で照合し、添付のサイズと空の一覧と本文なしを区別する。拒否応答の本文や認証情報を掲載しない。

検査項目 `tests/architecture/test_http_evidence.py::test_masked_http_trace`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L460 "secret" not in body and "添付 6 bytes" in body and body.count("curl -i") == len(routes) → ('secret' not in '#### 通信記録 合...・対象を開示しない応答）'
L461 "実測 HTTP 200" in body and '"count": 4' in body → ('実測 HTTP 200' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '"count": 4' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...
L462 "実測 HTTP 409" in body and '"generation": 2' in body → ('実測 HTTP 409' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '"generation": 2' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を
L463 "実測 HTTP 204" in body and '"空"' in body → ('実測 HTTP 204' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '"空"' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments
L464 body.count("応答本文：非掲載") == 3 and "公開済み" not in body and "78421" not in body → (3 == 3 and '公開済み' not in '#### 通信記録 合...・対象を開示しない応答）'
期待した例外 ValueError → 添付の要約と操作が一致しません。
期待した例外 ValueError → 添付の要約と操作が一致しません。
期待した例外 ValueError → 本文なしの応答に値があります。
L476 f"実測 HTTP {status}" in body and entry["output"] == "本文非掲載" → ('実測 HTTP 401' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '\u672c\u6587...e\u63b2\u8f09' == '\u672c\u6587...e\u63b2\u8f09'
期待した例外 ValueError → 拒否応答の本文は掲載できません。
L476 f"実測 HTTP {status}" in body and entry["output"] == "本文非掲載" → ('実測 HTTP 403' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '\u672c\u6587...e\u63b2\u8f09' == '\u672c\u6587...e\u63b2\u8f09'
期待した例外 ValueError → 拒否応答の本文は掲載できません。
L476 f"実測 HTTP {status}" in body and entry["output"] == "本文非掲載" → ('実測 HTTP 404' in '#### 通信記録 合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。 クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う...cuments/{key}\u3000実測 HTTP 404 ```sh\ncurl -i -X GET "$BASE_URL/api/documents/{key}"\n``` 応答本文：非掲載（未認証・権限外・対象を開示しない応答）' and '\u672c\u6587...e\u63b2\u8f09' == '\u672c\u6587...e\u63b2\u8f09'
期待した例外 ValueError → 拒否応答の本文は掲載できません。
期待した例外 ValueError → 応答と操作の不一致です。
期待した例外 ValueError → 実行した検査式かHTTP実測がありません。
期待した例外 ValueError → 許可していない内容です。
期待した例外 ValueError → 実行した検査式かHTTP実測がありません。
L493 '"verdict": "OK"' in review_report and '"section": 1' in review_report → ('"verdict": "OK"' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...      "evidence": {\n        "revision": "非表示",\n        "section": 1\n      }\n    }\n  ],\n  "verdict": "OK"\n}\n```' and '"section": 1' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合
L494 "secret-id" not in review_report and "secret-text" not in review_report → ('secret-id' not in '#### 通信記録\n..."OK"\n}\n```'
期待した例外 ValueError → 許可していない内容です。
L681 f'curl -i -X GET "$BASE_URL/api/usage{suffix}"' in body → 'curl -i -X GET "$BASE_URL/api/usage?end=2026-12-14&start=2026-12-01"' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...[]\n```\n操作 5\u3000GET /api/usage\u3000実測 HTTP 200\n```sh\ncurl -i -X GET "$BASE_URL/api/usage"\n```\n```json\n[]\n```'
L682 f'curl -i -X POST "$BASE_URL/api/audit-export{suffix}"' in body → 'curl -i -X POST "$BASE_URL/api/audit-export?end=2026-12-14&start=2026-12-01"' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...[]\n```\n操作 5\u3000GET /api/usage\u3000実測 HTTP 200\n```sh\ncurl -i -X GET "$BASE_URL/api/usage"\n```\n```json\n[]\n```'
L683 body.count(suffix) == 2 and body.count('curl -i -X GET "$BASE_URL/api/usage"') == 2 → (2 == 2 and 2 == 2)
L684 "secret" not in body and all("secret" not in row for row in requests) → ('secret' not in '#### 通信記録\n...son\n[]\n```'
期待した例外 ValueError → HTTP証跡には許可した操作の期間だけを掲載できます。
期待した例外 ValueError → HTTP証跡には許可した操作の期間だけを掲載できます。
期待した例外 ValueError → HTTP証跡には許可した操作の期間だけを掲載できます。
L634 summary in str(lines) and "synthetic-owner" not in str(lines) → ('取下げ（世代 2）' in '[\'#### 通信記録\', \'合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\', \'クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が...`assert seen == (key, applicant, "取下げ", generation + 1)`：期待 true ／ 実測 true\', \'- 状態と世代：期待 取下げ（世代 2） ／ 実測 取下げ（世代 2）\']' and 'synthetic-owner' not in "['#### 通信記録... 取下げ（世代 2）']"
期待した例外 ValueError → 操作 5 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 閲覧申請の取下げ対象の世代が異なります。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
L634 summary in str(lines) and "synthetic-owner" not in str(lines) → ('更新番号：期待 3 ／ 実測 3' in '[\'#### 通信記録\', \'合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\', \'クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が...査式 `assert seen == (None, None, version["expected"] + 1)`：期待 true ／ 実測 true\', \'- 下書きと公開版：ともになし ／ 更新番号：期待 3 ／ 実測 3\']' and 'synthetic-owner' not in "['#### 通信記録...待 3 ／ 実測 3']"
期待した例外 ValueError → 公開取下げ後の版または更新番号が一致しません。
期待した例外 ValueError → 公開取下げ後の版または更新番号が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 監査出力の期間と検査した操作が一致しません。
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
L660 node in response_matrix(spec, junit)[0][3]["200"] → 'tests/test_governance.py::test_usage_and_audit_export' in {'tests/test_demo.py::test_only', 'tests/test_governance.py::test_usage_and_audit_export'}
期待した例外 ValueError → POST の文書初期状態が違います。
期待した例外 ValueError → POST の文書初期状態が違います。
期待した例外 ValueError → POST の引用結果が違います。
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
L579 "synthetic-name" not in str(render(sample, sample["observation"])) → 'synthetic-name' not in "['#### 通信記録... ／ 実測 true']"
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
L592 node in response_matrix(spec, junit)[0][3]["201"] → 'tests/test_governance.py::test_directory_invitation' in {'tests/test_demo.py::test_only', 'tests/test_governance.py::test_directory_invitation'}
L598 "secret" not in result and json.loads(result)["post_fact"] == (False if field == "sent" else 1) → ('secret' not in '{"input": "...tins", 200]}'
期待した例外 ValueError → 許可していない POST の実測値です。
L598 "secret" not in result and json.loads(result)["post_fact"] == (False if field == "sent" else 1) → ('secret' not in '{"input": "...view", 200]}'
期待した例外 ValueError → 許可していない POST の実測値です。
L723 text.count("目的：") == len(keys) and len(lines) == 2 * len(keys) → (12 == 12 and 24 == (2 * 12))
L724 all("期待" in line and "実測" in line for line in lines) → True
L725 "規程がない状態を照会する" in text and "curl -i -X GET" in text and "[]" in text → ('規程がない状態を照会する' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...e.status_code == 409`）：期待 409 ／ 実測 409\n- 検査式 `assert response.json() == {"detail": "承認状態が変わりました。"}`：期待 true ／ 実測 true' and 'curl -i -X GET' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成
L726 text.index("規程を承認する") < text.index("再承認が競合で拒否されることを確認する") → 3169 < 3516
L727 "synthetic-body" not in text → 'synthetic-body' not in '#### 通信記録\n...ue ／ 実測 true'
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
L242 f"状態と世代：期待 {state} ／ 実測 {state}" in proof → '状態と世代：期待 承認待ち（世代 1） ／ 実測 承認待ち（世代 1）' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...dy.get("generation")) == ("承認待ち", revoked["generation"] + 1)`：期待 true ／ 実測 true\n- 状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）'
L242 f"状態と世代：期待 {state} ／ 実測 {state}" in proof → '状態と世代：期待 承認済み（世代 2） ／ 実測 承認済み（世代 2）' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...dy.get("generation")) == ("承認待ち", revoked["generation"] + 1)`：期待 true ／ 実測 true\n- 状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）'
L242 f"状態と世代：期待 {state} ／ 実測 {state}" in proof → '状態と世代：期待 取消済み（世代 3） ／ 実測 取消済み（世代 3）' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...dy.get("generation")) == ("承認待ち", revoked["generation"] + 1)`：期待 true ／ 実測 true\n- 状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）'
L242 f"状態と世代：期待 {state} ／ 実測 {state}" in proof → '状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...dy.get("generation")) == ("承認待ち", revoked["generation"] + 1)`：期待 true ／ 実測 true\n- 状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）'
L243 proof.count("応答本文：非掲載") == 3 → 3 == 3
L251 response_matrix(spec, junit)[0][3]["201"] == {ACCESS_CASE} → {'tests/test_...ument_access'} == {'tests/test_...ument_access'}
期待した例外 ValueError → 操作 1 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 1 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 1 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 1 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 2 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 2 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 6 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 6 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 10 の状態と世代が検査式の期待値と一致しません。
期待した例外 ValueError → 操作 10 の状態と世代が検査式の期待値と一致しません。
L790 responses == traces == [409, 200] → [409, 200] == [409, 200]
L792 result.index("実測 HTTP 409") < result.index("実測 HTTP 200") → 154 < 278
L539 keys == ["setup-audience", "setup-editors", "setup-document", "setup-draft"] → ['setup-audie...'setup-draft'] == ['setup-audie...'setup-draft']
L540 len(render(data, data["observation"])) > 0 → 27 > 0
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
L524 f"期待 {expected} ／ 実測 {expected}" in proof → '期待 添付 3 bytes ／ 実測 添付 3 bytes' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...）：期待 200 ／ 実測 200\n- 検査式 `assert seen == expected_attachment`：期待 true ／ 実測 true\n- 添付サイズ：期待 添付 3 bytes ／ 実測 添付 3 bytes'
期待した例外 ValueError → 操作 2 の添付サイズが検査式の期待値と一致しません。
期待した例外 ValueError → 操作 2 の添付サイズが検査式の期待値と一致しません。
L524 f"期待 {expected} ／ 実測 {expected}" in proof → '期待 添付 35 bytes ／ 実測 添付 35 bytes' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...dy.get("generation")) == ("承認待ち", revoked["generation"] + 1)`：期待 true ／ 実測 true\n- 状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）'
期待した例外 ValueError → 操作 4 の添付サイズが検査式の期待値と一致しません。
期待した例外 ValueError → 操作 4 の添付サイズが検査式の期待値と一致しません。
L524 f"期待 {expected} ／ 実測 {expected}" in proof → '期待 0 件 ／ 実測 0 件' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...dy.get("generation")) == ("承認待ち", revoked["generation"] + 1)`：期待 true ／ 実測 true\n- 状態と世代：期待 承認待ち（世代 4） ／ 実測 承認待ち（世代 4）'
期待した例外 ValueError → 操作 9 の実測が空の一覧ではありません。
期待した例外 ValueError → 操作 9 の実測が空の一覧ではありません。
L524 f"期待 {expected} ／ 実測 {expected}" in proof → '期待 0 件 ／ 実測 0 件' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...e.status_code == 409`）：期待 409 ／ 実測 409\n- 検査式 `assert response.json() == {"detail": "承認状態が変わりました。"}`：期待 true ／ 実測 true'
期待した例外 ValueError → 操作 1 の実測が空の一覧ではありません。
期待した例外 ValueError → 操作 1 の実測が空の一覧ではありません。
````
