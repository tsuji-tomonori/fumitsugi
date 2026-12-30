# PUB-470：競合を解消して手元の値を保存する。

![PUB-470：競合を解消して手元の値を保存する。](../screenshots/454-office-conflict.png)

#### 関連するHTTP検査（別の合成データ）

- [容量不足・時間切れ・保存中断・競合に遭っても原本と直前の下書きを失わず、読取専用への切替と再試行を挟んで同じ変更を一度だけ確定できる。：`test_office_458_3_recovery`](tests-test_office_capacity-py--test_office_458_3_recovery-820c61da36.md)

- [別タブの再送で版を増やさず、他の編集者の確定を取り消せず、手元で再編集したファイルの基準版がずれた場合は再取込を止める。：`test_office_460_2_resend`](tests-test_office_versions-py--test_office_460_2_resend-7b578c7cc1.md)

- [申請後に共同下書きを編集しても申請版は変わらず、担当者から外れると再同期、入力、プレビュー、原本と編集用の取得が止まる。：`test_office_460_3_revoked`](tests-test_office_versions-py--test_office_460_3_revoked-4b6d51b928.md)
