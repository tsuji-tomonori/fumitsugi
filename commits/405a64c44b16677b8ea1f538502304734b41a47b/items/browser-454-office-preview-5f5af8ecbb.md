# PUB-462：選択範囲の抜粋から申請版と配布物を作る。

![PUB-462：選択範囲の抜粋から申請版と配布物を作る。](../screenshots/454-office-preview.png)

#### 関連するHTTP検査（別の合成データ）

- [文継の表とExcelの公開版、手元のExcel・CSVから見える列を対応付け、抽出・整列・重複・空欄と郵便番号の先頭ゼロ、日付・金額の表示を確認できる。：`test_office_482_1_recipients`](tests-test_office_merge-py--test_office_482_1_recipients-b8a20bfbff.md)

- [案内状・封筒・ラベルの配置、宛名・敬称・条件分岐を指定して、ひな形にはWordフィールドを残し、完成版から接続先・別の宛先・不要な列を除外できる。：`test_office_482_2_fields`](tests-test_office_merge-py--test_office_482_2_fields-521bac1d5c.md)

- [選択した3件の対象とページを確認し、DOCX・PDFを一括または個別に取得でき、再実行は重複せず、権限取消・途中失敗時は未完成の成果物を取得できない。：`test_office_482_3_delivery`](tests-test_office_merge-py--test_office_482_3_delivery-8832e04696.md)

- [承認待ち・差し戻し中は旧版だけを検索、引用、配布し、承認で申請時の値へ切り替え、失効後の取得を拒否し、旧版を復元できる。：`test_office_457_3_publication`](tests-test_office_versions-py--test_office_457_3_publication-e693cdae86.md)

- [原本、編集用の出力と公開した配布物を区別し、読者が編集用の直リンクや過去の版を指定しても取得できない。：`test_office_download_permissions`](tests-test_office_versions-py--test_office_download_permissions-37dfa146b1.md)
