"""旅費業務の独立した期待式と版・描画・証跡の照合。製品計算コードを利用しない。"""

import json
import math
import re
from pathlib import Path

FIXTURE = Path("tests/e2e/native_travel_fixture.json")
CASES = ["travel-parent", "travel-independent"]
NAVY = ["double", "3px", "rgb(34, 51, 102)"]
GRAY = ["dotted", "1px", "rgb(128, 128, 128)"]
CAPTION = {"kind": "svg-double", "color": "#223366", "outer": 6, "mask": 4, "inner": 2}
STAGES = [
    "markdown-convert",
    "borders",
    "merge-title",
    "formula-copy",
    "pivot-preview",
    "chart-preview",
    "personal-draft",
    "initial-published",
    "device",
    "pending-old",
    "reject-diff",
    "rejected-old",
    "approve-diff",
    "updated-published",
    "search-current",
    "exact-citation",
    "pivot-citation",
    "pivot-search",
    "old-archive",
    "immediate-published",
]


def expected(fixture, revised=False):
    rows = [list(row) for row in fixture["rows"]]
    if revised:
        rows[2][2] = fixture["revisedQuantity"]
    amounts, departments, months, cross = [], {}, {}, {}
    for department, month, quantity, price in rows:
        amount = quantity * price
        amounts.append(amount)
        departments[department] = departments.get(department, 0) + amount
        months[month] = months.get(month, 0) + amount
        key = department + "/" + month
        cross[key] = cross.get(key, 0) + amount
    return {
        "rows": rows,
        "amounts": amounts,
        "departments": departments,
        "months": months,
        "cross": cross,
        "total": sum(amounts),
    }


def require(condition, message):
    if not condition:
        raise ValueError("旅費業務証跡: " + message)


def exact(left, right):
    return json.dumps(left, ensure_ascii=False, sort_keys=True, allow_nan=False) == json.dumps(
        right, ensure_ascii=False, sort_keys=True, allow_nan=False
    )


def fields(value, names):
    require(isinstance(value, dict) and set(value) == set(names.split()), "証跡の欠落・余剰項目があります。")


def stored(receipt, values):
    require(
        exact(
            receipt,
            {
                "formulas": [f"=C{row}*D{row}" for row in (2, 3, 4)],
                "amounts": values["amounts"],
                "sourceRange": "A1:E4",
                "mergedCaption": "A11:E11",
            },
        ),
        "式の参照・金額・範囲・結合が一致しません。",
    )


def drawn(receipt, values, version):
    fields(receipt, "revision drawnBorders marks pivotMatrix")
    require(receipt["revision"] == version, "描画版が一致しません。")
    require(receipt["drawnBorders"] == {"navy": NAVY, "gray": GRAY, "caption": CAPTION}, "罫線が失われています。")
    matrix = receipt["pivotMatrix"]
    require(
        isinstance(matrix, list)
        and len(matrix) == 4
        and all(
            isinstance(line, list) and len(line) == 4 and all(isinstance(item, str) for item in line)
            for line in matrix
        )
        and len({line[0] for line in matrix[1:]}) == 3,
        "集計行列に欠落・重複があります。",
    )
    require(matrix[0][0] == "行項目" and matrix[0][-1].startswith("総計 / 合計"), "集計見出しが一致しません。")
    months = []
    for text in matrix[0][1:-1]:
        match = re.fullmatch(r"text:(\S+) / 合計 E 金額", text)
        require(match is not None, "月項目が一致しません。")
        months.append(match[1])
    require(set(months) == set(values["months"]) and len(months) == len(set(months)), "月の重複または欠落。")
    rows = dict((line[0], line[1:]) for line in matrix[1:])
    target = {
        "text:" + dept: [
            str(values["cross"][dept + "/" + month]) if dept + "/" + month in values["cross"] else "該当なし"
            for month in months
        ]
        + [str(amount)]
        for dept, amount in values["departments"].items()
    } | {"総計": [str(values["months"][month]) for month in months] + [str(values["total"])]}
    require(rows == target, "古い集計、誤った月・部署集計または総計です。")
    marks = receipt["marks"]
    require(
        isinstance(marks, list)
        and all(isinstance(mark, str) for mark in marks)
        and len(marks) == len(values["departments"]),
        "グラフ系列数が一致しません。",
    )
    expected_marks = [f"部署金額 / text:{dep}: {amount} 円" for dep, amount in values["departments"].items()]
    require(sorted(marks) == sorted(expected_marks), "グラフの値が集計結果と一致しません。")


def check_measurements(measurements, checkout=Path("."), *, cases=None):
    fixtures = json.loads((checkout / FIXTURE).read_text("utf-8"))
    require(
        isinstance(fixtures, list)
        and len(fixtures) == 2
        and [(f["id"], f["width"]) for f in fixtures] == [("parent", 1280), ("independent", 320)],
        "固定シナリオ原本不一致。",
    )
    cases = CASES if cases is None else list(cases)
    require(bool(cases) and cases == [case for case in CASES if case in cases], "検証対象のシナリオ指定不正。")
    require(
        isinstance(measurements, list) and [receipt["case"] for receipt in measurements] == cases,
        "シナリオの欠落・重複・順序不一致。",
    )
    chosen = [fixture for fixture in fixtures if "travel-" + fixture["id"] in cases]
    for receipt, fixture in zip(measurements, chosen, strict=True):
        fields(
            receipt,
            "case width document touchEmulated physicalDevice stages horizontal oldVersion newVersion old new "
            "firstStored newStored archiveStored oldDraw pendingDraw rejectedDraw newDraw search citation "
            "aggregateCitation aggregateSearch immediate revoked",
        )
        fields(receipt["horizontal"], "scroll content viewport")
        fields(receipt["search"], "document revision")
        fields(receipt["immediate"], "revision total")
        fields(receipt["citation"], "document revision row column")
        width = fixture["width"]
        mobile = width != 1280
        require(
            type(receipt["width"]) is int
            and receipt["width"] == width
            and receipt["touchEmulated"] is mobile
            and receipt["physicalDevice"] is False,
            "端末条件を偽ってはいけません。",
        )
        required = [("touch-ime" if mobile else "pc-focus") if s == "device" else s for s in STAGES]
        require(receipt["stages"] == required, "実行条件・証跡の欠落または重複。")
        horizontal = receipt["horizontal"]
        require(
            all(
                type(horizontal[k]) in (int, float) and math.isfinite(horizontal[k]) and horizontal[k] >= 0
                for k in ("scroll", "content", "viewport")
            ),
            "スクロール計測が不正です。",
        )
        if mobile:
            require(
                horizontal["content"] > horizontal["viewport"] > 0 and horizontal["scroll"] > 0,
                "狭幅で実際に横スクロールしていません。",
            )
        old, new = expected(fixture), expected(fixture, True)
        require(exact(receipt["old"], old) and exact(receipt["new"], new), "独立期待値に一致しません。")
        old_version, new_version = receipt["oldVersion"], receipt["newVersion"]
        for revision in (old_version, new_version, receipt["immediate"]["revision"]):
            require(isinstance(revision, str) and re.fullmatch(r"[0-9a-f]{32}", revision), "版ID不正。")
        require(
            len({old_version, new_version, receipt["immediate"]["revision"]}) == 3, "公開版が区別されていません。"
        )
        stored(receipt["firstStored"], old)
        stored(receipt["newStored"], new)
        stored(receipt["archiveStored"], old)
        for key in ("oldDraw", "pendingDraw", "rejectedDraw"):
            drawn(receipt[key], old, old_version)
        drawn(receipt["newDraw"], new, new_version)
        require(
            isinstance(receipt["document"], str)
            and re.fullmatch(r"[0-9a-f]{32}", receipt["document"])
            and receipt["search"]["document"] == receipt["document"]
            and receipt["search"]["revision"] == new_version,
            "検索の版が一致しません。",
        )
        require(
            exact(
                receipt["citation"],
                {"document": receipt["document"], "revision": new_version, "row": 3, "column": 4},
            ),
            "引用の版またはセル参照がずれています。",
        )
        for key in ("aggregateCitation", "aggregateSearch"):
            require(
                exact(
                    receipt[key],
                    {
                        "document": receipt["document"],
                        "revision": new_version,
                        "row": 8,
                        "column": 3,
                        "value": new["total"],
                    },
                ),
                "検索・AI引用から開いた総計セルの版・位置・金額が一致しません。",
            )
        require(
            exact(receipt["immediate"]["total"], new["total"])
            and exact(receipt["revoked"], {"reader": 404, "editor": 403}),
            "即時公開または失効の観測が不足しています。",
        )
