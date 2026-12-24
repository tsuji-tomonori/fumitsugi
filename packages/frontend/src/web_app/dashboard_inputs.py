"""利用集計・監査の検索条件。HTTPの期間とUUIDの形式を送信前に照合する。"""

import re
from datetime import date

_HEX = "[0-9a-fA-F]"
_UUID_BODY = f"{_HEX}{{8}}-{_HEX}{{4}}-{_HEX}{{4}}-{_HEX}{{4}}-{_HEX}{{12}}"
_UUID = re.compile(rf"(?:{_HEX}{{32}}|{_UUID_BODY}|\{{{_UUID_BODY}\}}|urn:uuid:{_UUID_BODY})")


def filter_errors(start, end, trace=""):
    errors = {}
    limits = []
    for key, raw in (("start", start), ("end", end)):
        if raw:
            try:
                limits.append(date.fromisoformat(raw))
            except ValueError:
                errors["period-" + key] = "有効な日付を指定してください。"
    if len(limits) == 2 and limits[0] > limits[1]:
        errors["period-end"] = "終了日は開始日以降にしてください。"
    if trace and not _UUID.fullmatch(trace):
        errors["audit-trace"] = "要求IDはUUID形式で入力してください。"
    return errors
