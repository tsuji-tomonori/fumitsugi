"""合成HTTP操作から公開してよい構造と数値だけを記録する。"""

import json
import re
import shlex

FIELDS = frozenset(
    "title sections text heading data name attachments status revision generation expected sequence accept number votes steps published draft detail id document author kind project query citations editable metadata request_id section total count limit offset page items results members leaders role active answer approved progress groups visible code".split()
)
STATES = frozenset(
    (
        "承認待ち",
        "承認済み",
        "取消済み",
        "公開済み",
        "差戻し",
        "引用",
        "根拠不足",
        "未申請",
        "OK",
        "NG",
        "不明",
        "非表示",
    )
)
WITHHELD_STATUS = frozenset({401, 403, 404})
WITHHELD_BODY = "本文非掲載"


def safe(value, key=""):
    if isinstance(value, dict):
        return {name: safe(v, name) for name, v in value.items() if name in FIELDS}
    if isinstance(value, list):
        return [safe(v, key) for v in value[:4]]
    if value is None or isinstance(value, bool):
        return value
    if (
        key
        in {"sequence", "expected", "generation", "number", "section", "total", "count", "limit", "offset", "page"}
        and type(value) is int
        and 0 <= value < 10**8
    ):
        return value
    if key == "status" and isinstance(value, str) and value in STATES:
        return value
    return "非表示"


def payload(raw):
    if not raw:
        return "空"
    try:
        return safe(json.loads(raw))
    except ValueError, UnicodeError:
        return "非JSON"


def trace(number, route, request, response, binary):
    if route[2] in WITHHELD_STATUS:
        body = WITHHELD_BODY
    else:
        body = f"添付 {len(response)} bytes" if binary else payload(response)
    record = dict(number=number, route=route, input=payload(request), output=body)
    return json.dumps(record, ensure_ascii=False, sort_keys=True)


def render(values, observations):
    requests = values.get("http_response", [])
    traces = values.get("http_trace", [])
    if not requests and not traces:
        return []
    if len(requests) != len(traces) or not any(re.match(r"L\d+ .+ → ", line) for line in observations):
        raise ValueError("実行した検査式かHTTP実測がありません。")
    result = [
        "#### 通信記録",
        "合成試験の順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。",
    ]
    for n, (request, item) in enumerate(zip(requests, traces, strict=True), 1):
        method, path, status = json.loads(request)
        data = json.loads(item)
        if (
            data["number"] != n
            or data["route"] != [method, path, status]
            or not re.fullmatch(r"/api/[a-zA-Z0-9_/{}/.-]+", path)
            or method not in {"GET", "POST", "PUT", "DELETE", "PATCH"}
        ):
            raise ValueError("応答と操作の不一致です。")
        for field in ("input", "output"):
            value = data[field]
            if field == "output" and status in WITHHELD_STATUS:
                if value != WITHHELD_BODY:
                    raise ValueError("拒否応答の本文は掲載できません。")
                continue
            if (
                safe(value) != value
                and value not in ("空", "非JSON")
                and not (field == "output" and re.fullmatch("添付 [0-9]+ bytes", str(value)))
            ):
                raise ValueError("許可していない内容です。")
        command = f'curl -i -X {method} "$BASE_URL{path}"'
        if data["input"] not in ("空", "非JSON"):
            command += " --json " + shlex.quote(json.dumps(data["input"], ensure_ascii=False))
        output = (
            "応答本文：非掲載（未認証・権限外・対象を開示しない応答）"
            if status in WITHHELD_STATUS
            else "\x60\x60\x60json\n" + json.dumps(data["output"], ensure_ascii=False, indent=2) + "\n\x60\x60\x60"
        )
        result.extend(
            [
                f"操作 {n}　{method} {path}　実測 HTTP {status}",
                "\x60\x60\x60sh\n" + command + "\n\x60\x60\x60",
                output,
            ]
        )
    return result
