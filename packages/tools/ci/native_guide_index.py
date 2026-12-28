"""表計算の受入条件と操作ごとの実画面・検査結果を対応付ける。"""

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
    digests, dimensions, seen = {}, {}, {}
    for filename in sorted(names(checkout)):
        path = directory / filename
        if not path.is_file() or path.is_symlink():
            raise ValueError("隔離操作案内の画像ではありません。")
        data = path.read_bytes()
        if len(data) <= 32 or not data.startswith(b"\x89PNG\r\n\x1a\n") or data[12:16] != b"IHDR":
            raise ValueError("隔離操作案内の画像形式が不正です。")
        digest = sha256(data).hexdigest()
        if digest in seen:
            raise ValueError(f"隔離操作案内のテーマや赤枠が重複しています。{seen[digest]} と {filename}")
        seen[digest] = filename
        digests[filename] = digest
        dimensions[filename] = struct.unpack(">II", data[16:24])
        if not all(dimensions[filename]):
            raise ValueError("隔離操作案内の画像寸法が不正です。")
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


# 各行は子Issueの受入条件順。先頭のIDが操作案内、以降は関連する画面・独立検査。
ACCEPTANCE = {
    187: (
        "PUB-187 UI-210 QA-186",
        "PUB-189 PUB-187 QA-212",
        "PUB-188 PUB-190 QA-328 QA-340",
        "PUB-190 QA-216 UI-272",
    ),
    188: (
        "UI-188 UI-187 QA-298",
        "UI-187 UI-189 QA-242 QA-252 QA-350",
        "UI-188 UI-035 QA-352 QA-409",
        "UI-190 QA-228",
    ),
    189: ("UI-191 UI-281 QA-250", "UI-191 QA-250 UI-278", "UI-192 UI-193 QA-330", "UI-191 QA-326 UI-281"),
    190: ("UI-195 QA-260", "UI-195 QA-260 QA-358", "UI-196 UI-195 QA-260", "UI-196 UI-278 UI-262"),
    191: ("UI-197 QA-280", "UI-197 QA-280", "UI-197 UI-196 UI-278", "UI-197 UI-199 QA-280"),
    192: ("UI-198 QA-358", "UI-198 UI-210", "UI-198 UI-191 UI-210", "UI-198 UI-199 UI-262"),
    193: ("UI-199 QA-137", "UI-199 QA-316", "UI-200 QA-316", "UI-200 UI-199 QA-137"),
    194: ("UI-201 UI-210", "UI-202 UI-250", "UI-202 UI-204 QA-411", "UI-203 UI-204 UI-268 UI-273"),
    195: ("UI-206 UI-207", "UI-206 UI-207", "UI-207 UI-208 UI-209", "UI-206 UI-208 QA-306"),
    196: ("UI-212 UI-214 QA-184 QA-194", "UI-211 QA-336", "UI-211 UI-207 QA-336", "UI-213 UI-214"),
    197: ("UI-218 UI-221", "UI-216 UI-220", "UI-217 UI-220", "UI-217 UI-218 UI-221 QA-411"),
    198: ("UI-223 UI-224 UI-227", "UI-225 UI-226 QA-358", "UI-222 UI-227 QA-411", "UI-223 UI-222 QA-382"),
    199: (
        "UI-228 UI-230 QA-179",
        "UI-229 UI-231 UI-232 UI-233 QA-284",
        "UI-230 UI-280 QA-216",
        "UI-280 UI-235 UI-259 PUB-194",
    ),
    200: ("UI-234 UI-235 UI-237", "UI-235 UI-280 QA-156", "UI-235 UI-236 QA-294"),
    201: ("UI-238 UI-240 UI-241 QA-158", "UI-239 UI-242 UI-243", "UI-240 UI-239 UI-242"),
    202: ("UI-244 UI-248 QA-330", "UI-245 UI-247 UI-250 UI-252", "UI-248 UI-246 UI-249 UI-251 QA-162"),
    203: ("UI-253 UI-256 QA-168", "UI-254 UI-257 UI-258", "UI-255 UI-256 QA-274"),
    204: ("UI-259 UI-260 UI-263", "UI-261 UI-260 UI-264 QA-278", "UI-262 UI-265 QA-292", "UI-259 UI-261 UI-280"),
    205: (
        "UI-266 UI-267 UI-268 UI-269 UI-270 UI-273 QA-127 QA-137",
        "UI-266 UI-271 UI-274 UI-281 QA-411",
        "UI-272 PUB-189 QA-362",
        "UI-266 QA-180 OPS-052",
    ),
    206: (
        "UI-280 UI-278 OPS-041 OPS-190 QA-213",
        "UI-278 UI-275 UI-276 UI-279",
        "UI-278 UI-277 UI-035 QA-250 QA-326",
        "UI-280 ACCESS-048 QA-211 QA-231 OPS-187 OPS-188 OPS-189",
    ),
}


def issue_index(native, active, evidence):
    from packages.tools.ci.registry import catalog

    tests = {cid: name for entry in catalog().values() for cid, name in entry["conditions"].items() if name}
    if set(ACCEPTANCE) != set(range(187, 207)):
        raise ValueError("表計算の子Issueが不足しています。")
    lines = []
    covered = set()
    for group, title in (
        ((*range(187, 201), 205, 206), "基本機能と公開・品質"),
        (range(201, 205), "拡張機能"),
    ):
        lines.extend(
            [
                "",
                "## " + title,
                "",
                "| Issue | 条件 | 受入テストの期待値 | 操作・画像 | 検査と実測結果 |",
                "| --- | --- | --- | --- | --- |",
            ]
        )
        for issue in group:
            if len(ACCEPTANCE[issue]) != (3 if 200 <= issue <= 203 else 4):
                raise ValueError(f"表計算の受入条件数が一致しません。#{issue}")
            for number, row in enumerate(ACCEPTANCE[issue], 1):
                ids = row.split()
                if not ids or ids[0] not in native or len(set(ids)) != len(ids):
                    raise ValueError(f"表計算の操作案内の対応が不正です。#{issue}")
                docs, results = [], []
                for cid in ids:
                    if cid not in tests or cid not in active or active[cid][0].split("::")[-1] != tests[cid]:
                        raise ValueError(f"表計算の検査先が一致しません。{cid}")
                    if cid in native:
                        if not native[cid]["cases"] or not native[cid]["images"]:
                            raise ValueError(f"表計算の操作・画像が不足しています。{cid}")
                        covered.add(cid)
                        docs.append(f"[{cid}](#{cid.lower()})")
                    if evidence is not None:
                        if not evidence.get(cid):
                            raise ValueError(f"表計算の実測結果がありません。{cid}")
                        results.extend(f"[{cid} 合格]({item})" for item in evidence[cid])
                    else:
                        results.append(cid)
                claim = active[ids[0]][1].replace("|", "&#124;").replace("\n", " ")
                lines.append(
                    f"| [#{issue}](https://github.com/tsuji-tomonori/fumitsugi/issues/{issue}) | AC-{number:02} | "
                    f"{claim} | {'、'.join(docs)} | {'、'.join(results)} |"
                )
    if covered != set(native):
        raise ValueError("表計算の受入条件と画面索引に未対応の項目があります。")
    return lines


def write(out, rows, *, active, evidence=None, source=None):
    native, captures = definitions()
    if set(native) != {key for key, row in rows.items() if row.get("scope")}:
        raise ValueError("通常の画面索引と隔離操作案内の条件が一致しません。")
    if source is not None:
        from packages.tools.ci.native_spreadsheet_browser import REPORT

        if not evidence:
            raise ValueError("表計算の実測結果がありません。")
        receipt = json.loads((out / REPORT.name).read_text(encoding="utf-8"))
        check(receipt, source, out / DIRECTORY.name)
    registered = {cid for cid, row in native.items() if row["images"]}
    lines = [
        "# 文書内の表計算（#186）",
        "",
        "子Issue 20件の受入条件76件。操作・画像のリンクで手順を確認できます。"
        "実測結果のリンクには入力、検査式と期待値、実行結果を掲載します。",
        "画像は合成データを使った隔離環境で撮影しました。タッチ操作はChromiumで再現しています。"
        "本番は配備後に同じコミットの本番E2EとG6で確認します。"
        if source is not None
        else "画面と実測結果はCI実行時に照合します。",
        f"隔離画面の登録 {len(registered)}/{len(native)}条件、"
        f"{len(captures)}画面。条件単位の意味的な全実証を示すものではありません。",
        "画像のない条件や未撮影の組合せは不足として表示し、通常ガイドの合格数に含めません。",
        (
            f"検証元：{source['sha']}／実行ID：{source['run']}。隔離工程の記録と画像のバイトを照合。"
            if source is not None
            else "設計登録のみ。実行結果と画像は未確認。"
        ),
    ]
    lines.extend(issue_index(native, active, evidence if source is not None else None))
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
    return registered
