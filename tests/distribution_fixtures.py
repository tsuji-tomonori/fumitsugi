"""配布証跡の照合に渡す固定の最小データ。"""

import hashlib
import json
import struct
from pathlib import Path
from zlib import compress, crc32


def _png(width, height, fill=0):
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", crc32(kind + data))

    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 1, 0, 0, 0, 0))
        + chunk(b"IDAT", compress((b"\0" + bytes([fill]) * ((width + 7) // 8)) * height))
        + chunk(b"IEND", b"")
    )


def tablet_journey_evidence(directory: Path):
    from packages.tools.ci.provenance import TABLET_JOURNEY_IMAGES

    directory.mkdir()
    for i, name in enumerate(sorted(TABLET_JOURNEY_IMAGES)):
        (directory / name).write_bytes(_png(820, 1180 + i))
    return directory


def reader_panel_evidence(review: Path, source: str):
    directory = review / "reader-panel"
    directory.mkdir()
    rows = []
    for scene, width, height in (
        ("two-questions", 1440, 900),
        ("exact-second-section", 1440, 900),
        ("no-evidence", 1440, 900),
        ("deadline-keeps-question", 1440, 600),
        ("drawer-deadline-390", 390, 560),
        ("drawer-deadline-820", 820, 600),
        ("unavailable-other-document", 1440, 900),
        ("revoked-current-revision", 390, 844),
    ):
        image = _png(width, height)
        name = scene + ".png"
        (directory / name).write_bytes(image)
        rows.append(
            dict(
                name=scene,
                image=name,
                viewport=dict(width=width, height=height),
                sha256=hashlib.sha256(image).hexdigest(),
            )
        )
    path = directory / "manifest.json"
    path.write_text(
        json.dumps(
            dict(
                base=source,
                overlaySha256=hashlib.sha256(b"").hexdigest(),
                browser="Chromium 141.0.7390.37",
                evidence=rows,
            )
        ),
        encoding="utf-8",
    )
    return directory


def demo_review_evidence(directory: Path, source: str):
    from packages.tools.ci.provenance import DEMO_SHA, demo_inventory, demo_viewport

    directory.mkdir(parents=True, exist_ok=True)
    refs, captures, _ = demo_inventory()

    def image(file, width, height, capture):
        data = _png(width, height + 12 if capture == "full-page" else height)
        (directory / file).write_bytes(data)
        return dict(
            file=file,
            viewport=dict(width=width, height=height),
            capture=capture,
            sha256=hashlib.sha256(data).hexdigest(),
        )

    scenes = {key: dict(second=n, **image(file, 1920, 1080, "video-frame")) for key, (n, file) in refs.items()}
    rows = [
        dict(
            scene=scene,
            device=device,
            condition=condition,
            **image(file, *demo_viewport(scene, device), "full-page" if scene == "editor" else "viewport"),
        )
        for scene, device, file, condition in sorted(captures)
    ]
    (directory / "index.html").write_text("<!doctype html>画面比較", encoding="utf-8")
    (directory / "manifest.json").write_text(
        json.dumps(dict(source=source, demo=dict(sha=DEMO_SHA, scenes=scenes), captured=rows)),
        encoding="utf-8",
    )
    reader_panel_evidence(directory, source)
    return directory


def guide_image_evidence(directory):
    """原画と赤枠が同寸法・異なるバイト列である合成PNGを登録する。"""
    from packages.tools.ci.guide_images import FILES

    directory.mkdir(parents=True, exist_ok=True)
    originals = sorted(name for name in FILES if name.endswith("-original.png"))
    for index, filename in enumerate(originals):
        width, height = 390 + index, 80
        (directory / filename).write_bytes(_png(width, height, 0))
        (directory / filename.replace("-original.png", "-marked.png")).write_bytes(_png(width, height, 1))
    return directory


def native_guide_evidence(directory, checkout=Path(".")):
    """構造検査の合成画像。実ブラウザー画像と混同しない。"""
    from hashlib import sha256

    from packages.tools.ci.native_guide_index import CAPTURE, MAP, hashes, names

    directory.mkdir(parents=True)
    originals = sorted(name for name in names(checkout) if name.endswith("-original.png"))
    for index, filename in enumerate(originals):
        width, height = 390 + index, 100
        (directory / filename).write_bytes(_png(width, height, 0))
        (directory / filename.replace("-original.png", "-marked.png")).write_bytes(_png(width, height, 1))
    return {
        "guide_map": sha256((checkout / MAP).read_bytes()).hexdigest(),
        "guide_capture": sha256((checkout / CAPTURE).read_bytes()).hexdigest(),
        "guide_images": hashes(directory, checkout),
    }


def capacity_evidence(root, source):
    """合成LambdaディレクトリとZipの実サイズを配布テンプレートの参照へ結ぶ。"""
    import json
    from zipfile import ZipFile

    from packages.tools.ci.capacity import RETAINED, asset_index, capacity_report, measure, sha_file

    directory = root / "capacity-fixture"
    code = directory / "code"
    code.mkdir(parents=True, exist_ok=True)
    (code / "module.py").write_bytes(b"xyz")
    with ZipFile(directory / "layer.zip", "w") as layer:
        layer.writestr("python/example.py", b"abcde")
    (directory / "manifest.json").write_text(
        json.dumps({"artifacts": {"asset": {"type": "cdk:asset-manifest", "properties": {"file": "files.json"}}}})
    )
    (directory / "files.json").write_text(
        json.dumps(
            {
                "files": {
                    "code": {
                        "source": {"path": "code", "packaging": "zip"},
                        "destinations": {"fixture": {"objectKey": "code.zip", "bucketName": "fixture-bucket"}},
                    },
                    "layer": {
                        "source": {"path": "layer.zip", "packaging": "file"},
                        "destinations": {"fixture": {"objectKey": "layer.zip", "bucketName": "fixture-bucket"}},
                    },
                }
            }
        )
    )
    tags = [{"Key": "Application", "Value": "Fumitsugi"}]

    def resource(kind, owner, properties):
        if kind == "AWS::S3::Bucket":
            purpose = {"Site": "portal", "Documents": "revisions", "Evidence": "verification"}
            properties = {"Tags": tags + [{"Key": "FumitsugiPurpose", "Value": purpose[owner]}]}
        return {
            "Type": kind,
            "Metadata": {"FumitsugiConstruct": "Fumitsugi/" + owner + "/Resource"},
            "Properties": properties,
        }

    owners = dict(zip(RETAINED, ("Site", "Documents", "Evidence", "Database", "Users"), strict=True))
    resources = {
        key: resource(
            kind,
            owners[key],
            {"UserPoolTags": {"Application": "Fumitsugi"}} if kind == "AWS::Cognito::UserPool" else {"Tags": tags},
        )
        | {"DeletionPolicy": "Retain", "UpdateReplacePolicy": "Retain"}
        for key, kind in RETAINED.items()
    }
    resources["Layer"] = resource(
        "AWS::Lambda::LayerVersion",
        "DatabaseDependencies",
        {"Content": {"S3Key": "layer.zip", "S3Bucket": "fixture-bucket"}},
    )
    resources["Api"] = resource(
        "AWS::Lambda::Function",
        "ApiHandler",
        {"Code": {"S3Key": "code.zip", "S3Bucket": "fixture-bucket"}, "Layers": [{"Ref": "Layer"}], "Tags": tags},
    )
    template = {"Resources": resources}
    # CLIの独立構築パス照合器に渡す合成fixture。実CDKの出力・実績ではない。
    metadata = {
        "/" + row["Metadata"]["FumitsugiConstruct"]: [{"type": "aws:cdk:logicalId", "data": key}]
        for key, row in resources.items()
    }
    (directory / "Fumitsugi.metadata.json").write_text(json.dumps(metadata))
    path = root / "cdk.out/Fumitsugi.template.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(template), encoding="utf-8")
    record = capacity_report(
        template, measure(template, directory, asset_index(directory)), source, sha_file(path)
    )
    assert record["observations"] == {
        "スタック資源数": 7,
        "最大関数サイズ（バイト）": 8,
        "最大付属レイヤー数": 1,
        "同時実行": None,
    }
    return record


def native_print_fixture(directory):
    """manifestの構造検査用ダミー。実PDFの生成・抽出はChromium工程で別に確認する。"""
    from packages.tools.ci.native_print_evidence import hashes

    directory.mkdir(parents=True)
    for width in (1280, 320):
        (directory / f"export-{width}.pdf").write_bytes(f"%PDF-1.4\nfixture {width}\n%%EOF\n".encode())
        (directory / f"export-{width}.txt").write_text(
            "見出し 結合の原文\f見出し 最後まで印刷されます\f", encoding="utf-8"
        )
        (directory / f"export-chart-{width}.pdf").write_bytes(f"%PDF-1.4\nchart fixture {width}\n%%EOF\n".encode())
        (directory / f"export-chart-{width}.txt").write_text("売上 総計 3500\f", encoding="utf-8")
        (directory / f"emphasis-print-{width}.pdf").write_bytes(
            f"%PDF-1.4\nemphasis fixture {width}\n%%EOF\n".encode()
        )
        (directory / f"emphasis-print-{width}.txt").write_text(
            "前重要後 **通常値** 前**重要**後 12.5 先確認後 同時\f", encoding="utf-8"
        )
    return {"print_artifacts": hashes(directory)}


def native_emphasis_fixture(print_artifacts=None, widths=(1280, 320)):
    """normal native report構造検査専用の合成値。実DOM/PDFは隔離Chromeで別に取得する。"""
    return [
        {
            "case": f"emphasis-{width}",
            "width": width,
            "id": f"{index + 1:032x}/table",
            "revision": f"{index + 3:032x}",
            "printRevision": f"{index + 3:032x}",
            "marked": True,
            "literal": True,
            "formulaRaw": True,
            "print": True,
            "pdf": True,
            "save": 200,
            "publish": 201,
            "intent": "fumitsugi:markdown-emphasis:v1",
            "sourceKept": True,
            "raw": {"marked": "前**重要**後", "literal": "**通常値**", "numeric": 12.5, "formula": "前**重要**後"},
            "rendered": {
                "marked": "前重要後",
                "literal": "**通常値**",
                "numeric": "12.5",
                "formula": "前**重要**後",
                "highlight": "確認",
                "combined": "同時",
            },
            "printed": {
                "marked": "前重要後",
                "literal": "**通常値**",
                "numeric": "12.5",
                "formula": "前**重要**後",
                "highlight": "確認",
                "combined": "同時",
            },
            "pdfSha": print_artifacts[f"emphasis-print-{width}.pdf"] if print_artifacts else "a" * 64,
            "pdfTextSha": print_artifacts[f"emphasis-print-{width}.txt"] if print_artifacts else "b" * 64,
        }
        for width in widths
        for index in ((1280, 320).index(width),)
    ]


def guide_range_fixture(source, checkout, receipt, *, attempt=1, part=None, expected=None):
    """合成配布fixture用の範囲データ。実ブラウザー観測として公表しない。"""
    from packages.tools.ci.browser_runs import COMMANDS
    from packages.tools.ci.guide_stage_ranges import PARTS, part_report, plan, report

    expected = plan(checkout) if expected is None else expected
    stages = {
        stage: {
            "command": ["node", *COMMANDS[stage]],
            "coverage_files": 1,
            "ranges": {
                name: [[[0, expected["lengths"][stage][name], 1, True]]] for name in expected["files"][stage]
            },
        }
        for stage in (COMMANDS if part is None else PARTS[part])
    }
    if part is None:
        return report(source, attempt, expected, stages, official=True, browser_receipt=receipt)
    return part_report(source, attempt, expected, stages, part, receipt)


def synthetic_guide_range_plan():
    """独立単体の最小範囲正本。実際のNode試験は別のfixtureで検査する。"""
    from packages.tools.ci.browser_runs import COMMANDS

    return {
        "map_sha256": "a" * 64,
        "files": {stage: {entry: "b" * 64} for stage, (entry, *_) in COMMANDS.items()},
        "lengths": {stage: {entry: 10} for stage, (entry, *_) in COMMANDS.items()},
        "conditions": ["UI-001"],
        "observations": [("UI-001", stage, entry, "fixture", [(1, 2)]) for stage, (entry, *_) in COMMANDS.items()],
    }
