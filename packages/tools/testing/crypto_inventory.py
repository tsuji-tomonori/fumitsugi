"""合成テンプレートとソースから秘密値を取り出さずに暗号技術台帳を生成する。"""

import ast
import json

COGNITO = "https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-verifying-a-jwt.html"
TLS = "https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html"
NIST = "https://csrc.nist.gov/News/2024/postquantum-cryptography-fips-approved/"
HASHES = {"sha256": "SHA-256", "sha384": "SHA-384", "sha512": "SHA-512"}
POLICIES = {
    "TLSv1",
    "TLSv1_2016",
    "TLSv1.1_2016",
    "TLSv1.2_2018",
    "TLSv1.2_2019",
    "TLSv1.2_2021",
    "TLSv1.2_2025",
    "TLSv1.3_2025",
}


def known(value, allowed):
    if not isinstance(value, str) or value not in allowed:
        raise ValueError("未分類の暗号設定です。値を出力せずに停止しました。")
    return value


def source_algorithms(path):
    tree = ast.parse(path.read_text())
    aliases = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            aliases.update({part.asname or part.name: part.name for part in node.names})
        if isinstance(node, ast.ImportFrom) and node.module in ("hashlib", "hmac"):
            aliases.update({part.asname or part.name: f"{node.module}.{part.name}" for part in node.names})
    result = set()
    for call in (node for node in ast.walk(tree) if isinstance(node, ast.Call)):
        if not (
            isinstance(call.func, ast.Name)
            or isinstance(call.func, ast.Attribute)
            and isinstance(call.func.value, ast.Name)
        ):
            continue
        name = ast.unparse(call.func).split(".")
        api = ".".join([aliases.get(name[0], name[0]), *name[1:]])
        if api in ("hmac.digest", "hmac.new", "hashlib.new"):
            position = 0 if api == "hashlib.new" else 2
            arg = next((kw.value for kw in call.keywords if kw.arg in ("digest", "digestmod", "name")), None)
            if arg is None and len(call.args) > position:
                arg = call.args[position]
            algo = known(arg.value if isinstance(arg, ast.Constant) else None, HASHES)
            result.add(("HMAC-" if api.startswith("hmac.") else "") + HASHES[algo])
        elif api.startswith("hashlib."):
            result.add(HASHES[known(api[8:], HASHES)])
        elif api == "hmac.compare_digest":
            continue
        elif api.startswith("hmac."):
            raise ValueError("未知のMAC処理です。")
    return result


def inventory(template, root):
    rows = []

    def add(use, algo, asset, provider, change, test):
        rows.append(
            {
                "用途": use,
                "方式": algo,
                "保護対象": asset,
                "AWS依存": provider,
                "移行判断": change,
                "回帰検査": test,
            }
        )

    resources = list(template["Resources"].values())

    def props(kind):
        return [row["Properties"] for row in resources if row["Type"] == kind]

    [authorizer] = props("AWS::ApiGatewayV2::Authorizer")
    pool_ids = {key for key, row in template["Resources"].items() if row["Type"] == "AWS::Cognito::UserPool"}
    client_ids = {
        key
        for key, row in template["Resources"].items()
        if row["Type"] == "AWS::Cognito::UserPoolClient"
        and row["Properties"].get("UserPoolId") in [{"Ref": pool} for pool in pool_ids]
    }
    jwt = authorizer.get("JwtConfiguration", {})
    if (
        authorizer.get("AuthorizerType") != "JWT"
        or jwt.get("Issuer") not in [{"Fn::GetAtt": [pool, "ProviderURL"]} for pool in pool_ids]
        or not jwt.get("Audience")
        or not all(value in [{"Ref": key} for key in client_ids] for value in jwt["Audience"])
    ):
        raise ValueError("認証構成の対応付けが必要です。")
    add(
        "利用者の署名検証",
        "RS256（Cognito仕様）",
        "アクセストークン",
        "Cognito・API Gateway",
        "発行側・検証側の対応と鍵ローテーションを再確認",
        "ACCESS-018・本番ログイン",
    )
    [edge] = props("AWS::CloudFront::Distribution")
    config = edge["DistributionConfig"]
    cert = config.get("ViewerCertificate", {})
    minimum = known(cert["MinimumProtocolVersion"], POLICIES) if "MinimumProtocolVersion" in cert else "AWS既定"
    transport = sorted(
        {
            known(b["ViewerProtocolPolicy"], {"redirect-to-https", "https-only", "allow-all"})
            for b in [config["DefaultCacheBehavior"], *config.get("CacheBehaviors", [])]
        }
    )
    add(
        "公開入口の通信",
        f"TLS（{minimum}） / {', '.join(transport)}",
        "ブラウザーと配信経路",
        "CloudFront",
        "鍵交換の採用はクライアントとの交渉に依存。実通信で確認してから判定",
        "ACCESS-019・G6",
    )
    [oac] = props("AWS::CloudFront::OriginAccessControl")
    signing = oac["OriginAccessControlConfig"]
    protocol = known(signing["SigningProtocol"], {"sigv4"})
    behavior = known(signing["SigningBehavior"], {"always", "never", "no-override"})
    add(
        "配信元の署名",
        f"{protocol} / {behavior}",
        "公開サイトのS3取得",
        "CloudFront・S3",
        "AWSの署名方式に追随",
        "OPS-040",
    )
    for bucket in props("AWS::S3::Bucket"):
        tags = {tag["Key"]: tag["Value"] for tag in bucket["Tags"]}
        purpose = known(tags.get("FumitsugiPurpose"), {"portal", "revisions", "verification"})
        [rule] = bucket["BucketEncryption"]["ServerSideEncryptionConfiguration"]
        algo = known(rule["ServerSideEncryptionByDefault"]["SSEAlgorithm"], {"AES256", "aws:kms", "aws:kms:dsse"})
        add(
            "保存時暗号化 / " + purpose,
            algo,
            "配信・文書・検証データの該当用途",
            "S3",
            "対称暗号と鍵管理の変更を分けて検証",
            "OPS-040",
        )
    add(
        "添付の取得",
        "認証済みHTTPS・署名URLなし",
        "非公開添付",
        "API Gateway・S3",
        "取消後の取得ごとの再認可を維持",
        "ACCESS-040",
    )
    store = ast.parse((root / "packages/database/src/store.py").read_text())
    modes = [
        known(
            kw.value.value if isinstance(kw.value, ast.Constant) else None,
            {"verify-full", "verify-ca", "require", "prefer", "allow", "disable"},
        )
        for call in ast.walk(store)
        if isinstance(call, ast.Call) and ast.unparse(call.func) == "psycopg.connect"
        for kw in call.keywords
        if kw.arg == "sslmode"
    ]
    if len(modes) != 1:
        raise ValueError("DBのTLS設定を確認してください。")
    add(
        "DB接続",
        "TLS / " + modes[0],
        "DB認証と文書メタデータ",
        "Aurora DSQL",
        "接続側のCAとサーバー対応を照合",
        "OPS-005・本番DB移行",
    )
    session = ast.parse((root / "packages/frontend/src/web_app/apis/session.py").read_text())
    challenges = [
        known(value.value if isinstance(value, ast.Constant) else None, {"S256", "plain"})
        for node in ast.walk(session)
        if isinstance(node, ast.Dict)
        for key, value in zip(node.keys, node.values, strict=True)
        if isinstance(key, ast.Constant) and key.value == "code_challenge_method"
    ]
    if len(challenges) != 1:
        raise ValueError("PKCE設定を確認してください。")
    add(
        "認可コード交換",
        "PKCE / " + challenges[0],
        "認可コード",
        "Cognito",
        "ブラウザーとCognitoの双方で検証",
        "G4・本番ログイン",
    )
    for package in ("backend", "frontend", "database", "agent", "model"):
        for path in sorted((root / "packages" / package / "src").rglob("*.py")):
            for algo in source_algorithms(path):
                filename = path.relative_to(root).as_posix()
                if filename.endswith("/browser_session.py"):
                    data, test = "セッションCookieの結合", "ACCESS-018・本番ログイン"
                elif filename.endswith("/web_app/apis/session.py"):
                    data, test = "PKCE検証子のチャレンジ", "G4・本番ログイン"
                else:
                    data, test = "業務識別子・照合値", "G4・既存保存値の互換"
                add(filename, algo, data, "アプリ実装", "方式変更時に旧値・既存セッションとの互換を検証", test)
    return sorted(rows, key=lambda r: (r["用途"], r["方式"]))


def generate(out, template, root):
    rows = inventory(template, root)
    (out / "crypto-inventory.json").write_text(
        json.dumps(rows, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    )
    fields = list(rows[0])
    lines = [
        "# 暗号技術台帳",
        "",
        "配備設定とソースから抽出した方式です。PQCでの接続実測・移行完了は別途判定します。",
        "",
        "| " + " | ".join(fields) + " |",
        "| " + " | ".join("---" for _ in fields) + " |",
    ]
    lines.extend("| " + " | ".join(r[f] for f in fields) + " |" for r in rows)
    lines.extend(["", f"参考資料　[Cognito]({COGNITO})、[CloudFront]({TLS})、[NISTのPQC標準]({NIST})"])
    (out / "crypto-inventory.md").write_text("\n".join(lines) + "\n")
