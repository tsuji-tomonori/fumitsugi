"""合成資源の依存先と観測できた割当の残量を分けて表示する。"""

import hashlib
import json
import re
from datetime import datetime
from pathlib import Path, PurePosixPath
from stat import S_ISLNK
from zipfile import BadZipFile, ZipFile

SUB_VARIABLE = re.compile(r"\$\{([A-Za-z][A-Za-z0-9_.:]*)\}")


CFN_LIMIT = 500
LAMBDA_LIMIT = 250 * 1024**2
LAMBDA_LAYER_LIMIT = 5
OFFICIAL_LIMITS = (
    {
        "name": "スタック資源数",
        "scope": "公式",
        "value": CFN_LIMIT,
        "source": "https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-limits.html",
        "at": "2026-12-24T16:50:31+00:00",
        "kind": "固定上限",
    },
    {
        "name": "最大関数サイズ（バイト）",
        "scope": "公式",
        "value": LAMBDA_LIMIT,
        "source": "https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html",
        "at": "2026-12-24T16:50:31+00:00",
        "kind": "展開後・レイヤー込み・固定上限",
    },
    {
        "name": "最大付属レイヤー数",
        "scope": "公式",
        "value": LAMBDA_LAYER_LIMIT,
        "source": "https://docs.aws.amazon.com/general/latest/gr/lambda-service.html",
        "at": "2026-12-24T18:58:30+00:00",
        "kind": "関数当たりの固定上限",
    },
    {
        "name": "同時実行",
        "scope": "公式",
        "value": 1000,
        "source": "https://docs.aws.amazon.com/general/latest/gr/lambda-service.html",
        "at": "2026-12-24T16:50:31+00:00",
        "kind": "リージョン既定割当・調整可能（アカウント実値ではない）",
    },
)
REPORT = Path("build/evidence/capacity.json")
TEMPLATE = Path("cdk.out/Fumitsugi.template.json")
PURPOSE = {
    "Site": "ポータル配信資材とその保護",
    "Documents": "承認済み本文・添付と版の保持",
    "Evidence": "検証証跡の保存",
    "Database": "業務状態の永続保存",
    "ApplicationRole": "APIと索引の最小権限",
    "OriginSecret": "CloudFront入口の信頼境界",
    "FailedIndex": "失敗した索引の再調査",
    "Publication": "確定版の非同期索引",
    "Operations": "業務ログと障害購読",
    "Failures": "障害通知の配信先",
    "FailureDelivery": "障害通知の再送",
    "ErrorReporter": "障害ログの匿名化と配送開始",
    "JapaneseEncoder": "検索モデルの推論",
    "EncoderLive": "検索モデルの配備版",
    "DatabaseDependencies": "DBクライアントの依存ライブラリ",
    "ApiHandler": "文書・承認・認可API",
    "ApiLive": "APIの配備版",
    "IndexHandler": "公開版の非同期索引",
    "WorkerLive": "索引の配備版",
    "Migrate": "スキーマと接続権限の移行",
    "Api": "HTTP入口とJWT認証・統合ルート",
    "Portal": "CloudFrontによる配信と入口制限",
    "Users": "認証とユーザー管理",
    "DirectoryInvite": "利用者の招待・所属確認",
    "TestIdentity": "隔離した検証利用者の管理",
    "TestDataCleanup": "検証資材だけの片付け",
    "AdminGroup": "管理者の認証グループ",
    "AuditGroup": "監査担当の認証グループ",
    "BrowserSession": "ブラウザー認証セッション",
    "PublishSite": "配備済み画面資材の転送",
}
BUCKET_PURPOSE = {"Site": "portal", "Documents": "revisions", "Evidence": "verification"}
TAG_FIELDS = {
    **dict.fromkeys(
        (
            "AWS::S3::Bucket",
            "AWS::DSQL::Cluster",
            "AWS::IAM::Role",
            "AWS::SecretsManager::Secret",
            "AWS::SQS::Queue",
            "AWS::Logs::LogGroup",
            "AWS::SNS::Topic",
            "AWS::StepFunctions::StateMachine",
            "AWS::Lambda::Function",
            "AWS::Lambda::EventSourceMapping",
            "AWS::ApiGatewayV2::Api",
            "AWS::ApiGatewayV2::Stage",
            "AWS::CloudFront::Distribution",
        ),
        "Tags",
    ),
    "AWS::Cognito::UserPool": "UserPoolTags",
}
NO_TAGS = frozenset(
    (
        "AWS::S3::BucketPolicy",
        "AWS::IAM::Policy",
        "AWS::SQS::QueuePolicy",
        "AWS::Logs::SubscriptionFilter",
        "AWS::Lambda::Permission",
        "AWS::Lambda::Version",
        "AWS::Lambda::Alias",
        "AWS::Lambda::LayerVersion",
        "AWS::ApiGatewayV2::Integration",
        "AWS::ApiGatewayV2::Route",
        "AWS::ApiGatewayV2::Authorizer",
        "AWS::CloudFront::OriginAccessControl",
        "AWS::Cognito::UserPoolDomain",
        "AWS::Cognito::UserPoolClient",
        "AWS::Cognito::UserPoolGroup",
        "Custom::CDKBucketDeployment",
        "AWS::CDK::Metadata",
    )
)
# 2026-12-24公式main 3fbf5d1 と同ツリーの合成で確認した業務データ保持資源。
RETAINED = {
    "SiteE53D7754": "AWS::S3::Bucket",
    "Documents7E5B2978": "AWS::S3::Bucket",
    "Evidence4CC26D68": "AWS::S3::Bucket",
    "Database": "AWS::DSQL::Cluster",
    "Users0A0EEA89": "AWS::Cognito::UserPool",
}


def ownership(resource, *, strict=False):
    kind = resource["Type"]
    path = resource.get("Metadata", {}).get("FumitsugiConstruct")
    segments = path.split("/") if isinstance(path, str) else []
    owner = segments[1] if len(segments) >= 2 else ""
    purpose = PURPOSE.get(owner)
    if owner.startswith("Custom::CDKBucketDeployment"):
        purpose, classification = "CDKが生成した画面配備の補助関数・権限", "CDK補助"
    elif kind == "AWS::CDK::Metadata":
        purpose, classification = "CDK構成のメタデータ", "CDK補助"
    else:
        classification = "構成要素" if len(segments) == 2 or segments[2:] == ["Resource"] else "CDK補助"
    if strict and (not purpose or (not segments and kind != "AWS::CDK::Metadata")):
        raise ValueError("CDK構築パスと用途が未登録です。")
    return path or "構築パス未確認", purpose or "用途未登録", classification


def management(resource, *, strict=False, required_bucket=None):
    kind = resource["Type"]
    field = TAG_FIELDS.get(kind)
    raw = resource.get("Properties", {}).get(field, {})
    if isinstance(raw, list):
        if any(
            not isinstance(row, dict) or not isinstance(row.get("Key"), str) or "Value" not in row for row in raw
        ):
            if strict:
                raise ValueError("管理タグの形式が不正です。")
            return "管理タグ形式不明"
        tags = {row["Key"]: row["Value"] for row in raw}
        if len(tags) != len(raw):
            if strict:
                raise ValueError("管理タグが重複しています。")
            return "管理タグ重複"
    else:
        tags = raw if isinstance(raw, dict) else {}
    if field:
        if tags.get("Application") != "Fumitsugi":
            if strict:
                raise ValueError("タグ対応資源の管理Applicationタグが未設定です。")
            return "タグ対応・管理タグ未設定"
        path = resource.get("Metadata", {}).get("FumitsugiConstruct", "")
        owner = path.split("/")[1] if isinstance(path, str) and "/" in path else None
        required = (required_bucket or BUCKET_PURPOSE.get(owner)) if kind == "AWS::S3::Bucket" else None
        if required is not None and (
            tags.get("FumitsugiPurpose") != required or BUCKET_PURPOSE.get(owner) != required
        ):
            if strict:
                raise ValueError("バケットの管理用途タグが構築要素と一致しません。")
            return "Application=Fumitsugi、用途タグ不一致"
        known = [f"Application={tags['Application']}"]
        if tags.get("FumitsugiPurpose") in ("portal", "revisions", "verification"):
            known.append("FumitsugiPurpose=" + tags["FumitsugiPurpose"])
        if unknown := len(tags) - len(known):
            known.append(f"その他{unknown}件（値は非掲載）")
        return "、".join(known)
    if kind in NO_TAGS:
        return "タグ非対応"
    if strict:
        raise ValueError("タグの対応状況が未登録です。")
    return "タグ対応未確認"


def retained_resources(template, prior=RETAINED):
    for identifier, kind in prior.items():
        resource = template["Resources"].get(identifier, {})
        if (
            resource.get("Type") != kind
            or resource.get("DeletionPolicy") != "Retain"
            or resource.get("UpdateReplacePolicy") != "Retain"
        ):
            raise ValueError("既存保持資源の論理IDまたは保持方針が変わりました。")
    return sorted(prior)


def sha_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def unpacked_size(path, packaging):
    if path.is_symlink():
        raise ValueError("配布資材にシンボリックリンクがあります。")
    if packaging == "zip" and path.is_dir():
        files = list(path.rglob("*"))
        if not files or any(item.is_symlink() or not (item.is_dir() or item.is_file()) for item in files):
            raise ValueError("配布資材が空かリンクを含みます。")
        regular = [item for item in files if item.is_file()]
        if not regular:
            raise ValueError("配布資材にファイルがありません。")
        return sum(item.stat().st_size for item in regular)
    if packaging == "file" and path.is_file():
        try:
            with ZipFile(path) as archive:
                entries = archive.infolist()
                files = [entry for entry in entries if not entry.is_dir()]
                if not files or len({entry.filename for entry in files}) != len(files):
                    raise ValueError("配布ZIPが空か重複しています。")
                if any(
                    S_ISLNK(entry.external_attr >> 16)
                    or PurePosixPath(entry.filename).is_absolute()
                    or ".." in PurePosixPath(entry.filename).parts
                    or "\\" in entry.filename
                    for entry in entries
                ):
                    raise ValueError("配布ZIPの参照先またはリンクが不正です。")
                total = sum(entry.file_size for entry in files)
                if total > LAMBDA_LIMIT or archive.testzip() is not None:
                    raise ValueError("配布ZIPの上限または内容が不正です。")
                return total
        except BadZipFile as exc:
            raise ValueError("配布ZIPの内容が不正です。") from exc
    raise ValueError("配布資材の展開方式が未確認です。")


def asset_index(directory):
    assembly = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
    assets = {}
    for item in assembly["artifacts"].values():
        if item["type"] != "cdk:asset-manifest":
            continue
        manifest = directory / item["properties"]["file"]
        if not manifest.resolve().is_relative_to(directory.resolve()):
            raise ValueError("配布manifestの参照先が不正です。")
        for entry in json.loads(manifest.read_text(encoding="utf-8"))["files"].values():
            source = entry["source"]
            for dest in entry["destinations"].values():
                key = dest["objectKey"]
                if key in assets and assets[key] != source:
                    raise ValueError("配布オブジェクトの参照先が重複しています。")
                assets[key] = source
    return assets


def measure(template, directory, assets):
    resources = template["Resources"]
    cache = {}

    def size(properties):
        key = properties.get("S3Key")
        if not isinstance(key, str) or key not in assets:
            raise ValueError("Lambda配布資材をmanifestで特定できません。")
        if key not in cache:
            source = assets[key]
            path = directory / source.get("path", "")
            if not path.resolve().is_relative_to(directory.resolve()):
                raise ValueError("配布資材が合成フォルダの外を参照しています。")
            cache[key] = unpacked_size(path, source.get("packaging"))
        return cache[key]

    layers = {
        name: size(row["Properties"]["Content"])
        for name, row in resources.items()
        if row["Type"] == "AWS::Lambda::LayerVersion"
    }
    functions = {}
    for name, row in resources.items():
        if row["Type"] != "AWS::Lambda::Function":
            continue
        props = row["Properties"]
        code = size(props["Code"])
        attached = []
        for ref in props.get("Layers", []):
            if not isinstance(ref, dict) or set(ref) != {"Ref"} or ref["Ref"] not in layers:
                raise ValueError("付属Lambdaレイヤーの実サイズが未確認です。")
            attached.append(ref["Ref"])
        if len(set(attached)) != len(attached):
            raise ValueError("Lambdaレイヤー参照が重複しています。")
        reserved = props.get("ReservedConcurrentExecutions")
        if reserved is not None and (type(reserved) is not int or reserved < 0):
            raise ValueError("予約同時実行数が未確認です。")
        functions[name] = {
            "code": code,
            "layers": attached,
            "total": code + sum(layers[key] for key in attached),
            "reserved": reserved,
        }
    return {"layers": layers, "functions": functions}


def capacity_report(template, measurements, source, template_sha):
    resources = template["Resources"]
    kept = retained_resources(template)
    paths = set()
    for identifier, resource in resources.items():
        path, _, _ = ownership(resource, strict=True)
        if path in paths:
            raise ValueError("CDK構築パスが重複しています。")
        paths.add(path)
        # 論理IDの意味を変えたメタデータを付けても既存本文の用途を置き換えない。
        required_bucket = {
            "SiteE53D7754": "portal",
            "Documents7E5B2978": "revisions",
            "Evidence4CC26D68": "verification",
        }.get(identifier)
        management(resource, strict=True, required_bucket=required_bucket)
    functions, layers = measurements["functions"], measurements["layers"]
    expected_functions = {key for key, row in resources.items() if row["Type"] == "AWS::Lambda::Function"}
    expected_layers = {key for key, row in resources.items() if row["Type"] == "AWS::Lambda::LayerVersion"}
    if set(functions) != expected_functions or set(layers) != expected_layers or not functions:
        raise ValueError("全Lambdaとレイヤーの配布サイズが未確認です。")
    if len(resources) > CFN_LIMIT or any(
        type(value) is not int or not 0 <= value <= LAMBDA_LIMIT for value in layers.values()
    ):
        raise ValueError("スタック資源上限または配布サイズが不正です。")
    for key, item in functions.items():
        props = resources[key]["Properties"]
        expected = [entry["Ref"] for entry in props.get("Layers", [])]
        if len(expected) > LAMBDA_LAYER_LIMIT:
            raise ValueError("付属Lambdaレイヤー数が公式上限を超えています。")
        if len(set(expected)) != len(expected) or any(layer not in layers for layer in expected):
            raise ValueError("付属Lambdaレイヤー参照が重複または未確認です。")
        if (
            type(item["code"]) is not int
            or item["code"] < 0
            or item["layers"] != expected
            or item["reserved"] != props.get("ReservedConcurrentExecutions")
            or (item["reserved"] is not None and (type(item["reserved"]) is not int or item["reserved"] < 0))
            or type(item["total"]) is not int
            or item["total"] != item["code"] + sum(layers[layer] for layer in expected)
            or item["total"] > LAMBDA_LIMIT
        ):
            raise ValueError("Lambdaの配布サイズ・レイヤー・上限が不正です。")
    observations = {
        "スタック資源数": len(resources),
        "最大関数サイズ（バイト）": max(row["total"] for row in functions.values()),
        "最大付属レイヤー数": max(len(row["layers"]) for row in functions.values()),
        "同時実行": None,
    }
    return {
        "source": source,
        "template_sha256": template_sha,
        "retained": kept,
        "limits": list(OFFICIAL_LIMITS),
        "measurements": measurements,
        "observations": observations,
        "account": {
            "status": "未取得",
            "reason": "CIは隔離合成。アカウント固有の割当と使用中の同時実行は未観測。",
        },
        "reserved_concurrency": sum(row["reserved"] or 0 for row in functions.values()),
    }


def validate_report(template, report, source, template_sha):
    expected = capacity_report(template, report["measurements"], source, template_sha)
    if report != expected:
        raise ValueError("容量証跡の合成元・配布サイズまたは取得元が一致しません。")
    return expected


def main():
    from packages.tools.ci.provenance import identity

    root = TEMPLATE.parent.resolve()
    template = json.loads(TEMPLATE.read_text(encoding="utf-8"))
    report = capacity_report(template, measure(template, root, asset_index(root)), identity(), sha_file(TEMPLATE))
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("\n".join(inventory(template, report["limits"], report["observations"])))


def substitution_references(substitution):
    if isinstance(substitution, str):
        text, variables = substitution, {}
    elif (
        isinstance(substitution, list)
        and len(substitution) == 2
        and isinstance(substitution[0], str)
        and isinstance(substitution[1], dict)
    ):
        text, variables = substitution
    else:
        return
    for name in SUB_VARIABLE.findall(text):
        if name not in variables:
            yield name.partition(".")[0]


def references(value):
    if isinstance(value, dict):
        for name, item in value.items():
            if name == "Ref" and isinstance(item, str):
                yield item
            if name == "Fn::GetAtt":
                yield item[0] if isinstance(item, list) else item.split(".")[0]
            if name == "Fn::Sub":
                yield from substitution_references(item)
            yield from references(item)
    elif isinstance(value, list):
        for item in value:
            yield from references(item)


def margin(usage, limit):
    if usage is not None and (type(usage) is not int or usage < 0):
        raise ValueError("使用量が不正です。")
    if limit is None:
        return None
    if (
        limit["scope"] not in {"公式", "アカウント"}
        or not limit["source"]
        or datetime.fromisoformat(limit["at"]).tzinfo is None
        or type(limit["value"]) is not int
        or limit["value"] < 0
    ):
        raise ValueError("割当の出所か値が不正です。")
    return limit["value"] - usage if usage is not None else None


def inventory(template, limits=(), observations=None):
    resources = template["Resources"]
    rows = ["", "## 構成要素と参照先", "", "|論理ID|構築パス・用途|種別|管理タグ|依存先|", "|---|---|---|---|---|"]
    for key, r in sorted(resources.items()):
        props = r.get("Properties", {})
        path, purpose, classification = ownership(r)
        deps = r.get("DependsOn", [])
        links = (set(references(props)) | set([deps] if isinstance(deps, str) else deps)) & resources.keys()
        rows.append(
            f"|{key}|{path} ・ {purpose}|{classification}|{management(r)}|{'、'.join(sorted(links)) or 'なし'}|"
        )
    rows += [
        "",
        "## 使用見込みと余裕",
        "",
        "|項目|見込み|区分|上限|残量|取得元|取得日時|",
        "|---|---|---|---|---|---|---|",
    ]
    for name, used in {
        "スタック資源数": len(resources),
        "最大関数サイズ（バイト）": None,
        "最大付属レイヤー数": None,
        "同時実行": None,
        **(observations or {}),
    }.items():
        for scope in ("公式", "アカウント"):
            found = [r for r in limits if r["name"] == name and r["scope"] == scope]
            if len(found) > 1:
                raise ValueError("割当が重複しています。")
            record = found[0] if found else {}
            left = margin(used, record or None)
            rows.append(
                f"|{name}|{used if used is not None else '未取得'}|{scope}|{record.get('value', '未取得')}{'（' + record['kind'] + '）' if record.get('kind') else ''}|{left if left is not None else '未判定'}|{record.get('source', '未取得')}|{record.get('at', '未取得')}|"
            )
    return rows


def events(template):
    from packages.backend.src.event_log import Operation
    from packages.tools.ci.registry import REGISTRY

    rows = ["", "## 関数と出力条件", "", "|論理ID|呼び出し先|出力|確認先|", "|---|---|---|---|"]
    for key, r in sorted(template["Resources"].items()):
        if r["Type"] != "AWS::Lambda::Function":
            continue
        handler = r["Properties"].get("Handler", "未設定")
        sources = {
            "packages.backend.src.api.handler": (
                Operation.API + "・" + Operation.PUBLICATION,
                "要求IDから応答と公開記録を確認",
            ),
            "packages.backend.src.worker.consume": (Operation.INDEX, "相関IDから再試行と失敗キューを確認"),
        }
        event, action = sources.get(handler, ("実行基盤", "実行IDから例外または時間切れを確認"))
        rows.append(f"|{key}|{handler}|{event}|{action}|")
    rows += [
        "",
        "業務ログは500以上をエラー、その他を情報として記録する。実行基盤のエラーは同じ実行IDで照合する。",
        "",
    ]
    for item in REGISTRY:
        for op in item.operations:
            rows.append(f"- `{op}`　{Operation.API}（応答時）・{item.key}")
    return rows


if __name__ == "__main__":
    main()
