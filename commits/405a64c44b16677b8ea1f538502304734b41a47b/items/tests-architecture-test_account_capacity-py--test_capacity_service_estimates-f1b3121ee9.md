# 合成結果の公開割当との差を対象ごとの最大数で算出し、条件分岐や不明な参照先は未判定にする。

検査項目 `tests/architecture/test_account_capacity.py::test_capacity_service_estimates`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L200 result("Logs", {"A": group, **{f"Child{i}": stream for i in range(count)}}) == (
            f"{count}・{delta}",
            "未取得・未取得・未判定",
        ) → ('0・5', '未取得・未取得・未判定') == ('0・5', '未取得・未取得・未判定')
L200 result("Logs", {"A": group, **{f"Child{i}": stream for i in range(count)}}) == (
            f"{count}・{delta}",
            "未取得・未取得・未判定",
        ) → ('4・1', '未取得・未取得・未判定') == ('4・1', '未取得・未取得・未判定')
L200 result("Logs", {"A": group, **{f"Child{i}": stream for i in range(count)}}) == (
            f"{count}・{delta}",
            "未取得・未取得・未判定",
        ) → ('5・0', '未取得・未取得・未判定') == ('5・0', '未取得・未取得・未判定')
L200 result("Logs", {"A": group, **{f"Child{i}": stream for i in range(count)}}) == (
            f"{count}・{delta}",
            "未取得・未取得・未判定",
        ) → ('6・-1', '未取得・未取得・未判定') == ('6・-1', '未取得・未取得・未判定')
L204 result(
        "Logs",
        {
            "A": group,
            "B": group,
            "One": stream,
            "Two": stream,
            "Three": row("Logs::SubscriptionFilter", LogGroupName={"Ref": "B"}),
        },
    ) == ("2・3", "未取得・未取得・未判定") → ('2・3', '未取得・未取得・未判定') == ('2・3', '未取得・未取得・未判定')
L214 result("Logs", {"Child": stream}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L215 result("Logs", {"A": group, "Child": stream | {"Condition": "Conditional"}}) == (
        "未判定",
        "未取得・未取得・未判定",
    ) → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L220 result("Logs", {"A": group, "Child": row("Logs::SubscriptionFilter", LogGroupName=foreign)}) == (
            "未判定",
            "未取得・未取得・未判定",
        ) → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L220 result("Logs", {"A": group, "Child": row("Logs::SubscriptionFilter", LogGroupName=foreign)}) == (
            "未判定",
            "未取得・未取得・未判定",
        ) → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L220 result("Logs", {"A": group, "Child": row("Logs::SubscriptionFilter", LogGroupName=foreign)}) == (
            "未判定",
            "未取得・未取得・未判定",
        ) → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L220 result("Logs", {"A": group, "Child": row("Logs::SubscriptionFilter", LogGroupName=foreign)}) == (
            "未判定",
            "未取得・未取得・未判定",
        ) → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L229 result(
        "ApiGatewayV2", {"A": api(), "B": api(), "R": route, "U": row("ApiGatewayV2::Route", ApiId={"Ref": "B"})}
    ) == ("1・299", "未取得・未取得・未判定") → ('1・299', '未取得・未取得・未判定') == ('1・299', '未取得・未取得・未判定')
L239 result("ApiGatewayV2", {"A": unknown, "R": route}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L239 result("ApiGatewayV2", {"A": unknown, "R": route}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L239 result("ApiGatewayV2", {"A": unknown, "R": route}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L239 result("ApiGatewayV2", {"A": unknown, "R": route}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L239 result("ApiGatewayV2", {"A": unknown, "R": route}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L241 result("SNS", {"A": row("SNS::Topic", FifoTopic=flags)}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L241 result("SNS", {"A": row("SNS::Topic", FifoTopic=flags)}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L241 result("SNS", {"A": row("SNS::Topic", FifoTopic=flags)}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L242 result(
        "SNS",
        {"A": row("SNS::Topic"), "B": row("SNS::Topic", FifoTopic=True), "C": row("SNS::Topic", FifoTopic=False)},
    ) == ("2・99998", "未取得・未取得・未判定") → ('2・99998', '未取得・未取得・未判定') == ('2・99998', '未取得・未取得・未判定')
L246 result("SNS", {"A": row("SNS::Subscription")}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L252 result(
        "CloudFront", {"A": distribution(default), "B": distribution(default | {"CacheBehaviors": [{}, {}]})}
    ) == ("3・72", "未取得・未取得・未判定") → ('3・72', '未取得・未取得・未判定') == ('3・72', '未取得・未取得・未判定')
L261 result("CloudFront", {"A": distribution(dynamic)}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L261 result("CloudFront", {"A": distribution(dynamic)}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L261 result("CloudFront", {"A": distribution(dynamic)}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L261 result("CloudFront", {"A": distribution(dynamic)}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L262 result("CloudFront", {"A": row("CloudFront::OriginAccessControl")}) == (
        "未判定",
        "未取得・未取得・未判定",
    ) → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L266 result("DSQL", {"Db": row("DSQL::Cluster")}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L267 result("SQS", {"Q": row("SQS::Queue")}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L268 result("S3", {"A": row("S3::Bucket"), "B": row("S3::Bucket")}) == ("2・9998", "未取得・未取得・未判定") → ('2・9998', '未取得・未取得・未判定') == ('2・9998', '未取得・未取得・未判定')
L269 result(
        "S3",
        {
            "Role": row(
                "IAM::Policy", PolicyDocument={"Statement": [{"Effect": "Allow", "Action": "s3:GetObject"}]}
            )
        },
    ) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L277 result("Other", {"X": row("Other::Unknown")}) == ("未判定", "未取得・未取得・未判定") → ('未判定', '未取得・未取得・未判定') == ('未判定', '未取得・未取得・未判定')
L278 result("Lambda", {"X": row("Lambda::Function")}) == ("上表参照", "未取得・未取得・未判定") → ('上表参照', '未取得・未取得・未判定') == ('上表参照', '未取得・未取得・未判定')
L279 result("CloudFormation", {}) == ("上表参照", "未取得・未取得・未判定") → ('上表参照', '未取得・未取得・未判定') == ('上表参照', '未取得・未取得・未判定')
```
