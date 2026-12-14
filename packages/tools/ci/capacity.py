"""合成資源の依存先と観測できた割当の残量を分けて表示する。"""

import re
from datetime import datetime

SUB_VARIABLE = re.compile(r"\$\{([A-Za-z][A-Za-z0-9_.:]*)\}")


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
    if limit is None or usage is None:
        return None
    if (
        limit["scope"] not in {"公式", "アカウント"}
        or not limit["source"]
        or datetime.fromisoformat(limit["at"]).tzinfo is None
        or type(limit["value"]) is not int
        or limit["value"] < 0
    ):
        raise ValueError("割当の出所か値が不正です。")
    return limit["value"] - usage


def inventory(template, limits=(), observations=None):
    resources = template["Resources"]
    rows = ["", "## 構成要素と参照先", "", "|論理ID|構築パス・用途|管理タグ|依存先|", "|---|---|---|---|"]
    for key, r in sorted(resources.items()):
        props = r.get("Properties", {})
        tags = props.get("Tags", [])
        path = r.get("Metadata", {}).get("aws:cdk:path", "構築パスなし")
        deps = r.get("DependsOn", [])
        links = (set(references(props)) | set([deps] if isinstance(deps, str) else deps)) & resources.keys()
        purpose = props.get("Handler") or next(
            (t["Value"] for t in tags if isinstance(t, dict) and t.get("Key") == "FumitsugiPurpose"), r["Type"]
        )
        state = (
            "設定済み"
            if tags
            else (
                "タグ対象外"
                if r["Type"] in {"AWS::IAM::Policy", "AWS::Lambda::Permission", "AWS::S3::BucketPolicy"}
                else "タグ未観測"
            )
        )
        rows.append(f"|{key}|{path} ・ {purpose}|{state}|{'、'.join(sorted(links)) or 'なし'}|")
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
                f"|{name}|{used if used is not None else '未取得'}|{scope}|{record.get('value', '未取得')}|{left if left is not None else '未判定'}|{record.get('source', '未取得')}|{record.get('at', '未取得')}|"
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
