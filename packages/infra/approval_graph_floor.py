"""並列承認の導入後は、対応済みのHTTP版だけを切戻し先にする。"""

import json
import re
from pathlib import Path

GRAPH_FORMAT = 1
FEATURES = ("approval_graph", "native_spreadsheet")


def floor_record(floor):
    if floor is None:
        return None
    if not isinstance(floor, dict) or set(floor) != {"version", "source_sha", "production_run"}:
        raise ValueError("並列承認の互換性床を確認してください。")
    if any(type(floor[k]) is not int or floor[k] < 1 for k in ("version", "production_run")):
        raise ValueError("互換性床の関数版・本番実行番号を確認してください。")
    if not isinstance(floor["source_sha"], str) or not re.fullmatch("[a-f0-9]{40}", floor["source_sha"]):
        raise ValueError("互換性床の配備元SHAを確認してください。")
    return floor


def graph_configuration(value, pins):
    if (
        not isinstance(value, dict)
        or set(value) != {"enabled", "floor", "activation_run"}
        or type(value["enabled"]) is not bool
    ):
        raise ValueError("並列承認の有効化設定を確認してください。")
    floor = floor_record(value["floor"])
    activation = value["activation_run"]
    if value["enabled"] and (type(activation) is not int or activation < 1):
        raise ValueError("互換性床の登録を本番検証した実行番号が必要です。")
    if not value["enabled"] and activation is not None:
        raise ValueError("無効化中は有効化用の実行番号を指定しません。")
    if floor is None:
        if value["enabled"]:
            raise ValueError("本番確認済みの互換性床なしでは並列承認を有効化できません。")
    elif "Api" in pins:
        # 知らない保持版を番号の大小だけで対応済みと扱わない。
        if pins["Api"] != floor["version"]:
            raise ValueError("HTTP APIの切戻しは確認済みの互換性床の版だけを指定してください。")
        if value["enabled"]:
            raise ValueError("HTTP APIを固定する間は新しい並列承認設定を無効にしてください。")
    return value


def coordinated_configuration(config, pins):
    """同じHTTP APIの永続形式は同一の切戻し床を共同で登録する。"""
    if not isinstance(config, dict) or set(config) != set(FEATURES):
        raise ValueError("共同床の機能が欠落しています。")
    if (
        not isinstance(pins, dict)
        or len(pins) > 1
        or pins.keys() - {"Api", "Worker", "Encoder"}
        or any(type(value) is not int or value < 1 for value in pins.values())
    ):
        raise ValueError("切戻し対象の関数と版が不正です。")
    settings = [graph_configuration(config[name], {}) for name in FEATURES]
    floor, other = (row["floor"] for row in settings)
    if floor != other:
        raise ValueError("並列承認と表計算は同一のAPI互換性床を共同登録します。")
    if (
        floor is not None
        and "Api" in pins
        and (pins["Api"] != floor["version"] or any(row["enabled"] for row in settings))
    ):
        raise ValueError("HTTP APIの切戻しは両機能OFFの共同互換性床だけを指定してください。")
    return floor


def deployment_configuration(graph_file: Path, native_file: Path, pins):
    config = {
        "approval_graph": json.loads(graph_file.read_text(encoding="utf-8")),
        "native_spreadsheet": json.loads(native_file.read_text(encoding="utf-8")),
    }
    coordinated_configuration(config, pins)
    if config["native_spreadsheet"]["enabled"]:
        # 表計算の書込みは現在の実装では隔離試験環境だけに限定される。
        raise ValueError("ネイティブ表計算の本番編集はまだ有効化できません。")
    return config
