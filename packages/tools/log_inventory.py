"""APIとLambdaのログ経路を合成済みの配備定義から一覧にする。"""

import ast
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

from packages.backend.src.event_log import Operation
from packages.tools.ci.source_policy import LAMBDA_SOURCE_AREAS, direct_log_outputs
from packages.tools.design_docs import save

METHODS = frozenset({"get", "put", "post", "delete", "options", "head", "patch", "trace"})
API_LOGS = {
    "packages.backend.src.api.handler": (Operation.API, Operation.PUBLICATION),
    "packages.backend.src.worker.consume": (Operation.INDEX,),
}
# これらの本番処理は業務Eventを直接出さないが、AWS実行ログの障害購読を省略しない。
RUNTIME_ONLY = frozenset(
    {
        "handler.handler",
        "packages.backend.src.worker.migrate",
        "packages.backend.src.directory.provision",
    }
)


# 実際の出力式に対応する運用上の意味。式・出力箇所の変更時はこの対応表も更新する。
WRITERS = {
    ("api.py", "unexpected", "api", "500", "failure_kind(exc)"): (
        1,
        "想定外のAPI例外",
        "ERROR",
        "要求IDで失敗分類を確認",
    ),
    ("api.py", "handler", "api", "500", "api_result"): (
        1,
        "LambdaのAPI処理自体が例外",
        "ERROR",
        "同じ実行IDのAPI例外を確認",
    ),
    ("api.py", "handler", "api", "result['statusCode']", "api_result"): (
        1,
        "入口認証後のAPI応答を返す",
        "5xxはERROR、その他INFO",
        "5xxの要求IDから調査",
    ),
    ("operations.py", "api_result", "api", "status", ""): (
        2,
        "API応答の共通出力（相関スコープ既存・新設）",
        "5xxはERROR、その他INFO",
        "同じ実行の重複行を区別",
    ),
    ("wiki.py", "Wiki.publish", "publication", "200", ""): (
        1,
        "公開処理が新版を選択し索引送信待ちを登録する前",
        "INFO",
        "相関IDと確定済み公開・索引を別途照合",
    ),
    ("outbox.py", "dispatch", "publication", "503", "Failure.ASYNC"): (
        1,
        "確定後のキュー送信例外",
        "ERROR",
        "相関IDから送信待ちと再送を確認",
    ),
    ("outbox.py", "recover", "publication", "503", "Failure.ASYNC"): (
        1,
        "索引送信待ちの回復中の例外",
        "ERROR",
        "送信待ちと再送の状態を確認",
    ),
    ("worker.py", "consume", "index", "500", "Failure.ASYNC"): (
        1,
        "キューの個別レコードの索引処理例外",
        "ERROR",
        "実行IDと相関IDで対象レコードを調査",
    ),
    ("worker.py", "consume", "index", "200", ""): (
        1,
        "キューの個別レコードを正常に処理",
        "INFO",
        "公開・索引の経緯を相関IDで照合",
    ),
}


# 出力式の名前・引数が同じでも条件や前後の制御を変更すると運用説明が古くなる。
# 小さな出力責務の関数単位でASTを固定し、意味の変わる差分は説明とともにレビューする。
# コメント・空白・行番号はハッシュに含めない。
WRITER_FLOW = {
    ("api.py", "handler"): "78e0d5bbff8cf9e39c3756f7cee43c5613bd9a6360489116ce3982d60d8de134",
    ("api.py", "unexpected"): "7e471b7754ea12989f7196427a08c36cbb6be3b1cfbaa443cb87c9ad81d62cbe",
    ("browser_session.py", "origin_allowed"): "f120595cacbce0e1711333490b360dba58222651cf6a2715f83445e29361c4b6",
    ("event_log.py", "emit"): "18220bc4cd8ff9d8fe55f8abd2c2318e8c00e288b7e1c9b46df4f9dcedb40acb",
    ("event_log.py", "scope"): "b7ee15e1c7f1b11d04b5796d79a155e7054ce2eced2dc7ab6c5ee38f49e34cba",
    ("operations.py", "api_result"): "2d99843ede35ce31fad2225ce9081770442b359bce67de00555fc82a3db19f85",
    ("outbox.py", "dispatch"): "5a1ee7faecf91f72892a2111a2d2977f71102cd70470559eb73a9dfef9354db2",
    ("outbox.py", "recover"): "14458161709e1d056a214838ce6133a652b10319cd55d2c3251766fe86fb8d3c",
    ("wiki.py", "Wiki.publish"): "687e58664bb8325769cea55fc6b2b21d3a2285b5e59610afef89a6e579351acd",
    ("worker.py", "consume"): "37ba6f86d666df5ee563a3054f309daab2ac3a38bccaa904552b4fdb6fc65062",
}


def writer_sites(root):
    sites, functions = {}, {}

    class Scan(ast.NodeVisitor):
        def __init__(self, path):
            self.path = path
            self.scope = []
            self.emit_names = {"emit"}
            self.result_names = {"api_result"}

        def visit_ImportFrom(self, node):
            if node.module and node.module.endswith(("event_log", "operations")):
                for name in node.names:
                    if name.name == "emit":
                        self.emit_names.add(name.asname or name.name)
                    if name.name == "api_result":
                        self.result_names.add(name.asname or name.name)

        def visit_ClassDef(self, node):
            self.scope.append(node.name)
            self.generic_visit(node)
            self.scope.pop()

        def visit_FunctionDef(self, node):
            name = ".".join((*self.scope, node.name))
            key = (self.path, name)
            if key in WRITER_FLOW:
                functions[key] = hashlib.sha256(ast.dump(node, include_attributes=False).encode()).hexdigest()
            self.visit_ClassDef(node)

        visit_AsyncFunctionDef = visit_FunctionDef

        def visit_Call(self, node):
            name = (
                node.func.id
                if isinstance(node.func, ast.Name)
                else (node.func.attr if isinstance(node.func, ast.Attribute) else "")
            )
            if name in self.emit_names and self.path != "event_log.py":
                if len(node.args) not in (2, 3):
                    raise ValueError("業務ログの出力式が不明です。")
                operation, status, *failure = node.args
                if not isinstance(operation, ast.Attribute) or ast.unparse(operation.value) != "Operation":
                    raise ValueError("業務ログの種別が不明です。")
                try:
                    op = Operation[operation.attr].value
                except KeyError as exc:
                    raise ValueError("業務ログの種別が不明です。") from exc
                args = (op, ast.unparse(status), ast.unparse(failure[0]) if failure else "")
            elif name in self.result_names:
                if len(node.args) != 3:
                    raise ValueError("APIログの出力式が不明です。")
                args = ("api", ast.unparse(node.args[2]), "api_result")
            else:
                self.generic_visit(node)
                return
            key = (self.path, ".".join(self.scope), *args)
            sites.setdefault(key, []).append(node.lineno)
            self.generic_visit(node)

    for area in LAMBDA_SOURCE_AREAS:
        for path in sorted((root / area).rglob("*.py")):
            tree = ast.parse(path.read_text(encoding="utf-8"))
            relative = path.relative_to(root).as_posix()
            if found := list(direct_log_outputs(tree, relative)):
                raise ValueError(f"業務ログの実出力条件: {relative}:{found[0][0]} {found[0][1]}")
            if area == "packages/backend/src/":
                name = path.relative_to(root / area).as_posix()
                Scan(name).visit(tree)
    expected = Counter({key: value[0] for key, value in WRITERS.items()})
    if Counter({key: len(lines) for key, lines in sites.items()}) != expected:
        raise ValueError("業務ログの実出力箇所と運用台帳が一致しません。")
    if {key[2] for key in sites} != {op.value for op in Operation}:
        raise ValueError("業務ログ型の種別と出力箇所が一致しません。")
    needed = {(key[0], key[1]) for key in sites} | {
        ("event_log.py", "emit"),
        ("event_log.py", "scope"),
        ("browser_session.py", "origin_allowed"),
    }
    if set(WRITER_FLOW) != needed or any(functions.get(key) != WRITER_FLOW[key] for key in needed):
        raise ValueError("業務ログの実出力条件と運用台帳が一致しません。")
    return sites


def writer_rows(root, functions, subscribed):
    sites = writer_sites(root)
    by_op = {
        op.value: [name for name in sorted(subscribed) if op in API_LOGS.get(functions[name]["Handler"], ())]
        for op in Operation
    }
    result = [
        "",
        "## 実装の出力条件・重要度・対応",
        "",
        "型・実装の出力式・Lambdaの通知購読を照合しました。件数はソース上の出力箇所であり、実運用の発生件数ではありません。",
        "",
        "| Lambdaの論理ID | 出力箇所 | イベント | 出力条件 | 重要度 | 調査・対応 | 制御のAST SHA256 |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for key, lines in sorted(sites.items()):
        path, function, op, status, failure = key
        _, condition, level, advice = WRITERS[key]
        location = "、".join(f"`{path}:{line}`" for line in lines)
        handlers = "、".join(f"`{name}`" for name in by_op[op])
        result.append(
            f"| {handlers} | {location} `{function}` | `{op}` | {condition}（`{status}`） | {level} | {advice} | `{WRITER_FLOW[(path, function)]}` |"
        )
    result.extend(
        (
            "",
            "業務ログの共通出力と相関生成も意味の変わるAST差分をPRで再確認します。",
            *(
                f"- `{path}:{name}`: `{WRITER_FLOW[(path, name)]}`"
                for path, name in (
                    ("event_log.py", "emit"),
                    ("event_log.py", "scope"),
                    ("browser_session.py", "origin_allowed"),
                )
            ),
            "Lambdaに配布する自社実装の直接ログ出力は禁止し、型付きEventの実装だけを許します。"
            "ツール・テスト・ブラウザーとAWS／依存ライブラリーの実行ログ自体はこの静的検査の対象外です。",
            "",
            "### 障害通知の調査",
            "",
            "購読対象LambdaのAWS実行ログでERROR・error・timeoutも通知対象です。業務ログのないLambdaには業務イベントを仮定しません。",
            "同一実行（索引は実行IDと相関IDの組）を購読配信内でまとめ、重複行を除く件数と確認できた最初・最後の時刻の前後5分を示します。",
            "同じログ行IDの実行・相関・障害分類が対立する場合は除外し、時刻だけ対立する場合はその行の時刻を採用しません。",
            "ログ内とAWSの外側に正しい形式の実行IDがあり、両者が対立する場合は通知に含めません。",
            "API・公開で実行IDと相関IDが異なる業務ログは、不正な相関として先着・後着の順序に関係なく通知から除外します。",
            "別配信の同じ実行は既配送の識別子で重複防止します。通知済みの内容を再送で書き換えません。",
            "絞り込みは実際に記録された要求ID・相関IDに限定します。未記録の識別子を配送重複防止用のハッシュで補いません。",
            "AWS実行ログだけの障害は業務相関ID未記録、実行IDなしの業務ログは要求ID未記録です。確認できるID・時刻だけを示します。",
            "通知のリンク先の原文はCloudWatchの閲覧権限が必要です。配送関数自身は通知元から外し、転送元グループも照合します。",
            "Lambdaが生成する形式のストリーム名だけをリンクに使います。不明な名前は転記せず、固定の購読グループと調査時間帯を案内します。",
        )
    )
    return result


def resources(template, kind):
    return {name: value["Properties"] for name, value in template["Resources"].items() if value["Type"] == kind}


def ref(value):
    if isinstance(value, dict) and set(value) == {"Ref"} and isinstance(value["Ref"], str):
        return value["Ref"]
    if isinstance(value, dict) and set(value) == {"Fn::GetAtt"}:
        name, attribute = value["Fn::GetAtt"]
        if isinstance(name, str) and attribute == "Arn":
            return name
    raise ValueError("CloudFormationの参照先を解決できません。")


def gateway_functions(template, functions):
    integrations = resources(template, "AWS::ApiGatewayV2::Integration")
    aliases = resources(template, "AWS::Lambda::Alias")
    result = {}
    for route in resources(template, "AWS::ApiGatewayV2::Route").values():
        key = route["RouteKey"]
        target = route["Target"].get("Fn::Join")
        if not isinstance(target, list) or len(target) != 2 or target[0] != "":
            raise ValueError(f"APIの統合先を解決できません。{key}")
        prefix, link = target[1]
        integration = integrations.get(ref(link), {})
        if prefix != "integrations/" or integration.get("IntegrationType") != "AWS_PROXY":
            raise ValueError(f"APIの統合先を解決できません。{key}")
        dest = ref(integration["IntegrationUri"])
        if dest in aliases:
            dest = ref(aliases[dest]["FunctionName"])
        if dest not in functions or key in result:
            raise ValueError(f"APIの関数が不明または重複しています。{key}")
        result[key] = dest
    return result


def operation_functions(spec, gateway):
    result = {}
    for path, operations in sorted(spec["paths"].items()):
        for method in sorted(METHODS & operations.keys()):
            key = f"{method.upper()} {path}"
            if key in gateway:
                result[key] = gateway[key]
                continue
            matcher = [(route, function) for route, function in gateway.items() if applies(route, method, path)]
            if len(matcher) != 1:
                raise ValueError(f"APIのログ経路が不明または重複しています。{key}")
            result[key] = matcher[0][1]
    return result


def applies(route, method, path):
    verb, _, rule = route.partition(" ")
    if verb not in {"ANY", method.upper()}:
        return False
    prefix = rule.removesuffix("{proxy+}")
    return path == rule or (prefix != rule and path.startswith(prefix) and len(path) > len(prefix))


def subscription_terms(pattern):
    terms = re.findall(r'\(\$\.([\w.]+) = "([^"]+)"\)', pattern) if isinstance(pattern, str) else []
    expected = {("level", "ERROR"), ("record.status", "error"), ("record.status", "timeout")}
    if (
        len(terms) != len(expected)
        or set(terms) != expected
        or pattern != "{ " + " || ".join(f'($.{path} = "{value}")' for path, value in terms) + " }"
    ):
        raise ValueError("業務ログの障害購読条件が登録と一致しません。")
    return set(terms)


def delivery_binding(template, functions, receiver, group):
    """通知の購読権限から配送定義とSNSまで、合成済みの接続を照合する。"""
    failure = "障害の通知経路または配送権限が合成結果と一致しません。"
    try:
        reporter = functions[receiver]
        if reporter["Handler"] != "packages.backend.src.operations.notify":
            raise ValueError(failure)
        receiver_arn = {"Fn::GetAtt": [receiver, "Arn"]}
        group_arn = {"Fn::GetAtt": [group, "Arn"]}
        permissions = [
            item
            for item in resources(template, "AWS::Lambda::Permission").values()
            if item["FunctionName"] in ({"Ref": receiver}, receiver_arn)
        ]
        if permissions != [
            {
                "Action": "lambda:InvokeFunction",
                "FunctionName": receiver_arn,
                "Principal": "logs.amazonaws.com",
                "SourceArn": group_arn,
            }
        ]:
            raise ValueError(failure)

        flow_id = ref(reporter["Environment"]["Variables"]["DELIVERY_ARN"])
        flow = resources(template, "AWS::StepFunctions::StateMachine")[flow_id]
        if flow.get("StateMachineType", "STANDARD") != "STANDARD":
            raise ValueError(failure)
        topics = resources(template, "AWS::SNS::Topic")
        join = flow["DefinitionString"]["Fn::Join"]
        if join[0] != "":
            raise ValueError(failure)
        # 参照を論理IDに置換する。実ARNや環境値は生成物へ転記しない。
        references = []
        parts = []
        for piece in join[1]:
            if isinstance(piece, str):
                parts.append(piece)
            else:
                key = ref(piece)
                references.append(key)
                parts.append("aws" if key == "AWS::Partition" else key)
        [topic] = [key for key in references if key in topics]
        if references != ["AWS::Partition", topic]:
            raise ValueError(failure)

        # 通知先の追加は別の権限判断を必要とする。現行の配備定義には
        # 購読者を登録していないため、生成資材から暗黙に通知先を増やせない。
        # 実環境の購読者・既存ポリシー・閲覧者を確認したことにはしない。
        if topics[topic].get("Subscription", []) != []:
            raise ValueError(failure)
        for kind in ("AWS::SNS::Subscription", "AWS::SNS::TopicInlinePolicy"):
            for item in resources(template, kind).values():
                target = ref(item["TopicArn"])
                if target == topic or target not in topics:
                    raise ValueError(failure)
        for item in resources(template, "AWS::SNS::TopicPolicy").values():
            targets = item["Topics"]
            if not isinstance(targets, list) or not targets:
                raise ValueError(failure)
            for target in map(ref, targets):
                if target == topic or target not in topics:
                    raise ValueError(failure)
        expected = {
            "StartAt": "SendFailure",
            "States": {
                "SendFailure": {
                    "End": True,
                    "Retry": [{"ErrorEquals": ["SNS.InternalError", "SNS.Throttled"], "MaxAttempts": 3}],
                    "Type": "Task",
                    "Resource": "arn:aws:states:::sns:publish",
                    "Parameters": {
                        "TopicArn": topic,
                        "Message.$": "$.message",
                        "Subject": "文継の処理で障害が発生しました",
                    },
                }
            },
        }
        if json.loads("".join(parts)) != expected:
            raise ValueError(failure)

        policies = resources(template, "AWS::IAM::Policy")
        roles = resources(template, "AWS::IAM::Role")
        reporter_role, delivery_role = ref(reporter["Role"]), ref(flow["RoleArn"])
        # 現行CDKが生成する配備資材の同一アカウント・リージョンに信頼関係を限定する。
        # IAMの実効権限や実環境のSNS購読者を、この合成検査で確認したことにはしない。
        match = re.fullmatch(
            r"cdk-[a-z0-9-]+-assets-([0-9]{12})-([a-z]{2}(?:-[a-z]+)+-[0-9]+)",
            reporter["Code"]["S3Bucket"],
        )
        if match is None:
            raise ValueError(failure)
        account, region = match.groups()
        partition = {"Ref": "AWS::Partition"}
        trust = {
            reporter_role: {
                "Statement": [
                    {
                        "Action": "sts:AssumeRole",
                        "Effect": "Allow",
                        "Principal": {"Service": "lambda.amazonaws.com"},
                    }
                ],
                "Version": "2012-10-17",
            },
            delivery_role: {
                "Statement": [
                    {
                        "Action": "sts:AssumeRole",
                        "Effect": "Allow",
                        "Principal": {"Service": "states.amazonaws.com"},
                        "Condition": {
                            "ArnLike": {
                                "aws:SourceArn": {
                                    "Fn::Join": [
                                        "",
                                        ["arn:", partition, f":states:{region}:{account}:stateMachine:*"],
                                    ]
                                }
                            },
                            "StringEquals": {"aws:SourceAccount": account},
                        },
                    }
                ],
                "Version": "2012-10-17",
            },
        }
        managed = {
            reporter_role: [
                {
                    "Fn::Join": [
                        "",
                        ["arn:", partition, ":iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"],
                    ]
                }
            ],
            delivery_role: [],
        }
        if reporter_role == delivery_role:
            raise ValueError(failure)
        for role_id, action, target in (
            (reporter_role, "states:StartExecution", flow_id),
            (delivery_role, "sns:Publish", topic),
        ):
            if (
                role_id not in roles
                or roles[role_id].get("Policies")
                or roles[role_id].get("AssumeRolePolicyDocument") != trust[role_id]
                or roles[role_id].get("ManagedPolicyArns", []) != managed[role_id]
            ):
                raise ValueError(failure)
            statements = [
                statement
                for policy in policies.values()
                if {"Ref": role_id} in policy.get("Roles", [])
                for statement in policy["PolicyDocument"]["Statement"]
            ]
            if statements != [{"Action": action, "Effect": "Allow", "Resource": {"Ref": target}}]:
                raise ValueError(failure)
    except (KeyError, TypeError, IndexError, ValueError) as error:
        raise ValueError(failure) from error
    return flow_id, topic


def write_log_inventory(out, template, spec, *, source_root=None):
    functions = resources(template, "AWS::Lambda::Function")
    groups = resources(template, "AWS::Logs::LogGroup")
    subscriptions = resources(template, "AWS::Logs::SubscriptionFilter")
    routes = gateway_functions(template, functions)
    api = operation_functions(spec, routes)
    if len(subscriptions) != 1:
        raise ValueError("障害の通知経路は合成結果上で一意である必要があります。")
    sub = next(iter(subscriptions.values()))
    subscription_terms(sub.get("FilterPattern"))
    receiver, group = ref(sub["DestinationArn"]), ref(sub["LogGroupName"])
    if receiver not in functions or group not in groups:
        raise ValueError("障害の通知経路の関数またはロググループが不明です。")
    subscribed = {
        name
        for name, props in functions.items()
        if props.get("LoggingConfig", {}).get("LogGroup") == {"Ref": group}
    }
    if any(functions[name]["LoggingConfig"].get("LogFormat") != "JSON" for name in subscribed):
        raise ValueError("業務ログの形式はJSONである必要があります。")
    if receiver in subscribed:
        raise ValueError("障害通知の配送関数を通知元に含められません。")
    if not set(api.values()).issubset(subscribed) or not set(routes.values()).issubset(subscribed):
        raise ValueError("APIの関数が業務ログの通知対象から外れています。")
    if any(props["Handler"] in RUNTIME_ONLY and name not in subscribed for name, props in functions.items()):
        raise ValueError("AWS実行ログ専用の業務関数が障害通知対象から外れています。")
    declared = {op for handler in subscribed for op in API_LOGS.get(functions[handler]["Handler"], ())}
    if missing := set(Operation) - declared:
        names = "、".join(sorted(missing))
        raise ValueError(f"業務イベントの掲載先がありません。{names}")
    if functions[receiver].get("Environment", {}).get("Variables", {}).get("FAILURE_LOG_GROUP") != {"Ref": group}:
        raise ValueError("配送関数の通知元グループが購読先と一致しません。")
    delivery, topic = delivery_binding(template, functions, receiver, group)
    rows = [
        "# API・Lambdaのログ経路",
        "",
        "FastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。",
        "",
        f"通知対象のロググループ：`{group}`。配送関数：`{receiver}`。",
        f"発行経路：`{delivery}` → `{topic}`（合成済みの購読元制限、同一配備アカウントの信頼関係と配送権限を照合）。",
        "この配備定義には通知先の購読設定・トピックポリシーを含めません。",
        "この台帳ではSNSの実購読者・受信やCloudWatchの実利用者の権限を確認していません。",
        "",
        "対象ロググループの購読条件（CloudFormation）：",
        "",
        "```text",
        sub["FilterPattern"],
        "```",
        "",
        "状態コード5xxの業務ログはERROR、その他はINFOです。"
        "通知の識別子から該当時間帯を確認します。個別のAPIパス、本文、資格情報を検索キーとして転記しません。",
        "",
        "| Lambdaの論理ID | ハンドラー | ログ形式の明示設定 | 業務イベント | 障害通知の購読対象 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for name, props in sorted(functions.items()):
        handler = props["Handler"]
        operations = "、".join(f"`{op}`" for op in API_LOGS.get(handler, ())) or "業務イベントなし"
        fmt = props.get("LoggingConfig", {}).get("LogFormat", "明示なし")
        target = "対象" if name in subscribed else "対象外"
        rows.append(f"| `{name}` | `{handler}` | {fmt} | {operations} | {target} |")
    rows.extend(
        [
            "",
            "APIはLambdaまで到達して実装で処理された操作に限ります。配信入口で拒否されたものは含みません。",
            "公開の業務イベントは個々のルートで常に出る意味ではありません。"
            "公開に伴う索引キュー送信・回復での例外時にも記録します。",
            "",
            "| OpenAPIの操作 | 配備上の受け口 |",
            "| --- | --- |",
            *(f"| `{key}` | `{name}` |" for key, name in api.items()),
            "",
            "| API Gatewayのルート | Lambdaの論理ID |",
            "| --- | --- |",
            *(f"| `{route}` | `{name}` |" for route, name in sorted(routes.items())),
            "",
            "[業務ログの項目と値](log-dictionary.md)",
        ]
    )
    rows.extend(writer_rows(source_root or Path(__file__).resolve().parents[2], functions, subscribed))
    save(out / "log-inventory.md", rows)
