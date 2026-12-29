# 判定表と独立した業務例

対象版 `a10538da8622ab40faa90bc979f251720980ace4`　実行 52420894595　試行 1

入力 930 件。未分類・未決・矛盾・到達不能・実測との差分はいずれも0件。

各軸の直積を順に列挙し、同順位の複数判定を拒否する。世代・版・確認時点の差は −1、0、+1。状態が成立しない入力も拒否を検査する。

合成SQLiteの確定行と送信待ち、ローカル保存物を観測する。外部キューへの配信や実環境の記録は対象外。

[全入力・優先規則・期待値・実測](decision-space.json) ・ [主張と検証義務](obligations.md)

## publish　申請者と別人の責任者が現在の申請版を承認する

一段の最終承認を扱う。並列の合流・差戻しは別の遷移検査。

関連条件 PUB-001、PUB-002、PUB-007　[実行 90 件](items/tests-test_business_decisions-py--test_business_decisions-publish--0a2d9e9b78.md)

- 異なる世代（409）　`{"role": "owner", "sequence": -1, "revision": -1, "route": "current"}`
- 異なる申請版（409）　`{"role": "owner", "sequence": 0, "revision": -1, "route": "current"}`
- 本人または非担当（403）　`{"role": "owner", "sequence": 0, "revision": 0, "route": "current"}`
- 経路変更（409）　`{"role": "owner", "sequence": 0, "revision": 0, "route": "changed"}`
- 最終承認（200）　`{"role": "approver", "sequence": 0, "revision": 0, "route": "current"}`
- 対象外所属（403）　`{"role": "outside", "sequence": -1, "revision": -1, "route": "current"}`

## grant　責任者が読者の閲覧申請に回答する

申請者は読者。承認者の候補として現在の責任者が存在する。

関連条件 ACCESS-014、ACCESS-030、ACCESS-031　[実行 180 件](items/tests-test_business_decisions-py--test_business_decisions-grant--3984619ed9.md)

- 異なる世代（409）　`{"role": "owner", "generation": -1, "state": "pending", "epoch": -1}`
- 設定変更（409）　`{"role": "owner", "generation": 0, "state": "pending", "epoch": -1}`
- 付与（200）　`{"role": "owner", "generation": 0, "state": "pending", "epoch": 0}`
- 承認待ち以外（409）　`{"role": "owner", "generation": 0, "state": "granted", "epoch": -1}`
- 本人または非担当（403）　`{"role": "member", "generation": 0, "state": "pending", "epoch": 0}`
- 対象外所属（403）　`{"role": "outside", "generation": -1, "state": "pending", "epoch": -1}`

## revoke　公開範囲から外す前に付与済みの閲覧承認を取り消す

組織管理権限のない利用者による取消。責任者と編集可能な所有者を区別する。

関連条件 ACCESS-014、ACCESS-031　[実行 60 件](items/tests-test_business_decisions-py--test_business_decisions-revoke--d73db2feee.md)

- 異なる世代（409）　`{"role": "owner", "generation": -1, "state": "pending"}`
- 未承認（409）　`{"role": "owner", "generation": 0, "state": "pending"}`
- 失効（200）　`{"role": "owner", "generation": 0, "state": "granted"}`
- 管理対象外（403）　`{"role": "member", "generation": -1, "state": "pending"}`

## read　承認済みの読者が公開時の版を再取得する

公開版を番号指定で取得する。外部所属は閲覧部署の全層で対象外。

関連条件 ACCESS-014、ACCESS-030、ACCESS-031　[実行 540 件](items/tests-test_business_decisions-py--test_business_decisions-read--753bdf86ce.md)

- 別版（404）　`{"role": "owner", "state": "pending", "epoch": -1, "release": "current", "revision": -1}`
- 所属編集者（200）　`{"role": "owner", "state": "pending", "epoch": -1, "release": "current", "revision": 0}`
- 公開中以外（404）　`{"role": "owner", "state": "pending", "epoch": -1, "release": "paused", "revision": -1}`
- 閲覧権なし（404）　`{"role": "reader", "state": "pending", "epoch": -1, "release": "current", "revision": 0}`
- 設定変更（404）　`{"role": "reader", "state": "granted", "epoch": -1, "release": "current", "revision": 0}`
- 閲覧承認（200）　`{"role": "reader", "state": "granted", "epoch": 0, "release": "current", "revision": 0}`
- 別所属（404）　`{"role": "outside", "state": "pending", "epoch": -1, "release": "current", "revision": -1}`

## revise　所属する編集者が改訂を提出する

有効な本文と承認経路のある新規改訂。編集途中の個人保存は別経路。

関連条件 PUB-002、PUB-001　[実行 30 件](items/tests-test_business_decisions-py--test_business_decisions-revise--1c59e8f796.md)

- 異なる世代（409）　`{"role": "owner", "sequence": -1, "route": "current"}`
- 改訂（200）　`{"role": "owner", "sequence": 0, "route": "current"}`
- 経路変更（409）　`{"role": "owner", "sequence": 0, "route": "changed"}`
- 編集不可（403）　`{"role": "reader", "sequence": -1, "route": "current"}`

## retire　現在の管理者が別の管理者の権限を剥奪する

登録済みの管理者同士の剥奪。未登録の外部権限の人数を推定しない。

関連条件 ACCESS-028、QA-198　[実行 18 件](items/tests-test_business_decisions-py--test_business_decisions-retire--2b89d8f6da.md)

- 自己剥奪（422）　`{"admin": "active", "target": "self", "receipt": -1}`
- 確認対象の変更（409）　`{"admin": "active", "target": "other", "receipt": -1}`
- 他者剥奪（200）　`{"admin": "active", "target": "other", "receipt": 0}`
- 権限失効（403）　`{"admin": "revoked", "target": "self", "receipt": -1}`

## sheet　旧形式の保存版を表示し、派生証跡のない旧申請の承認を拒む

固定版の派生結果の照合。数式の再計算と表示内容の正当性は別の検査。

関連条件 UI-231、UI-233、QA-284　[実行 12 件](items/tests-test_business_decisions-py--test_business_decisions-sheet--0537daf37c.md)

- 旧保存版（200）　`{"mode": "display", "proof": "legacy"}`
- 照合済み（200）　`{"mode": "display", "proof": "v1"}`
- 未知または破損（409）　`{"mode": "display", "proof": "unknown"}`
- 旧申請（409）　`{"mode": "approve", "proof": "legacy"}`

