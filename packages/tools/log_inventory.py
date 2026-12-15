"""APIとLambdaのログ経路を合成済みの配備定義から一覧にする。"""

from packages.backend.src.event_log import Operation
from packages.tools.design_docs import save

METHODS = frozenset({"get", "put", "post", "delete", "options", "head", "patch", "trace"})
API_LOGS = {
    "packages.backend.src.api.handler": (Operation.API, Operation.PUBLICATION),
    "packages.backend.src.worker.consume": (Operation.INDEX,),
}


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


def write_log_inventory(out, template, spec):
    functions = resources(template, "AWS::Lambda::Function")
    groups = resources(template, "AWS::Logs::LogGroup")
    subscriptions = resources(template, "AWS::Logs::SubscriptionFilter")
    routes = gateway_functions(template, functions)
    api = operation_functions(spec, routes)
    if len(subscriptions) != 1:
        raise ValueError("障害の通知経路は合成結果上で一意である必要があります。")
    sub = next(iter(subscriptions.values()))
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
    declared = {op for handler in subscribed for op in API_LOGS.get(functions[handler]["Handler"], ())}
    if missing := set(Operation) - declared:
        names = "、".join(sorted(missing))
        raise ValueError(f"業務イベントの掲載先がありません。{names}")
    rows = [
        "# API・Lambdaのログ経路",
        "",
        "FastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。",
        "",
        f"通知対象のロググループ：`{group}`。配送関数：`{receiver}`。",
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
    save(out / "log-inventory.md", rows)
