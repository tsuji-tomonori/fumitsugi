"""合成資源の依存先と観測できた割当の残量を分けて表示する。"""

import hashlib
import json
import re
from datetime import datetime
from pathlib import Path, PurePosixPath
from stat import S_ISLNK
from zipfile import BadZipFile, ZipFile

from packages.tools.ci.capacity_estimates import estimate

SUB_VARIABLE = re.compile(r"\$\{([A-Za-z][A-Za-z0-9_.:]*)\}")


CFN_LIMIT = 500
LAMBDA_LIMIT = 250 * 1024**2
LAMBDA_LAYER_LIMIT = 5
CDK_METADATA_ID = "CDKMetadata"
CDK_METADATA_TYPE = "AWS::CDK::Metadata"
CDK_METADATA_PATH = "Fumitsugi/CDKMetadata/Default"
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
# 公開資料の代表割当。全サービスの全API割当を網羅する一覧ではない。
# 実アカウントへの照会は行わず、構成資源の数を実使用量に流用しない。
SERVICE_LIMITS = {
    "S3": ("汎用バケット数", 10000, "個/アカウント", True, "s3.html", "AWS::S3::Bucket"),
    "DSQL": ("接続数", 10000, "接続/クラスタ", True, "dsql.html", None),
    "IAM": ("ロール数", 1000, "個/アカウント", True, "iam-service.html", "AWS::IAM::Role"),
    "SecretsManager": (
        "シークレット数",
        500000,
        "個/アカウント・リージョン",
        False,
        "asm.html",
        "AWS::SecretsManager::Secret",
    ),
    "SQS": ("キューポリシーサイズ", 8192, "バイト/キュー", False, "sqs-service.html", None),
    "Logs": ("サブスクリプションフィルター数", 5, "個/ロググループ", False, "cwl_region.html", None),
    "SNS": ("標準トピック数", 100000, "個/アカウント", True, "sns.html", None),
    "StepFunctions": (
        "ステートマシン数",
        100000,
        "個/アカウント・リージョン",
        True,
        "step-functions.html",
        "AWS::StepFunctions::StateMachine",
    ),
    "ApiGatewayV2": ("HTTP APIルート数", 300, "個/HTTP API", True, "apigateway.html", None),
    "CloudFront": ("キャッシュ動作数", 75, "個/ディストリビューション", True, "cf_region.html", None),
    "Cognito": (
        "東京のユーザープール数",
        1000,
        "個/アカウント・東京リージョン",
        True,
        "cognito.html",
        "AWS::Cognito::UserPool",
    ),
}
SERVICE_LIMITS_AT = "2026-12-28T04:21:45+00:00"
ACTION_SERVICES = {
    "apigateway": "ApiGatewayV2",
    "cognito-idp": "Cognito",
    "states": "StepFunctions",
    **{name.lower(): name for name in SERVICE_LIMITS},
    "lambda": "Lambda",
}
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
PRIMARY_TYPES = {
    **dict.fromkeys(("Site", "Documents", "Evidence"), "AWS::S3::Bucket"),
    "Database": "AWS::DSQL::Cluster",
    "ApplicationRole": "AWS::IAM::Role",
    "OriginSecret": "AWS::SecretsManager::Secret",
    **dict.fromkeys(("FailedIndex", "Publication"), "AWS::SQS::Queue"),
    "Operations": "AWS::Logs::LogGroup",
    "Failures": "AWS::SNS::Topic",
    "FailureDelivery": "AWS::StepFunctions::StateMachine",
    **dict.fromkeys(
        (
            "ErrorReporter",
            "JapaneseEncoder",
            "ApiHandler",
            "IndexHandler",
            "Migrate",
            "DirectoryInvite",
            "TestIdentity",
            "TestDataCleanup",
            "BrowserSession",
        ),
        "AWS::Lambda::Function",
    ),
    **dict.fromkeys(("EncoderLive", "ApiLive", "WorkerLive"), "AWS::Lambda::Alias"),
    "DatabaseDependencies": "AWS::Lambda::LayerVersion",
    "Api": "AWS::ApiGatewayV2::Api",
    "Portal": "AWS::CloudFront::Distribution",
    "Users": "AWS::Cognito::UserPool",
    **dict.fromkeys(("AdminGroup", "AuditGroup"), "AWS::Cognito::UserPoolGroup"),
    "PublishSite": "Custom::CDKBucketDeployment",
}
FUNCTION_HELPERS = {"AWS::IAM::Role", "AWS::IAM::Policy", "AWS::Lambda::Version", "AWS::Lambda::Permission"}
OWNER_HELPERS = {
    **dict.fromkeys(("Site", "Documents", "Evidence"), {"AWS::S3::BucketPolicy"}),
    **dict.fromkeys(("FailedIndex", "Publication"), {"AWS::SQS::QueuePolicy"}),
    "ApplicationRole": {"AWS::IAM::Policy"},
    "Operations": {"AWS::Logs::SubscriptionFilter", "AWS::Lambda::Permission"},
    "FailureDelivery": {"AWS::IAM::Role", "AWS::IAM::Policy"},
    **{key: FUNCTION_HELPERS for key, kind in PRIMARY_TYPES.items() if kind == "AWS::Lambda::Function"},
    "IndexHandler": FUNCTION_HELPERS | {"AWS::Lambda::EventSourceMapping"},
    "Api": {
        "AWS::ApiGatewayV2::Stage",
        "AWS::ApiGatewayV2::Integration",
        "AWS::ApiGatewayV2::Route",
        "AWS::ApiGatewayV2::Authorizer",
        "AWS::Lambda::Permission",
    },
    "Portal": {"AWS::CloudFront::OriginAccessControl"},
    "Users": {"AWS::Cognito::UserPoolDomain", "AWS::Cognito::UserPoolClient"},
    "PublishSite": {"AWS::Lambda::LayerVersion"},
}
PSEUDO_PARAMETERS = {
    "AWS::AccountId",
    "AWS::NotificationARNs",
    "AWS::NoValue",
    "AWS::Partition",
    "AWS::Region",
    "AWS::StackId",
    "AWS::StackName",
    "AWS::URLSuffix",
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
TAG_MAP_TYPES = {"AWS::ApiGatewayV2::Api", "AWS::ApiGatewayV2::Stage", "AWS::Cognito::UserPool"}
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
    if kind == CDK_METADATA_TYPE and path is None:
        # CDK自身が合成時に追加する資源は、Stack初期化時の独自メタデータを持たない。
        path = CDK_METADATA_PATH
    segments = path.split("/") if isinstance(path, str) else []
    owner = segments[1] if len(segments) >= 2 else ""
    purpose = PURPOSE.get(owner)
    if kind == CDK_METADATA_TYPE:
        purpose, classification = (
            "CDK構成のメタデータ" if path == CDK_METADATA_PATH else None,
            "CDK補助",
        )
    elif owner.startswith("Custom::CDKBucketDeployment"):
        purpose, classification = "CDKが生成した画面配備の補助関数・権限", "CDK補助"
    else:
        classification = "構成要素" if len(segments) == 2 or segments[2:] == ["Resource"] else "CDK補助"
    expected = {PRIMARY_TYPES.get(owner)}
    if classification == "CDK補助":
        expected |= OWNER_HELPERS.get(owner, set())
        if owner.startswith("Custom::CDKBucketDeployment"):
            expected |= {"AWS::Lambda::Function", "AWS::IAM::Role", "AWS::IAM::Policy"}
    if kind != "AWS::CDK::Metadata" and (
        len(segments) < 2 or segments[0] != "Fumitsugi" or not all(segments) or kind not in expected
    ):
        purpose = None
    if strict and not purpose:
        raise ValueError("CDK構築パスと用途が未登録または資源種別と不一致です。")
    return path or "構築パス未確認", purpose or "用途未登録", classification


def management(resource, *, strict=False, required_bucket=None):
    kind = resource["Type"]
    field = TAG_FIELDS.get(kind)
    properties = resource.get("Properties", {})
    tag_fields = set(properties) & {"Tags", "UserPoolTags"}

    def wrong_shape():
        if strict:
            raise ValueError("管理タグの形式または対応項目が不正です。")
        return "管理タグ形式不明"

    # CFNのmap形式はAPI Gateway V2とCognito UserPoolのみ。その他の登録済み
    # タグ対応資源はKey/Value配列を使い、タグ非対応資源の誤った設定も黙認しない。
    if (field or kind in NO_TAGS) and tag_fields - {field}:
        return wrong_shape()
    shape = dict if kind in TAG_MAP_TYPES or field is None else list
    raw = properties.get(field, shape())
    if not isinstance(raw, shape):
        return wrong_shape()
    if isinstance(raw, list):
        if any(
            not isinstance(row, dict)
            or set(row) != {"Key", "Value"}
            or not isinstance(row["Key"], str)
            or not row["Key"]
            for row in raw
        ):
            return wrong_shape()
        tags = {row["Key"]: row["Value"] for row in raw}
        if len(tags) != len(raw):
            if strict:
                raise ValueError("管理タグが重複しています。")
            return "管理タグ重複"
    else:
        if any(not isinstance(key, str) or not key for key in raw):
            return wrong_shape()
        tags = raw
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
        owner = {"Database": "Database", "Users0A0EEA89": "Users"}.get(identifier)
        if owner and resource.get("Metadata", {}).get("FumitsugiConstruct", "").split("/")[:2] != [
            "Fumitsugi",
            owner,
        ]:
            raise ValueError("既存保持資源の論理IDに対応する用途が変わりました。")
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


def asset_index(directory, *, target=None):
    assembly = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
    if target is not None and assembly["artifacts"].get("Fumitsugi", {}).get("environment") != target:
        raise ValueError("検証用CDKの合成先が固定したアカウント・リージョンと一致しません。")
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
                key, bucket = dest.get("objectKey"), dest.get("bucketName")
                if not isinstance(key, str) or not key or not isinstance(bucket, str) or not bucket:
                    raise ValueError("配布オブジェクトのバケットまたはキーが未確認です。")
                if key in assets and assets[key]["source"] != source:
                    raise ValueError("配布オブジェクトの参照先が重複しています。")
                asset = assets.setdefault(key, {"source": source, "buckets": set()})
                asset["buckets"].add(bucket)
    return {key: {"source": item["source"], "buckets": sorted(item["buckets"])} for key, item in assets.items()}


def assembly_path(identifier, resource):
    generated = resource["Type"] == CDK_METADATA_TYPE
    path = resource.get("Metadata", {}).get("FumitsugiConstruct")
    if (identifier == CDK_METADATA_ID) != generated or (generated and path not in (None, CDK_METADATA_PATH)):
        raise ValueError("CDK構築パスの独立記録と生成メタデータのID・型・パスが不一致です。")
    if generated:
        return "/" + CDK_METADATA_PATH
    if not isinstance(path, str) or not path:
        raise ValueError("CDK構築パスの独立記録と照合する資源のパスがありません。")
    return "/" + path


def verify_assembly_ownership(template, directory):
    """CDKが合成後に出力する論理ID登録を、テンプレートの用途パスから独立に照合する。"""
    metadata = directory / "Fumitsugi.metadata.json"
    if not metadata.is_file() or metadata.is_symlink():
        raise ValueError("CDK構築パスの独立した合成記録がありません。")
    resources = template["Resources"]

    def unique(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("CDK構築パスの独立記録で属性が重複しています。")
        return result

    data = json.loads(metadata.read_text(encoding="utf-8"), object_pairs_hook=unique)
    declared = set().union(
        *(
            template.get(section, {}).keys()
            for section in ("Resources", "Parameters", "Outputs", "Rules", "Conditions", "Mappings")
        )
    )
    paths = {}
    for path, entries in data.items():
        for entry in entries:
            if entry["type"] != "aws:cdk:logicalId":
                continue
            key = entry["data"]
            if key not in declared:
                raise ValueError("CDK構築パスの独立記録に未登録の論理IDがあります。")
            if key in resources:
                if key in paths:
                    raise ValueError("CDK構築パスの独立記録で論理IDが重複しています。")
                paths[key] = path
    expected = {key: assembly_path(key, row) for key, row in resources.items()}
    if paths != expected:
        raise ValueError("CDK構築パスの独立記録に欠落または不一致があります。")
    return paths


def measure(template, directory, assets):
    resources = template["Resources"]
    cache = {}

    def size(properties):
        key, bucket = properties.get("S3Key"), properties.get("S3Bucket")
        if not isinstance(key, str) or key not in assets:
            raise ValueError("Lambda配布資材をmanifestで特定できません。")
        if (
            not isinstance(bucket, str)
            or bucket not in assets[key].get("buckets", [])
            or "S3ObjectVersion" in properties
        ):
            raise ValueError("Lambda配布資材のバケットまたは版をmanifestで特定できません。")
        if key not in cache:
            source = assets[key]["source"]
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


def service_quota_scope(template):
    """合成資源・明示IAM許可のサービス別代表割当を、アカウントの実値と分離する。"""
    groups = {"CloudFormation": {}}
    actions = set()
    for row in template["Resources"].values():
        kind = row["Type"]
        parts = kind.split("::")
        # CDKメタデータ・カスタム資源もスタックの資源数には含める。
        service = parts[1] if len(parts) == 3 and parts[0] == "AWS" and parts[1] != "CDK" else "CloudFormation"
        count = groups.setdefault(service, {})
        count[kind] = count.get(kind, 0) + 1
        props = row.get("Properties", {})
        # 信頼ポリシーのSTS AssumeRoleは業務用IAM操作の列挙に含めない。
        policies = [props.get("PolicyDocument", {})] if kind == "AWS::IAM::Policy" else []
        if kind == "AWS::IAM::Role":
            policies.extend(p.get("PolicyDocument", {}) for p in props.get("Policies", []))
        for policy in policies:
            for statement in policy.get("Statement", []):
                if statement.get("Effect") != "Allow":
                    continue
                allowed = statement.get("Action", [])
                for action in [allowed] if isinstance(allowed, str) else allowed:
                    prefix = action.partition(":")[0] if isinstance(action, str) else ""
                    actions.add(ACTION_SERVICES.get(prefix, "未登録IAMサービス"))
    for service in actions:
        groups.setdefault(service, {})
    rows = []
    for service, counts in sorted(groups.items()):
        if service == "CloudFormation":
            limits = [dict(OFFICIAL_LIMITS[0])]
        elif service == "Lambda":
            limits = [dict(limit) for limit in OFFICIAL_LIMITS[1:]]
        elif service in SERVICE_LIMITS:
            name, value, unit, adjustable, page, resource_type = SERVICE_LIMITS[service]
            limits = [
                {
                    "name": name,
                    "scope": "公式",
                    "value": value,
                    "unit": unit,
                    "kind": "既定割当・調整可能" if adjustable else "固定上限",
                    "source": "https://docs.aws.amazon.com/general/latest/gr/" + page,
                    "at": SERVICE_LIMITS_AT,
                    "stack_configured": counts.get(resource_type, 0) if resource_type else None,
                }
            ]
        else:
            limits = []
        rows.append(
            {
                "service": service,
                "resource_types": dict(sorted(counts.items())),
                "explicit_iam_permission": service in actions,
                "official": limits,
                "official_status": "代表項目確認済み" if limits else "未取得",
                "account": {"status": "未取得", "quota": None, "usage": None, "remaining": None},
            }
        )
    return rows


def capacity_report(template, measurements, source, template_sha):
    resources = template["Resources"]
    kept = retained_resources(template)
    paths = [ownership(resource)[0] for resource in resources.values()]
    if len(paths) != len(set(paths)):
        raise ValueError("CDK構築パスが重複しています。")
    for identifier, resource in resources.items():
        assembly_path(identifier, resource)
        ownership(resource, strict=True)
        dependency_links(template, resource, strict=True)
        # 論理IDの意味を変えたメタデータを付けても既存本文の用途を置き換えない。
        required_bucket = {
            "SiteE53D7754": "portal",
            "Documents7E5B2978": "revisions",
            "Evidence4CC26D68": "verification",
        }.get(identifier)
        management(resource, strict=True, required_bucket=required_bucket)
    if set(measurements) != {"functions", "layers"}:
        raise ValueError("測定対象の未登録または余剰があります。")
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
            set(item) != {"code", "layers", "total", "reserved"}
            or type(item["code"]) is not int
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
        "service_quota_scope": service_quota_scope(template),
        "observations": observations,
        "account": {
            "status": "未取得",
            "reason": "CIは隔離合成。アカウント固有の割当と使用中の同時実行は未観測。",
            "account": None,
            "region": None,
            "source": None,
            "at": None,
            "quota": None,
            "usage": None,
            "remaining": None,
        },
        "reserved_concurrency": sum(row["reserved"] or 0 for row in functions.values()),
    }


def validate_report(template, report, source, template_sha):
    expected = capacity_report(template, report["measurements"], source, template_sha)
    if json.dumps(report, sort_keys=True, allow_nan=False) != json.dumps(
        expected, sort_keys=True, allow_nan=False
    ):
        raise ValueError("容量証跡の合成元・配布サイズまたは取得元が一致しません。")
    return expected


def main():
    from packages.tools.ci.provenance import identity

    root = TEMPLATE.parent.resolve()
    template = json.loads(TEMPLATE.read_text(encoding="utf-8"))
    paths = verify_assembly_ownership(template, root)
    print(f"CDK合成の独立構築パス記録：{len(paths)}/{len(template['Resources'])}")
    assets = asset_index(root, target="aws://111111111111/ap-northeast-1")
    report = capacity_report(template, measure(template, root, assets), identity(), sha_file(TEMPLATE))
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


def dependency_links(template, resource, *, strict=False):
    resources = set(template["Resources"])
    deps = resource.get("DependsOn", [])
    explicit = {deps} if isinstance(deps, str) else set(deps)
    referred = set(references(resource.get("Properties", {})))
    unknown = (explicit - resources) | (
        referred - resources - set(template.get("Parameters", {})) - PSEUDO_PARAMETERS
    )
    if strict and unknown:
        raise ValueError("合成資源に解決できない依存先があります。")
    return (explicit | referred) & resources, unknown


def margin(usage, limit):
    if usage is not None and (type(usage) is not int or usage < 0):
        raise ValueError("使用量が不正です。")
    if limit is None:
        return None
    if (
        limit["scope"] not in {"公式", "アカウント"}
        or not isinstance(limit["source"], str)
        or not limit["source"].strip()
        or not isinstance(limit["at"], str)
        or datetime.fromisoformat(limit["at"]).tzinfo is None
        or type(limit["value"]) is not int
        or limit["value"] < 0
    ):
        raise ValueError("割当の出所か値が不正です。")
    # 調整可能なリージョン既定割当は、そのアカウントの利用余裕とは限らない。
    if limit.get("scope") == "公式" and limit.get("name") == "同時実行":
        return None
    return limit["value"] - usage if usage is not None else None


def inventory(template, limits=(), observations=None):
    resources = template["Resources"]
    rows = ["", "## 構成要素と参照先", "", "|論理ID|構築パス・用途|種別|管理タグ|依存先|", "|---|---|---|---|---|"]
    for key, r in sorted(resources.items()):
        path, purpose, classification = ownership(r)
        links, unknown = dependency_links(template, r)
        linked = "、".join(sorted(links)) or "なし"
        if unknown:
            linked += f"・未解決参照{len(unknown)}件（値は非掲載）"
        rows.append(f"|{key}|{path} ・ {purpose}|{classification}|{management(r)}|{linked}|")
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
    rows += [
        "",
        "## サービス別の割当対象",
        "",
        "合成資源数と明示IAM許可の対象を列挙する。代表公開割当であり、全APIの割当一覧ではない。",
        "構成数はアカウント全体の使用量ではなく、使用量・余裕は実照会まで未判定。",
        "",
        "構成分の見込みと公開値との差は同じ単位で示す。負数は公開値の超過を表す。",
        "[HTTP APIごとのルート](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-quotas.html)と"
        "[ロググループごとのフィルター](https://docs.aws.amazon.com/general/latest/gr/cwl_region.html)は最大数、"
        "CloudFrontは既定の動作1件を含めた配信ごとの最大数を使う。動的な割当先や接続需要などは未判定。",
        "",
        "|サービス|合成種別と構成数|明示IAM許可|代表公開割当|構成分の見込み・公開値との差|実割当・使用量・残量|",
        "|---|---|---|---|---|---|",
    ]
    for service in service_quota_scope(template):
        kinds = "、".join(f"{kind}: {count}" for kind, count in service["resource_types"].items()) or "なし"
        declared = (
            "、".join(
                f"{limit['name']}: {limit['value']} {limit.get('unit', '')}（{limit['kind']}）"
                f" [{limit['at']}]({limit['source']})"
                for limit in service["official"]
            )
            or "未取得"
        )
        iam = "あり" if service["explicit_iam_permission"] else "明示許可なし"
        rows.append(
            f"|{service['service']}|{kinds}|{iam}|{declared}|{estimate(resources, service)}|未取得・未取得・未判定|"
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
