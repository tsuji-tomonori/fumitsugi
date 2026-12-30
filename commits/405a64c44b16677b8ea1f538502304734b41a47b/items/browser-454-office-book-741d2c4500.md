# PUB-473：セルに数式を入力して再計算する。

![PUB-473：セルに数式を入力して再計算する。](../screenshots/454-office-book.png)

#### 関連するHTTP検査（別の合成データ）

- [数量4で2,000円を求め、標準と増加のシナリオを往復して1変数・2変数の感度表で入力を維持し、無解・計算回数超過なら保存しない。：`test_office_470_1_analysis`](tests-test_office_analysis-py--test_office_470_1_analysis-fcb2e4a57b.md)

- [シートをまたいで数式表示、段階評価、参照元・先とウォッチを切り替え、循環・エラーを検出して解決するまで前の保存値を保つ。：`test_office_470_2_formula_diagnostics`](tests-test_office_analysis-py--test_office_470_2_formula_diagnostics-f2cdd2e8b0.md)

- [同じxltxから2文書に独立したブックを作り、名前・入力規則・保護・式・印刷設定と原本の不変性を照合する。：`test_office_470_3_template`](tests-test_office_analysis-py--test_office_470_3_template-4a4d92323b.md)

- [縦横棒・積み上げ・折れ線・面・円・散布図・複合と第2軸・ドーナツ・バブル・ヒストグラム・ウォーターフォールを系列付きで作成し、スパークラインを編集できる。：`test_office_467_1_chart_kinds`](tests-test_office_charts-py--test_office_467_1_chart_kinds-2d53d758a5.md)

- [タイトル・系列・色・軸と単位・凡例・空欄・ラベル・近似曲線・誤差範囲を編集し、明細の追記と再集計で参照式とキャッシュを更新してピボットとの接続を維持できる。：`test_office_467_2_chart_series`](tests-test_office_charts-py--test_office_467_2_chart_series-bde9d6f452.md)

- [画像・図形とテキストボックスの重なり・移動・固定先・文字・代替テキストを保存し、未対応の図は変換前に確認できる。：`test_office_467_3_drawing`](tests-test_office_charts-py--test_office_467_3_drawing-04da94d73a.md)

- [Excelの演算順序、空欄と空文字、数値文字列、真偽値、有効桁、比較、丸めとエラーの伝播を同じ入力で照合できる。：`test_office_462_1_semantics`](tests-test_office_formula-py--test_office_462_1_semantics-e61199999a.md)

- [1900年と1904年の方式、架空の日付を含む59〜61、時刻、経過時間、和暦と先頭ゼロを含む長い識別子を区別できる。：`test_office_462_2_dates`](tests-test_office_formula-py--test_office_462_2_dates-e44648a17f.md)

- [手動計算・揮発性関数・循環・反復計算と保存値を区別し、古い計算結果の申請を防いで再計算を明示的に確定できる。：`test_office_462_3_calculation_lock`](tests-test_office_formula-py--test_office_462_3_calculation_lock-990c73900a.md)

- [既存41関数と追加の積和・条件付き集計・検索・文字・日付・統計・財務関数を引数の省略・検索方向・重複・集計先の範囲とともに検査し、未検証の候補を区別できる。：`test_office_463_1_function_index`](tests-test_office_formula-py--test_office_463_1_function_index-494a102014.md)

- [動的配列、配列定数、暗黙の交差、スピル参照と共有式を保持し、展開先の衝突を示して解消後に再展開できる。：`test_office_463_2_dynamic_arrays`](tests-test_office_formula-py--test_office_463_2_dynamic_arrays-70d48f849a.md)

- [名前とLET・LAMBDAを展開し、未知の関数、未確定の外部式や再帰上限をゼロや空欄に置き換えず、編集前の式を残せる。：`test_office_463_3_names_and_lambda`](tests-test_office_formula-py--test_office_463_3_names_and_lambda-544bea2faf.md)

- [同じテーブルを参照する二つの集計を一つのキャッシュで更新し、元範囲・行列・小計・総計・集計方法・並びと展開状態を編集できる。：`test_office_466_1_pivots`](tests-test_office_pivot-py--test_office_466_1_pivots-eadc568438.md)

- [年月と整数でグループ化し、比率・累計・式・表示形式・レポート抽出・スライサー・タイムラインと連動先を変更し、可視明細を確認できる。：`test_office_466_2_pivot_filters`](tests-test_office_pivot-py--test_office_466_2_pivot_filters-f1be8541b8.md)

- [明細の追記と削除で共有キャッシュを再構成し、再集計できない保存値を区別して、配布には選んだ集計値だけを残す。：`test_office_466_3_cache`](tests-test_office_pivot-py--test_office_466_3_cache-0b5a6ffb98.md)

- [シート別に用紙・向き・余白・倍率とページ数・複数範囲・繰り返し見出し・改ページ・中央配置・枠線とページ番号を設定できる。：`test_office_468_1_page_setup`](tests-test_office_print-py--test_office_468_1_page_setup-189b847ebd.md)

- [メモ・スレッド・返信と解決状態を別に保ち、行と列の移動や内部リンクを追跡し、削除前に影響を知らせて外部リンクへの接続を拒否する。：`test_office_468_2_notes`](tests-test_office_print-py--test_office_468_2_notes-191d5aa350.md)

- [A4縦2ページと横1ページのプレビューとPDFで、改ページ・繰り返し見出し・全明細を確認し、権限を再確認して公開部分だけを取得できる。：`test_office_468_3_print_pdf`](tests-test_office_print-py--test_office_468_3_print_pdf-0dd6621a32.md)

- [正負・ゼロ・文字の書式、通貨、和暦、分数、指数、テーマ色と濃淡、基準書式、斜線、結合、縦書き・折返し・縮小を選択範囲で変更できる。：`test_office_464_1_number_and_cell_styles`](tests-test_office_rules-py--test_office_464_1_number_and_cell_styles-a3e9e19022.md)

- [入力時の案内、拒否・警告を編集し、範囲や名前を使う規則と、相対式・重複・上位・色尺度・バー・アイコンの優先順位と停止条件を再現できる。：`test_office_464_2_validation_and_conditions`](tests-test_office_rules-py--test_office_464_2_validation_and_conditions-f13fc99820.md)

- [保護シートのロックされた合計と非表示の式を守り、許されたセル入力だけを反映し、ブック構造・操作制限と文継の認可を区別できる。：`test_office_464_3_protection`](tests-test_office_rules-py--test_office_464_3_protection-b53d95a5d7.md)

- [テーブルの作成・改名・列名変更・明細の追記と削除で、集計行、計算列、当該行、見出し、データ、総計と別シートの参照を更新できる。：`test_office_465_1_structured_table`](tests-test_office_tables-py--test_office_465_1_structured_table-b56800d676.md)

- [値・色・年月日・上位下位・空白で絞り、手動非表示との違いを守りながら、複数列の並べ替え、重複削除と区切り位置を確認できる。：`test_office_465_2_filters`](tests-test_office_tables-py--test_office_465_2_filters-82f5f1e984.md)

- [Excelから文字・式・書式と結合を区別して貼り付け、演算・空白無視・転置・連続入力・候補と可視セル選択を使い、一括操作を取り消して再実行できる。：`test_office_465_3_clipboard`](tests-test_office_tables-py--test_office_465_3_clipboard-581720aeaf.md)

- [移動・改名・複製・削除前に参照元を確認し、空白や引用符を含む名前、内部リンクと、同名のブック定義・シート定義を区別できる。：`test_office_461_2_references`](tests-test_office_workbook-py--test_office_461_2_references-fb9f097f48.md)

- [共有文字列の部分書式・ふりがなと空白・書式だけのセルを残し、全シート取得の権限がない編集者には公開範囲の配布を案内する。：`test_office_461_3_rich_cells`](tests-test_office_workbook-py--test_office_461_3_rich_cells-bb687d765d.md)
