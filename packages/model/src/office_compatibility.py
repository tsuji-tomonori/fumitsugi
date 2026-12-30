"""形式、規格、部品、操作、実機の組み合わせ単位で判定する。"""

import re

from packages.model.src import office_external

OPERATIONS = ("取込", "表示", "作成", "編集", "出力", "再取込")
MODES = ("編集可能", "変更せず保持", "値・画像などに変換", "拒否", "未検証")
REQUIRED = frozenset({"取込", "編集", "出力", "再取込"})
TARGET = {"system": "Windows", "edition": "Microsoft 365", "language": "ja-JP"}
DEPENDENCIES = {
    "externalLink": ("外部ブック", "参照式・外部リンク"),
    "connections": ("接続", "接続先・資格情報"),
    "queryTable": ("クエリ", "外部から更新する表"),
    "model": ("データモデル", "Power Pivot・関係・メジャー"),
    "customXml": ("カスタム XML", "データ連結・クエリ定義"),
    "vbaProject": ("VBA", "マクロ"),
    "oleObject": ("埋め込み", "外部アプリケーション"),
    "slicerCache": ("スライサー", "ピボットの抽出条件"),
    "timelineCache": ("タイムライン", "日付フィルター"),
}
KNOWN = {
    "officeDocument": "本体",
    "worksheet": "シート",
    "table": "テーブル",
    "styles": "スタイル",
    "sharedStrings": "共有文字列",
    "calcChain": "計算順序",
    "sheetMetadata": "動的配列などのセル情報",
    "chart": "グラフ",
    "chartEx": "統計グラフ",
    "chartStyle": "グラフの書式",
    "chartColorStyle": "グラフの配色",
    "slicer": "スライサー",
    "timeline": "タイムライン",
    "drawing": "図",
    "image": "画像",
    "pivotCacheDefinition": "ピボットの集計元",
    "pivotCacheRecords": "ピボットの明細",
    "pivotTable": "ピボット",
    "comments": "コメント・メモ",
    "commentsExtended": "返信",
    "commentsExtensible": "スレッド情報",
    "commentsIds": "コメント番号",
    "people": "校閲者",
    "person": "コメント作成者",
    "threadedComment": "スレッド形式コメント",
    "header": "ヘッダー",
    "footer": "フッター",
    "footnotes": "脚注",
    "endnotes": "文末脚注",
    "numbering": "番号付け",
    "settings": "文書設定",
    "theme": "テーマ",
    "hyperlink": "内部リンク",
    "printerSettings": "印刷環境",
    "core-properties": "文書情報",
    "extended-properties": "統計",
    "custom-properties": "ユーザー設定",
    "thumbnail": "サムネイル",
    "vmlDrawing": "従来の図",
    "fontTable": "フォント一覧",
    "webSettings": "表示設定",
}
NAME = {"xlsx": "Excel", "xltx": "Excel", "docx": "Word", "dotx": "Word"}


def condition(issue, number):
    if issue not in range(455, 483) or number not in {1, 2, 3}:
        raise ValueError("Office の受入条件に該当しません。")
    return f"PUB-{455 + (issue - 455) * 3 + number - 1:03d}"


def identity(fmt, standard, part, operation, environment):
    if operation not in OPERATIONS or standard not in ("Strict", "Transitional"):
        raise ValueError("試験の操作と規格を指定してください。")
    return dict(
        format=fmt,
        standard=standard,
        application=NAME[fmt],
        part=part,
        operation=operation,
        **{k: environment.get(k, "") for k in ("system", "edition", "build", "language")},
    )


def grade(key, samples):
    if key["part"] not in KNOWN or not all(key.values()):
        return "未検証"
    rows = [
        row
        for row in samples
        if all(row.get(k) == v for k, v in key.items() if k != "operation")
        and row.get("source") == "実機"
        and row.get("evidence")
    ]
    candidates = [r for r in rows if r["operation"] == key["operation"]]
    if not candidates or any(row.get("success") is not True for row in rows):
        return "未検証"
    result = candidates[0].get("mode")
    if result not in MODES or any(row.get("mode") != result for row in rows):
        return "未検証"
    trials: dict[tuple, set[str]] = {}
    for row in rows:
        trial = row["evidence"], row.get("id"), row.get("probe")
        trials.setdefault(trial, set()).add(row["operation"])
    if result == "編集可能" and not any(REQUIRED | {key["operation"]} <= seen for seen in trials.values()):
        return "未検証"
    return result


def inventory(pkg):
    kinds: dict[str, set[str]] = {}
    for mapping in pkg.links.values():
        for kind, target in mapping.values():
            if target:
                kinds.setdefault(kind, set()).add(target)
    attached = set().union(*kinds.values())
    dependencies = []
    entries = []
    for part, mime in pkg.types.items():
        if part.endswith(".rels"):
            continue
        for token, (label, impact) in DEPENDENCIES.items():
            if token.casefold() not in ("/" + part + " " + mime).casefold():
                continue
            consumers = [s for s, r in pkg.links.items() if any(name == part for _, name in r.values())]
            destinations = [name for name in consumers if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", name)]
            tree = pkg.trees.get(part)
            refresh = "不明"
            if tree is not None and "refreshOnLoad" in tree.attrib:
                refresh = "起動時更新を停止" if tree.attrib["refreshOnLoad"] in {"1", "true"} else "自動更新なし"
            dependencies.append(dict(kind=label, affects=impact, destinations=destinations, refresh=refresh))
        if part not in attached:
            kinds.setdefault("orphan", set()).add(part)
    for relation, parts in sorted(kinds.items()):
        label = KNOWN.get(relation, "未検証の部品")
        mode = "未検証"
        if pkg.locked:
            mode = "拒否"
        elif relation in KNOWN and (
            pkg.protected
            or pkg.unknown
            or relation in {"printerSettings", "thumbnail", "theme", "fontTable", "webSettings"}
        ):
            mode = "変更せず保持"
        entries.append(dict(kind=label, count=len(parts), mode=mode))
    return {
        "application": NAME[pkg.format],
        "parts_by_type": entries,
        "operations": list(OPERATIONS),
        "dependencies": office_external.explain(pkg, dependencies),
        "environment": "実機の製品名・ビルド・言語は原本から確定できません。実測表で確認してください。",
    }
