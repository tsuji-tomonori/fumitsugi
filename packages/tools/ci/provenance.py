"""実測値を生成した版・実行とファイルの内容を、公開前に照合する。"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

from packages.tools.ci.guide_images import FILES as GUIDE_IMAGES

DEMO_SHA = "3adb33d2737547f32dbb112eeb3853663648312a"
DEMO_SCENES = {
    "layout": (27.5, "UI-037"),
    "intake": (2.3, "UI-052"),
    "reading": (6, "UI-037"),
    "editor": (13.5, "UI-053"),
    "submission": (17.3, "PUB-046"),
    "approval-review": (23, "PUB-045"),
    "answer": (33, "UI-054"),
    "citation": (37.8, "UI-054"),
    "download": (41.5, "UI-055"),
}


READER_PANEL_VIEWPORTS = {
    "two-questions": (1440, 900),
    "exact-second-section": (1440, 900),
    "no-evidence": (1440, 900),
    "deadline-keeps-question": (1440, 600),
    "drawer-deadline-390": (390, 560),
    "drawer-deadline-820": (820, 600),
    "unavailable-other-document": (1440, 900),
    "revoked-current-revision": (390, 844),
}
READER_PANEL_FILES = {"manifest.json", *(f"{scene}.png" for scene in READER_PANEL_VIEWPORTS)}


TABLET_JOURNEY_IMAGES = {
    f"same-document-tablet-{scene}.png"
    for scene in (
        "personal-draft",
        "owner-reviewer",
        "owner-writer",
        "owner-published",
        "final-review",
        "reader-metadata-old",
        "reader-metadata-current",
        "published-citation",
        "reader-metadata-reload",
        "citation-reload",
    )
}


def tablet_journey_images(directory):
    """タブレットの通し操作の10場面を、既存の比較画像と分けて照合する。"""
    if (
        not directory.is_dir()
        or directory.is_symlink()
        or {path.name for path in directory.iterdir()} != TABLET_JOURNEY_IMAGES
        or any(not path.is_file() or path.is_symlink() for path in directory.iterdir())
    ):
        raise ValueError("タブレット通し検証の証跡に欠落・余剰があります。")
    unique = set()
    for name in sorted(TABLET_JOURNEY_IMAGES):
        image = (directory / name).read_bytes()
        fingerprint = hashlib.sha256(image).hexdigest()
        if (
            not image.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            or not image.endswith(b"\x00\x00\x00\x00IEND\xaeB\x60\x82")
            or int.from_bytes(image[16:20], "big") != 820
            or int.from_bytes(image[20:24], "big") < 1180
            or fingerprint in unique
        ):
            raise ValueError(f"タブレット通し検証の画像が不正または重複です: {name}")
        unique.add(fingerprint)
    return TABLET_JOURNEY_IMAGES


def reader_panel_files(directory, source_sha):
    """AIの引用検証も配布元と撮影画像が一致するときだけ採用する。"""
    if (
        not directory.is_dir()
        or directory.is_symlink()
        or {path.name for path in directory.iterdir()} != READER_PANEL_FILES
        or any(not path.is_file() or path.is_symlink() for path in directory.iterdir())
    ):
        raise ValueError("AI・引用の証跡が不足しているか、未登録ファイルが含まれます。")
    report = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
    if (
        report.get("base") != source_sha
        or report.get("overlaySha256") != hashlib.sha256(b"").hexdigest()
        or not re.fullmatch(r"Chromium [0-9]+(?:\.[0-9]+)+", report.get("browser", ""))
    ):
        raise ValueError("AI・引用の証跡が配布元の版または実ブラウザーと一致しません。")
    rows = report["evidence"]
    if len(rows) != len(READER_PANEL_VIEWPORTS) or {row["name"] for row in rows} != set(READER_PANEL_VIEWPORTS):
        raise ValueError("AI・引用の証跡が登録された場面と一致しません。")
    for row in rows:
        width, height = READER_PANEL_VIEWPORTS[row["name"]]
        name = row["name"] + ".png"
        image = (directory / name).read_bytes()
        if (
            row["image"] != name
            or row["viewport"] != {"width": width, "height": height}
            or not image.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            or int.from_bytes(image[16:20], "big") != width
            or int.from_bytes(image[20:24], "big") < height
            or hashlib.sha256(image).hexdigest() != row["sha256"]
        ):
            raise ValueError(f"AI・引用の撮影条件または画像が不一致です: {name}")
    return READER_PANEL_FILES


def demo_inventory():
    refs = {scene: (second, f"reference-{scene}.png") for scene, (second, _) in DEMO_SCENES.items()}
    captures = {
        (scene, device, f"{scene}-{device}.png", condition)
        for scene, (_, condition) in DEMO_SCENES.items()
        for device in ("desktop", "tablet", "phone")
    }
    filenames = {"manifest.json", "index.html", *(ref[1] for ref in refs.values()), *(x[2] for x in captures)}
    return refs, captures, filenames


def demo_viewport(scene, device):
    """動画比較で使う実ブラウザーの画面幅と高さを定義する。"""
    if device == "desktop":
        return (1280, 800) if scene == "intake" else (1280, 960) if scene == "editor" else (1440, 900)
    return {"tablet": (820, 1180), "phone": (390, 844)}[device]


def demo_png(directory, row, dimensions, capture):
    """比較用のPNGが所定の画面寸法と採取時のハッシュに一致することを確認する。"""
    width, height = dimensions
    image = (directory / row["file"]).read_bytes()
    actual_height = int.from_bytes(image[20:24], "big")
    if (
        row.get("capture") != capture
        or row.get("viewport") != {"width": width, "height": height}
        or not image.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
        or not image.endswith(b"\x00\x00\x00\x00IEND\xaeB\x60\x82")
        or int.from_bytes(image[16:20], "big") != width
        or actual_height < height
        or capture != "full-page"
        and actual_height != height
        or hashlib.sha256(image).hexdigest() != row.get("sha256")
    ):
        raise ValueError(f"デモ比較の撮影条件または画像が不一致です: {row['file']}")


def demo_files(directory, source_sha):
    """対象版の9場面とデモ基準、3画面幅の全27画像を確認する。"""
    refs, expected, names = demo_inventory()
    if (
        not directory.is_dir()
        or directory.is_symlink()
        or {p.name for p in directory.iterdir()} != names | {"reader-panel"}
        or any(not (directory / name).is_file() or (directory / name).is_symlink() for name in names)
    ):
        raise ValueError("デモ比較の証跡が不足しています。")
    manifest = (directory / "manifest.json").read_text(encoding="utf-8")
    report = json.loads(manifest)
    demo = report["demo"]
    captured = [(r["scene"], r["device"], r["file"], r["condition"]) for r in report["captured"]]
    if (
        report["source"] != source_sha
        or demo["sha"] != DEMO_SHA
        or {scene: (r["second"], r["file"]) for scene, r in demo["scenes"].items()} != refs
        or len(captured) != len(expected)
        or set(captured) != expected
    ):
        raise ValueError("デモ比較の証跡が別の版または条件です。")
    for row in demo["scenes"].values():
        demo_png(directory, row, (1920, 1080), "video-frame")
    for row in report["captured"]:
        scene, device = row["scene"], row["device"]
        demo_png(directory, row, demo_viewport(scene, device), "full-page" if scene == "editor" else "viewport")
    return names


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def identity():
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    if sha != os.environ["VERIFIED_COMMIT"]:
        raise ValueError(f"検査対象SHAが不一致: {sha}")
    return {
        "repository": os.environ["GITHUB_REPOSITORY"],
        "sha": sha,
        "run": os.environ["GITHUB_RUN_ID"],
        "pr": os.environ.get("PR_NUMBER", ""),
        "event": os.environ["GITHUB_EVENT_NAME"],
    }


def files(root, group, *, checkout=Path(".")):
    if group == "acceptance":
        return [
            "evidence/test-plan.json",
            "evidence/tests.xml",
            "evidence/condition-results.json",
            "evidence/mutations.json",
            "coverage.json",
            "unit-coverage.json",
        ]
    if group == "native-browser":
        from packages.tools.build_frontend import DIST, inventory
        from packages.tools.ci.native_distribution import GUIDES, INPUTS, NATIVE_REPORT
        from packages.tools.ci.native_guide_index import hashes as native_guide_hashes
        from packages.tools.ci.native_print_evidence import DIRECTORY as PRINTS
        from packages.tools.ci.native_print_evidence import hashes as print_hashes

        native_images = native_guide_hashes(root / GUIDES, checkout)
        printed = print_hashes(root / PRINTS)
        return [
            INPUTS.as_posix(),
            NATIVE_REPORT.as_posix(),
            *((DIST / name).as_posix() for name in sorted(inventory(root / DIST))),
            *((GUIDES / name).as_posix() for name in sorted(native_images)),
            *((PRINTS / name).as_posix() for name in sorted(printed)),
        ]
    if group == "distribution":
        from packages.tools.ci.native_distribution import CORE, NATIVE, PRODUCERS

        return [
            *files(root, CORE, checkout=checkout),
            *files(root, NATIVE, checkout=checkout),
            f"{CORE}.json",
            f"{NATIVE}.json",
            PRODUCERS.as_posix(),
        ]
    if group == "distribution-core":
        screens = json.loads((checkout / "tests/e2e/screens.json").read_text())
        directory = Path("build/evidence/screenshots")
        expected = {f"{key}.png" for key in screens} | {f"guide-images/{name}" for name in GUIDE_IMAGES}
        actual = {p.relative_to(root / directory).as_posix() for p in (root / directory).rglob("*")}
        if actual != expected | {"guide-images"}:
            raise ValueError("画像の欠落・余剰があります。")
        review = Path("build/evidence/demo-review")
        source_sha = json.loads((root / "build/frontend.json").read_text())["sha"]
        review_images = demo_files(root / review, source_sha)
        reader_panel = review / "reader-panel"
        reader_captures = reader_panel_files(root / reader_panel, source_sha)
        intake = Path("build/evidence/demo-intake")
        intake_images = {
            "145-import-desktop.png",
            "145-import-tablet.png",
            "145-import-mobile.png",
            "145-import-missing-attachment.png",
            "145-import-before-save-preview.png",
        }
        intake_dir = root / intake
        if (
            not intake_dir.is_dir()
            or intake_dir.is_symlink()
            or {p.name for p in intake_dir.iterdir()} != intake_images | {"tablet-journey"}
            or any(not (intake_dir / name).is_file() or (intake_dir / name).is_symlink() for name in intake_images)
        ):
            raise ValueError("取り込み画面の証跡が不足しているか、未登録の画像があります。")
        tablet = intake / "tablet-journey"
        tablet_captures = tablet_journey_images(root / tablet)
        site = root / "build/verified-site"
        report = json.loads((root / "build/frontend.json").read_text())
        actual = {p.relative_to(site).as_posix(): digest(p) for p in site.rglob("*") if p.is_file()}
        if (
            actual != report["files"]
            or not actual
            or json.loads((site / "release.json").read_text()) != {"sha": report["sha"]}
        ):
            raise ValueError("配布物と再生成結果が一致しません。")
        return [
            "build/frontend.json",
            *("build/verified-site/" + name for name in sorted(actual)),
            "build/evidence/recovery.json",
            "build/evidence/browser.jsonl",
            "build/evidence/browser-run.json",
            "build/evidence/browser-python-trace.json",
            "build/evidence/guide-node-ranges.json",
            "build/evidence/browser-coverage.json",
            "build/evidence/encoder.json",
            "build/evidence/capacity.json",
            "build/evidence/encoder-unit-coverage.json",
            "build/evidence/encoder-tools-coverage.json",
            "build/evidence/lambda-build-coverage.json",
            "build/evidence/frontend-build-coverage.json",
            "distribution-capture-proof.json",
            "cdk.out/Fumitsugi.template.json",
            *((directory / name).as_posix() for name in sorted(expected)),
            *((review / name).as_posix() for name in sorted(review_images)),
            *((reader_panel / name).as_posix() for name in sorted(reader_captures)),
            *((intake / name).as_posix() for name in sorted(intake_images)),
            *((tablet / name).as_posix() for name in sorted(tablet_captures)),
        ]
    if group == "scale":
        return ["audit-scale.json"]
    if group == "verification":
        return sorted(
            str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p != root / "verification.json"
        )
    raise ValueError(group)


def manifest(group, root, source, check=False, *, checkout=None):
    path = root / (group + ".json")
    if group in ("distribution-core", "native-browser"):
        from packages.tools.ci.native_distribution import attempt

        producer_attempt = json.loads(path.read_text())["attempt"] if check else attempt()
        if type(producer_attempt) is not int or producer_attempt < 1:
            raise ValueError("配布生成元の試行が不正です。")
    if group == "distribution":
        from packages.tools.ci.native_distribution import combined_record

        combined_record(root, source, checkout or Path("."))
    if group == "native-browser":
        from packages.tools.ci.native_distribution import native_assets

        actual_checkout = checkout or Path(".")
        sha = subprocess.check_output(["git", "-C", str(actual_checkout), "rev-parse", "HEAD"], text=True).strip()
        if sha != source["sha"]:
            raise ValueError("照合するチェックアウトが配布元SHAと一致しません。")
        if native_assets(root, source, actual_checkout, stamp=not check)["attempt"] != producer_attempt:
            raise ValueError("隔離配布の実行試行が不一致です。")
    if group == "distribution-core":
        from packages.tools.ci.browser_coverage import REPORT as BROWSER_COVERAGE
        from packages.tools.ci.browser_coverage import check_report as check_browser_coverage
        from packages.tools.ci.browser_runs import PORTS, RUN_RECEIPT, check_receipt
        from packages.tools.ci.browser_trace import REPORT as BROWSER_TRACE
        from packages.tools.ci.browser_trace import check_report as check_trace
        from packages.tools.ci.capacity import REPORT as CAPACITY_REPORT
        from packages.tools.ci.capacity import TEMPLATE as CAPACITY_TEMPLATE
        from packages.tools.ci.capacity import validate_report as validate_capacity
        from packages.tools.ci.core_capture import check_proof
        from packages.tools.testing.coverage_gate import ENCODER_TOOLS_REPORT, verify_encoder_tools
        from packages.tools.testing.encoder_unit import PROBE, REPORT, check_report
        from packages.tools.testing.frontend_build_coverage import REPORT as FRONTEND_BUILD_REPORT
        from packages.tools.testing.frontend_build_coverage import verify_receipt
        from packages.tools.testing.lambda_build_coverage import REPORT as LAMBDA_REPORT
        from packages.tools.testing.lambda_build_coverage import verify_checkout_receipt

        frontend = json.loads((root / "build/frontend.json").read_text())
        if frontend["sha"] != source["sha"]:
            raise ValueError("配布物が別の版です。")
        if checkout is not None:
            sha = subprocess.check_output(["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True).strip()
            if sha != source["sha"]:
                raise ValueError("照合するチェックアウトが配布元SHAと一致しません。")
        checkout = root if checkout is None else checkout
        check_report(
            checkout, json.loads((root / REPORT).read_text()), json.loads((root / PROBE).read_text()), source
        )
        verify_encoder_tools(
            checkout, root / "build/evidence", json.loads((root / ENCODER_TOOLS_REPORT).read_text()), source
        )
        verify_checkout_receipt(checkout, json.loads((root / LAMBDA_REPORT).read_text()), source["sha"])
        validate_capacity(
            json.loads((root / CAPACITY_TEMPLATE).read_text()),
            json.loads((root / CAPACITY_REPORT).read_text()),
            source,
            digest(root / CAPACITY_TEMPLATE),
        )
        verify_receipt(
            json.loads((root / FRONTEND_BUILD_REPORT).read_text()),
            checkout,
            source,
            (root / "build/frontend.json").read_bytes(),
        )
        check_receipt(json.loads((root / RUN_RECEIPT).read_text()), source)
        check_trace(json.loads((root / BROWSER_TRACE).read_text()), source, checkout, frontend["files"], PORTS)
        check_browser_coverage(
            json.loads((root / BROWSER_COVERAGE).read_text()), source["sha"], frontend["files"], checkout
        )
    content = {
        "source": source,
        "files": {key: digest(root / key) for key in files(root, group, checkout=checkout or Path("."))},
    }
    if group in ("distribution-core", "native-browser"):
        content["attempt"] = producer_attempt
    if check and json.loads(path.read_text()) != content:
        raise ValueError(f"版・実行元・内容の不一致: {group}")
    if group == "distribution-core":
        check_proof(root, checkout, source, producer_attempt)
    if not check:
        path.write_text(json.dumps(content, sort_keys=True, ensure_ascii=False, indent=2) + "\n")
    return content["files"]


def stage_report_inputs(root, checkout, source):
    if root.resolve().is_relative_to(checkout.resolve()) or checkout.resolve().is_relative_to(root.resolve()):
        raise ValueError("配布物はチェックアウトと別の展開先が必要です。")
    from packages.tools.ci.native_distribution import PRODUCERS, attempt

    if json.loads((root / PRODUCERS).read_text())["attempt"] != attempt():
        raise ValueError("配布結合の過去試行を採用できません。")
    verified = manifest("distribution", root, source, check=True, checkout=checkout)
    inputs = [
        Path(name)
        for name in verified
        if name.startswith("build/evidence/") or name == "cdk.out/Fumitsugi.template.json"
    ]
    for path in inputs:
        target = checkout / path
        if target.exists() or any((checkout / p).is_symlink() for p in (path, *path.parents)):
            raise ValueError(f"既存の証跡入力を上書きしません: {path}")
    for path in inputs:
        target = checkout / path
        target.parent.mkdir(parents=True, exist_ok=True)
        with (root / path).open("rb") as src, target.open("xb") as dest:
            shutil.copyfileobj(src, dest)


def lineage(pulls, source):
    matches = [
        p
        for p in pulls
        if p["merged_at"]
        and p["merge_commit_sha"] == source["sha"]
        and p["base"]["ref"] == "main"
        and p["base"]["repo"]["full_name"] == source["repository"]
    ]
    if len(matches) != 1 or source["event"] != "push" or source["pr"]:
        raise ValueError("統合版とマージ済みPRが一致しません。")
    (pr,) = matches
    if not re.fullmatch("[0-9a-f]{40}", pr["head"]["sha"]):
        raise ValueError("PR先端SHAが不正です。")
    return {**source, "merged_pr": pr["number"], "head": pr["head"]["sha"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["stamp", "check", "check-extracted", "lineage", "stage-reports"])
    parser.add_argument("group")
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    source = identity()
    if args.action == "lineage":
        print(json.dumps(lineage(json.loads(Path(args.group).read_text()), source), indent=2))
    elif args.action == "stage-reports":
        if args.group != "distribution":
            parser.error("stage-reports は distribution 専用です。")
        stage_report_inputs(args.root, Path.cwd(), source)
    elif args.action == "check-extracted":
        manifest(args.group, args.root, source, check=True, checkout=Path.cwd())
    else:
        manifest(args.group, args.root, source, check=args.action == "check")
