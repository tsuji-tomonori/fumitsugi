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


def test_capacity_construct_reference_and_quota_binding(tmp_path, expected_error):
    """構築パスの独立記録・資源種別・実参照・厳密な計測分母を照合し、既定枠を実アカウント残量に置き換えない。"""
    from packages.tools.ci import capacity

    source = {"sha": "a" * 40}
    report = capacity_evidence(tmp_path, source)
    directory = tmp_path / "capacity-fixture"
    template = json.loads((tmp_path / capacity.TEMPLATE).read_text())
    measurements = report["measurements"]
    sha = report["template_sha256"]
    metadata = directory / "Fumitsugi.metadata.json"
    original = metadata.read_text()
    paths = capacity.verify_assembly_ownership(template, directory)
    assert len(paths) == len(template["Resources"])
    assert paths["Api"] == "/Fumitsugi/ApiHandler/Resource"
    for changed in ("wrong-owner", "foreign-stack", "unknown-reference", "missing-dependency"):
        altered = deepcopy(template)
        api = altered["Resources"]["Api"]
        if changed == "wrong-owner":
            api["Metadata"]["FumitsugiConstruct"] = "Fumitsugi/Documents/OtherResource"
            # 補助パスを装っても、独立論理ID記録と資源種別の双方の検査に反する。
            with expected_error(ValueError, match="独立記録"):
                capacity.verify_assembly_ownership(altered, directory)
            assert capacity.ownership(api)[1] == "用途未登録"
            with expected_error(ValueError, match="用途"):
                capacity.ownership(api, strict=True)
            reason = "用途"
        elif changed == "foreign-stack":
            api["Metadata"]["FumitsugiConstruct"] = "OtherStack/ApiHandler/Resource"
            reason = "構築パス"
        elif changed == "unknown-reference":
            api["Properties"]["Synthetic"] = {"Ref": "unknown-private-reference"}
            reason = "依存先"
        else:
            api["DependsOn"] = "unknown-private-reference"
            reason = "依存先"
        with expected_error(ValueError, match=reason):
            capacity.capacity_report(altered, measurements, source, sha)
        if changed in {"unknown-reference", "missing-dependency"}:
            rows = "\n".join(capacity.inventory(altered))
            assert "未解決参照1件" in rows and "unknown-private-reference" not in rows
    for changed in ("missing", "duplicate", "wrong-path", "unknown-id"):
        data = json.loads(original)
        record = data["/Fumitsugi/ApiHandler/Resource"]
        if changed == "missing":
            del data["/Fumitsugi/ApiHandler/Resource"]
        elif changed == "duplicate":
            record.extend(deepcopy(record))
        elif changed == "wrong-path":
            data["/Fumitsugi/Other/Resource"] = data.pop("/Fumitsugi/ApiHandler/Resource")
        else:
            data["/Fumitsugi/Unknown"] = [{"type": "aws:cdk:logicalId", "data": "Unknown"}]
        metadata.write_text(json.dumps(data))
        with expected_error(ValueError, match="独立記録"):
            capacity.verify_assembly_ownership(template, directory)
    metadata.write_text('{"duplicate": [], "duplicate": []}')
    with expected_error(ValueError, match="独立記録"):
        capacity.verify_assembly_ownership(template, directory)
    metadata.unlink()
    with expected_error(ValueError, match="独立した合成記録"):
        capacity.verify_assembly_ownership(template, directory)
    metadata.write_text(original)
    assert capacity.verify_assembly_ownership(template, directory) == paths
    # CDK CLI が合成時に作る唯一の標準生成資源。独立記録自体は省略できない。
    generated = deepcopy(template)
    generated["Resources"]["CDKMetadata"] = {"Type": "AWS::CDK::Metadata", "Properties": {"Analytics": "fixture"}}
    generated_path = "/Fumitsugi/CDKMetadata/Default"
    generated_data = json.loads(original) | {
        generated_path: [{"type": "aws:cdk:logicalId", "data": "CDKMetadata"}]
    }
    metadata.write_text(json.dumps(generated_data))
    assert capacity.verify_assembly_ownership(generated, directory) == paths | {"CDKMetadata": generated_path}
    generated_report = capacity.capacity_report(generated, measurements, source, sha)
    assert generated_report["observations"]["スタック資源数"] == 8
    assert capacity.ownership(generated["Resources"]["CDKMetadata"], strict=True) == (
        generated_path.removeprefix("/"),
        "CDK構成のメタデータ",
        "CDK補助",
    )
    for defect in ("id", "type", "template-path", "record-path", "record-missing", "normal-missing"):
        changed = deepcopy(generated)
        records = deepcopy(generated_data)
        if defect == "id":
            changed["Resources"]["OtherMetadata"] = changed["Resources"].pop("CDKMetadata")
            records[generated_path][0]["data"] = "OtherMetadata"
        elif defect == "type":
            changed["Resources"]["CDKMetadata"]["Type"] = "AWS::Lambda::Alias"
        elif defect == "template-path":
            changed["Resources"]["CDKMetadata"]["Metadata"] = {"FumitsugiConstruct": "Fumitsugi/Other/Default"}
        elif defect == "record-path":
            records["/Fumitsugi/Other/Default"] = records.pop(generated_path)
        elif defect == "record-missing":
            records.pop(generated_path)
        else:
            changed["Resources"]["Api"].pop("Metadata")
            records["/"] = records.pop("/Fumitsugi/ApiHandler/Resource")
        metadata.write_text(json.dumps(records))
        with expected_error(ValueError, match="独立記録"):
            capacity.verify_assembly_ownership(changed, directory)
    metadata.write_text(original)
    assert capacity.verify_assembly_ownership(template, directory) == paths
    # 既存生成物の型を数値と同値なbool/floatへ差し替えても、同一証跡と認めない。
    for key, value in (("最大付属レイヤー数", True), ("スタック資源数", 7.0)):
        altered = deepcopy(report)
        altered["observations"][key] = value
        with expected_error(ValueError, match="容量証跡"):
            capacity.validate_report(template, altered, source, sha)
    altered = deepcopy(measurements)
    altered["extra"] = "private-unknown"
    with expected_error(ValueError, match="余剰"):
        capacity.capacity_report(template, altered, source, sha)
    altered = deepcopy(measurements)
    altered["functions"]["Api"]["extra"] = "private-unknown"
    with expected_error(ValueError, match="配布サイズ"):
        capacity.capacity_report(template, altered, source, sha)
    default = next(limit for limit in capacity.OFFICIAL_LIMITS if limit["name"] == "同時実行")
    account = {
        "name": "同時実行",
        "scope": "アカウント",
        "value": 12,
        "source": "合成",
        "at": "2026-12-25T00:00:00+09:00",
    }
    assert capacity.margin(11, default) is None and capacity.margin(1001, default) is None
    assert [capacity.margin(value, account) for value in (11, 12, 13)] == [1, 0, -1]
    for invalid in ({"source": " "}, {"source": 7}, {"at": 123}):
        with expected_error(ValueError, match="割当"):
            capacity.margin(11, account | invalid)
    rows = "\n".join(capacity.inventory(template, [*report["limits"], account], {"同時実行": 11}))
    assert "|同時実行|11|公式|1000（リージョン既定割当・調整可能（アカウント実値ではない））|未判定|" in rows
    assert "|同時実行|11|アカウント|12|1|" in rows
    published = "\n".join(capacity.inventory(template, report["limits"], report["observations"]))
    assert "|同時実行|未取得|アカウント|未取得|未判定|" in published
    assert capacity.validate_report(template, report, source, sha) == report
    scope = {row["service"]: row for row in report["service_quota_scope"]}
    assert set(scope) == {"CloudFormation", "Cognito", "DSQL", "Lambda", "S3"}
    assert scope["S3"]["resource_types"] == {"AWS::S3::Bucket": 3}
    assert scope["S3"]["official"][0]["stack_configured"] == 3
    assert scope["DSQL"]["official"][0]["stack_configured"] is None
    assert all(
        row["account"] == {"status": "未取得", "quota": None, "usage": None, "remaining": None}
        for row in scope.values()
    )
    assert all(row["official"][0]["source"].startswith("https://docs.aws.amazon.com/") for row in scope.values())
    assert "構成数はアカウント全体の使用量ではなく" in published
    for defect in ("missing", "account", "default", "configured"):
        forged = deepcopy(report)
        [s3] = [row for row in forged["service_quota_scope"] if row["service"] == "S3"]
        if defect == "missing":
            forged["service_quota_scope"].remove(s3)
        elif defect == "account":
            s3["account"].update(status="取得済み", quota=10000, usage=3, remaining=9997)
        elif defect == "default":
            s3["official"][0]["value"] += 1
        else:
            s3["official"][0]["stack_configured"] = 0
        with expected_error(ValueError, match="容量証跡"):
            capacity.validate_report(template, forged, source, sha)
    # 未構成サービスの明示IAM許可を一覧に含め、未知の許可を無制限と表示しない。
    added = deepcopy(template)
    added["Resources"]["Policy"] = {
        "Type": "AWS::IAM::Policy",
        "Properties": {
            "PolicyDocument": {
                "Statement": [
                    {"Effect": "Allow", "Action": "states:StartExecution"},
                    {"Effect": "Allow", "Action": ["unknown:Operation", "s3:GetObject"]},
                    {"Effect": "Deny", "Action": "unneeded:Operation"},
                ]
            }
        },
    }
    added_scope = {row["service"]: row for row in capacity.service_quota_scope(added)}
    assert (
        added_scope["StepFunctions"]["explicit_iam_permission"]
        and not added_scope["StepFunctions"]["resource_types"]
    )
    assert added_scope["S3"]["explicit_iam_permission"]
    unknown = added_scope["未登録IAMサービス"]
    assert unknown["official_status"] == "未取得" and unknown["official"] == []
    assert unknown["account"]["remaining"] is None
    assert "unneeded" not in str(added_scope)


def test_capacity_tag_shape(tmp_path, expected_error):
    """実資源種別ごとのタグ構造・項目を区別し、不正な形状やタグ非対応資源を管理済みとしない。"""
    from packages.tools.ci.capacity import management

    source = {"sha": "a" * 40}
    report = capacity_evidence(tmp_path, source)
    template = json.loads((tmp_path / "cdk.out/Fumitsugi.template.json").read_text())
    resources = template["Resources"]
    # 固定用途・正規タグを持つ既存資源は引き続き受け付ける。
    assert capacity_report(template, report["measurements"], source, report["template_sha256"]) == report
    assert (
        management(resources["Documents7E5B2978"], strict=True)
        == "Application=Fumitsugi、FumitsugiPurpose=revisions"
    )
    for identifier, field, wrong in (
        ("Documents7E5B2978", "Tags", {"Application": "Fumitsugi", "FumitsugiPurpose": "revisions"}),
        ("Users0A0EEA89", "UserPoolTags", [{"Key": "Application", "Value": "Fumitsugi"}]),
    ):
        wrong_template = deepcopy(template)
        wrong_template["Resources"][identifier]["Properties"][field] = wrong
        with expected_error(ValueError, match="管理タグの形式"):
            capacity_report(wrong_template, report["measurements"], source, report["template_sha256"])

    tags = {"Application": "Fumitsugi", "Private": "非掲載の合成値"}
    for kind in ("AWS::ApiGatewayV2::Api", "AWS::ApiGatewayV2::Stage"):
        obj = {"Type": kind, "Properties": {"Tags": tags}}
        observed = management(obj, strict=True)
        assert observed == "Application=Fumitsugi、その他1件（値は非掲載）"
        assert "非掲載の合成値" not in observed
        obj["Properties"]["Tags"] = [{"Key": key, "Value": value} for key, value in tags.items()]
        with expected_error(ValueError, match="管理タグの形式"):
            management(obj, strict=True)

    invalid = [
        {
            "Type": "AWS::S3::Bucket",
            "Properties": {"Tags": [{"Key": "Application", "Value": "Fumitsugi", "unexpected": 1}]},
        },
        {
            "Type": "AWS::Cognito::UserPool",
            "Properties": {"UserPoolTags": tags, "Tags": [{"Key": "Application", "Value": "Fumitsugi"}]},
        },
        {"Type": "AWS::Lambda::Alias", "Properties": {"Tags": tags}},
        {"Type": "AWS::CDK::Metadata", "Properties": {"UserPoolTags": tags}},
    ]
    for obj in invalid:
        with expected_error(ValueError, match="管理タグの形式"):
            management(obj, strict=True)
        assert management(obj) == "管理タグ形式不明"
    assert management({"Type": "AWS::Lambda::Alias"}, strict=True) == "タグ非対応"
    assert management({"Type": "AWS::S3::Bucket"}) == "タグ対応・管理タグ未設定"
