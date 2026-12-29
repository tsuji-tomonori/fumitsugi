# 仕様の成功応答・未認証・入力エラーを照合し、本人の閲覧履歴は識別子を載せず件数と検査式を確認できる。

検査項目 `tests/architecture/test_http_evidence.py::test_contract_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
L74 "(apis/demo.md)" in report → '(apis/demo.md)' in '# HTTP契約の検証結果\n\n必須の応答はOpenAPIの成功応答、全操作の401、更新競合のある操作の409、リクエスト本文を受け付ける操作の422。\n表には受入テストで実際に観測したその他の応答も掲載する。\n成功応答は各経...rectory_dependency_boundary](items/tests-test_http_contracts-py--test_directory_dependency_boundary-a7925cfaa1.md) |\n'
L75 "[invite](items/" in report and "[repeat-invite](items/" in report → ('[invite](items/' in '# HTTP契約の検証結果\n\n必須の応答はOpenAPIの成功応答、全操作の401、更新競合のある操作の409、リクエスト本文を受け付ける操作の422。\n表には受入テストで実際に観測したその他の応答も掲載する。\n成功応答は各経...rectory_dependency_boundary](items/tests-test_http_contracts-py--test_directory_dependency_boundary-a7925cfaa1.md) |\n' and '[repeat-invite](items/' in '# HTTP契約の検証結果\n\n必須の応答はOpenAPIの成功応答、全操作の401、更新競合のある操作の409、リクエスト本文を受け付ける操作の422。\n表には受入テストで実際に観測したその他の応答も掲
L76 all(f"[{name}](items/" in report for name in names.values()) → True
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 照会結果の要約が期待値と一致しません。
期待した例外 ValueError → 照会結果の要約が期待値と一致しません。
L108 "本人の履歴：期待 1 件 ／ 実測 1 件" in proof and "synthetic-activity" not in proof → ('本人の履歴：期待 1 件 ／ 実測 1 件' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...`response.status_code == 200`）：期待 200 ／ 実測 200\n- 検査式 `assert response.json() == [submitted.json()]`：期待 true ／ 実測 true' and 'synthetic-activity' not in '#### 通信記録\n...ue ／ 実測 true'
L109 'curl -i -X GET "$BASE_URL/api/activity"' in proof and 'body[0]["kind"] == "閲覧"' in proof → ('curl -i -X GET "$BASE_URL/api/activity"' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...`response.status_code == 200`）：期待 200 ／ 実測 200\n- 検査式 `assert response.json() == [submitted.json()]`：期待 true ／ 実測 true' and 'body[0]["kind"] == "閲覧"' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 本人の操作履歴の件数またはマスク済みの参照情報が一致しません。
期待した例外 ValueError → 本人の操作履歴の件数またはマスク済みの参照情報が一致しません。
期待した例外 ValueError → 本人の操作履歴の件数またはマスク済みの参照情報が一致しません。
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
L132 activity in response_matrix(spec, junit)[0][3]["200"] → 'tests/test_governance.py::test_activity_inquiry_access' in {'tests/test_demo.py::test_observed_only', 'tests/test_governance.py::test_activity_inquiry_access'}
L138 "件数：期待 5 ／ 実測 5" in "\n".join(render(normal, normal["observation"])) → '件数：期待 5 ／ 実測 5' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...：期待 200 ／ 実測 200\n- 検査式 `assert seen == (d["id"], rev["published"], 1, data["sections"][0]["text"])`：期待 true ／ 実測 true'
期待した例外 ValueError → 照会結果の要約が期待値と一致しません。
期待した例外 ValueError → 照会結果の要約が期待値と一致しません。
期待した例外 ValueError → 照会結果の要約が期待値と一致しません。
L197 len(case_operations(node)) == count → 23 == 23
L197 len(case_operations(node)) == count → 2 == 2
L197 len(case_operations(node)) == count → 17 == 17
L197 len(case_operations(node)) == count → 35 == 35
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作 11 の添付サイズが検査式の期待値と一致しません。
L211 proof.count("添付サイズ：期待 添付 11 bytes ／ 実測 添付 11 bytes") == 2 → 2 == 2
L212 "response.content == old_file" in proof and "response.content == new_file" in proof → ('response.content == old_file' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...`（`response.status_code == 404`）：期待 404 ／ 実測 404\n- 検査式 `assert response.json() == MISSING_DOCUMENT`：期待 true ／ 実測 true' and 'response.content == new_file' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査した
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
期待した例外 ValueError → お気に入りの照会条件が記録されていません。
L175 "件数：期待 1 ／ 実測 1" in proof and "一覧：期待 0 件 ／ 実測 0 件" in proof → ('件数：期待 1 ／ 実測 1' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...]`（`response.status_code == 404`）：期待 404 ／ 実測 404\n- 検査式 `assert set(response.json()) == {"detail"}`：期待 true ／ 実測 true' and '一覧：期待 0 件 ／ 実測 0 件' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な
L176 "synthetic-ref" not in proof and "応答本文：非掲載" in proof → ('synthetic-ref' not in '#### 通信記録\n...ue ／ 実測 true'
期待した例外 ValueError → 照会結果の要約が期待値と一致しません。
期待した例外 ValueError → 操作 14 の実測が空の一覧ではありません。
期待した例外 ValueError → 操作 21 の状態と世代が検査式の期待値と一致しません。
```
