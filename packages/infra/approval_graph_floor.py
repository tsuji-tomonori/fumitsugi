"""並列承認の導入後は、対応済みのHTTP版だけを切戻し先にする。"""

import ast
import hashlib
import json
import os
import re
from importlib.util import resolve_name
from pathlib import Path

GRAPH_FORMAT = 1
# 保存Workbook.format_versionとは別。旧v1 readerは追加型・時刻・式の保存正本を読めない。
NATIVE_READER_FORMAT = 2
READER_SOURCES = (
    "packages/backend/src/approval_graph.py",
    "packages/backend/src/native_evidence.py",
    "packages/backend/src/native_review.py",
    "packages/backend/src/schemas.py",
    "packages/backend/src/spreadsheet.py",
    "packages/model/src/spreadsheet_formula.py",
    "packages/model/src/spreadsheet_functions.py",
)
FEATURES = ("approval_graph", "native_spreadsheet")


def internal_sources(root, filename):
    """読取り正本が静的に参照する内部モジュールを配布資材から解決する。"""
    package = ".".join(Path(filename).parts[:-1])

    def locate(module, aliases=()):
        if module != "packages" and not module.startswith("packages."):
            return []
        path = root.joinpath(*module.split("."))
        module_file, initializer = path.with_suffix(".py"), path / "__init__.py"
        if module_file.is_file() and initializer.is_file():
            raise ValueError("互換性床の内部読取り資材が重複しています。" + module)
        if module_file.is_file():
            return [module_file.relative_to(root).as_posix()]
        if initializer.is_file():
            result = [initializer.relative_to(root).as_posix()]
            # packageからの明示importは公開された値と子モジュールの両方があり得る。
            for alias in aliases:
                child = path / alias
                if child.with_suffix(".py").is_file() or child.is_dir():
                    result.extend(locate(module + "." + alias))
            return result
        if path.is_dir() and aliases and all(alias != "*" for alias in aliases):
            return [file for alias in aliases for file in locate(module + "." + alias)]
        raise FileNotFoundError("互換性床の内部読取り資材が特定できません。" + module)

    tree = ast.parse((root / filename).read_text(encoding="utf-8"), filename=filename)
    paths = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for item in node.names:
                if item.name == "importlib" or item.name.startswith("importlib."):
                    raise ValueError("互換性床の動的読取り依存は登録できません。")
                paths.extend(locate(item.name))
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if node.level:
                module = resolve_name("." * node.level + module, package)
            if (
                module == "importlib"
                or module.startswith("importlib.")
                or (module == "builtins" and any(item.name == "__import__" for item in node.names))
            ):
                raise ValueError("互換性床の動的読取り依存は登録できません。")
            paths.extend(locate(module, tuple(item.name for item in node.names)))
        elif isinstance(node, ast.Call) and (
            isinstance(node.func, ast.Name)
            and node.func.id == "__import__"
            or isinstance(node.func, ast.Attribute)
            and node.func.attr in {"__import__", "import_module"}
        ):
            raise ValueError("互換性床の動的読取り依存は登録できません。")
    return paths


def reader_sources(root):
    """保存段階・表計算・派生証跡の正本と内部依存を配布資材から全て照合する。"""
    sources = set(READER_SOURCES)
    for folder, pattern in (
        ("packages/backend/src", "spreadsheet*.py"),
        ("packages/backend/src", "native_*.py"),
        ("packages/model/src", "spreadsheet*.py"),
    ):
        sources.update(file.relative_to(root).as_posix() for file in (root / folder).glob(pattern))
    pending = list(sources)
    while pending:
        for dependency in internal_sources(root, pending.pop()):
            if dependency not in sources:
                sources.add(dependency)
                pending.append(dependency)
    return sorted(sources)


def reader_contract(root):
    """配布する両形式の読取り契約を、実際のソースから識別する。"""
    digest = hashlib.sha256()
    for filename in reader_sources(root):
        source = root / filename
        digest.update(filename.encode("ascii") + b"\0")
        digest.update(hashlib.sha256(source.read_bytes()).digest())
    return digest.hexdigest()


def floor_record(floor):
    if floor is None:
        return None
    fields = {"version", "source_sha", "production_run"}
    if not isinstance(floor, dict) or set(floor) not in (fields, fields | {"reader_contract"}):
        raise ValueError("並列承認の互換性床を確認してください。")
    if any(type(floor[k]) is not int or floor[k] < 1 for k in ("version", "production_run")):
        raise ValueError("互換性床の関数版・本番実行番号を確認してください。")
    if not isinstance(floor["source_sha"], str) or not re.fullmatch("[a-f0-9]{40}", floor["source_sha"]):
        raise ValueError("互換性床の配備元SHAを確認してください。")
    if "reader_contract" in floor and (
        not isinstance(floor["reader_contract"], str) or not re.fullmatch("[a-f0-9]{64}", floor["reader_contract"])
    ):
        raise ValueError("互換性床の読取り契約を確認してください。")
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
    if floor is not None and "reader_contract" not in floor:
        raise ValueError("両保存形式の対応読取り契約がない互換性床は登録できません。")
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
    floor = coordinated_configuration(config, pins)
    native = config["native_spreadsheet"]
    if native["enabled"] and native["activation_run"] == floor["production_run"]:
        raise ValueError("表計算の有効化には共同床を登録した後の本番検証が必要です。")
    return config


NATIVE_ACTIVATION_ASSET = "native-activation.json"


def deployment_identity():
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    sha = os.environ.get("GITHUB_SHA", "")
    run = os.environ.get("GITHUB_RUN_ID", "")
    attempt = os.environ.get("GITHUB_RUN_ATTEMPT", "")
    if (
        not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository)
        or not re.fullmatch("[a-f0-9]{40}", sha)
        or (os.environ.get("VERIFIED_COMMIT") and os.environ["VERIFIED_COMMIT"] != sha)
        or not re.fullmatch("[1-9][0-9]*", run)
        or not re.fullmatch("[1-9][0-9]*", attempt)
        or os.environ.get("GITHUB_ACTIONS") != "true"
        or os.environ.get("GITHUB_REF") != "refs/heads/main"
        or os.environ.get("GITHUB_WORKFLOW_REF") != repository + "/.github/workflows/deploy.yml@refs/heads/main"
        or os.environ.get("GITHUB_EVENT_NAME") not in ("push", "workflow_dispatch")
    ):
        raise ValueError("本番編集の配備実行・元SHAを確認してください。")
    return {"repository": repository, "sha": sha, "run": int(run), "attempt": int(attempt)}


def native_activation_payload(config, pins, root):
    """保護された配備内の共同床G6判定と、実際のLambda読取り資材を照合する。"""
    floor = coordinated_configuration(config, pins)
    if not config["native_spreadsheet"]["enabled"]:
        return None
    gate_path = os.environ.get("FUMITSUGI_NATIVE_DEPLOYMENT_GATE")
    if not gate_path:
        raise ValueError("本番編集には共同床登録後のG6配備証跡が必要です。")
    identity = deployment_identity()
    temp = Path(os.environ.get("RUNNER_TEMP", ""))
    expected = temp / "aliases/graph-gate.json"
    if not temp.is_absolute() or Path(gate_path) != expected or expected.resolve() != expected:
        raise ValueError("本番編集の保護配備が生成した証跡だけを使用してください。")
    gate = json.loads(expected.read_text(encoding="utf-8"))
    if not isinstance(gate, dict) or set(gate) != {
        "deployment",
        "floor",
        "features",
        "previous_floor",
        "previous_release",
        "previous_api",
        "proof",
    }:
        raise ValueError("本番編集の共同床G6配備証跡を確認してください。")
    if (
        gate["deployment"] != identity
        or type(gate["deployment"].get("run")) is not int
        or type(gate["deployment"].get("attempt")) is not int
        or floor_record(gate["floor"]) != floor
        or floor_record(gate["previous_floor"]) != floor
        or coordinated_configuration(gate["features"], pins) != floor
        or gate["features"] != config
        or floor["reader_contract"] != reader_contract(root)
        or pins
    ):
        raise ValueError("本番編集の同一版・共同床・実配布資材が一致しません。")
    prior = gate["previous_api"]
    previous_sha = gate["previous_release"]
    proof = gate["proof"]
    native = config["native_spreadsheet"]
    graph = config["approval_graph"]
    if (
        not isinstance(previous_sha, str)
        or not re.fullmatch("[a-f0-9]{40}", previous_sha)
        or previous_sha in (identity["sha"], floor["source_sha"])
        or not isinstance(prior, dict)
        or not isinstance(prior.get("version"), str)
        or not re.fullmatch("[1-9][0-9]*", prior["version"])
        or int(prior["version"]) <= floor["version"]
        or prior.get("source_sha") != previous_sha
        or not isinstance(prior.get("code_sha256"), str)
        or not prior["code_sha256"]
        or prior.get("reader_contract") != floor["reader_contract"]
        or type(prior.get("approval_graph_format")) is not int
        or prior["approval_graph_format"] != GRAPH_FORMAT
        or type(prior.get("native_spreadsheet_format")) is not int
        or prior["native_spreadsheet_format"] != NATIVE_READER_FORMAT
        or prior.get("native_spreadsheet_enabled") is not False
        or "native_spreadsheet_activation_run" not in prior
        or prior["native_spreadsheet_activation_run"] is not None
        or prior.get("approval_graph_enabled") is not graph["enabled"]
        or "approval_graph_activation_run" not in prior
        or prior["approval_graph_activation_run"] != graph["activation_run"]
        or (graph["enabled"] and type(prior["approval_graph_activation_run"]) is not int)
    ):
        raise ValueError("本番編集の前に共同床登録済みOFFのAPIとサイトを確認してください。")
    if (
        not isinstance(proof, dict)
        or set(proof) != {"repository", "source_sha", "run", "attempt", "artifact_id", "archive_sha256"}
        or proof["repository"] != identity["repository"]
        or proof["source_sha"] != previous_sha
        or type(proof["run"]) is not int
        or proof["run"] != native["activation_run"]
        or proof["run"] == floor["production_run"]
        or proof["run"] == identity["run"]
        or any(type(proof[key]) is not int or proof[key] < 1 for key in ("attempt", "artifact_id"))
        or not isinstance(proof["archive_sha256"], str)
        or not re.fullmatch("[a-f0-9]{64}", proof["archive_sha256"])
    ):
        raise ValueError("本番編集の直前G6実行・試行・成果物を確認してください。")
    root = root.resolve()
    sources = reader_sources(root)
    if any((root / name).resolve() != root / name for name in sources):
        raise ValueError("本番編集の読取り資材に別配置への参照は許可しません。")
    return {"format": 1, **gate, "reader_sources": sources}


def stamp_native_activation(staging: Path = Path("build/lambda"), config_dir: Path = Path("deploy")):
    """保護配備の業務ビルド後にだけ、同じ読取り資材へG6許可証を追加する。"""
    path = staging / NATIVE_ACTIVATION_ASSET
    if path.exists() or path.is_symlink():
        raise ValueError("既存の本番編集証跡を上書きできません。")
    pins = json.loads((config_dir / "rollback.json").read_text(encoding="utf-8"))
    config = deployment_configuration(
        config_dir / "approval-graph.json", config_dir / "native-spreadsheet.json", pins
    )
    if activation := native_activation_payload(config, pins, staging):
        with path.open("x", encoding="utf-8") as output:
            json.dump(activation, output, sort_keys=True, separators=(",", ":"))


if __name__ == "__main__":
    stamp_native_activation()
