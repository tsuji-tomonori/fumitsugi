# 保存先の実SQLite単体観測とページ計測の証跡受領で、未確定更新・物理版・未登録SQL・別条件と不足を拒否する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_storage_and_paging_receipt_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L6710 list(storage_trace.object_snapshot()) == ["body"] → ['body'] == ['body']
L6714 before == {("doc", "one"): (1, {"id": "one", "text": "original"})} → {('doc', 'one... 'original'})} == {('doc', 'one... 'original'})}
L6724 list(db.document_audit("one")) == [audit] → [{'id': 'y/on...ment': 'one'}] == [{'id': 'y/on...ment': 'one'}]
L6725 list(db.indexed_audit(audit["trace"])) == [audit] → [{'id': 'y/on...ment': 'one'}] == [{'id': 'y/on...ment': 'one'}]
L6728 Wiki(db, RevisionObjects(), "owner").row("doc", "one")["id"] == "one" → 'one' == 'one'
L6730 db.get("doc", "two") == {"id": "two"} → {'id': 'two'} == {'id': 'two'}
L6731 len(db.rows("doc")) == 2 and len(db.window("doc", "", 1)) == 1 → (2 == 2 and 1 == 1)
期待した例外 ValueError → 許可した更新行と実測の差分またはSQL対象が一致しません。
L6737 storage_trace.changed(before, after) == changed and after["doc", "one"][0] == 2 → ({('audit', 'y...'doc', 'two')} == {('audit', 'y...'doc', 'two')}
L6738 observer.sites and observer.calls → ({('store.py', 'document_audit', 531, 'audit', 'SELECT'), ('store.py', 'document_audit', 536, 'audit', 'SELECT'), ('sto...T'), ('store.py', 'indexed_audit', 508, 'audit', 'SELECT'), ('store.py', 'indexed_audit', 523, 'audit', 'SELECT'), ...} and {('wiki.py', 'row', 24, 'doc', 'CALL')})
L6739 storage_routes.observed_sites(observer.sites) and storage_routes.observed_reads(observer.sites) → ({('store.py', 'record_audit', 491, 'audit', 'put'), ('store.py', 'record_audit', 492, 'audit-trace', 'put')} and {('wiki.py', 'row', 24, 'doc', 'get')})
L6748 observer.receipt(before, after, expected) == {
        "commit": True,
        "changed": 3,
        "mutations": {"DELETE doc": 1, "INSERT doc": 1, "UPDATE doc": 1},
    } → {'commit': Tr...DATE doc': 1}} == {'commit': Tr...DATE doc': 1}}
L6753 "again" not in str(observer.events) and "again" not in str(observer.native) → ('again' not in "[('SELECT',...', 'three')]"
期待した例外 ValueError → 未登録の直接SQLが実行されました。
期待した例外 ValueError → 検査対象のSQLまで到達していません。
期待した例外 ValueError → 確定した物理版がSQLの遷移と一致しません。
期待した例外 ValueError → 物理版の遷移がSQLと一致しません。
期待した例外 RuntimeError → stop
L6777 observer.receipt(
        before, storage_trace.snapshot(), set(), rollback=True, attempted={("doc", "rollback")}
    ) == {"commit": False, "changed": 0, "mutations": {"INSERT doc": 1}} → {'commit': Fa...SERT doc': 1}} == {'commit': Fa...SERT doc': 1}}
期待した例外 ValueError → 成功時に確定していない更新があります。
L6788 observer.receipt(before, after, {("doc", "one")}, allow_read_renewal=True)["changed"] == 1 → 1 == 1
期待した例外 ValueError → 未登録の物理表にアクセスしています。
期待した例外 ValueError → 未登録のSQLです。
期待した例外 ValueError → 未登録のレコード種別にアクセスしています。
L6796 storage_trace.native_operation("SELECT unrelated") == ("UNREGISTERED", None, None) → ('UNREGISTERED', None, None) == ('UNREGISTERED', None, None)
期待した例外 ValueError → 合成SQLite専用の検査です。
L6807 storage_evidence.receipt(values, node) → ['#### SQLiteの実行SQLと確定行の照合（PUB-035）', 'HTTP経路は実装のFastAPI、キューの配送は合成イベント。SQLiteトレースとStore引数を照合し、別接続で読み取った全行の差分・物理版・版と本文の...| 6 | INSERT audit × 1、INSERT audit-trace × 1、INSERT rev × 1、UPDATE doc × 1、UPDATE group × 1、UPDATE policy × 1 |', ...]
期待した例外 ValueError → 保存先検査証跡が欠落または重複しています。
期待した例外 ValueError → 保存先検査証跡が欠落または重複しています。
期待した例外 ValueError → SQLと確定行の照合結果が期待と一致しません。
期待した例外 ValueError → 保存先検査式が未実行です。
期待した例外 ValueError → 保存先検査証跡の受入条件が不一致です。
L6807 storage_evidence.receipt(values, node) → ['#### 表計算再送・非同期索引の実SQLと確定行（QA-212）', '下書きHTTPの同一再送・拒否、実ワーカーの破損検出・通知SQL直後の中断・再配送・重複を独立SQLiteで観測。', 'ワーカーの200/500はHTTPで...件という区分。', '対象キーの物理版差分・確定原本を照合し、破損は読取り境界で注入して原本を書き換えない。実DSQL・SQSは未実行。', '', '| 工程 | 結果 | 確定 | 確定行差分 | 実行した更新SQL |', ...]
期待した例外 ValueError → 保存先検査証跡が欠落または重複しています。
期待した例外 ValueError → 保存先検査証跡が欠落または重複しています。
期待した例外 ValueError → SQLと確定行の照合結果が期待と一致しません。
期待した例外 ValueError → 保存先検査式が未実行です。
期待した例外 ValueError → 保存先検査証跡の受入条件が不一致です。
L6807 storage_evidence.receipt(values, node) → ['#### 移行の検査（OPS-006）', '合成SQLiteでDDLを適用。DSQLロールと権限付与はスタブ。途中停止後に再適用した。', '- DDL：2 回、ロール作成：1 回、権限対象：2 件', '- 失敗を検出し再試行で付与成功。既存行・物理版・内容の維持：1 件']
期待した例外 ValueError → 保存先検査証跡が欠落または重複しています。
期待した例外 ValueError → 保存先検査証跡が欠落または重複しています。
期待した例外 ValueError → SQLと確定行の照合結果が期待と一致しません。
期待した例外 ValueError → 保存先検査式が未実行です。
期待した例外 ValueError → 保存先検査証跡の受入条件が不一致です。
L6807 storage_evidence.receipt(values, node) → ['#### 公開履歴の再認可と保存先（QA-148）', '実HTTP・別接続の合成SQLite。固定旧版の原本を読み終えた時点で、別の許可されたHTTPが編集資格を更新する。', '- 正常HTTP 200：読取り再開 1 回、確定...外部の組織変更 1 行後に旧版取得 HTTP 403：拒否側の確定差分 0 行、ROLLBACK 2 回。', '- 旧版・現行版の原本を変更せず、拒否側の新規監査なし。実DSQLの並行性や最終認可後の競合を一般証明するものではない。']
期待した例外 ValueError → 保存先検査証跡が欠落または重複しています。
期待した例外 ValueError → 保存先検査証跡が欠落または重複しています。
期待した例外 ValueError → SQLと確定行の照合結果が期待と一致しません。
期待した例外 ValueError → 保存先検査式が未実行です。
期待した例外 ValueError → 保存先検査証跡の受入条件が不一致です。
L6818 storage_evidence.receipt({}, "a::other") == [] → [] == []
期待した例外 ValueError → Wiki.rowへの未登録の動的呼出しを観測しました。
L6830 db.same_read_stamp({}) → True
L6831 db.get("doc", "one") is not None and db.get("access", "missing") is None → ({'id': 'one', 'text': 'after renew'} is not None and None is None)
L6833 observed == {("doc", "one"): 4, ("access", "missing"): None} → {('doc', 'one...ssing'): None} == {('doc', 'one...ssing'): None}
L6835 db.read_stamp() == {} and db.same_read_stamp(observed) → ({} == {}
L6836 not db.same_read_stamp(observed | {("doc", "one"): 3}) → not False
L6840 not db.same_read_stamp(observed) → not False
L6863 stable_read(wiki, fetch) == calls → 1 == 1
L6864 len(fetched) == len(refreshed) == calls and outcomes == [] → (1 == 1 and [] == []
L6863 stable_read(wiki, fetch) == calls → 2 == 2
L6864 len(fetched) == len(refreshed) == calls and outcomes == [] → (2 == 2 and [] == []
期待した例外 Problem → 一覧の内容が変わりました。再取得してください。
L6864 len(fetched) == len(refreshed) == calls and outcomes == [] → (2 == 2 and [] == []
L6865 stable_read(SimpleNamespace(refresh=None), lambda: 7) == 7 → 7 == 7
L6876 cursor.fetchall() == [("one", 4)] → [('one', 4)] == [('one', 4)]
L6877 cursor_rows == {"doc": 1} and cursor_bytes == {"doc": 4} → (Counter({'doc': 1}) == {'doc': 1}
L6881 tuple(cursor) == (("a", 22), ("b", 3)) → (('a', 22), ('b', 3)) == (('a', 22), ('b', 3))
L6882 cursor_rows == {"doc": 1, "key": 2} and cursor_bytes == {"doc": 4, "key": 5} → (Counter({'key': 2, 'doc': 1}) == {'doc': 1, 'key': 2}
L6996 f"|catalog-middle|{measures['catalog-middle']['sql']}|10|2|20|4|" in rendered → '|catalog-middle|9|10|2|20|4|' in '#### 805文書・807名簿の実HTTPページ計測（PUB-052）\nSQLiteとFastAPIの合成データ。各操作20回。p95はローカル実測で、実DSQL・ネットワーク遅延、SLOの保証ではない。\nSQLはStoreのS....0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0]`\n- `metadata-last/after`: `[1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0]`'
L6997 "実クラスタの実行計画・実測は未確認" in rendered → '実クラスタの実行計画・実測は未確認' in '#### 805文書・807名簿の実HTTPページ計測（PUB-052）\nSQLiteとFastAPIの合成データ。各操作20回。p95はローカル実測で、実DSQL・ネットワーク遅延、SLOの保証ではない。\nSQLはStoreのS....0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0]`\n- `metadata-last/after`: `[1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0]`'
L6998 "分類付き公開一覧" in rendered → '分類付き公開一覧' in '#### 805文書・807名簿の実HTTPページ計測（PUB-052）\nSQLiteとFastAPIの合成データ。各操作20回。p95はローカル実測で、実DSQL・ネットワーク遅延、SLOの保証ではない。\nSQLはStoreのS....0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0]`\n- `metadata-last/after`: `[1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0]`'
L6999 "69000" in rendered  # 投影込み論理bytesの増加も隠さず表示する。 → '69000' in '#### 805文書・807名簿の実HTTPページ計測（PUB-052）\nSQLiteとFastAPIの合成データ。各操作20回。p95はローカル実測で、実DSQL・ネットワーク遅延、SLOの保証ではない。\nSQLはStoreのS....0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0]`\n- `metadata-last/after`: `[1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0]`'
L7000 "+15.0%" in rendered  # 総量が悪化する正当な測定も拒否せず掲載する。 → '+15.0%' in '#### 805文書・807名簿の実HTTPページ計測（PUB-052）\nSQLiteとFastAPIの合成データ。各操作20回。p95はローカル実測で、実DSQL・ネットワーク遅延、SLOの保証ではない。\nSQLはStoreのS....0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0]`\n- `metadata-last/after`: `[1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0]`'
期待した例外 ValueError → 分類付きページ計測の欠落または母集団が不正です。
期待した例外 ValueError → 分類付きページ計測の欠落または母集団が不正です。
期待した例外 ValueError → 分類付きページ計測の欠落または母集団が不正です。
期待した例外 ValueError → 分類付きページ計測の欠落または母集団が不正です。
期待した例外 ValueError → 分類付きページの観測項目が欠落または不正です。
期待した例外 ValueError → 分類付きページの旧新HTTP応答・原本削減・SQL上限が不一致です。
期待した例外 ValueError → 分類付きページの観測項目が欠落または不正です。
期待した例外 ValueError → 分類付きページの投影行・SQLが不足しています。
期待した例外 ValueError → 分類付きページの候補原本読取りが退行しています。
期待した例外 ValueError → 分類付きページの投影行・SQLが不足しています。
期待した例外 ValueError → ページ計測の読取行・論理bytesが不正です。
期待した例外 ValueError → 分類付きページの投影行・SQLが不足しています。
期待した例外 ValueError → 分類付きページの全候補物理世代照合が不足しています。
期待した例外 ValueError → 分類付きページの旧新HTTP応答・原本削減・SQL上限が不一致です。
期待した例外 ValueError → 分類付きページの旧新HTTP応答・原本削減・SQL上限が不一致です。
期待した例外 ValueError → 分類付きページの実SQL計画が欠落しています。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → 分類付きページの観測項目が欠落または不正です。
期待した例外 ValueError → 分類付きページ計測の欠落または母集団が不正です。
期待した例外 ValueError → 分類付きページの件数・順序・旧新応答が不正です。
期待した例外 ValueError → 分類付きページの実SQLで主キー索引が利用されていません。
L7044 paging_evidence.render({}, "other") == [] → [] == []
期待した例外 ValueError → ページ計測の受入条件が不一致です。
期待した例外 ValueError → ページ計測結果が欠落または重複しています。
期待した例外 ValueError → ページ計測結果が欠落または重複しています。
期待した例外 ValueError → ページ計測の観測項目が欠落しています。
期待した例外 ValueError → ページ計測の観測項目が欠落しています。
期待した例外 ValueError → 旧読取経路との互換またはDSQL SQL契約の実測が不足しています。
期待した例外 ValueError → 旧読取経路との互換またはDSQL SQL契約の実測が不足しています。
期待した例外 ValueError → ページ計測・索引実行計画に不足があります。
期待した例外 ValueError → ページ計測・索引実行計画に不足があります。
期待した例外 ValueError → 候補絞込みの索引実行計画が不正です。
期待した例外 ValueError → 集約・ページ順序の索引計画が不足しています。
期待した例外 ValueError → 集約・ページ順序の索引計画が不足しています。
期待した例外 ValueError → 最新の物理世代を主キーで照合する実行計画が不正です。
期待した例外 ValueError → 候補絞込みの索引実行計画が不正です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → 最新世代照合の実測が不足または不正です。
期待した例外 ValueError → 最新世代照合の実測が不足または不正です。
期待した例外 ValueError → ページ計測値が不足、不正、または全件読取へ退行しています。
期待した例外 ValueError → ページ計測値が不足、不正、または全件読取へ退行しています。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → ページ計測の原標本・p95が欠落または不一致です。
期待した例外 ValueError → 最新世代照合の実測が不足または不正です。
期待した例外 ValueError → ページ計測の読取行・論理bytesが不正です。
期待した例外 ValueError → 最新世代照合の実測が不足または不正です。
期待した例外 ValueError → ページ計測の読取行・論理bytesが不正です。
期待した例外 ValueError → ページ計測値が不足、不正、または全件読取へ退行しています。
期待した例外 ValueError → ページ計測値が不足、不正、または全件読取へ退行しています。
期待した例外 ValueError → ページ計測値が不足、不正、または全件読取へ退行しています。
期待した例外 ValueError → ページ計測の読取行・論理bytesが不正です。
期待した例外 ValueError → ページ計測値が不足、不正、または全件読取へ退行しています。
期待した例外 ValueError → ページ計測値が不足、不正、または全件読取へ退行しています。
期待した例外 ValueError → ページ計測値が不足、不正、または全件読取へ退行しています。
期待した例外 ValueError → 最新世代照合の実測が不足または不正です。
期待した例外 ValueError → 最新世代照合の実測が不足または不正です。
期待した例外 ValueError → 最新世代照合の実測が不足または不正です。
期待した例外 ValueError → 最新世代照合の実測が不足または不正です。
期待した例外 ValueError → 最新世代照合の実測が不足または不正です。
期待した例外 ValueError → 最新世代照合の実測が不足または不正です。
期待した例外 ValueError → 保存先検査が存在しません。tests/test_storage.py::test_storage_route_journey
期待した例外 ValueError → 保存先検査式の登録が不一致です。storage_route97
```
