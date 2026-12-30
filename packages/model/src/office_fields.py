"""ブックと文書の操作に共通する項目。"""


def option(key, label, sample="", choices=None):
    return dict(key=key, label=label, sample=sample, choices=choices or {})


def operation(label, target, value="", *options, analyze=False, example=""):
    result = dict(label=label, target=target, value=value, options=list(options), analyze=analyze)
    if example:
        result["example"] = example
    return result


YES = {"": "指定なし", "1": "有効"}
SWITCH = {"": "変更しない", "1": "有効", "0": "無効"}
