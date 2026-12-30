# PUB-524：コメントに返信し、変更を確認して採用する。

![PUB-524：コメントに返信し、変更を確認して採用する。](../screenshots/454-office-review.png)

#### 関連するHTTP検査（別の合成データ）

- [既存Markdownと添付を変更せずにWordを別の下書きで作成・取込し、節・表・画像・スタイル・番号・校閲と部品の関連先を確認できる。：`test_office_471_1_document_structure`](tests-test_office_document-py--test_office_471_1_document_structure-7129779af2.md)

- [見出し・太字・斜体・取消線を原文と整形表示で往復し、書き出し時の欠落を位置別に示して、表や画像の参照の移動・削除を拒否する。：`test_office_471_2_markdown`](tests-test_office_document-py--test_office_471_2_markdown-0f36b9877b.md)

- [原本と無変更の保存は同一で、単語の編集では本文以外の全部品を保ち、未知の依存や保存失敗の後も直前の版に戻せる。：`test_office_471_3_immutable_word_parts`](tests-test_office_document-py--test_office_471_3_immutable_word_parts-889c9b06f7.md)

- [本文・段落範囲で全半角、かな、英字大小、ワイルドカード、書式、タブや行と段落の区切りを指定し、一致件数を確認して一括置換と取り消しができる。：`test_office_480_1_replace`](tests-test_office_editing-py--test_office_480_1_replace-8493eaf7dd.md)

- [文字数・語数・ページ数と編集記号を確認し、本文を外部に送らず誤字・重複・表記ゆれ・用語辞書の候補を無視、個別修正、再確認できる。：`test_office_480_2_proofread`](tests-test_office_editing-py--test_office_480_2_proofread-bbdd4f525f.md)

- [Wordの貼り付けを元書式・貼付先書式・文字のみから選び、キーとタッチで操作し、拡大・読み上げと見出し階層、代替テキスト、表見出しの点検ができる。：`test_office_480_3_paste_accessibility`](tests-test_office_editing-py--test_office_480_3_paste_accessibility-e6baf26800.md)

- [和欧と数字の間隔、禁則・ぶら下げ、英単語の途中の折返し、文字幅と字数・行数のグリッドを指定し、PDF代替書体と改行の差を確認できる。：`test_office_473_1_japanese_layout`](tests-test_office_japanese-py--test_office_473_1_japanese_layout-0462500e3e.md)

- [縦書きと横書き、縦中横・ルビ・圏点・組み文字をWordの部品に保ち、異体字・絵文字・結合文字を文字単位で処理する。：`test_office_473_2_vertical_ruby`](tests-test_office_japanese-py--test_office_473_2_vertical_ruby-cdeccfc5b9.md)

- [再変換で結合文字を置き換え、親文字とルビをまとめて更新し、取り消しと再実行で対応を復元できる。：`test_office_473_3_reconversion`](tests-test_office_japanese-py--test_office_473_3_reconversion-d90c543226.md)

- [行内・四角・外周・上下・背面・前面で画像の差し替えとトリミング、縦横比、回転、説明を編集し、改ページ後のアンカーと固定位置を確認できる。：`test_office_477_1_pictures`](tests-test_office_media-py--test_office_477_1_pictures-9c4b6b9a9c.md)

- [図形・矢印を整列してグループ化し、接続先と図形内の文字書式、重なり順を変更し、SmartArt・WordArt・静的SVGの保持範囲を確認できる。：`test_office_477_2_shapes`](tests-test_office_media-py--test_office_477_2_shapes-190ff7f0d5.md)

- [Wordのグラフと埋め込み元を同じ版で更新し、内部ブックの権限を確認して静止画と編集用を選び、外部自動更新と配布先への流出を防ぐ。：`test_office_477_3_chart_book`](tests-test_office_media-py--test_office_477_3_chart_book-9bad7226b6.md)

- [箇条書き、途中再開・継続と多段階番号を作成し、見出しと階層を変更しても第1章・第1条・(1)・アの対応を保つ。：`test_office_475_1_numbering`](tests-test_office_outline-py--test_office_475_1_numbering-b3078645d7.md)

- [章を移動・複製し、見出し・ブックマーク・内部と外部のリンク、目次・図表番号と索引・相互参照の本文とページを更新できる。：`test_office_475_2_contents`](tests-test_office_outline-py--test_office_475_2_contents-6b320a347c.md)

- [更新前に命令・ロック・参照切れと差分を確認し、同じ版だけに適用する。承認版を開いても日付・ページ・番号と対象段落が変わらない。：`test_office_475_3_field_preview`](tests-test_office_outline-py--test_office_475_3_field_preview-19c4ac3289.md)

- [挿入・削除・移動・書式・表の履歴を変更前・変更後・見え消しで確認し、作成者・種類と範囲で絞って一部を保留できる。：`test_office_478_2_scope`](tests-test_office_review-py--test_office_478_2_scope-da196a57ee.md)

- [複数人から受け取った版の差分を照合し、重なる提案と認証者を区別して統合し、未処理の指摘と変更を申請前に確認できる。：`test_office_478_3_compare`](tests-test_office_review-py--test_office_478_3_compare-9625ba5e99.md)

- [ページ表示と連続表示に使う節別の用紙・縦横・余白・綴じ代・見開き・段組みと6種類の区切りを指定できる。：`test_office_474_1_sections`](tests-test_office_sections-py--test_office_474_1_sections-4704965005.md)

- [奇偶・先頭別のヘッダーとフッターを連動・解除し、番号形式と開始・総数、行番号、透かしと罫線を切り替えられる。：`test_office_474_2_headers`](tests-test_office_sections-py--test_office_474_2_headers-5e18238ea4.md)

- [見出しと次段落、段落の分割禁止、孤立行を紙面に反映し、印刷プレビューと同一の範囲・位置・ページ数でPDFを取得できる。：`test_office_474_3_word_print`](tests-test_office_sections-py--test_office_474_3_word_print-0a8a491968.md)

- [節ごとの脚注と文末脚注を移動・変換して番号と相互参照を更新し、連番、区切り線、注の本文と削除対象を確認できる。：`test_office_479_1_footnotes`](tests-test_office_sources-py--test_office_479_1_footnotes-9011c60c37.md)

- [文書内の引用タグごとに著者・題名・出版年・引用ページを管理し、出典の更新・重複と解除を各引用と文献一覧に反映できる。：`test_office_479_2_bibliography`](tests-test_office_sources-py--test_office_479_2_bibliography-3cfec10a02.md)

- [分数・上下付き・根号・総和・積分・行列・ギリシャ文字の数式を部品のまま編集し、画像化で失う再編集性と変換後の画像を事前に確認できる。：`test_office_479_3_equations`](tests-test_office_sources-py--test_office_479_3_equations-9749504620.md)

- [文字範囲に和欧フォント・サイズ・色・太字・斜体・下線・取り消し線・上下付き・マーカー・間隔・網掛け・罫線を設定し、混在を確認してコピー・解除できる。：`test_office_472_1_character_style`](tests-test_office_typography-py--test_office_472_1_character_style-f5ebd86c20.md)

- [段落の配置・左右インデント・字下げとぶら下げ・前後間隔・固定と倍数の行間・タブとリーダーを指定し、本文を変えずに設定を再利用できる。：`test_office_472_2_paragraph_style`](tests-test_office_typography-py--test_office_472_2_paragraph_style-1a1205142d.md)

- [標準と見出し1〜9を使い、基準と次のスタイル・テーマ・文字と段落の書式を継承して、一括変更・解除・取り消し後も直接指定を保つ。：`test_office_472_3_inherit_and_override`](tests-test_office_typography-py--test_office_472_3_inherit_and_override-efe69ff407.md)

- [Word表の行列を挿入・移動・削除し、結合と分割、表の連結、入れ子と文字列への変換で失う書式・位置を事前に確かめられる。：`test_office_476_1_grid`](tests-test_office_word_table-py--test_office_476_1_grid-29b85c2f26.md)

- [表スタイルと回り込み、固定・自動・均等な列幅、行高、セルの配置と余白・文字方向・辺別の線種、色、網掛けを個別に変更できる。：`test_office_476_2_borders`](tests-test_office_word_table-py--test_office_476_2_borders-a9764286e7.md)

- [見出し2行と縦横結合を3ページで繰り返し、行の分割可否、入れ子・段落、並べ替えと行追加後の計算フィールドを保持する。：`test_office_476_3_repeated_headers`](tests-test_office_word_table-py--test_office_476_3_repeated_headers-04f8b22462.md)
