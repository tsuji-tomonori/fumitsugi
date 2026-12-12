"""配布用ソースの収録範囲と日本語モデルの固定を検証する。"""

import re
import shutil
from pathlib import Path

from packages.tools import build_encoder, build_lambda

ROOT = Path(__file__).resolve().parents[2]


def test_lambda_sources(tmp_path, monkeypatch):
    """業務Lambdaは実行する4パッケージの全モジュールを同じ階層で配布する。"""
    packages = ("agent", "backend", "database", "model")
    monkeypatch.chdir(tmp_path)
    for package in packages:
        source = Path("packages") / package / "src"
        shutil.copytree(ROOT / source, source)
    monkeypatch.setattr(build_lambda.subprocess, "run", lambda *args, **kwargs: None)
    monkeypatch.setattr(build_lambda, "database_layer", lambda _root, dest: dest.touch())
    build_lambda.build()
    expected = {p for p in Path("packages").rglob("*.py")}
    staged = Path("build/lambda")
    assert {p.relative_to(staged) for p in (staged / "packages").rglob("*.py")} == expected
    assert (staged / "packages/agent/src/candidates.py").is_file()
    assert not list(staged.rglob("*.onnx")) and not (staged / "packages/model/encoder").exists()
    for path in expected:
        assert (staged / path).read_bytes() == path.read_bytes(), path


def test_encoder_assets():
    """エンコーダーは固定したリビジョンのモデルと語彙を配布し、重みのハッシュを照合できる。"""
    assets = build_encoder.ASSETS
    assert len({target for _, _, _, target, _ in assets}) == len(assets)
    assert {"model.onnx", "tokenizer.json"} <= {target for _, _, _, target, _ in assets}
    for repo, revision, filename, target, digest in assets:
        assert re.fullmatch(r"[0-9a-f]{7,40}", revision), (repo, filename)
        if target.endswith(".onnx"):
            assert re.fullmatch(r"[0-9a-f]{64}", digest or ""), target


def test_encoder_unit_guard(expected_error):
    """専用ロックの配布版で行・分岐の未達や計測漏れと、本体や順位検証との不一致を拒否する。"""
    from copy import deepcopy

    import yaml

    from packages.tools.testing.encoder_unit import (
        CASES,
        PROBE,
        REPORT,
        SOURCE,
        check_report,
        locked_versions,
        sha,
    )

    versions = locked_versions(ROOT)
    hashes = {target: digest for _, _, _, target, digest in build_encoder.ASSETS}
    hashes.update({"handler.py": sha(ROOT / SOURCE / "handler.py"), "lock": sha(ROOT / SOURCE / "uv.lock")})
    counts = dict(covered_lines=90, num_statements=100, covered_branches=85, num_branches=100)
    source = {"sha": "a" * 40, "run": "1"}
    coverage_case = {
        "summary": counts,
        "executed_lines": list(range(1, 91)),
        "missing_lines": list(range(91, 101)),
        "executed_branches": [[n, n + 1] for n in range(1, 86)],
        "missing_branches": [[n, n + 1] for n in range(86, 101)],
    }
    probe = {"hashes": hashes.copy(), "versions": versions[:]}
    report = {
        "source": source.copy(),
        "hashes": hashes.copy(),
        "versions": versions[:],
        "cases": dict.fromkeys(CASES, "合格"),
        "coverage": {"meta": {"branch_coverage": True}, "files": {"handler.py": coverage_case}},
    }

    assert check_report(ROOT, report, probe, source) == {"line": (90, 100, 90), "branch": (85, 100, 85)}
    for metric, value, message in [
        ("covered_lines", 89, "line"),
        ("covered_branches", 84, "branch"),
        ("num_branches", 0, "計測値"),
    ]:
        bad = deepcopy(report)
        detail = bad["coverage"]["files"]["handler.py"]
        detail["summary"][metric] = value
        if metric.startswith("covered"):
            suffix = metric.removeprefix("covered_")
            detail["missing_" + suffix].insert(0, detail["executed_" + suffix].pop())
        with expected_error(ValueError, match=message):
            check_report(ROOT, bad, probe, source)
    for section, values, message in [
        ("files", {}, "ファイル欠落"),
        ("files", {"handler.py": {"summary": counts}, "vendor.py": {"summary": counts}}, "配布元以外"),
        ("meta", {"branch_coverage": False}, "分岐測定"),
    ]:
        with expected_error(ValueError, match=message):
            check_report(ROOT, report | {"coverage": report["coverage"] | {section: values}}, probe, source)
    with expected_error(ValueError, match="未実行"):
        check_report(ROOT, report | {"cases": dict.fromkeys(CASES[1:], "合格")}, probe, source)
    for other in (
        report | {"source": source | {"sha": "b" * 40}},
        report | {"hashes": hashes | {"handler.py": "誤った版"}},
        report | {"hashes": hashes | {"lock": "誤った版"}},
        report | {"versions": ["異なるライブラリ"]},
    ):
        with expected_error(ValueError, match="ロック"):
            check_report(ROOT, other, probe, source)
    with expected_error(ValueError, match="実行版"):
        check_report(ROOT, report, probe | {"hashes": hashes | {"model.onnx": "旧モデル"}}, source)
    bad = deepcopy(report)
    bad["coverage"]["files"]["handler.py"]["executed_lines"].pop()
    with expected_error(ValueError, match="実行箇所"):
        check_report(ROOT, bad, probe, source)

    workflow = yaml.safe_load((ROOT / ".github/workflows/check.yml").read_text(encoding="utf-8"))
    steps = workflow["jobs"]["distribution"]["steps"]
    script = next(item["run"] for item in steps if "build_encoder" in item.get("run", ""))
    assert script.index("build_encoder") < script.index("encoder_probe.py") < script.index("encoder_unit")
    paths = next(item["with"]["path"].splitlines() for item in steps if item.get("id") == "upload")
    assert {REPORT.as_posix(), PROBE.as_posix()} <= set(paths)
    assert "distribution" in workflow["jobs"]["G4"]["needs"]


def test_dsql_layer(tmp_path, expected_error):
    """同じ接続依存から再現可能なLayerを生成し、CAが欠けた配布物を拒否する。"""
    from zipfile import ZipFile

    import certifi

    archives = []
    for n in range(2):
        root = tmp_path / str(n)
        for name in ("certifi", "psycopg", "psycopg_binary", "psycopg_binary.libs", "unrelated"):
            directory = root / name
            directory.mkdir(parents=True)
            (directory / "__init__.py").touch()
        archive = tmp_path / f"{n}.zip"
        with expected_error(FileNotFoundError):
            build_lambda.database_layer(root, archive)
        shutil.copyfile(certifi.where(), root / "certifi/cacert.pem")
        build_lambda.database_layer(root, archive)
        assert sorted(p.name for p in root.iterdir()) == ["unrelated"]
        with ZipFile(archive) as packed:
            assert set(packed.namelist()) == {
                "python/certifi/cacert.pem",
                "python/certifi/__init__.py",
                "python/psycopg/__init__.py",
                "python/psycopg_binary/__init__.py",
                "python/psycopg_binary.libs/__init__.py",
            }
        archives.append(archive.read_bytes())
    assert archives[0] == archives[1]


def test_offline_inventory(tmp_path, expected_error):
    """配布物の不足・旧資材・内容差と準備済み依存の改変をオフラインで検出する。"""
    from packages.tools.build_frontend import build, compare, inventory

    site = tmp_path / "site"
    site.mkdir()
    file = site / "index.html"
    file.write_text("a")
    clean = inventory(site)
    compare(clean, inventory(site))
    for changed in [{}, {**clean, "extra": "b"}, {"index.html": "b"}]:
        with expected_error(ValueError, match="配布物の差異"):
            compare(clean, changed)
    (tmp_path / "pyscript.tgz").write_bytes(b"changed")
    with expected_error(ValueError, match="ハッシュ"):
        build(tmp_path / "copy", tmp_path)
    assert set(clean) == {"index.html"}
