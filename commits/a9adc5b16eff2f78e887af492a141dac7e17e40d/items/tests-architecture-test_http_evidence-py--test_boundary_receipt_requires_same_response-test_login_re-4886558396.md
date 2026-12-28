# 境界検査の拒否内容は掲載せず、実行した式と経路が違う応答を拒否する。

検査項目 `tests/architecture/test_http_evidence.py::test_boundary_receipt_requires_same_response[test_login_required-401]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L269 f"実測 HTTP {status}" in evidence and f"assert response.status_code == {status}" in evidence → ('実測 HTTP 401' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を..._code == 401`：期待 401 ／ 実測 401\n- 検査式 `assert seen == ("application/json", {"detail": "ログインが必要です。"})`：期待 true ／ 実測 true' and 'assert response.status_code == 401' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを
L270 evidence.count("期待") == 2 and "synthetic-sensitive" not in evidence → (2 == 2 and 'synthetic-sensitive' not in '#### 通信記録\n...ue ／ 実測 true'
L271 ("応答本文：非掲載" in evidence) == (status == 401) → ('応答本文：非掲載' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を..._code == 401`：期待 401 ／ 実測 401\n- 検査式 `assert seen == ("application/json", {"detail": "ログインが必要です。"})`：期待 true ／ 実測 true') == (401 == 401)
L272 ("掲載用にマスク済み" in evidence) == (status == 422) → ('掲載用にマスク済み' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を..._code == 401`：期待 401 ／ 実測 401\n- 検査式 `assert seen == ("application/json", {"detail": "ログインが必要です。"})`：期待 true ／ 実測 true') == (401 == 422)
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の境界検査には実測応答が一つ必要です。
期待した例外 ValueError → 操作別の検査を別ケースに掲載できません。
```
