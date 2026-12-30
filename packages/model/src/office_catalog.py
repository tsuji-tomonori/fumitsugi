"""操作名、対象、入力欄と関数候補を画面と自動生成ガイドで共有する。"""

from packages.model.src import office_word_catalog
from packages.model.src.office_analysis import SCENARIOS, WATCH
from packages.model.src.office_chart import KINDS
from packages.model.src.office_chartx import SPARKS
from packages.model.src.office_clipboard import PASTE
from packages.model.src.office_drawing import ANCHORS, LAYER, SHAPES
from packages.model.src.office_fields import SWITCH, YES, operation, option
from packages.model.src.office_filter import FILTERS
from packages.model.src.office_functions import CATEGORIES, specifications
from packages.model.src.office_local import EXAMPLE
from packages.model.src.office_notes import NOTES
from packages.model.src.office_pivot_fields import FILTER_ACTIONS
from packages.model.src.office_print import ORIENTATIONS, PAPER_IDS
from packages.model.src.office_rules import FORMATS, OPERATORS, VALIDATION
from packages.model.src.office_tables import ACTIONS

TYPES = {"text": "文字列", "number": "数値", "formula": "数式", "boolean": "真偽値", "blank": "空白"}
METHODS = {"sum": "合計", "average": "平均", "count": "件数", "min": "最小", "max": "最大", "product": "積"}
OPERATOR = option("operator", "比較方法", choices=OPERATORS)
SECOND = option("second", "上限・2番目の式")
RANGE_LABEL = "セル範囲"
ROW = option("row", "行ラベルの列番号", "1")
VALUE = option("value", "集計する列番号", "2")
AGGREGATE = option("aggregate", "集計方法", choices=METHODS)
COLUMN = option("column", "範囲内の列番号（1から）", "1")
VISIBLE = option("visible", "可視セルだけ", choices=YES)

DATA_SOURCE = option("source", "別シートを参照する場合のシート名")
ANCHOR = option("anchor", "位置と大きさ", choices=ANCHORS)
ALT = option("alt", "代替テキスト")
CHART_STYLE = [
    option("color", "色（6桁のRGB）"),
    option("labels", "データラベル", choices=SWITCH),
    option(
        "legend", "凡例", choices={"": "変更しない", "none": "なし", "r": "右", "l": "左", "t": "上", "b": "下"}
    ),
    option("blank", "空白セル", choices={"": "変更しない", "gap": "間隔", "span": "線で結ぶ", "zero": "ゼロ"}),
    option("axisTitle", "数値軸のタイトル"),
    option("min", "下限"),
    option("max", "上限"),
    option("unit", "目盛・区間幅"),
    option(
        "trend",
        "近似曲線",
        choices={
            "": "変更しない",
            "none": "なし",
            "linear": "線形",
            "log": "対数",
            "power": "累乗",
            "exp": "指数",
        },
    ),
    option("error", "固定誤差（0で解除）"),
]

EXCEL = {
    "print": operation(
        "印刷の設定",
        "印刷範囲（複数はカンマ、維持は -）",
        "",
        option("paper", "用紙", choices={k: k for k in PAPER_IDS}),
        option("orientation", "向き", choices=ORIENTATIONS),
        option("margins", "余白（左・右・上・下・ヘッダー・フッター、mm）", "15,15,20,20,8,8"),
        option("scale", "倍率（％）"),
        option("pagesWide", "横のページ数"),
        option("pagesTall", "縦のページ数"),
        option("repeatRows", "繰り返す行（1:2、解除は0）"),
        option("repeatCols", "繰り返す列（A:B）"),
        option("rowBreaks", "指定行の後で改ページ（複数はカンマ、解除は0）"),
        option("colBreaks", "指定列の後で改ページ（列番号、解除は0）"),
        option("horizontalCentered", "水平中央", choices=SWITCH),
        option("verticalCentered", "垂直中央", choices=SWITCH),
        option("gridLines", "枠線", choices=SWITCH),
        option("header", "ヘッダー"),
        option("footer", "フッター（ページは &P、全ページは &N）"),
        option("startPage", "開始番号"),
    ),
    "printPreview": operation("印刷プレビュー・PDF", "印刷範囲（設定済みの範囲は -）", analyze=True),
    "note": operation(
        "セルのメモとコメント", "セル番地", "メモ・コメント・返信", option("action", "操作", choices=NOTES)
    ),
    "annotationImpact": operation("削除する範囲の注記とリンクを確認", RANGE_LABEL, analyze=True),
    "link": operation(
        "ブック内のリンク",
        "リンクを置くセル",
        "移動先のセル（空欄で解除）",
        option("sheet", "別シートへのリンク先"),
    ),
    "moveRange": operation("セルと注記を移動", RANGE_LABEL, "移動先の左上セル"),
    "newChart": operation(
        "グラフを作成",
        "配置範囲（例 E1:L16）",
        "タイトル",
        option("chart", "グラフの種類", choices=KINDS),
        DATA_SOURCE,
        option("range", "見出し行と項目列を含む範囲", "A1:B5"),
        ALT,
        ANCHOR,
        *CHART_STYLE,
    ),
    "chart": operation(
        "グラフの系列と表示を編集",
        "図番号（1から）",
        "タイトル",
        option("series", "系列番号（1から）"),
        DATA_SOURCE,
        option("categories", "項目またはXの範囲"),
        option("values", "値またはYの範囲"),
        option("bubbleSize", "バブルの大きさの範囲"),
        option("label", "系列名"),
        option("axis", "数値軸の番号（1から）"),
        *CHART_STYLE,
    ),
    "spark": operation(
        "スパークラインを編集",
        "表示するセル",
        "数値の範囲",
        option("chart", "種類", choices=SPARKS),
        DATA_SOURCE,
        option("color", "色"),
    ),
    "shape": operation(
        "画像・図形・テキストボックスを追加",
        "配置範囲",
        "図の中の文字、または画像データ",
        option("shape", "図の種類", choices=SHAPES),
        ALT,
        ANCHOR,
        option("fill", "塗りの色"),
        option("line", "線の色"),
        option("rotation", "回転角度"),
        option("color", "文字色"),
        option("size", "文字サイズ"),
    ),
    "drawing": operation(
        "図の移動・固定・重なり順と代替テキスト",
        "図番号（1から）",
        "移動先の範囲",
        ALT,
        option("anchor", "固定先", choices={"": "変更しない", **ANCHORS}),
        option("layer", "重なり順", choices=LAYER),
        option("text", "図の中の文字"),
    ),
    "cell": operation(
        "セルに入力",
        "セル番地",
        "値・数式",
        option("type", "入力形式", choices=TYPES),
        option("recalculate", "手動計算の場合", choices={"": "停止", "yes": "再計算する"}),
        option("warning", "入力規則の警告", choices={"": "確認する", "yes": "警告を確認し保存"}),
    ),
    "recalculate": operation("再計算して集計とグラフを更新", "起点セル"),
    "sheetImpact": operation("シートを参照する箇所を確認", "シート名", analyze=True),
    "sheet": operation(
        "シートを編集",
        "対象のシート名",
        "新しいシート名・移動先の順番（1から）",
        option(
            "action",
            "操作",
            choices={
                "add": "次に追加",
                "rename": "改名",
                "copy": "次に複製",
                "move": "移動",
                "visible": "表示",
                "hidden": "非表示",
                "veryHidden": "再表示を制限",
                "delete": "削除",
            },
        ),
    ),
    "define": operation(
        "名前を定義・変更・削除",
        "名前",
        "参照式（空欄で削除）",
        option("scope", "有効範囲", choices={"book": "ブック全体", "sheet": "選択したシート"}),
    ),
    "format": operation(
        "セルの書式・ロックを編集",
        RANGE_LABEL,
        "表示形式（例　#,##0、ggge年m月d日）",
        option("name", "フォント名"),
        option("sz", "文字サイズ"),
        option("b", "太字", choices=SWITCH),
        option("i", "斜体", choices=SWITCH),
        option("color", "文字色（RGBまたはtheme0〜11）", "006655"),
        option("fill", "塗りつぶし", "theme4"),
        option("tint", "テーマ色の濃淡（−1〜1）"),
        option(
            "border",
            "罫線",
            choices={
                "": "変更しない",
                "thin": "細線",
                "medium": "中線",
                "thick": "太線",
                "double": "二重線",
                "none": "なし",
            },
        ),
        option("line", "罫線色"),
        option(
            "diagonal",
            "斜線",
            choices={"": "変更しない", "up": "右上がり", "down": "右下がり", "both": "交差", "none": "なし"},
        ),
        option(
            "horizontal",
            "配置",
            choices={
                "": "変更しない",
                "left": "左",
                "center": "中央",
                "right": "右",
                "justify": "両端",
                "distributed": "均等",
            },
        ),
        option("textRotation", "文字の角度（縦書きは255）"),
        option("wrapText", "折り返し", choices=SWITCH),
        option("shrinkToFit", "縮小して表示", choices=SWITCH),
        option("base", "基準スタイル番号（0から）"),
        option("locked", "保護時のセルロック", choices=SWITCH),
        option("hidden", "保護時の数式非表示", choices=SWITCH),
    ),
    "merge": operation(
        "セルの結合・解除", RANGE_LABEL, "", option("action", "操作", choices={"merge": "結合", "split": "解除"})
    ),
    "validation": operation(
        "入力規則を編集",
        RANGE_LABEL,
        "条件、候補のカンマ区切り、または =名前",
        option("rule", "種類", choices=VALIDATION),
        OPERATOR,
        SECOND,
        option("blank", "空欄を許可", choices=YES),
        option("promptTitle", "入力時のタイトル"),
        option("prompt", "入力の案内"),
        option("errorTitle", "エラーのタイトル"),
        option("error", "規則違反の案内"),
        option("level", "エラー時", choices={"stop": "拒否", "warning": "警告", "information": "情報"}),
    ),
    "conditional": operation(
        "条件付き書式を編集",
        RANGE_LABEL,
        "比較値・式・件数",
        option("rule", "判定", choices=FORMATS),
        OPERATOR,
        SECOND,
        option("priority", "優先順位（1から）", "1"),
        option("stop", "一致時に以降を停止", choices=YES),
        option("color", "色", "FFCF9E"),
        option("low", "最小値の色", "F5F9FF"),
        option("bottom", "下位の判定", choices=YES),
        option("icons", "アイコン", choices={"3TrafficLights1": "信号", "3Arrows": "矢印", "3Symbols": "記号"}),
    ),
    "newTable": operation(
        "テーブルを作成",
        "見出しと明細の範囲",
        "テーブル名",
        option("style", "組み込みスタイル", "TableStyleMedium2"),
    ),
    "table": operation(
        "テーブルを編集",
        "テーブル名",
        "新しい名前・式・範囲・タブ区切りの1行",
        option("action", "操作", choices=ACTIONS),
        COLUMN,
        AGGREGATE,
    ),
    "filter": operation(
        "抽出と解除",
        "テーブル名または見出しを含む範囲",
        "抽出値・日付（年、年-月、年-月-日）・色・件数",
        COLUMN,
        option("filter", "抽出方法", choices=FILTERS),
    ),
    "sort": operation(
        "並べ替え・重複を削除",
        "テーブル名または明細の範囲",
        "優先順に列番号をカンマ区切り（降順は負数）",
        VISIBLE,
        option("unique", "重複行を削除", choices=YES),
    ),
    "split": operation(
        "区切り位置を確認・分割",
        "1列のセル範囲",
        "",
        option("delimiter", "区切り文字", ","),
        option("destination", "分割先の先頭セル"),
    ),
    "paste": operation(
        "コピーと一括貼り付け",
        "貼り付け先の左上セル",
        "Excelからタブ区切りで貼り付ける内容",
        option("source", "ブック内からコピーする場合の範囲"),
        option("sheet", "コピー元の別シート名"),
        option("mode", "貼り付け方", choices=PASTE),
        option("html", "ExcelのHTML表から読み取る", choices=YES),
        option("transpose", "行列を入れ替える", choices=YES),
        option("skip", "空白を無視", choices=YES),
        VISIBLE,
    ),
    "series": operation("連続データを作成", RANGE_LABEL, "開始値", option("step", "増分", "1"), VISIBLE),
    "suggest": operation("同じ列の入力候補を確認", "セル番地", "先頭の文字", analyze=True),
    "pivotInfo": operation(
        "ピボットの集計元と再集計結果を確認",
        "シート内の集計番号（1から）",
        "",
        COLUMN,
        option("item", "列の値に一致する可視明細を先頭50件まで表示"),
        analyze=True,
    ),
    "newPivot": operation(
        "ピボットテーブルを作成",
        "配置先の左上セル",
        "",
        option("source", "明細のシート名"),
        option("area", "見出しを含む範囲", "A1:C20"),
        ROW,
        VALUE,
        AGGREGATE,
    ),
    "query": operation(
        "ローカル表を結合・集計", "出力範囲（例 H1:I10）", "1行に1手順（空欄で再適用）　" + EXAMPLE
    ),
    "replaceTable": operation(
        "ローカル表を差し替え", "テーブル名", "見出しを含めて同じ行数の明細をタブ区切りで貼り付け"
    ),
    "goal": operation(
        "ゴールシーク",
        "数式のセル",
        "目標値",
        option("input", "変更する入力セル", "A2"),
        option("limit", "試行回数の上限（1〜100）", "50"),
    ),
    "scenario": operation(
        "シナリオを保存・復元",
        "シナリオ名",
        "保存する入力セル（例 A1,A2）",
        option("action", "操作", choices=SCENARIOS),
    ),
    "sensitivity": operation(
        "感度表（データテーブル）",
        "出力先の左上",
        "計算する数式のセル",
        option("row", "横方向の入力セル", "A1"),
        option("rowValues", "横に並べる入力値", "500,700"),
        option("column", "縦方向の入力セル", "A2"),
        option("columnValues", "縦に並べる入力値", "3,4"),
    ),
    "watch": operation("式と値をウォッチ", "セル", "", option("action", "操作", choices=WATCH)),
    "diagnose": operation("式の確認・参照追跡・ウォッチ", "セル", analyze=True),
    "pivot": operation(
        "ピボットテーブルを組み替え",
        "シート内の集計番号（1から）",
        "",
        option("row", "行ラベルの列番号（複数はカンマ、解除は0）"),
        option("col", "列ラベルの列番号"),
        VALUE,
        option("aggregate", "集計方法", choices={"": "変更しない", **METHODS}),
        option("source", "集計元を変更するシート名"),
        option("area", "集計元の範囲またはテーブル名"),
        option(
            "sort",
            "並び順",
            choices={"": "変更しない", "ascending": "昇順", "descending": "降順", "manual": "手動"},
        ),
        option("subtotal", "小計", choices=SWITCH),
        option("expanded", "展開", choices=SWITCH),
        option("rowGrandTotals", "行の総計", choices=SWITCH),
        option("colGrandTotals", "列の総計", choices=SWITCH),
        option("label", "表示名"),
        option("numberFormat", "値の表示形式"),
        option(
            "show",
            "表示方法",
            choices={
                "": "変更しない",
                "normal": "通常",
                "percentOfTotal": "総計に対する割合",
                "percentOfRow": "行内の比率",
                "percentOfCol": "列内の比率",
                "runTotal": "累計",
            },
        ),
    ),
    "pivotFilter": operation(
        "ピボットのグループ・抽出・計算フィールド",
        "シート内の集計番号（1から）",
        "内容（選択値、開始日と終了日、開始値・終了値・間隔をカンマ区切り、または計算式）",
        option("action", "操作", choices=FILTER_ACTIONS),
        COLUMN,
        option("label", "計算フィールド名"),
        option("links", "連動先の集計名をカンマ区切り"),
    ),
}


def functions():
    specs = specifications()
    category = {name: group for group, entries in CATEGORIES.items() for name in entries.split()}
    return [
        dict(
            name=name,
            group=category.get(name, "式の構文"),
            arguments=list(specs[name]) if name in specs else [],
            note="文継の計算対象。Excelでの検証範囲は操作ガイドを確認してください。"
            if name in specs
            else "未検証の関数です。値に置き換えずExcelで計算してください。",
        )
        for name in sorted(specs.keys() | category.keys())
    ]


def catalog(book):
    if not book:
        return {"commands": dict(office_word_catalog.groups())}
    items = {}
    for issue, label, names in (
        (461, "セル・シート", "cell sheetImpact sheet define"),
        (462, "再計算", "recalculate"),
        (464, "書式・入力規則", "format merge validation conditional"),
        (465, "テーブル・データ操作", "newTable table filter sort split paste series suggest"),
        (466, "ピボット", "pivotInfo newPivot pivot pivotFilter"),
        (467, "グラフ・図形", "newChart chart spark shape drawing"),
        (468, "メモ・印刷", "note annotationImpact link moveRange print printPreview"),
        (469, "ローカルデータ", "query replaceTable"),
        (470, "分析・数式検証", "goal scenario sensitivity watch diagnose"),
    ):
        for kind in names.split():
            items[kind] = EXCEL[kind] | {"group": label, "issue": issue}
    return {"commands": items, "functions": functions()}
