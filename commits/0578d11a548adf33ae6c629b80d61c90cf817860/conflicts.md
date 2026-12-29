# 二者の確定順と応答消失

対象版 `0578d11a548adf33ae6c629b80d61c90cf817860`　実行 52440072119　試行 1

SQLiteの独立接続で読取時点を固定。書込み競合の実験では遅延トランザクションを使い、古い読取点の拒否後に新しい取引で一度だけ再認可する。
応答消失は確定後の合成障害。検索・回答と再配信は実際の処理を実行する。外部キューは二重送信があり得る。SQLSTATE 40001 は模擬であり実DSQLの計測を含めない。
再送上限はこの検査での1回。利用者の再操作や外部配信全体の上限ではない。

[各接続のSQL・同期点・物理版・監査・通知](conflicts.json)

- [tests/test_conflict_schedules.py::test_conflict_orders[admin-0]](items/tests-test_conflict_schedules-py--test_conflict_orders-admin-0--156c826a01.md)　接続 3　同期点 14
- [tests/test_conflict_schedules.py::test_conflict_orders[admin-1]](items/tests-test_conflict_schedules-py--test_conflict_orders-admin-1--ff41fc3728.md)　接続 3　同期点 14
- [tests/test_conflict_schedules.py::test_conflict_orders[move-0]](items/tests-test_conflict_schedules-py--test_conflict_orders-move-0--dd74eed035.md)　接続 3　同期点 15
- [tests/test_conflict_schedules.py::test_conflict_orders[move-1]](items/tests-test_conflict_schedules-py--test_conflict_orders-move-1--7afa6bbc7f.md)　接続 3　同期点 14
- [tests/test_conflict_schedules.py::test_conflict_orders[epoch-0]](items/tests-test_conflict_schedules-py--test_conflict_orders-epoch-0--c2d7b34e47.md)　接続 3　同期点 14
- [tests/test_conflict_schedules.py::test_conflict_orders[epoch-1]](items/tests-test_conflict_schedules-py--test_conflict_orders-epoch-1--1aba0fbeca.md)　接続 3　同期点 15
- [tests/test_conflict_schedules.py::test_conflict_orders[publish-0]](items/tests-test_conflict_schedules-py--test_conflict_orders-publish-0--6a139b90c0.md)　接続 3　同期点 14
- [tests/test_conflict_schedules.py::test_conflict_orders[publish-1]](items/tests-test_conflict_schedules-py--test_conflict_orders-publish-1--54d187d199.md)　接続 3　同期点 14
- [tests/test_conflict_schedules.py::test_conflict_orders[grant-0]](items/tests-test_conflict_schedules-py--test_conflict_orders-grant-0--d953a0503c.md)　接続 3　同期点 14
- [tests/test_conflict_schedules.py::test_conflict_orders[grant-1]](items/tests-test_conflict_schedules-py--test_conflict_orders-grant-1--af19a05427.md)　接続 3　同期点 14
- [tests/test_conflict_schedules.py::test_conflict_orders[search-0]](items/tests-test_conflict_schedules-py--test_conflict_orders-search-0--4860fc3b0a.md)　接続 3　同期点 17
- [tests/test_conflict_schedules.py::test_conflict_orders[search-1]](items/tests-test_conflict_schedules-py--test_conflict_orders-search-1--c7a7dd8a13.md)　接続 3　同期点 17
- [tests/test_conflict_schedules.py::test_conflict_orders[quote-0]](items/tests-test_conflict_schedules-py--test_conflict_orders-quote-0--c190dab707.md)　接続 3　同期点 18
- [tests/test_conflict_schedules.py::test_conflict_orders[quote-1]](items/tests-test_conflict_schedules-py--test_conflict_orders-quote-1--b9b4ee93f6.md)　接続 3　同期点 17
- [tests/test_conflict_schedules.py::test_conflict_orders[worker-0]](items/tests-test_conflict_schedules-py--test_conflict_orders-worker-0--a1c84e8de4.md)　接続 4　同期点 20
- [tests/test_conflict_schedules.py::test_conflict_orders[worker-1]](items/tests-test_conflict_schedules-py--test_conflict_orders-worker-1--0f616c047d.md)　接続 4　同期点 20
- [tests/test_conflict_schedules.py::test_response_loss[publish]](items/tests-test_conflict_schedules-py--test_response_loss-publish--939b602da6.md)　接続 2　同期点 9
- [tests/test_conflict_schedules.py::test_response_loss[grant]](items/tests-test_conflict_schedules-py--test_response_loss-grant--0cb9c41f0b.md)　接続 2　同期点 9
