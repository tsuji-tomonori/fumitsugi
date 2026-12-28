# 検証者は実SQLiteの読取列と保存内容、返却の過剰や欠落、別経路の代用、禁止された同値更新を検出できる。

検査項目 `tests/architecture/test_operation_contract.py::test_operation_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L68 not checker.statements → not []
L70 db.get("governance", "administrators") is None → None is None
L75 checker.receipts == {"me": digest(checker.cases["me"])} → {'me': '0d969...dae5633257b5'} == {'me': '0d969...dae5633257b5'}
期待した例外 ValueError → 実行原本の重複・欠落・未登録です。me
期待した例外 ValueError → 未観測の工程または帰属しないSQLがあります。
L81 checker.result().keys() == {"me"} → dict_keys(['me']) == {'me'}
期待した例外 ValueError → 操作別CRUD・返却の不一致です。me fields
期待した例外 ValueError → 操作別CRUD・返却の不一致です。me fields
期待した例外 ValueError → 操作別CRUD・返却の不一致です。me write
期待した例外 ValueError → 操作別CRUD・返却の不一致です。me write
L94 db.get("profile", "owner") == row → {'id': 'owner..._name': '利用者'} == {'id': 'owner..._name': '利用者'}
L97 [tuple(r[:2]) for r in cursor.fetchall()] == [("owner", 2)] → [('owner', 2)] == [('owner', 2)]
L99 result["selected"] == {"profile/利用者": 2} → {'profile/利用者': 2} == {'profile/利用者': 2}
期待した例外 ValueError → 読取列が一致しません。profile
期待した例外 ValueError → 読取行の欠落・過剰・重複です。profile
期待した例外 ValueError → 読取行の欠落・過剰・重複です。profile
期待した例外 ValueError → 準備または業務操作で生じていない読取対象です。profile
期待した例外 ValueError → 許可した更新行と実測の差分またはSQL対象が一致しません。
L111 contract.compare_read("archive-old", access, access.rows, access.columns, origins) == ["公開照合"] → ['公開照合'] == ['公開照合']
L112 contract.compare_read("audit", access, access.rows, access.columns, {"e": "工程"}) == ["工程"] → ['工程'] == ['工程']
期待した例外 ValueError → 監査読取の範囲が一致しません。
期待した例外 ValueError → 対象版の公開まで監査を照合していません。
期待した例外 ValueError → 対象版の公開まで監査を照合していません。
期待した例外 ValueError → 対象版の公開まで監査を照合していません。
期待した例外 ValueError → 読取、更新、返却の対象工程が一致しません。
```
