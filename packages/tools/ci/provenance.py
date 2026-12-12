"""実測値を生成した版・実行とファイルの内容を、公開前に照合する。"""

import argparse
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

from packages.tools.ci.guide_images import FILES as GUIDE_IMAGES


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


def files(root, group):
    if group == "acceptance":
        return [
            "evidence/test-plan.json",
            "evidence/tests.xml",
            "evidence/condition-results.json",
            "evidence/mutations.json",
            "coverage.json",
            "unit-coverage.json",
        ]
    if group == "distribution":
        screens = json.loads(Path("tests/e2e/screens.json").read_text())
        directory = Path("build/evidence/screenshots")
        expected = {f"{key}.png" for key in screens} | {f"guide-images/{name}" for name in GUIDE_IMAGES}
        actual = {p.relative_to(root / directory).as_posix() for p in (root / directory).rglob("*")}
        if actual != expected | {"guide-images"}:
            raise ValueError("画像の欠落・余剰があります。")
        review = Path("build/evidence/demo-review")
        manifest = json.loads((root / review / "manifest.json").read_text())
        devices = ("desktop", "tablet", "phone")
        expected_review = {(d, f"approval-review-{d}.png", "PUB-045") for d in devices}
        captured = [(r["device"], r["file"], r["condition"]) for r in manifest["captured"]]
        if (
            manifest["source"] != json.loads((root / "build/frontend.json").read_text())["sha"]
            or manifest["demo"]
            != {
                "sha": "3adb33d2737547f32dbb112eeb3853663648312a",
                "second": 23,
                "file": "demo-review.png",
            }
            or len(captured) != len(devices)
            or set(captured) != expected_review
        ):
            raise ValueError("承認画面の証跡が別の版または条件です。")
        review_images = {"manifest.json", "demo-review.png"}
        review_images.update(item[1] for item in expected_review)
        if {p.name for p in (root / review).iterdir()} != review_images:
            raise ValueError("承認画面の証跡が不足しています。")
        intake = Path("build/evidence/demo-intake")
        intake_images = {"145-import-desktop.png", "145-import-mobile.png"}
        if {p.name for p in (root / intake).iterdir()} != intake_images:
            raise ValueError("取り込み画面の証跡が不足しています。")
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
            "cdk.out/Fumitsugi.template.json",
            *((directory / name).as_posix() for name in sorted(expected)),
            *((review / name).as_posix() for name in sorted(review_images)),
            *((intake / name).as_posix() for name in sorted(intake_images)),
        ]
    if group == "scale":
        return ["audit-scale.json"]
    if group == "verification":
        return sorted(
            str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p != root / "verification.json"
        )
    raise ValueError(group)


def manifest(group, root, source, check=False):
    path = root / (group + ".json")
    if group == "distribution" and json.loads((root / "build/frontend.json").read_text())["sha"] != source["sha"]:
        raise ValueError("配布物が別の版です。")
    content = {"source": source, "files": {key: digest(root / key) for key in files(root, group)}}
    if check:
        if json.loads(path.read_text()) != content:
            raise ValueError(f"版・実行元・内容の不一致: {group}")
    else:
        path.write_text(json.dumps(content, sort_keys=True, ensure_ascii=False, indent=2) + "\n")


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
    parser.add_argument("action", choices=["stamp", "check", "lineage"])
    parser.add_argument("group")
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    source = identity()
    if args.action == "lineage":
        print(json.dumps(lineage(json.loads(Path(args.group).read_text()), source), indent=2))
    else:
        manifest(args.group, args.root, source, check=args.action == "check")
