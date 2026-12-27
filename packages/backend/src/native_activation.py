"""検証済みの不変配布資材以外から本番表計算の書込みを許可しない。"""

import hashlib
import json
import re
from functools import lru_cache
from pathlib import Path

ASSET_ROOT = Path(__file__).resolve().parents[3]
MANIFEST = "native-activation.json"
_REQUIRED = {
    "packages/backend/src/approval_graph.py",
    "packages/backend/src/native_activation.py",
    "packages/backend/src/native_evidence.py",
    "packages/backend/src/native_review.py",
    "packages/backend/src/schemas.py",
    "packages/backend/src/spreadsheet.py",
    "packages/model/src/spreadsheet_formula.py",
    "packages/model/src/spreadsheet_functions.py",
}


def positive(value):
    return type(value) is int and value > 0


def sha(value, length):
    return isinstance(value, str) and re.fullmatch(f"[a-f0-9]{{{length}}}", value) is not None


def reader_hash(root, sources):
    if (
        not isinstance(sources, list)
        or not 1 <= len(sources) <= 256
        or any(
            not isinstance(name, str)
            or not re.fullmatch(
                r"packages/(agent|backend|database|model)/src/(?:[A-Za-z0-9_]+/)*[A-Za-z0-9_]+\.py", name
            )
            for name in sources
        )
        or sources != sorted(set(sources))
        or not _REQUIRED <= set(sources)
    ):
        raise ValueError("配布済みの読取り正本一覧が一致しません。")
    digest = hashlib.sha256()
    for name in sources:
        path = root / name
        if path.resolve() != path:
            raise ValueError("配布済みの読取り正本の場所が一致しません。")
        digest.update(name.encode("ascii") + b"\0")
        digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def valid_floor(floor):
    return (
        isinstance(floor, dict)
        and set(floor) == {"version", "production_run", "source_sha", "reader_contract"}
        and positive(floor["version"])
        and positive(floor["production_run"])
        and sha(floor["source_sha"], 40)
        and sha(floor["reader_contract"], 64)
    )


def read_activation(root):
    """実配布assetの読取り資材から契約を再計算する。外部アクセスは行わない。"""
    path = root / MANIFEST
    if path.resolve() != path:
        raise ValueError("同じ配布の有効化証跡ではありません。")
    data = json.loads(path.read_text(encoding="utf-8"))
    if (
        not isinstance(data, dict)
        or set(data)
        != {
            "format",
            "deployment",
            "floor",
            "features",
            "previous_floor",
            "previous_release",
            "previous_api",
            "proof",
            "reader_sources",
        }
        or type(data["format"]) is not int
        or data["format"] != 1
    ):
        raise ValueError("本番表計算の配布証跡を確認できません。")
    floor = data["floor"]
    if (
        not valid_floor(floor)
        or not valid_floor(data["previous_floor"])
        or floor != data["previous_floor"]
        or reader_hash(root, data["reader_sources"]) != floor["reader_contract"]
    ):
        raise ValueError("同一の共同床・実配布読取り契約が必要です。")
    return data


@lru_cache(maxsize=1)
def immutable_activation(root, version):
    # 公開Lambda版の実配布資材は不変。環境値との比較は毎回行う。
    return read_activation(root)


def enabled(environ, *, root=None):
    if any(key in environ for key in ("WIKI_DB", "WIKI_OBJECTS")):
        return False
    current = environ.get("FUMITSUGI_SOURCE_SHA")
    version = environ.get("AWS_LAMBDA_FUNCTION_VERSION", "")
    if (
        not environ.get("DSQL_HOST")
        or not environ.get("BODY_BUCKET")
        or not sha(current, 40)
        or not re.fullmatch("[1-9][0-9]*", version)
        or environ.get("FUMITSUGI_APPROVAL_GRAPH_FORMAT") != "1"
        or environ.get("FUMITSUGI_NATIVE_SPREADSHEET_FORMAT") != "2"
        or environ.get("FUMITSUGI_NATIVE_SPREADSHEETS") != "1"
    ):
        return False
    try:
        # 実配置だけキャッシュする。隔離fixtureでは毎回実ファイルを照合する。
        data = immutable_activation(ASSET_ROOT, version) if root is None else read_activation(root)
        floor, deployment, features, prior, proof = (
            data[key] for key in ("floor", "deployment", "features", "previous_api", "proof")
        )
        graph, native = features["approval_graph"], features["native_spreadsheet"]
        return (
            set(features) == {"approval_graph", "native_spreadsheet"}
            and all(
                set(row) == {"enabled", "floor", "activation_run"}
                and valid_floor(row["floor"])
                and row["floor"] == floor
                for row in features.values()
            )
            and native["enabled"] is True
            and positive(native["activation_run"])
            and native["activation_run"] == proof["run"]
            and positive(proof["run"])
            and proof["run"] != floor["production_run"]
            and environ.get("FUMITSUGI_NATIVE_SPREADSHEET_FLOOR_RUN") == str(floor["production_run"])
            and positive(proof["attempt"])
            and positive(proof["artifact_id"])
            and sha(proof["archive_sha256"], 64)
            and isinstance(deployment["repository"], str)
            and re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", deployment["repository"]) is not None
            and deployment["repository"] == proof["repository"]
            and deployment["sha"] == current
            and positive(deployment["run"])
            and deployment["run"] != proof["run"]
            and positive(deployment["attempt"])
            and current != floor["source_sha"]
            and current != data["previous_release"]
            and int(version) > floor["version"]
            and sha(data["previous_release"], 40)
            and floor["source_sha"] != data["previous_release"]
            and proof["source_sha"] == data["previous_release"] == prior["source_sha"]
            and isinstance(prior["version"], str)
            and re.fullmatch("[1-9][0-9]*", prior["version"]) is not None
            and int(prior["version"]) > floor["version"]
            and int(version) > int(prior["version"])
            and bool(prior["code_sha256"])
            and type(prior["approval_graph_format"]) is int
            and prior["approval_graph_format"] == 1
            and type(prior["native_spreadsheet_format"]) is int
            and prior["native_spreadsheet_format"] == 2
            and prior["native_spreadsheet_enabled"] is False
            and prior["native_spreadsheet_activation_run"] is None
            and type(graph["enabled"]) is bool
            and (positive(graph["activation_run"]) if graph["enabled"] else graph["activation_run"] is None)
            and prior["approval_graph_enabled"] is graph["enabled"]
            and prior["approval_graph_activation_run"] == graph["activation_run"]
            and (not graph["enabled"] or positive(prior["approval_graph_activation_run"]))
            and prior["reader_contract"]
            == floor["reader_contract"]
            == environ.get("FUMITSUGI_SHARED_READER_SHA256")
            and environ.get("FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN") == str(native["activation_run"])
            and environ.get("FUMITSUGI_APPROVAL_GRAPH_ENABLED") == ("1" if graph["enabled"] else "0")
            and environ.get("FUMITSUGI_APPROVAL_GRAPH_ACTIVATION_RUN") == str(graph["activation_run"] or 0)
        )
    except OSError, ValueError, KeyError, TypeError, AttributeError:
        return False
