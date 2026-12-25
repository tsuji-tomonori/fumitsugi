# ネイティブ表・共同OFFの専用操作索引

本番ではネイティブ表・並列承認とも既定OFFです。以下は明示的に有効化した隔離合成データの画面と、共同OFFの受入試験です。通常公開画面の案内や実機・本番の検証済み表示ではありません。
隔離画面の登録 7/12条件、10画面。条件単位の意味的な全実証を示すものではありません。
画像のない条件や未撮影の組合せは不足として表示し、通常ガイドの合格数に含めません。
検証元：4331d83bf9e1fefe095f2cab558cf48c53b244fe／実行ID：51722597100。隔離工程の記録と画像のバイトを照合。

## [ACCESS-048](guide-traceability.md#access-048)

対象：閲覧する人・執筆する人・承認する人
両機能を停止しても公開済みの表を読み、承認中の原本を保持します。旧版で表や承認段階を省略して書き換えられません。
残存事項：共同のOFF切替、旧クライアントとDAG・表の同時保護はtest_joint_graph_native_off_transitionの独立試験対象。現在のnative ON隔離画面にはOFF切替と両機能同時状態の画像がない。

## [PUB-187](guide-traceability.md#pub-187)

対象：閲覧する人・執筆する人
表を含む公開文書を開くと、本文と同じ版の表が表示されます。保存・公開前の入力は読者の版に混ぜません。
隔離試験の観測点：reader-native-table、publication-conflict-keeps-input
- light：[実画面](native-guides/native-reader-table-light-original.png)・[操作箇所](native-guides/native-reader-table-light-marked.png)
- dark：[実画面](native-guides/native-reader-table-dark-original.png)・[操作箇所](native-guides/native-reader-table-dark-marked.png)
残存事項：隔離画面は公開と競合時の同版保持。2同名表、承認前後の組合せは受入試験test_native_spreadsheet_revision_roundtripで別検査。

## [PUB-188](guide-traceability.md#pub-188)

対象：執筆する人
表の位置・セル・範囲・参照と本文の対応を確認して保存します。不明な形式や別文書の表は公開できません。
残存事項：不正形式・ID/範囲・別文書参照の全拒否はtest_native_spreadsheet_invalid_references。拒否の個別実画面は未登録。

## [PUB-189](guide-traceability.md#pub-189)

対象：執筆する人・閲覧する人
部分保存の障害時は旧公開版を維持し、再試行しても同じ版を重複して公開しません。
残存事項：ストレージやDB確定中断の再実行はtest_native_spreadsheet_atomic_retryで隔離障害を注入。操作画面中断の個別画像は未登録。

## [PUB-190](guide-traceability.md#pub-190)

対象：執筆する人
表付き下書きを保存し、競合したときは手元の入力を失わず最新版を別タブで確認します。
隔離試験の観測点：personal-save、personal-conflict-keeps-input
- light：[実画面](native-guides/native-draft-conflict-light-original.png)・[操作箇所](native-guides/native-draft-conflict-light-marked.png)
- dark：[実画面](native-guides/native-draft-conflict-dark-original.png)・[操作箇所](native-guides/native-draft-conflict-dark-marked.png)
残存事項：隔離画面は本人の保存と競合の拒否。旧クライアント、機能OFF、破損時の上書き拒否はtest_native_spreadsheet_draft_and_recoveryで別検査。

## [UI-187](guide-traceability.md#ui-187)

対象：執筆する人
Markdown本文から変換候補を更新し、対象の表を選びます。変換前の表示で文字列と数値を照合して確定するか取り消します。
隔離試験の観測点：select-convert、cancel、undo、source-visual
- light：[実画面](native-guides/native-convert-preview-light-original.png)・[操作箇所](native-guides/native-convert-preview-light-marked.png)
- dark：[実画面](native-guides/native-convert-preview-dark-original.png)・[操作箇所](native-guides/native-convert-preview-dark-marked.png)

## [UI-188](guide-traceability.md#ui-188)

対象：執筆する人
表の位置とIDを確認して移動・複製・削除します。複製先と元表は別々に管理します。
残存事項：表単位の移動・複製・削除の全操作はtest_native_table_placement_operations。現隔離ブラウザーには個別実画像が未登録。

## [UI-189](guide-traceability.md#ui-189)

対象：執筆する人
コードブロックや不正な形式、選択後に変更した表は変換しません。現在の本文から候補を取り直します。 表名は200文字以内、行数と列数は許容範囲内にしてください。超過した入力はそのまま訂正できます。
隔離試験の観測点：grid-input-bounds-1280、grid-input-bounds-390
- light：[実画面](native-guides/native-grid-input-name-light-original.png)・[操作箇所](native-guides/native-grid-input-name-light-marked.png)
- dark：[実画面](native-guides/native-grid-input-name-dark-original.png)・[操作箇所](native-guides/native-grid-input-name-dark-marked.png)
残存事項：表名の200文字境界と行列の範囲外入力は隔離画面で検証。コードブロック・壊れた表・異文書・不明な参照の個別画面は未登録、受入試験で別に検査。

## [UI-190](guide-traceability.md#ui-190)

対象：執筆する人
Markdownを書き出すと、表の表示値で原文を確認できます。書き出しによって保存済みのネイティブ表は変更しません。
隔離試験の観測点：markdown-export
- light：[実画面](native-guides/native-markdown-export-light-original.png)・[操作箇所](native-guides/native-markdown-export-light-marked.png)
- dark：[実画面](native-guides/native-markdown-export-dark-original.png)・[操作箇所](native-guides/native-markdown-export-dark-marked.png)
残存事項：隔離画面では書き出しと元表不変を確認。数式表示値の詳細はtest_native_table_export_preserves_originalで別検査。

## [UI-191](guide-traceability.md#ui-191)

対象：執筆する人
セルまたは範囲を選択して日本語や改行を含む値を編集します。文字列001や数式に似た文字列は文字のまま保持できます。 セルの文字数上限は8,000文字です。数値型で許容範囲外の値を入力すると確定せず、その値を保ったまま訂正できます。
隔離試験の観測点：grid-1280、grid-390、grid-320、grid-input-bounds-1280、grid-input-bounds-390
- light：[実画面](native-guides/native-grid-edit-light-original.png)・[操作箇所](native-guides/native-grid-edit-light-marked.png)
- dark：[実画面](native-guides/native-grid-edit-dark-original.png)・[操作箇所](native-guides/native-grid-edit-dark-marked.png)
- light：[実画面](native-guides/native-grid-input-cell-light-original.png)・[操作箇所](native-guides/native-grid-input-cell-light-marked.png)
- dark：[実画面](native-guides/native-grid-input-cell-dark-original.png)・[操作箇所](native-guides/native-grid-input-cell-dark-marked.png)
- light：[実画面](native-guides/native-grid-input-number-light-original.png)・[操作箇所](native-guides/native-grid-input-number-light-marked.png)
- dark：[実画面](native-guides/native-grid-input-number-dark-original.png)・[操作箇所](native-guides/native-grid-input-number-dark-marked.png)

## [UI-192](guide-traceability.md#ui-192)

対象：執筆する人
行や列の挿入・移動・寸法・固定を変更して、既存セルが別のIDへ移らないことを確認します。本文へ反映して下書きに保存します。 行列の寸法は1〜2,000px、固定範囲は現在の行列数以下で入力します。
隔離試験の観測点：grid-1280、grid-390、grid-320、grid-input-bounds-1280、grid-input-bounds-390
- light：[実画面](native-guides/native-grid-axis-light-original.png)・[操作箇所](native-guides/native-grid-axis-light-marked.png)
- dark：[実画面](native-guides/native-grid-axis-dark-original.png)・[操作箇所](native-guides/native-grid-axis-dark-marked.png)
- light：[実画面](native-guides/native-grid-input-dimension-light-original.png)・[操作箇所](native-guides/native-grid-input-dimension-light-marked.png)
- dark：[実画面](native-guides/native-grid-input-dimension-dark-original.png)・[操作箇所](native-guides/native-grid-input-dimension-dark-marked.png)

## [UI-193](guide-traceability.md#ui-193)

対象：執筆する人
数式や結合など既存の参照を壊す操作は受け付けません。元の表を保持したまま、許可された操作だけを行います。
残存事項：未対応数式・結合・参照の構造保護はtest_native_grid_protects_references_and_format。現隔離ブラウザーに禁止状態の個別実画像がない。
