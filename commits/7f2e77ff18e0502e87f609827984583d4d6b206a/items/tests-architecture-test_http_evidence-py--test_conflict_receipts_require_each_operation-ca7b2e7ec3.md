# 同じ409を観測しただけでは合格にせず、同じ見た目の別経路と実行していない検査式を拒む。

検査項目 `tests/architecture/test_http_evidence.py::test_conflict_receipts_require_each_operation`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
L712 {status for status in response_matrix(spec, junit)[0][3]} == {"200", "401", "409"} → {'200', '401', '409'} == {'200', '401', '409'}
L714 "古い世代の組織変更を拒む" in shown → '古い世代の組織変更を拒む' in '#### 通信記録\n合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。\nクエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を...e.status_code == 409`）：期待 409 ／ 実測 409\n- 検査式 `assert response.json() == {"detail": "承認状態が変わりました。"}`：期待 true ／ 実測 true'
L715 "synthetic-private" not in shown → 'synthetic-private' not in '#### 通信記録\n...ue ／ 実測 true'
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
期待した例外 ValueError → 操作別の検査式と実測応答が一致しません。
```
