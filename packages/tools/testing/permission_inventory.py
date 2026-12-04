"""OpenAPIから操作ごとの権限条件を決定的に生成する。"""


def inventory(spec):
    lines = ["# APIの権限条件", "", "| メソッド | パス | 条件 |", "| --- | --- | --- |"]
    for path, methods in sorted(spec["paths"].items()):
        for method, operation in sorted(methods.items()):
            permission = operation.get("x-fumitsugi-permission")
            if not permission:
                raise ValueError(f"権限定義がありません: {method} {path}")
            lines.append(f"| {method.upper()} | {path} | {permission} |")
    return lines
