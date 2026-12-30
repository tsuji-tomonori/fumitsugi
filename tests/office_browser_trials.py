"""Officeの合成原本を編集・承認・閲覧し、取得した版を実機で編集して同じ画面に戻す。"""

import json
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from packages.tools.ci import office_report, portal_shards
from tests import office_desktop as native
from tests import office_journeys as journeys
from tests import office_oracle as oracle


def visit(folder, phase):
    port = portal_shards.PORTS[3]
    env = os.environ.copy()
    for key in (
        "ENCODER",
        "BODY_BUCKET",
        "DSQL_HOST",
        "QUEUE_URL",
        "FUMITSUGI_NATIVE_SPREADSHEETS",
        "FUMITSUGI_OFFICE_MODE",
    ):
        env.pop(key, None)
    env.update(
        FUMITSUGI_TEST_PORT=port,
        PYTHONPATH=str(Path.cwd()),
        FUMITSUGI_BROWSER_PYTHON=sys.executable,
        WIKI_DB=str(folder / "db"),
        WIKI_OBJECTS=str(folder / "store"),
    )
    with TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "build/evidence").mkdir(parents=True)
        with portal_shards.server(root, env, port):
            subprocess.run(
                ["node", "tests/local/office_journey.cjs", str(folder), phase], env=env, check=True, timeout=360
            )
    return json.loads((folder / (phase + ".json")).read_text())


def check_browser(record):
    before, after = record["publish"], record["return"]
    test = record["desktop"]
    for fmt, expected, count in (
        ("xlsx", "合計\t7000\n営業\t4000\n開発\t3000", 6),
        ("docx", "出張の5営業日前までに申請します。", 1),
    ):
        visible = before[fmt]
        edited = after[fmt]
        files = record["files"]
        proof = (
            before["browser"] == after["browser"]
            and visible["reviewed"] == visible["visible"] == expected
            and visible["selection"] == count
            and files["untouched." + fmt] == files["source." + fmt] != files["edited." + fmt]
            and files["returned." + fmt] != files["edited." + fmt] != files["published." + fmt]
        )
        if fmt == "xlsx":
            proof = proof and (
                test["afterRefresh"] == [7000, 4000, 7000, 7000]
                and test["chart"] == [4000, 3000]
                and test["restored"] == [6500, 6500, 3500]
                and edited == dict(generation=3, amounts=["6500", "3500", "3000"], pivots=["6500", "6500"])
            )
        else:
            proof = proof and (
                test["wordUpdated"]
                and test["wordAccepted"]
                and test["finalPages"] == 4
                and test["wordSaved"] == ["returned.docx"]
                and record["policy"]["toc"] == {"申請期限": 3, "別表": 4, "補足": 4}
                and edited == dict(generation=4, pages=4, pending=0, threads=2)
            )
        yield dict(
            issue=459, ac=1, name="編集・承認・読者の画面と承認版の実機編集後の再取込", format=fmt, success=proof
        )
    sdk = record["sdk"]["validations"]
    yield dict(
        issue=459,
        ac=2,
        name="ブラウザーで取得した原本・編集用・配布用と再取込のSDK差分",
        success=sdk.keys() == record["files"].keys()
        and all(
            v == sdk["source.xlsx"]
            if k in {"source.xlsx", "edited.xlsx", "returned.xlsx", "untouched.xlsx"}
            else v["count"] == 0
            for k, v in sdk.items()
        ),
    )


def browser(folder):
    web = Path("packages/frontend").resolve()
    for path in office_report.browser_sources():
        built = web / "dist" / path.relative_to(web / "src/web_app")
        if not built.is_file() or built.read_bytes() != path.read_bytes():
            raise ValueError("ブラウザー試験の前に最新の画面をビルドしてください。")
    folder = folder.resolve()
    source = native.source(folder)
    publication = visit(folder, "publish")
    for fmt in ("xlsx", "docx"):
        del publication[fmt]["id"]
    assert not oracle.book((folder / "edited.xlsx").read_bytes(), 4)
    journeys.verify_word((folder / "edited.docx").read_bytes(), added=False)
    info = native.desktop(
        folder,
        "office_review.ps1",
        ["Test-TravelWorkbook", "Test-TravelPolicy"],
        ["edited.xlsx", "edited.docx"],
        ["returned.xlsx", "returned.docx"],
    )
    assert not oracle.book((folder / "returned.xlsx").read_bytes(), 3)
    report = {
        "source": source,
        "publish": publication,
        "desktop": info,
        "policy": journeys.verify_word((folder / "returned.docx").read_bytes(), added=True),
        "return": visit(folder, "return"),
    }
    names = [
        stem + "." + fmt
        for fmt in ("xlsx", "docx")
        for stem in ("source", "untouched", "published", "edited", "returned")
    ]
    report["files"] = {name: oracle.fingerprint((folder / name).read_bytes()) for name in names}
    report["sdk"] = native.desktop(folder, "office_validate.ps1", [], names, [])
    report["checks"] = list(check_browser(report))
    return report
