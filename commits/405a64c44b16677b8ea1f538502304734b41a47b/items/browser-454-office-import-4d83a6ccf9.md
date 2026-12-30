# PUB-456：取り込む前に形式と保持できない部品を確認する。

![PUB-456：取り込む前に形式と保持できない部品を確認する。](../screenshots/454-office-import.png)

#### 関連するHTTP検査（別の合成データ）

- [Officeの取込・展開・保存、本文内の表、公開本文と添付の異なる上限を画面とAPIで確認し、上限ちょうどまで保存できる。：`test_office_458_1_budgets`](tests-test_office_capacity-py--test_office_458_1_budgets-492361d23b.md)

- [接続を開かずに外部ブック・クエリ・モデルの関係とメジャー・外部集計・アドインの出力先と更新状態を調べ、資格情報を非表示にする。：`test_office_469_1_dependencies`](tests-test_office_data-py--test_office_469_1_dependencies-6dcd5bd87f.md)

- [接続付きの原本を保存せずに指定範囲内の可視の数値・真偽値だけを表示し、ローカル表の手動差し替えで式の実行やキャッシュの持ち込みを防ぐ。：`test_office_469_2_cached_values`](tests-test_office_data-py--test_office_469_2_cached_values-2a1550c4fd.md)

- [結合・追加・列選択・型変換・抽出・集計をプレビューして再適用し、更新時刻と影響範囲を照合して外部手順と変更後の古い確認を拒否する。：`test_office_469_3_pipeline`](tests-test_office_data-py--test_office_469_3_pipeline-01969b4167.md)

- [文継の申請書やDOTXの表紙、定型文、ヘッダー、スタイル、文書情報と版番号を引き継ぎ、記入値・画像・作成者・履歴を残さず新規文書を別々に作れる。：`test_office_481_1_template`](tests-test_office_form-py--test_office_481_1_template-1d78260c2b.md)

- [テキスト、リッチテキスト、チェック、日付、選択、画像、繰り返しの入力欄を作成して、識別子、初期表示、候補、ロック、必須とエラーを確認できる。：`test_office_481_2_controls`](tests-test_office_form-py--test_office_481_2_controls-67282f0752.md)

- [記入・校閲・読み取りの制限と例外範囲を維持し、不明な制限の解除を拒み、記入後の差し戻しと再提出でも原本と旧公開版を再現できる。：`test_office_481_3_restrictions`](tests-test_office_form-py--test_office_481_3_restrictions-c238225b8a.md)

- [形式、規格、部品、操作、実機の製品・ビルド・言語を区別し、合成試験だけや新しい部品は未検証と表示する。：`test_office_455_1_evidence`](tests-test_office_package-py--test_office_455_1_evidence-561f3153ab.md)

- [未検証の拡張がある部品と計算できないセルを件数・位置付きで検出し、無編集の再取得で原本と関連先を保ち、整合しない編集を止める。：`test_office_455_3_preserved_extensions`](tests-test_office_package-py--test_office_455_3_preserved_extensions-665a485efa.md)

- [部品名と型、関連元と参照先、展開量、件数、深さ、圧縮率と処理期限の検査で壊れた原本や上限超過の確定を防ぐ。：`test_office_456_1_limits`](tests-test_office_package-py--test_office_456_1_limits-25b5e2f017.md)

- [実行部品、署名、外部テンプレート、リンク画像、分割した外部フィールドとデータ接続を実行も取得もせずに拒否し、保護された原本を維持する。：`test_office_456_2_nonexecution`](tests-test_office_package-py--test_office_456_2_nonexecution-6c087bc13d.md)

- [確定前の検査と再試行でも外部参照や壊れた部品を拒否し、取消や失敗の後も原本と直前の下書きを取得できる。：`test_office_456_3_failed_import`](tests-test_office_versions-py--test_office_456_3_failed_import-7e367a2f2f.md)
