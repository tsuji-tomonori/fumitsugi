"""機能が本番OFFの間、通常の役割案内とは独立した隔離実画面の索引を作る。"""

import json
import re
import struct
from hashlib import sha256
from pathlib import Path

from packages.tools.design_docs import save

MAP = Path("tests/e2e/native_guide_map.json")
CAPTURE = Path("tests/e2e/native_guide_capture.cjs")
DIRECTORY = Path("build/evidence/native-guides")
INDEX = "native-guide-traceability.md"


MANAGED_REMOVAL_CASE = "managed-table-removal-readback"
MANAGED_REMOVAL_SHOTS = (
    "native-managed-delete-blocked",
    "native-managed-delete-graph",
    "native-managed-delete-confirm",
    "native-managed-delete-saved",
)


def validate_managed_removal(rows, source):
    """既存管理表の案内を複製表の削除へ置き換えても、観測点の欠落を許さない。"""
    row = rows.get("UI-188", {})
    if (
        not set(MANAGED_REMOVAL_SHOTS) <= set(row.get("images", ()))
        or MANAGED_REMOVAL_CASE not in row.get("cases", ())
        or not all(
            f"「{label}」" in row.get("guide", "") and f'"{label}"' in source
            for label in ("グラフを削除", "グラフ削除を確定", "表を削除", "削除を確定", "公開へ", "即時公開する")
        )
        or any(
            len(re.findall(r'capture\([^,]+,\s*"' + shot + r'"\s*,', source)) != 1
            for shot in MANAGED_REMOVAL_SHOTS
        )
        or not all(
            marker in source
            for marker in (
                "assert.deepEqual(after.removed_tables,[target])",
                "assert.deepEqual(current.spreadsheet.tables,[retained])",
                "assert.deepEqual(archived.spreadsheet,initial.spreadsheet)",
                'assert.equal(await reader.locator(".native-table").count(),1)',
            )
        )
    ):
        raise ValueError("管理表削除の案内・撮影・実結果の観測点が不足しています。UI-188")


def definitions(checkout=Path(".")):
    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("隔離操作案内の条件・属性が重複しています。")
            result[key] = value
        return result

    rows = json.loads((checkout / MAP).read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)
    captures = {image: condition for condition, row in rows.items() for image in row["images"]}
    if (
        not rows
        or sum(len(row["images"]) for row in rows.values()) != len(captures)
        or any(
            not row["role"].strip()
            or not row["guide"].strip()
            or (not row["images"] and not row["gap"].strip())
            or (bool(row["images"]) != bool(row["cases"]))
            or not re.fullmatch(r"(?:ACCESS|PUB|UI)-\d{3}", condition)
            for condition, row in rows.items()
        )
    ):
        raise ValueError("隔離操作案内の条件・画像の重複や不足があります。")
    sources = "\n".join(
        (checkout / name).read_text(encoding="utf-8")
        for name in (
            "tests/e2e/native_tables.cjs",
            "tests/e2e/native_grid189.cjs",
            "tests/e2e/native_borders190.cjs",
            "tests/e2e/native_merge191.cjs",
            "tests/e2e/native_format192.cjs",
            "tests/e2e/native_batch193.cjs",
            "tests/e2e/native_formula194.cjs",
            "tests/e2e/native_functions195.cjs",
            "tests/e2e/native_data196.cjs",
            "tests/e2e/native_pivot197.cjs",
            "tests/e2e/native_chart198.cjs",
            "tests/e2e/native_review199.cjs",
            "tests/e2e/native_evidence200.cjs",
            "tests/e2e/native_rules201.cjs",
            "tests/e2e/native_sheets202.cjs",
            "tests/e2e/native_import203.cjs",
            "tests/e2e/native_export204.cjs",
            "tests/e2e/native_emphasis188.cjs",
            "tests/e2e/native_perf205.cjs",
            "tests/e2e/native_travel206.cjs",
            "tests/e2e/native_guide_gaps100.cjs",
            "tests/e2e/native_joint100.cjs",
        )
    )
    validate_managed_removal(rows, (checkout / "tests/e2e/native_guide_gaps100.cjs").read_text(encoding="utf-8"))

    from packages.tools.ci.native_travel_receipt import STAGES

    travel_source = (checkout / "tests/e2e/native_travel206.cjs").read_text(encoding="utf-8")
    travel = {
        f"travel-{case}-{('pc-focus' if case == 'parent' else 'touch-ime') if stage == 'device' else stage}"
        for case in ("parent", "independent")
        for stage in STAGES
    }
    if {image for image in captures if image.startswith("travel-")} != travel or any(
        not re.search(r'"' + re.escape(stage) + r'"', travel_source)
        for stage in (*[stage for stage in STAGES if stage != "device"], "pc-focus", "touch-ime")
    ):
        raise ValueError("旅費の実操作索引・撮影箇所が不足しています。")
    if any(
        not re.search(r'capture\([^,]+,\s*"' + re.escape(image) + r'"\s*,', sources)
        for image in captures
        if image not in travel
    ):
        raise ValueError("隔離操作案内に対応する実際の撮影箇所がありません。")
    return rows, captures


def names(checkout=Path(".")):
    _, captures = definitions(checkout)
    return {
        f"{image}-{mode}-{kind}.png"
        for image in captures
        for mode in ("light", "dark")
        for kind in ("original", "marked")
    }


def hashes(directory, checkout=Path(".")):
    if (
        not directory.is_dir()
        or directory.is_symlink()
        or {p.name for p in directory.iterdir()} != names(checkout)
    ):
        raise ValueError("隔離操作案内の画像が不足しているか、余分な画像があります。")
    digests, dimensions = {}, {}
    for filename in sorted(names(checkout)):
        path = directory / filename
        if not path.is_file() or path.is_symlink():
            raise ValueError("隔離操作案内の画像ではありません。")
        data = path.read_bytes()
        if len(data) <= 32 or not data.startswith(b"\x89PNG\r\n\x1a\n") or data[12:16] != b"IHDR":
            raise ValueError("隔離操作案内の画像形式が不正です。")
        digests[filename] = sha256(data).hexdigest()
        dimensions[filename] = struct.unpack(">II", data[16:24])
        if not all(dimensions[filename]):
            raise ValueError("隔離操作案内の画像寸法が不正です。")
    if len(set(digests.values())) != len(digests):
        raise ValueError("隔離操作案内のテーマや赤枠が重複しています。")
    for name, dims in dimensions.items():
        if name.endswith("-original.png") and dims != dimensions[name.replace("-original.png", "-marked.png")]:
            raise ValueError("隔離操作案内の原画と赤枠の画像寸法が一致しません。")
    return digests


def check(receipt, source, directory, checkout=Path(".")):
    rows, _ = definitions(checkout)
    cases = set().union(
        *(
            receipt[name]
            for name in (
                "cases",
                "gridCases",
                "borderCases",
                "mergeCases",
                "formatCases",
                "batchCases",
                "formulaCases",
                "functionCases",
                "dataCases",
                "pivotCases",
                "chartCases",
                "reviewCases",
                "evidenceCases",
                "rulesCases",
                "sheetCases",
                "importCases",
                "exportCases",
                "emphasisCases",
                "perfCases",
                "journeyCases",
                "guideGapCases",
                "jointCases",
            )
        )
    )
    if (
        receipt["source"] != source
        or receipt["scope"] != "isolated-synthetic-only"
        or receipt["feature_flag"] != "on-for-fixture"
        or receipt["guide_map"] != sha256((checkout / MAP).read_bytes()).hexdigest()
        or receipt["guide_capture"] != sha256((checkout / CAPTURE).read_bytes()).hexdigest()
        or any(not set(row["cases"]) <= cases for row in rows.values())
        or receipt["guide_images"] != hashes(directory, checkout)
    ):
        raise ValueError("隔離操作案内の版・実行・能力別証跡・画像が一致しません。")


def write(out, rows, *, source=None):
    native, captures = definitions()
    if set(native) != {key for key, row in rows.items() if row.get("scope")}:
        raise ValueError("通常の画面索引と隔離操作案内の条件が一致しません。")
    if source is not None:
        from packages.tools.ci.native_spreadsheet_browser import REPORT

        receipt = json.loads((out / REPORT.name).read_text(encoding="utf-8"))
        check(receipt, source, out / DIRECTORY.name)
    lines = [
        "# ネイティブ表・共同OFFの専用操作索引",
        "",
        "本番ではネイティブ表・並列承認とも既定OFFです。以下は明示的に有効化した隔離合成データの画面と、"
        "共同OFFの受入試験です。通常公開画面の案内や実機・本番の検証済み表示ではありません。",
        f"隔離画面の登録 {sum(bool(row['images']) for row in native.values())}/{len(native)}条件、"
        f"{len(captures)}画面。条件単位の意味的な全実証を示すものではありません。",
        "画像のない条件や未撮影の組合せは不足として表示し、通常ガイドの合格数に含めません。",
        (
            f"検証元：{source['sha']}／実行ID：{source['run']}。隔離工程の記録と画像のバイトを照合。"
            if source is not None
            else "設計登録のみ。実行結果と画像は未確認。"
        ),
    ]
    for condition, row in sorted(native.items()):
        lines.extend(
            [
                "",
                f"## [{condition}](guide-traceability.md#{condition.lower()})",
                "",
                f"対象：{row['role']}",
                row["guide"],
            ]
        )
        if row["cases"]:
            lines.append("隔離試験の観測点：" + "、".join(row["cases"]))
        for image in row["images"]:
            if source is None:
                lines.append(f"- 撮影登録：{image}（画像未確認）")
            else:
                for mode in ("light", "dark"):
                    prefix = f"{DIRECTORY.name}/{image}-{mode}"
                    lines.append(f"- {mode}：[実画面]({prefix}-original.png)・[操作箇所]({prefix}-marked.png)")
        if row["gap"]:
            lines.append("残存事項：" + row["gap"])
    save(out / INDEX, lines)
