"""合成したLambdaの付属レイヤー上限と資源用途を照合する。"""

import json
from copy import deepcopy
from zipfile import ZipFile

from packages.tools.ci.capacity import asset_index, capacity_report, inventory, measure, unpacked_size
from tests.distribution_fixtures import capacity_evidence


def test_capacity_layer_and_tag_guard(tmp_path, expected_error):
    """実ZIPの展開量と関数当たりのレイヤー数を分け、用途タグ欠落・重複、境界超過と破損ZIPを拒否する。"""
    source = {"sha": "a" * 40}
    record = capacity_evidence(tmp_path, source)
    directory = tmp_path / "capacity-fixture"
    template = json.loads((tmp_path / "cdk.out/Fumitsugi.template.json").read_text())
    assets = asset_index(directory)
    sha = record["template_sha256"]
    assert record["account"]["status"] == "未取得" and record["observations"]["同時実行"] is None

    for tags in (
        [{"Key": "Application", "Value": "Fumitsugi"}],
        [{"Key": "Application", "Value": "Fumitsugi"}, {"Key": "FumitsugiPurpose", "Value": "portal"}],
        [
            {"Key": "Application", "Value": "Other"},
            {"Key": "Application", "Value": "Fumitsugi"},
            {"Key": "FumitsugiPurpose", "Value": "revisions"},
        ],
    ):
        broken = deepcopy(template)
        broken["Resources"]["Documents7E5B2978"]["Properties"]["Tags"] = tags
        with expected_error(ValueError, match="用途タグ|重複"):
            capacity_report(broken, measure(broken, directory, assets), source, sha)

    broken = deepcopy(template)
    document = broken["Resources"]["Documents7E5B2978"]
    document["Metadata"]["FumitsugiConstruct"] = "Fumitsugi/Site/Alternate"
    document["Properties"]["Tags"][1]["Value"] = "portal"
    with expected_error(ValueError, match="用途タグ"):
        capacity_report(broken, measure(broken, directory, assets), source, sha)
    duplicate = deepcopy(template)
    duplicate["Resources"]["Api"]["Properties"]["Layers"] *= 2
    with expected_error(ValueError, match="重複"):
        measure(duplicate, directory, assets)
    forged = deepcopy(record["measurements"])
    forged["functions"]["Api"]["layers"] *= 2
    forged["functions"]["Api"]["total"] += 5
    with expected_error(ValueError, match="重複"):
        capacity_report(duplicate, forged, source, sha)

    layer = template["Resources"]["Layer"]
    for count in range(2, 7):
        key = f"Layer{count}"
        template["Resources"][key] = layer | {
            "Metadata": {"FumitsugiConstruct": f"Fumitsugi/DatabaseDependencies/{key}"}
        }
        template["Resources"]["Api"]["Properties"]["Layers"].append({"Ref": key})
        measured = measure(template, directory, assets)
        assert measured["functions"]["Api"]["total"] == 3 + count * 5
        if count < 4:
            continue
        try:
            checked = capacity_report(template, measured, source, sha)
        except ValueError as exc:
            assert count == 6 and "レイヤー数" in str(exc)
        else:
            assert count <= 5, "[capacity-layer-limit] 一関数への六個の付属レイヤーを拒否する"
            assert checked["observations"]["最大付属レイヤー数"] == count
            assert f"|最大付属レイヤー数|{count}|公式|5（関数当たりの固定上限）|{5 - count}|" in "\n".join(
                inventory(template, checked["limits"], checked["observations"])
            )

    empty = tmp_path / "empty"
    (empty / "sub").mkdir(parents=True)
    with expected_error(ValueError, match="ファイル"):
        unpacked_size(empty, "zip")

    archive = tmp_path / "broken.zip"
    with ZipFile(archive, "w") as zipfile:
        zipfile.writestr("body", b"original-8-byte-content")
    assert unpacked_size(archive, "file") == 23
    archive.write_bytes(archive.read_bytes().replace(b"original-8-byte-content", b"replaced-8-byte-content"))
    with expected_error(ValueError, match="内容"):
        unpacked_size(archive, "file")
    with ZipFile(archive, "w") as zipfile:
        zipfile.writestr("../outside", b"abc")
    with expected_error(ValueError, match="参照先"):
        unpacked_size(archive, "file")
