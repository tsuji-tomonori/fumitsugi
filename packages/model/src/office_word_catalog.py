"""文書編集の操作、対象範囲と入力欄。"""

from packages.model.src import office_bibliography as bibliography
from packages.model.src import (
    office_equation,
    office_footnotes,
    office_form,
    office_media,
    office_merge,
    office_proof,
    office_protection,
    office_recipients,
    office_shapes,
    office_word_chart,
    office_word_paste,
)
from packages.model.src import office_japanese as ja
from packages.model.src import office_outline as outline
from packages.model.src import office_references as ref
from packages.model.src import office_sections as sections
from packages.model.src import (
    office_table_style as table_style,
)
from packages.model.src import (
    office_table_text as table_text,
)
from packages.model.src import office_tracking as track
from packages.model.src import office_typography as typography
from packages.model.src import (
    office_word_table as tables,
)
from packages.model.src.office_drawing import LAYER
from packages.model.src.office_fields import SWITCH, YES, operation, option
from packages.model.src.office_print import ORIENTATIONS, PAPER_IDS

OLD = option("old", "変更前の語句")
AUTHOR = option("author", "変更者で絞り込み")
CATEGORY = option("category", "種類で絞り込み", choices={"": "すべて", **track.CATEGORIES})
CHANGE_ID = "変更番号（複数はカンマ）、段落範囲 P1:3 または * で全件"
SPAN = option("span", "文字範囲（1:3は先頭3文字、空欄は段落全体）")
DIRECT = [
    option("action", "操作", choices=typography.ACTIONS),
    option("from", "コピー元の段落番号または段落/文字範囲", "1/2:4"),
]
FORMAT_TARGET = "段落番号・範囲またはスタイル識別子"


def selection(key, label, choices):
    return option(key, label, choices={"": "変更しない", **choices})


PLACEMENT = [
    option("name", "図の名前"),
    option("alt", "代替テキスト"),
    selection("wrap", "文字列の折り返し", office_media.WRAP),
    option("fixed", "ページ内で位置を固定", choices=SWITCH),
    option("x", "横位置（mm）"),
    option("y", "縦位置（mm）"),
    option("width", "幅（mm）"),
    option("height", "高さ（mm）"),
    option("ratio", "縦横比を固定", choices=SWITCH),
    option("gap", "本文からの距離（mm）"),
    option("rotate", "回転角度（度）"),
]
CROP = option("crop", "トリミング（左・上・右・下の%）", "0,5,0,5")
INSIDE = [
    selection("align", "文字揃え", typography.ALIGN),
    option("east", "和文フォント"),
    option("size", "文字サイズ（pt）"),
    option("color", "文字色（RGB）"),
    option("b", "太字", choices=SWITCH),
    option("i", "斜体", choices=SWITCH),
]
WORD = {
    "bibliography": operation(
        "Wordの引用元・引用形式",
        "出典タグ（例 Guide、形式だけなら -）",
        "題名",
        option("action", "操作", choices=bibliography.ACTION),
        option("author", "著者・団体名"),
        option("year", "年"),
        option("pages", "収録ページ"),
        selection("style", "文書の引用形式", bibliography.NAMES),
    ),
    "cite": operation(
        "引用・文献一覧",
        "段落番号（文献一覧は空の段落）",
        "登録済み出典のタグ",
        option("action", "操作", choices=bibliography.CITE),
        option("pages", "引用ページ", "12"),
    ),
    "equation": operation(
        "数式を挿入",
        "段落番号",
        "式本体・分子・行列（列はタブ、行は改行）",
        option("type", "種類", choices=office_equation.KINDS),
        option("lower", "下付き・分母・下限"),
        option("upper", "上付き・根指数・上限"),
    ),
    "mathPart": operation("数式の要素を編集", "数式番号", "新しい値・文字", option("item", "要素番号", "1")),
    "mathPicture": operation("数式を画像に変換", "数式番号"),
    "footnote": operation(
        "脚注・文末脚注を挿入", "段落番号", "注の本文", option("type", "注の種類", choices=office_footnotes.KINDS)
    ),
    "editFootnote": operation(
        "注記の編集・移動・相互参照",
        "注の一覧番号",
        "編集後の本文",
        option("action", "操作", choices=office_footnotes.METHOD),
        option("to", "移動先または参照を追加する段落番号"),
    ),
    "noteLayout": operation(
        "注番号・区切り線",
        "節番号",
        "区切り線に使う文字",
        option("type", "対象", choices=office_footnotes.KINDS),
        option("restart", "番号の振り直し", choices=office_footnotes.RESTART),
        option("number", "番号の形式", choices=sections.NUMBER),
        option("start", "開始番号", "1"),
        option("separator", "文書全体の区切り線", choices=office_footnotes.SEPARATOR),
    ),
    "picture": operation(
        "画像を挿入・差し替え",
        "挿入先の段落番号または差し替える図番号",
        "",
        option("action", "操作", choices={"add": "挿入", "replace": "差し替え"}),
        *PLACEMENT,
        CROP,
    ),
    "placement": operation(
        "図の配置・サイズ・トリミング", "図番号", "", option("paragraph", "移動先の段落番号"), *PLACEMENT, CROP
    ),
    "wordShape": operation(
        "図形・テキストボックス・コネクタ",
        "段落番号",
        "図形内の文字",
        option("shape", "図形", choices=office_shapes.PRESET),
        *PLACEMENT,
        option("fill", "塗り（RGB）"),
        option("line", "線の色（RGB）"),
        option("from", "接続元の図番号"),
        option("to", "接続先の図番号（接続図にまとめます）"),
        *INSIDE,
    ),
    "shapeText": operation(
        "図の文字と書式",
        "図番号",
        "変更後の文字（空欄で書式のみ）",
        option("item", "図の中の番号", "1"),
        option("paragraph", "図形内の段落番号", "1"),
        *INSIDE,
    ),
    "alignShapes": operation(
        "整列・グループ化",
        "図番号をカンマ区切りで指定",
        "",
        option("action", "操作", choices=office_shapes.ALIGN),
        option("name", "グループ名"),
    ),
    "wordLayer": operation("図の重なり順", "図番号", "", option("layer", "順序", choices=LAYER)),
    "wordChart": operation(
        "グラフの挿入・静止画の選択",
        "段落番号",
        "見出しを含むタブ区切りの表（先頭列は項目）",
        option("mode", "保存方法", choices=office_word_chart.MODES),
        option("chart", "グラフの種類", choices=office_word_chart.KINDS),
        option("title", "タイトル"),
        option("legend", "凡例", choices={"b": "下", "t": "上", "l": "左", "r": "右", "none": "なし"}),
        option("dataTable", "グラフにデータテーブルを表示", choices=YES),
        option("alt", "代替テキスト"),
    ),
    "chartData": operation("グラフの内部ブック・系列を確認", "図番号", analyze=True),
    "wordSeries": operation(
        "グラフの元データを編集",
        "図番号",
        "新しい値または式",
        option("sheet", "シート名（空欄は先頭）"),
        option("cell", "内部ブックのセル", "B3"),
        option("type", "入力する種類", choices={"number": "数値", "text": "文字列", "formula": "数式"}),
    ),
    "wordTable": operation(
        "Word表を挿入・入れ子にする",
        "直前の段落番号または表番号/セル（例 1/B2）",
        "各行の値（空白の表は行・列数で指定）",
        option("rows", "行数", "2"),
        option("cols", "列数", "2"),
        option("separator", "列を区切る文字", choices=tables.SEPARATORS),
    ),
    "tableText": operation(
        "Word表のセル・計算",
        "表番号/セル（例 1/C2）",
        "セルの段落または式（例 =SUM(ABOVE)）",
        option("action", "操作", choices=tables.MODES),
        option("paragraph", "セル内の段落番号", "1"),
    ),
    "tableStructure": operation(
        "Word表の行・列・結合・分割",
        "表番号/セル範囲（例 1/A1:B2）",
        "",
        option("action", "操作", choices=tables.MODIFY),
        option("after", "選択位置の後に挿入", choices=YES),
        option("to", "移動後の行・列番号"),
        option("rows", "分割後の行数"),
        option("cols", "分割後の列数"),
        option("numeric", "選択範囲の左端を数値順にする", choices=YES),
        option("desc", "降順", choices=YES),
    ),
    "tableStyle": operation(
        "Word表の書式・繰り返し見出し",
        "表番号または表番号/セル範囲",
        "",
        option("style", "表スタイル（解除は -）", "TableGrid"),
        selection("layout", "列幅", table_style.LAYOUT),
        option("widths", "各列の幅（mm）", "30,70,50"),
        option("equal", "列を均等に配分", choices=YES),
        selection("wrap", "回り込み", table_style.WRAP),
        option("x", "横位置（mm）"),
        option("y", "縦位置（mm）"),
        option("space", "本文からの距離（mm）"),
        option("headers", "先頭から繰り返す行数"),
        option("split", "行の途中で改ページ", choices=SWITCH),
        option("height", "行高（mm）"),
        option("rule", "行高の設定", choices={"atLeast": "最小", "exact": "固定", "auto": "自動"}),
        option("padding", "上・右・下・左の内側余白（mm）", "1,2,1,2"),
        selection("align", "横位置", table_style.ALIGN),
        selection("valign", "縦位置", table_style.VALIGN),
        selection("direction", "文字の方向", table_style.DIRECTION),
        option("fill", "網掛け（RGB）"),
        option("edges", "罫線を引く辺", "top,bottom,left,right"),
        selection("line", "罫線の種類", table_style.LINE),
        option("weight", "太さ（1/8pt）"),
        option("color", "線の色（RGB）"),
    ),
    "convertTable": operation(
        "Word表と文字列の変換",
        "表番号または段落範囲",
        "",
        option("mode", "変換", choices=table_text.CONVERT),
        option("separator", "区切り", choices=tables.SEPARATORS),
    ),
    "bookmark": operation(
        "ブックマーク", "段落番号", "ブックマークの名前", option("action", "操作", choices=ref.BOOKMARK), SPAN
    ),
    "hyperlink": operation(
        "リンクを追加",
        "末尾に追加する段落番号",
        "表示文字列",
        option("url", "#ブックマーク名 または HTTPS URL（接続なし）"),
    ),
    "reference": operation(
        "相互参照・日付・ページ番号",
        "段落番号",
        "更新するまでの表示",
        option("type", "種類", choices=ref.REFERENCES),
        option("name", "参照先のブックマーク名"),
        option("lock", "更新をロック", choices=YES),
    ),
    "contents": operation(
        "目次・図表目次・索引を挿入",
        "空の段落番号",
        "",
        option("type", "種類", choices=ref.CONTENTS),
        option("level", "目次の深さ", "3"),
        option("name", "図表のラベル", "表"),
    ),
    "caption": operation(
        "図表番号を挿入", "空の段落番号", "説明", option("name", "ラベル", "表"), option("mark", "ブックマーク名")
    ),
    "indexEntry": operation("索引に用語を登録", "段落番号", "用語"),
    "updateFields": operation(
        "目次・フィールドの更新",
        "フィールド番号・範囲（全部は *）",
        "",
        option("date", "日付を更新する場合のみ指定", "2026-12-30"),
    ),
    "lockField": operation(
        "フィールドのロック", "フィールド番号", "", option("lock", "操作", choices={"1": "ロック", "0": "解除"})
    ),
    "numbering": operation(
        "箇条書き・段落番号・見出し番号",
        "段落番号・範囲",
        "",
        option("action", "操作", choices=outline.LIST_ACTION),
        option("format", "新規リストの書式", choices=outline.FORMATS),
        option("headings", "見出しに連結", choices=YES),
        option("level", "階層（1〜9、空欄は見出しに合わせる）"),
        option("id", "継続するリスト番号（空欄は直前）"),
        option("start", "開始番号"),
    ),
    "chapter": operation(
        "章の移動・複製・削除",
        "見出しの段落番号",
        "",
        option("action", "操作", choices=outline.CHAPTER),
        option("before", "挿入先の段落の直前（空欄は末尾）"),
    ),
    "printPreview": operation("印刷プレビュー・PDF", "段落範囲（文書全体は -）", analyze=True),
    "paragraph": operation("段落を編集", "段落番号", "本文"),
    "japanese": operation(
        "和文の段落組版",
        "段落範囲",
        "",
        option("kinsoku", "禁則処理", choices=SWITCH),
        option("overflowPunct", "句読点のぶら下げ", choices=SWITCH),
        option("autoSpaceDE", "和文と英字の間隔", choices=SWITCH),
        option("autoSpaceDN", "和文と数字の間隔", choices=SWITCH),
        option("wordWrap", "英単語の途中で折り返す", choices=SWITCH),
        option("snapToGrid", "グリッドに合わせる", choices=SWITCH),
    ),
    "pageGrid": operation(
        "文字数と行数",
        "節番号",
        "",
        option("action", "操作", choices={"set": "設定", "clear": "解除"}),
        option("chars", "1行の文字数", "40"),
        option("lines", "1ページの行数", "36"),
        option("base", "既定の文字サイズ（1/2 pt）", "21"),
    ),
    "ruby": operation(
        "ルビ・親文字を編集",
        "段落番号",
        "読み",
        SPAN,
        option("action", "操作", choices=ja.RUBY),
        option("index", "変更するルビの順番", "1"),
        option("base", "変更後の親文字"),
        option("align", "配置", choices=ja.ALIGNMENTS),
        option("size", "ルビのサイズ（1/2 pt）", "11"),
        option("raise", "ルビの位置（1/2 pt）", "22"),
    ),
    "eastAsian": operation(
        "縦中横・圏点・組み文字",
        "段落番号",
        "",
        SPAN,
        selection("em", "傍点の種類", ja.EMPHASIS),
        option("width", "文字幅（%）"),
        option("vertical", "縦中横", choices=SWITCH),
        option("compress", "文字を圧縮", choices=SWITCH),
        option("combine", "組み文字", choices=SWITCH),
        option("brackets", "括弧", choices=ja.COMBINATION),
    ),
    "sectionBreak": operation(
        "節・ページ・段の区切り",
        "区切りを入れる段落の番号",
        "",
        option("break", "区切り", choices=sections.BREAKS),
    ),
    "pageSetup": operation(
        "節の用紙・余白・段組み",
        "節番号",
        "",
        selection("paper", "用紙", {k: k for k in PAPER_IDS}),
        selection("orientation", "用紙の向き", ORIENTATIONS),
        selection("direction", "文字の方向", sections.DIRECTION),
        *(
            option(k, label + "（mm）")
            for k, label in zip(
                sections.MARGINS,
                ("上余白", "右余白", "下余白", "左余白", "綴じ代", "ヘッダー", "フッター"),
                strict=True,
            )
        ),
        option("columns", "段数", "2"),
        option("gap", "段間隔（mm）"),
        option("separator", "段の境界線", choices=SWITCH),
        option("mirror", "見開き（文書全体）", choices=SWITCH),
        option("first", "先頭ページを別指定", choices=SWITCH),
        option("even", "奇偶別（文書全体）", choices=SWITCH),
        selection("number", "ページ番号", sections.NUMBER),
        option("start", "開始番号（連続は -）"),
        option("lines", "行番号の間隔（なしは0）"),
        selection(
            "pageBorder", "ページ罫線", {"single": "実線", "double": "二重", "dotted": "点線", "none": "解除"}
        ),
    ),
    "header": operation(
        "ヘッダー・フッター・透かし",
        "節番号",
        "内容（ページ番号 {PAGE}、全ページ数 {NUMPAGES}、節内のページ数 {SECTIONPAGES}）",
        option("story", "欄", choices=sections.STORIES),
        option("placement", "対象", choices=sections.PLACEMENT),
        option(
            "action",
            "操作",
            choices={
                "set": "置き換え",
                "unlink": "前節と連動を解除",
                "inherit": "前節と連動",
                "blank": "空欄にする",
            },
        ),
        option("align", "位置", choices={"center": "中央", "left": "左", "right": "右"}),
        option("watermark", "透かし文字"),
    ),
    "font": operation(
        "文字の書式・コピー",
        FORMAT_TARGET,
        "",
        SPAN,
        *DIRECT,
        option("east", "和文フォント", "游明朝"),
        option("latin", "欧文フォント", "Calibri"),
        selection("theme", "テーマのフォント", typography.THEME),
        option("size", "サイズ（pt）", "10.5"),
        option("color", "色（RGB）", "16345A"),
        option("b", "太字", choices=SWITCH),
        option("i", "斜体", choices=SWITCH),
        option("strike", "取り消し線", choices=SWITCH),
        selection("u", "下線", typography.UNDERLINE),
        selection("vertAlign", "文字位置", typography.BASELINE),
        selection("highlight", "マーカー", typography.HIGHLIGHT),
        option("spacing", "文字間隔（pt）"),
        option("width", "文字幅（%）"),
        option("shading", "網掛け（RGB）"),
        selection("border", "罫線", typography.BORDERS),
        option("borderSize", "太さ（1/8 pt）"),
        option("borderColor", "罫線の色（RGB）"),
    ),
    "paragraphFormat": operation(
        "段落の配置・インデント・タブ",
        FORMAT_TARGET,
        "",
        *DIRECT,
        selection("align", "配置", typography.ALIGN),
        option("left", "左インデント（pt）"),
        option("right", "右インデント（pt）"),
        option("firstLine", "字下げ（pt）"),
        option("hanging", "ぶら下げ（pt）"),
        option("before", "段落前（pt）"),
        option("after", "段落後（pt）"),
        option(
            "lineRule", "行間の単位", choices={"auto": "倍数", "exact": "固定値（pt）", "atLeast": "最小値（pt）"}
        ),
        option("line", "行間"),
        option("tabs", "タブ（位置pt/配置/リーダー。解除は -）", "72/left/dot,144/right/hyphen"),
        option("keepNext", "次段落と分離しない", choices=SWITCH),
        option("keepLines", "段落内で分割しない", choices=SWITCH),
        option("widowControl", "孤立行を防ぐ", choices=SWITCH),
        option("pageBreakBefore", "段落前で改ページ", choices=SWITCH),
    ),
    "style": operation(
        "スタイルの管理・適用",
        FORMAT_TARGET,
        "適用する識別子または作成時の表示名",
        option("action", "操作", choices=typography.STYLE_ACTIONS),
        option("type", "種類", choices={"paragraph": "段落", "character": "文字"}),
        SPAN,
        option("basedOn", "基準の識別子（解除は -）", "Normal"),
        option("next", "次の段落の識別子", "Normal"),
        option("level", "見出し階層（本文は0）"),
    ),
    "formatInfo": operation("書式の混在と継承を確認", "段落範囲", "", SPAN, analyze=True),
    "append": operation(
        "次に段落・見出しを追加", "段落番号", "追加する本文", option("level", "見出しの階層（本文は0）", "0")
    ),
    "comment": operation("コメントを追加", "段落番号", "コメント本文", SPAN),
    "reply": operation("コメントに返信", "コメント番号", "返信本文"),
    "resolve": operation("コメントを解決", "コメント番号"),
    "reopen": operation("コメントを再開", "コメント番号"),
    "propose": operation(
        "挿入・削除・修正を提案", "段落番号", "変更後の語句（空欄で削除、変更前が空欄なら末尾に追加）", OLD
    ),
    "trackMove": operation("移動を提案", "移動元の段落番号", "", SPAN, option("to", "末尾に移動する段落番号")),
    "trackFormat": operation("書式変更を提案", "段落番号", "", SPAN, *INSIDE[1:]),
    "trackRow": operation(
        "Word表の行変更を提案",
        "表番号/セル",
        "次の行に挿入する値をタブ区切りで指定",
        option("action", "操作", choices={"ins": "行の追加", "del": "行の削除"}),
    ),
    "reviewInfo": operation("未処理の変更を絞り込み", CHANGE_ID, "", AUTHOR, CATEGORY, analyze=True),
    "compare": operation(
        "別の版と比較・提案を統合",
        "段落範囲または * で全体",
        "",
        option("label", "変更者の記録がない場合の表示名"),
    ),
    "accept": operation("変更を採用", CHANGE_ID, "", AUTHOR, CATEGORY),
    "reject": operation("変更を却下", CHANGE_ID, "", AUTHOR, CATEGORY),
    "addControl": operation(
        "申請書の入力欄を作成",
        "追加する段落番号",
        "項目の名前",
        option("type", "入力の種類", choices=office_form.KINDS),
        option("required", "記入を必須にする", choices=YES),
        option("prompt", "初期表示"),
        option("lock", "ロック", choices=office_form.LOCKS),
        option("list", "ドロップダウンの選択肢（改行区切り）"),
    ),
    "control": operation(
        "入力欄に記入",
        "入力欄の識別子",
        "記入値（繰り返し項目は改行区切り）",
        option("b", "リッチテキストの太字", choices=SWITCH),
        option("i", "斜体", choices=SWITCH),
        option("color", "文字色（RGB）"),
        option("size", "文字サイズ（pt）"),
    ),
    "controlImage": operation("画像欄に記入", "入力欄の識別子"),
    "restrict": operation(
        "編集を制限（解除はWordで操作）",
        "読み取り専用の例外段落範囲、その他は -",
        "",
        option("type", "許可する操作", choices=office_protection.MODES),
    ),
    "saveTemplate": operation(
        "記入値を除いたひな形を作成", "文書全体 *", "ひな形名", option("version", "版番号"), analyze=True
    ),
    "mergeFields": operation(
        "差し込みひな形の本文を作成",
        "基準の段落番号",
        "本文（項目は {{氏名}} のように記入、改行で別段落）",
        option("action", "挿入位置", choices={"new": "段落の後", "replace": "段落を置き換える"}),
        example=office_merge.LETTER,
    ),
    "mailMerge": operation(
        "宛先を差し込んで印刷",
        "ひな形の段落範囲または * で本文全体",
        "項目名=列名|表示方法（1行に1組、同じ名前の文字列は指定不要）",
        option("type", "宛先データ", choices=office_recipients.SOURCES),
        option("document", "公開文書のID"),
        option("version", "現在の公開版ID（空欄で最新）"),
        option("table", "文継の表名"),
        option("sheet", "シート名"),
        option("area", "列名行を含む範囲", "A1:H6"),
        option("encoding", "CSVの文字コード", choices={"utf-8-sig": "UTF-8", "cp932": "Windows 日本語"}),
        option("records", "明細番号（先頭データ行が1、カンマ区切り、全件は *）", "1,2,4"),
        option("where", "絞り込む列名"),
        option("equals", "絞り込む値（完全一致）"),
        option("sort", "並べ替える列名（文字順）"),
        option("order", "並べる順序", choices=office_recipients.ORDER),
        option("unique", "重複を調べる列名（空欄で行全体）"),
        option("duplicates", "重複の処理", choices=office_recipients.DUPLICATES),
        option("layout", "用紙・配置", choices=office_merge.LAYOUTS),
        option("output", "出力形式", choices=office_merge.OUTPUTS),
        option("bundle", "出力単位", choices=office_merge.BUNDLES),
        analyze=True,
        example=office_merge.EXAMPLE,
    ),
    "proofread": operation(
        "日本語校正と文字数",
        "段落範囲または * で本文全体",
        "追加の用語辞書（置換前と置換後をタブ区切りで1行に1組）",
        analyze=True,
    ),
    "proofChange": operation(
        "校正候補の反映・無視",
        "段落番号（無視の解除は *）",
        "追加の用語辞書",
        option("action", "操作", choices=office_proof.CHOICES),
        option("key", "候補の識別子"),
        option("scope", "校正した段落範囲"),
    ),
    "accessibility": operation("見出し順・代替テキスト・表見出しの点検", "文書全体 *", analyze=True),
    "wordPaste": operation(
        "Wordから貼り付け",
        "貼付先の段落番号",
        "貼り付ける本文（表示中の段落を選んで Ctrl＋V）",
        option("mode", "書式", choices=office_word_paste.MODE),
        option("action", "挿入位置", choices=office_word_paste.ACTIONS),
    ),
    "replace": operation(
        "検索・置換",
        "段落範囲（1:10）または * で全体",
        "置換後の語句（空欄で削除、^p 段落・^l 改行・^t タブ）",
        option("old", "検索語句（^p 段落・^l 改行・^t タブ）"),
        option("style", "段落スタイル"),
        option("b", "太字に一致", choices=SWITCH),
        option("i", "斜体に一致", choices=SWITCH),
        option("east", "和文フォント"),
        option("color", "文字色（RGB）"),
        option("width", "全角・半角をまとめる", choices=YES),
        option("kana", "ひらがな・カタカナをまとめる", choices=YES),
        option("case", "英字の大小をまとめる", choices=YES),
        option("wildcard", "ワイルドカード", choices=YES),
    ),
    "markdown": operation(
        "Markdownで編集・書き出し",
        "段落範囲（1:10）",
        "「原文と欠落箇所を確認」で読み込んだ本文（段落は空行で区切ります）",
    ),
}


def groups():
    for issue, label, names in (
        (471, "本文・Markdown", "paragraph append markdown"),
        (472, "書式・スタイル", "font paragraphFormat style formatInfo"),
        (473, "日本語の組版", "japanese pageGrid ruby eastAsian"),
        (474, "用紙・ページ", "sectionBreak pageSetup header printPreview"),
        (
            475,
            "見出し・番号・参照",
            "numbering chapter bookmark hyperlink reference contents caption indexEntry updateFields lockField",
        ),
        (476, "表", "wordTable tableText tableStructure tableStyle convertTable"),
        (
            477,
            "画像・図形・グラフ",
            "picture placement wordShape shapeText alignShapes wordLayer wordChart chartData wordSeries",
        ),
        (
            478,
            "コメント・校閲",
            "comment reply resolve reopen propose trackMove trackFormat trackRow reviewInfo compare accept reject",
        ),
        (
            479,
            "注・出典・数式",
            "footnote editFootnote noteLayout bibliography cite equation mathPart mathPicture",
        ),
        (480, "検索・校正・貼り付け", "replace proofread proofChange accessibility wordPaste"),
        (481, "申請書・テンプレート", "addControl control controlImage restrict saveTemplate"),
        (482, "差し込み印刷", "mergeFields mailMerge"),
    ):
        for kind in names.split():
            yield kind, WORD[kind] | {"group": label, "issue": issue}
