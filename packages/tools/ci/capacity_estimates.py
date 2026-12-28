"""合成された構成分だけについて、公開割当の単位に合わせて見込みを数える。"""

from collections import Counter


def maximum_children(items, parent, child, foreign_key):
    parents = {key for key, row in items.items() if row["Type"] == parent}
    if not parents:
        return None
    if parent == "AWS::ApiGatewayV2::Api":
        for key in parents:
            api = items[key].get("Properties", {})
            if api.get("ProtocolType") != "HTTP" or {"Body", "BodyS3Location", "Target", "RouteKey"} & api.keys():
                return None
    counts = Counter({key: 0 for key in parents})
    for row in items.values():
        if row["Type"] == child:
            link = row.get("Properties", {}).get(foreign_key)
            if (
                not isinstance(link, dict)
                or set(link) != {"Ref"}
                or not isinstance(link["Ref"], str)
                or link["Ref"] not in parents
            ):
                return None
            counts[link["Ref"]] += 1
    return max(counts.values())


def maximum_behaviors(items):
    totals = []
    for row in items.values():
        if row["Type"] == "AWS::CloudFront::Distribution":
            config = row.get("Properties", {}).get("DistributionConfig")
            if not isinstance(config, dict) or not isinstance(config.get("DefaultCacheBehavior"), dict):
                return None
            entries = config.get("CacheBehaviors", [])
            if not isinstance(entries, list) or any(not isinstance(e, dict) or "Fn::If" in e for e in entries):
                return None
            totals.append(1 + len(entries))
    return max(totals, default=None)


def configured(resources, service, direct):
    items = {key: row for key, row in resources.items() if row["Type"].startswith(f"AWS::{service}::")}
    if not items or any("Condition" in row for row in items.values()):
        return None
    if service == "ApiGatewayV2":
        return maximum_children(items, "AWS::ApiGatewayV2::Api", "AWS::ApiGatewayV2::Route", "ApiId")
    if service == "Logs":
        return maximum_children(items, "AWS::Logs::LogGroup", "AWS::Logs::SubscriptionFilter", "LogGroupName")
    if service == "CloudFront":
        return maximum_behaviors(items)
    if service == "SNS":
        flags = [
            row.get("Properties", {}).get("FifoTopic", False)
            for row in items.values()
            if row["Type"] == "AWS::SNS::Topic"
        ]
        if flags and all(isinstance(flag, bool) for flag in flags):
            return flags.count(False)
        return None
    return direct


def estimate(resources, service):
    name = service["service"]
    if name in {"CloudFormation", "Lambda"}:
        return "上表参照"
    if len(service["official"]) != 1:
        return "未判定"
    limit = service["official"][0]
    used = configured(resources, name, limit["stack_configured"])
    if used is None:
        return "未判定"
    return f"{used}・{limit['value'] - used}"
