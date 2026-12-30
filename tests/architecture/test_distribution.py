"""配布用ソースの収録範囲と日本語モデルの固定を検証する。"""

import re
import shutil
from pathlib import Path

import pytest

from packages.tools import build_encoder, build_lambda

ROOT = Path(__file__).resolve().parents[2]


def test_lambda_sources(tmp_path, monkeypatch, expected_error, capsys):
    """業務Lambdaは実行する4パッケージの全モジュールを同じ階層で配布する。"""
    import hashlib
    import runpy
    import sys
    from zipfile import ZipFile

    import certifi

    packages = ("agent", "backend", "database", "model")
    monkeypatch.chdir(tmp_path)
    for package in packages:
        source = Path("packages") / package / "src"
        shutil.copytree(ROOT / source, source, ignore=shutil.ignore_patterns("__pycache__"))

    install_count = 0
    drift = False
    export_receipt = b"synthetic dependency receipt"
    fixture_source = b"# stable locked fixture\n"

    def fixture_dependencies(args, *, check, stdout=None):
        nonlocal install_count
        assert check
        if args == [
            "uv",
            "export",
            "--locked",
            "--no-dev",
            "--no-emit-project",
            "--output-file",
            "build/lambda-requirements.txt",
        ]:
            Path(args[-1]).write_bytes(export_receipt)
            return
        assert args == [
            "uv",
            "pip",
            "install",
            "--require-hashes",
            "--only-binary",
            ":all:",
            "--python-platform",
            "x86_64-manylinux_2_34",
            "--python-version",
            "3.14",
            "--target",
            args[-3],
            "-r",
            "build/lambda-requirements.txt",
        ]
        assert Path(args[-1]).read_bytes() == export_receipt
        target = Path(args[-3])
        assert target.resolve().parent.is_relative_to(Path("build").resolve()) and target.name == "function"
        assert list(target.iterdir()) == []
        install_count += 1
        for name in ("certifi", "psycopg", "psycopg_binary"):
            package = target / name
            package.mkdir()
            value = f"# fixture {install_count}\n".encode() if drift and name == "psycopg" else fixture_source
            (package / "__init__.py").write_bytes(value)
        shutil.copyfile(certifi.where(), target / "certifi/cacert.pem")

    def invoke(*options):
        entry = build_lambda.__file__
        monkeypatch.setattr(sys, "argv", [entry, *options])
        runpy.run_path(entry, run_name="__main__")

    monkeypatch.setattr(build_lambda.subprocess, "run", fixture_dependencies)
    invoke()
    assert install_count == 1 and "DSQL Layer SHA-256" not in capsys.readouterr().out
    staged = Path("build/lambda")
    layer = Path("build/dsql-layer.zip")
    before = layer.read_bytes()
    with ZipFile(layer) as archive:
        assert archive.read("python/psycopg/__init__.py") == fixture_source
        assert "python/certifi/cacert.pem" in archive.namelist()

    stale = staged / "only-in-previous-build.py"
    stale.write_text("# old fixture", encoding="utf-8")
    invoke("--check-rebuild")
    assert install_count == 3 and not stale.exists() and layer.read_bytes() == before
    assert capsys.readouterr().out.splitlines() == [f"DSQL Layer SHA-256: {hashlib.sha256(before).hexdigest()}"]
    expected = {p for p in Path("packages").rglob("*.py")}
    assert {p.relative_to(staged) for p in (staged / "packages").rglob("*.py")} == expected
    font = Path("packages/model/src/fonts/NotoSansMath-Regular.ttf")
    license_file = Path("packages/model/src/fonts/OFL.txt")
    assert "The Noto Project Authors" in license_file.read_text(encoding="utf-8")
    assert "SIL Open Font License, Version 1.1" in license_file.read_text(encoding="utf-8")
    expected.update({font, license_file})
    assert (staged / "packages/agent/src/candidates.py").is_file()
    assert not list(staged.rglob("*.onnx")) and not (staged / "packages/model/encoder").exists()
    assert not (staged / "native-activation.json").exists()
    for path in expected:
        assert (staged / path).read_bytes() == path.read_bytes(), path

    drift = True
    with expected_error(SystemExit, match="同じlockから再構築したLayerのSHAが異なります。"):
        invoke("--check-rebuild")
    assert install_count == 5 and layer.read_bytes() != before
    assert "DSQL Layer SHA-256" not in capsys.readouterr().out


def test_encoder_assets():
    """エンコーダーは固定したリビジョンのモデルと語彙を配布し、重みのハッシュを照合できる。"""
    assets = build_encoder.ASSETS
    assert len({target for _, _, _, target, _ in assets}) == len(assets)
    assert {"model.onnx", "tokenizer.json"} <= {target for _, _, _, target, _ in assets}
    for repo, revision, filename, target, digest in assets:
        assert re.fullmatch(r"[0-9a-f]{7,40}", revision), (repo, filename)
        if target.endswith(".onnx"):
            assert re.fullmatch(r"[0-9a-f]{64}", digest or ""), target


@pytest.mark.parametrize(
    "case, observation",
    [
        ("問題なし", "Publication guide, step 1"),
        ("旧Python", "Publication guide, step 1"),
        ("メール", "synthetic-screenshot@example.invalid"),
        ("認証値", "Bearer synthetic-placeholder"),
        ("固定の認証用文字列", "reader-fixture"),
        ("JWT形式", "eyJfixture.sample.invalid"),
        ("対照未検出", "Publication guide, step 1"),
        ("OCR失敗", "Publication guide, step 1"),
        ("OCR時間切れ", "Publication guide, step 1"),
        ("画像なし", ""),
        ("出力先なし", ""),
    ],
    ids=(
        "clean",
        "legacy-python",
        "email",
        "authorization",
        "fixture",
        "jwt",
        "control",
        "ocr-error",
        "ocr-timeout",
        "no-images",
        "no-directory",
    ),
)
def test_published_image_privacy(tmp_path, monkeypatch, expected_error, case, observation):
    """掲載画像がない場合や、対照の未検出、認証値やメールの写り込み、文字認識の失敗で配布前の検査を止める。"""
    import os
    import runpy
    import subprocess
    import sys
    from threading import Barrier

    dest = tmp_path / "screenshots"
    nested = dest / "guide-images"
    nested.mkdir(parents=True)
    control = tmp_path / "control.png"
    overview = dest / "01-overview.png"
    screenshot = nested / "02-approve.png"
    ignored = dest / "not-published.txt"
    from tests.distribution_fixtures import _png

    for path in (control, overview, screenshot):
        path.write_bytes(_png(32, 32))
    ignored.touch()

    observed = []
    simultaneous = Barrier(2)
    if case == "旧Python":
        monkeypatch.delattr(os, "process_cpu_count", raising=False)
        monkeypatch.setattr(os, "cpu_count", lambda: 2)
    else:
        monkeypatch.setattr(os, "process_cpu_count", lambda: 2, raising=False)

    def tesseract(args, *, capture_output, text, check, timeout, env):
        image = Path(args[1])
        observed.append(image)
        assert args == ["tesseract", str(image), "stdout", "-l", "eng"]
        assert capture_output and text and check and timeout == 60
        assert env == os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"}
        if image != control:
            simultaneous.wait(timeout=5)  # 正常・漏洩・OCR失敗のどの場合も2画像を実際に並行開始
        if case == "OCR失敗" and image == screenshot:
            raise subprocess.CalledProcessError(1, args)
        if case == "OCR時間切れ" and image == screenshot:
            raise subprocess.TimeoutExpired(args, timeout)
        output = {
            control: "No marker" if case == "対照未検出" else "control@example.invalid",
            overview: "Documents and revisions",
            screenshot: observation,
        }[image]
        return subprocess.CompletedProcess(args, 0, stdout=output, stderr="")

    def run():
        runpy.run_module("packages.tools.ci.screen_privacy", run_name="__main__")

    monkeypatch.setattr(subprocess, "run", tesseract)
    monkeypatch.setattr(sys, "argv", ["screen_privacy", str(dest), str(control)])
    if case in ("画像なし", "出力先なし"):
        overview.unlink()
        screenshot.unlink()
        if case == "出力先なし":
            dest.rename(tmp_path / "elsewhere")
        with expected_error(ValueError, match="掲載画像がありません"):
            run()
        assert observed == [control]
    elif case == "対照未検出":
        with expected_error(ValueError, match="合成メールの写り込みを検出できません"):
            run()
        assert observed == [control]
    elif case in ("OCR失敗", "OCR時間切れ"):
        with expected_error(subprocess.CalledProcessError if case == "OCR失敗" else subprocess.TimeoutExpired):
            run()
        assert observed[0] == control and sorted(observed[1:]) == sorted([overview, screenshot])
    else:
        if case in ("問題なし", "旧Python"):
            run()
        else:
            with expected_error(ValueError, match="掲載画像に認証値・メールの候補があります") as caught:
                run()
            message = str(caught.value)
            assert screenshot.name in message and observation not in message
        assert observed[0] == control and sorted(observed[1:]) == sorted([overview, screenshot])

    if case == "問題なし":
        from functools import partial
        from threading import Lock

        from packages.tools.ci import screen_privacy

        low = nested / "03-near-limit.png"
        high = dest / "04-large.png"
        giant = dest / "05-giant.png"
        low.write_bytes(_png(2999, 2000))
        high.write_bytes(_png(3000, 2000))
        giant.write_bytes(_png(1280, 19596))
        assert screen_privacy.png_pixels(low) == 5_998_000
        assert screen_privacy.png_pixels(high) == 6_000_000
        assert screen_privacy.png_pixels(giant) == 25_082_880
        invalid = dest / "06-invalid.png"
        invalid.touch()
        with expected_error(ValueError, match="PNG寸法"):
            screen_privacy.png_pixels(invalid)
        invalid.write_bytes(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" + b"\x00" * 8)
        with expected_error(ValueError, match="PNG寸法"):
            screen_privacy.png_pixels(invalid)
        invalid.unlink()

        # 実際に小画像2件を並行開始し、全小画像終了後だけ大画像を一件ずつ検査する。
        small = {overview, screenshot, low}
        large = [high, giant]
        lock = Lock()

        def inspected(path, mode, active, completed, called, first_pair):
            called.append(path)
            if path == control:
                return True
            with lock:
                if path in large:
                    assert not active and small <= completed
                else:
                    assert not (set(large) & active)
                active.add(path)
            if path in {overview, screenshot}:
                first_pair.wait(timeout=5)
            if path == giant:
                if mode == "timeout":
                    raise subprocess.TimeoutExpired(["tesseract", str(path)], 60)
                if mode == "leak":
                    return True
            with lock:
                active.remove(path)
                completed.add(path)
            return False

        for mode in ("clean", "leak", "timeout"):
            active, completed, called = set(), set(), []
            monkeypatch.setattr(
                screen_privacy,
                "inspect",
                partial(
                    inspected, mode=mode, active=active, completed=completed, called=called, first_pair=Barrier(2)
                ),
            )
            if mode == "clean":
                screen_privacy.verify(dest, control)
                assert completed == small | set(large)
            elif mode == "timeout":
                with expected_error(subprocess.TimeoutExpired):
                    screen_privacy.verify(dest, control)
            else:
                with expected_error(ValueError, match=giant.name):
                    screen_privacy.verify(dest, control)
            assert called[0] == control and called[-2:] == large
            assert len(called) == len(set(called)) == 6


def encoder_journey_fixture(source, hashes):
    """固定の基準データで検査器の入力を合成する。実行済みモデル証跡ではない。"""
    import json

    from packages.tools.testing.encoder_journey import (
        FIXTURE,
        expected_calls,
        expected_index_models,
        metrics,
        model_identities,
    )

    baseline = json.loads((ROOT / FIXTURE).read_text(encoding="utf-8"))
    current = {key: baseline[key] for key in ("healthy", "outage", "recovered")}
    current.update(artifact=hashes, version_change=baseline["outage"])
    return {
        "condition": "KNOW-041",
        "source": source,
        "baseline": baseline,
        "current": current,
        "calls": expected_calls(),
        "wrong_rate": 0,
        "models": model_identities(expected_index_models()),
        "version_change": "同じ実モデルで実行版識別子の切替を合成",
        "metrics": metrics(current),
        "baseline_metrics": metrics(baseline),
    }


def test_encoder_unit_guard(tmp_path, expected_error):
    """配備と証跡生成は展開後の配布版を照合し、専用計測の未達や版・実行・内容の不一致を拒否する。"""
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
    probe = {"hashes": hashes.copy(), "versions": versions[:], "journey": encoder_journey_fixture(source, hashes)}
    report = {
        "source": source.copy(),
        "hashes": hashes.copy(),
        "versions": versions[:],
        "cases": dict.fromkeys(CASES, "合格"),
        "coverage": {"meta": {"branch_coverage": True}, "files": {"handler.py": coverage_case}},
    }

    assert check_report(ROOT, report, probe, source) == {"line": (90, 100, 90), "branch": (85, 100, 85)}
    with expected_error(ValueError, match="検索の実モデル・実行元・呼出し証跡"):
        check_report(ROOT, report, {key: value for key, value in probe.items() if key != "journey"}, source)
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
    steps = workflow["jobs"]["distribution-core"]["steps"]
    script = next(item["run"] for item in steps if "build_encoder" in item.get("run", ""))
    assert script.index("build_encoder") < script.index("tests/encoder_tools_runner.py")
    runner = (ROOT / "tests/encoder_tools_runner.py").read_text()
    assert (
        runner.index("subprocess.run(")
        < runner.index("encoder_journey.main(")
        < runner.index("encoder_unit.main(")
    )
    paths = next(item["with"]["path"].splitlines() for item in steps if item.get("id") == "upload")
    from packages.tools.testing.coverage_gate import ENCODER_TOOLS_REPORT

    assert {REPORT.as_posix(), PROBE.as_posix(), ENCODER_TOOLS_REPORT.as_posix()} <= set(paths)
    assert {"distribution-core", "native-browser", "distribution"} <= set(workflow["jobs"]["G4"]["needs"])
    check_extracted_distribution(tmp_path, report, probe, workflow["jobs"]["reports"]["steps"], expected_error)


def lambda_receipt(revision, source, limits):
    from copy import deepcopy

    from packages.tools.testing.lambda_build_coverage import CASES, ENTRY, RUNTIME, classify

    details = {
        "meta": {"branch_coverage": True},
        "files": {
            ENTRY: {
                "summary": {
                    "covered_lines": 90,
                    "num_statements": 100,
                    "covered_branches": 85,
                    "num_branches": 100,
                },
                "executed_lines": list(range(1, 91)),
                "missing_lines": list(range(91, 101)),
                "excluded_lines": [],
                "executed_branches": [[line, line + 1] for line in range(1, 86)],
                "missing_branches": [[line, line + 1] for line in range(86, 101)],
            },
        },
    }
    coverage = classify(details, limits)
    return {
        "source": revision,
        "inputs": source,
        "unit": {"cases": list(CASES), "details": details, "coverage": coverage},
        "build": {
            "entries": [
                "python -m packages.tools.build_lambda",
                "python -m packages.tools.build_lambda --check-rebuild",
            ],
            "details": deepcopy(details),
            "coverage": deepcopy(coverage),
        },
        "outputs": {
            "layer_sha256": "b" * 64,
            "layer_members": 10,
            "boot": {
                "module": "task/packages/backend/src/api.py",
                "driver": "python/psycopg/__init__.py",
                "origin": 403,
                "anonymous": 401,
                "routes": 59,
                "office": ["post"],
            },
            "modules": sum(name.startswith(tuple(root + "/" for root in RUNTIME)) for name in source),
        },
    }


def test_lambda_build_coverage_keeps_runtime_and_unit_separate(tmp_path, expected_error):
    """Lambda配布生成は単体と固定ロックからの実ビルドを別々に判定し、未達・欠測・別の版を拒否する。"""
    from copy import deepcopy

    import yaml

    from packages.tools.testing.lambda_build_coverage import (
        ENTRY,
        REPORT,
        classify,
        install_build,
        sha,
        summary,
        verify_receipt,
    )

    limits = {"line": 90, "branch": 85}
    source = {ENTRY: {"sha256": "a" * 64}, "uv.lock": {"sha256": "b" * 64}}
    revision = "c" * 40
    receipt = lambda_receipt(revision, source, limits)
    verify_receipt(receipt, source, revision, limits)
    for name in receipt["outputs"]["boot"]:
        missing = deepcopy(receipt)
        del missing["outputs"]["boot"][name]
        with expected_error(ValueError, match="出力識別子"):
            verify_receipt(missing, source, revision, limits)
    rows = summary(receipt)
    assert "| 単体 | C0（行） | 90 / 100 | 90.00％ | 90％ |" in rows
    assert "| 実ビルド | C1（分岐） | 85 / 100 | 85.00％ | 85％ |" in rows
    for stage in ("unit", "build"):
        below = deepcopy(receipt)
        detail = below[stage]["details"]["files"][ENTRY]
        detail["missing_branches"].insert(0, detail["executed_branches"].pop())
        detail["summary"]["covered_branches"] = 84
        below[stage]["coverage"] = classify(below[stage]["details"], limits)
        with expected_error(ValueError, match=stage + ".*閾値に未達"):
            verify_receipt(below, source, revision, limits)
        omitted = deepcopy(receipt)
        omitted[stage]["details"]["files"].clear()
        with expected_error(ValueError, match="ファイル欠落"):
            verify_receipt(omitted, source, revision, limits)
        invented = deepcopy(receipt)
        invented[stage]["coverage"]["line"]["covered"] = 96
        with expected_error(ValueError, match=stage + ".*測定明細が不一致"):
            verify_receipt(invented, source, revision, limits)
    for other in (
        receipt | {"source": "d" * 40},
        receipt | {"inputs": source | {"uv.lock": {"sha256": "d" * 64}}},
    ):
        with expected_error(ValueError, match="別のソースまたは依存ロック"):
            verify_receipt(other, source, revision, limits)
    stage, checkout = tmp_path / "stage", tmp_path / "checkout"
    payload = stage / "build/lambda"
    payload.mkdir(parents=True)
    (payload / "app.py").write_text("fixture = True\n", encoding="utf-8")
    (stage / "build/dsql-layer.zip").write_bytes(b"fixture layer")
    checkout.mkdir()
    install_build(stage, checkout, {"layer_sha256": sha(b"fixture layer")})
    assert (checkout / "build/lambda/app.py").read_bytes() == (payload / "app.py").read_bytes()
    assert (checkout / "build/dsql-layer.zip").read_bytes() == b"fixture layer"
    with expected_error(ValueError, match="上書きしません"):
        install_build(stage, checkout, {"layer_sha256": sha(b"fixture layer")})
    steps = yaml.safe_load((ROOT / ".github/workflows/check.yml").read_text())["jobs"]["distribution-core"][
        "steps"
    ]
    run = next(row["run"] for row in steps if "npx --yes aws-cdk" in row.get("run", ""))
    assert run.index("lambda_build_coverage --install-build") < run.index("aws-cdk")
    upload = next(row["with"]["path"].splitlines() for row in steps if row.get("id") == "upload")
    assert REPORT.as_posix() in upload


def frontend_build_receipt(checkout, source, frontend):
    import hashlib

    from packages.tools.testing.frontend_build_coverage import INPUTS, NEGATIVE, TARGET, TARGETS
    from packages.tools.testing.tools_cli_coverage import aggregate, hashes

    summary = dict(covered_lines=90, num_statements=100, covered_branches=85, num_branches=100)
    stages = {
        context: {
            "meta": {"branch_coverage": True},
            "files": {
                TARGET: {
                    "summary": summary.copy(),
                    "executed_lines": list(range(1, 91)),
                    "missing_lines": list(range(91, 101)),
                    "excluded_lines": [],
                    "executed_branches": [[n, n + 1] for n in range(1, 86)],
                    "missing_branches": [[n, n + 1] for n in range(86, 101)],
                    "contexts": {str(n): [context] for n in range(1, 91)},
                }
            },
        }
        for context in TARGETS
    }
    return {
        "source": source,
        "attempt": 1,
        "hashes": hashes(checkout, source["sha"], INPUTS),
        "frontend_sha256": hashlib.sha256(frontend).hexdigest(),
        "status": {
            context: {
                "source": source,
                "attempt": 1,
                "status": 1 if context in NEGATIVE else 0,
                "reason": NEGATIVE.get(context),
            }
            for context in TARGETS
        },
        "stages": stages,
        "coverage": aggregate(stages, {"line": 90, "branch": 85}, TARGETS),
    }


def test_frontend_build_coverage_guard(tmp_path, expected_error):
    """実配布・再生成・不正資材拒否の各局面を同版の生成物と照合し、CLIの欠測や異なる分母を拒否する。"""
    import json
    import subprocess
    from copy import deepcopy

    import yaml

    from packages.tools.testing.frontend_build_coverage import INPUTS, REPORT, TARGET, TARGETS, verify_receipt

    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    for name in INPUTS:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, path)
    subprocess.run(["git", "-C", str(tmp_path), "add", "."], check=True)
    subprocess.run(
        [
            "git",
            "-C",
            str(tmp_path),
            "-c",
            "user.name=test",
            "-c",
            "user.email=fixture@example.invalid",
            "commit",
            "-qm",
            "fixture",
        ],
        check=True,
    )
    sha = subprocess.check_output(["git", "-C", str(tmp_path), "rev-parse", "HEAD"], text=True).strip()
    source = {"repository": "fixture/distribution", "sha": sha, "run": "17", "event": "push", "pr": ""}
    frontend = json.dumps({"sha": sha, "files": {"app.py": "fixture"}}).encode()
    accepted = frontend_build_receipt(tmp_path, source, frontend)
    assert verify_receipt(accepted, tmp_path, source, frontend)["branch"] == {
        "covered": 85,
        "total": 100,
        "minimum": 85,
    }
    with expected_error(ValueError, match="生成物が一致しません"):
        verify_receipt(accepted, tmp_path, source, frontend + b"\n")
    missing = deepcopy(accepted)
    del missing["stages"]["frontend-reproduce"]
    with expected_error(ValueError, match="局面が不足"):
        verify_receipt(missing, tmp_path, source, frontend)
    false_status = deepcopy(accepted)
    false_status["status"]["frontend-link"]["status"] = 0
    with expected_error(ValueError, match="拒否局面"):
        verify_receipt(false_status, tmp_path, source, frontend)
    wrong_context = deepcopy(accepted)
    wrong_context["stages"]["frontend-reproduce"]["files"][TARGET]["contexts"]["1"] = ["frontend-build"]
    with expected_error(ValueError, match="実行文脈"):
        verify_receipt(wrong_context, tmp_path, source, frontend)
    low = deepcopy(accepted)
    for context in TARGETS:
        row = low["stages"][context]["files"][TARGET]
        row["summary"]["covered_branches"] = 84
        row["missing_branches"].insert(0, row["executed_branches"].pop())
    with expected_error(ValueError, match="build_frontend.py branch: 84/100"):
        verify_receipt(low, tmp_path, source, frontend)
    changed = deepcopy(accepted)
    changed["coverage"][TARGET]["line"]["covered"] = 100
    with expected_error(ValueError, match="集計値と明細"):
        verify_receipt(changed, tmp_path, source, frontend)
    mixed = deepcopy(accepted)
    mixed["status"]["frontend-build"]["attempt"] = 2
    with expected_error(ValueError, match="実行・拒否局面"):
        verify_receipt(mixed, tmp_path, source, frontend)
    (tmp_path / TARGET).write_text("changed = 1\n")
    with expected_error(ValueError, match="確定コミットと実CLI入力"):
        verify_receipt(accepted, tmp_path, source, frontend)
    jobs = yaml.safe_load((ROOT / ".github/workflows/check.yml").read_text())["jobs"]
    steps = jobs["distribution-capture"]["steps"]
    build = next(step["run"] for step in steps if "frontend_build_coverage build" in step.get("run", ""))
    reproduce = next(step["run"] for step in steps if "frontend_build_coverage reproduce" in step.get("run", ""))
    assert "frontend_build_coverage finalize" in reproduce and "--offline" in reproduce
    assert "frontend-build-coverage" in build
    for name in ("distribution-capture", "distribution-core"):
        upload = next(
            step["with"]["path"].splitlines() for step in jobs[name]["steps"] if step.get("id") == "upload"
        )
        assert REPORT.as_posix() in upload


def check_extracted_distribution(tmp_path, report, probe, report_steps, expected_error):
    import json
    import os
    import subprocess
    import sys
    from zipfile import ZipFile

    import yaml

    from packages.tools.build_frontend import (
        SHARED_CHART,
        SHARED_DISPLAY,
        SHARED_EXPORT,
        SHARED_FORMULA,
        SHARED_FUNCTIONS,
        SHARED_IMPORT,
        SHARED_LAYOUT,
        SHARED_LIMITS,
        SHARED_MODELS,
        SHARED_PIVOT,
        SHARED_RULES,
        SHARED_TABLES,
        SHARED_WORKBOOK,
        inventory,
    )
    from packages.tools.ci import native_perf_receipt as perf
    from packages.tools.ci import native_travel_receipt as travel
    from packages.tools.ci.browser_coverage import EXTENDED_PHASES, WORKFLOWS, summarize
    from packages.tools.ci.browser_coverage import REPORT as BROWSER_COVERAGE
    from packages.tools.ci.browser_runs import COMMANDS, PORTS, RUN_RECEIPT
    from packages.tools.ci.browser_trace import REPORT as BROWSER_TRACE
    from packages.tools.ci.browser_trace import SOURCE as BROWSER_SOURCE
    from packages.tools.ci.browser_trace import inventory as browser_inventory
    from packages.tools.ci.guide_images import FILES
    from packages.tools.ci.guide_stage_ranges import REPORT as RANGE_REPORT
    from packages.tools.ci.guide_traceability import MAP as GUIDE_MAP
    from packages.tools.ci.guide_traceability import browser_sources as guide_sources
    from packages.tools.ci.native_guide_index import CAPTURE as NATIVE_GUIDE_CAPTURE
    from packages.tools.ci.native_guide_index import DIRECTORY as NATIVE_GUIDE_DIRECTORY
    from packages.tools.ci.native_guide_index import MAP as NATIVE_GUIDE_MAP
    from packages.tools.ci.native_spreadsheet_browser import (
        BATCH_CASES,
        BATCH_OBSERVATIONS,
        BATCH_SCRIPT,
        BORDER_CASES,
        BORDER_OBSERVATIONS,
        BORDER_SCRIPT,
        CASES,
        CHART_CASES,
        CHART_OBSERVATIONS,
        CHART_SCRIPT,
        DATA_CASES,
        DATA_OBSERVATIONS,
        DATA_SCRIPT,
        EMPHASIS_CASES,
        EMPHASIS_OBSERVATIONS,
        EMPHASIS_RUNNER,
        EMPHASIS_SCRIPT,
        EVIDENCE_CASES,
        EVIDENCE_MODEL,
        EVIDENCE_OBSERVATIONS,
        EVIDENCE_RUNNER,
        EVIDENCE_SCRIPT,
        EXPORT_CASES,
        EXPORT_FIXTURE,
        EXPORT_OBSERVATIONS,
        EXPORT_RUNNER,
        EXPORT_SCRIPT,
        FORMAT_CASES,
        FORMAT_OBSERVATIONS,
        FORMAT_SCRIPT,
        FORMULA_CASES,
        FORMULA_OBSERVATIONS,
        FORMULA_SCRIPT,
        FUNCTION_CASES,
        FUNCTION_OBSERVATIONS,
        FUNCTION_SCRIPT,
        GRID_CASES,
        GRID_SCRIPT,
        GUIDE_ATOMIC_FIXTURE,
        GUIDE_GAP_CASES,
        GUIDE_GAP_SCRIPT,
        IMPORT_CASES,
        IMPORT_FIXTURE,
        IMPORT_OBSERVATIONS,
        IMPORT_RUNNER,
        IMPORT_SCRIPT,
        JOINT_CASES,
        JOINT_SCRIPT,
        LIFECYCLE,
        MERGE_CASES,
        MERGE_OBSERVATIONS,
        MERGE_SCRIPT,
        PERF_CASES,
        PERF_OBSERVATIONS,
        PERF_RUNNER,
        PERF_SCRIPT,
        PIVOT_CASES,
        PIVOT_OBSERVATIONS,
        PIVOT_SCRIPT,
        PORTAL,
        REVIEW_CASES,
        REVIEW_MODEL,
        REVIEW_OBSERVATIONS,
        REVIEW_RUNNER,
        REVIEW_SCRIPT,
        RULES_CASES,
        RULES_OBSERVATIONS,
        RULES_RUNNER,
        RULES_SCRIPT,
        SHEETS_CASES,
        SHEETS_OBSERVATIONS,
        SHEETS_RUNNER,
        SHEETS_SCRIPT,
        TRAVEL_CASES,
        TRAVEL_OBSERVATIONS,
        TRAVEL_RECEIPT,
        TRAVEL_RUNNER,
        TRAVEL_SCRIPT,
    )
    from packages.tools.ci.native_spreadsheet_browser import REPORT as NATIVE_BROWSER
    from packages.tools.ci.native_spreadsheet_browser import SCRIPT as NATIVE_SCRIPT
    from packages.tools.testing.coverage_gate import ENCODER_TOOLS, ENCODER_TOOLS_REPORT, ENCODER_TOOLS_RUNNER
    from packages.tools.testing.encoder_journey import FIXTURE
    from packages.tools.testing.encoder_unit import PROBE, REPORT, SOURCE
    from packages.tools.testing.frontend_build_coverage import INPUTS as FRONTEND_INPUTS
    from packages.tools.testing.frontend_build_coverage import REPORT as FRONTEND_BUILD_REPORT
    from packages.tools.testing.lambda_build_coverage import ENTRY, RUNTIME, inputs
    from packages.tools.testing.lambda_build_coverage import REPORT as LAMBDA_REPORT
    from tests.distribution_fixtures import guide_range_fixture

    checkout, run = tmp_path / "checkout", tmp_path / "runner"

    def write(path, value):
        file = checkout / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(json.dumps(value), encoding="utf-8")

    def git(*args):
        return subprocess.check_output(
            [
                "git",
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.invalid",
                "-c",
                "core.hooksPath=/dev/null",
                *args,
            ],
            cwd=checkout,
            text=True,
        ).strip()

    for path in (
        SOURCE / "handler.py",
        SOURCE / "uv.lock",
        FIXTURE,
        *(Path(name) for name in (*ENCODER_TOOLS, ENCODER_TOOLS_RUNNER)),
        Path("pyproject.toml"),
        Path("uv.lock"),
        Path(ENTRY),
        *(next((ROOT / pkg).glob("*.py")).relative_to(ROOT) for pkg in RUNTIME),
        Path("tests/e2e/screens.json"),
        NATIVE_SCRIPT,
        GRID_SCRIPT,
        NATIVE_GUIDE_MAP,
        NATIVE_GUIDE_CAPTURE,
        BORDER_SCRIPT,
        MERGE_SCRIPT,
        FORMAT_SCRIPT,
        BATCH_SCRIPT,
        GUIDE_GAP_SCRIPT,
        GUIDE_ATOMIC_FIXTURE,
        JOINT_SCRIPT,
        FORMULA_SCRIPT,
        FUNCTION_SCRIPT,
        DATA_SCRIPT,
        PIVOT_SCRIPT,
        CHART_SCRIPT,
        REVIEW_SCRIPT,
        REVIEW_RUNNER,
        REVIEW_MODEL,
        EVIDENCE_SCRIPT,
        EVIDENCE_RUNNER,
        EVIDENCE_MODEL,
        EMPHASIS_SCRIPT,
        EMPHASIS_RUNNER,
        TRAVEL_SCRIPT,
        PORTAL,
        LIFECYCLE,
        TRAVEL_RUNNER,
        TRAVEL_RECEIPT,
        travel.FIXTURE,
        PERF_SCRIPT,
        PERF_RUNNER,
        perf.FIXTURE,
        perf.CONTRACT,
        EXPORT_SCRIPT,
        EXPORT_RUNNER,
        EXPORT_FIXTURE,
        IMPORT_SCRIPT,
        IMPORT_RUNNER,
        IMPORT_FIXTURE,
        SHEETS_SCRIPT,
        SHEETS_RUNNER,
        RULES_SCRIPT,
        RULES_RUNNER,
        SHARED_EXPORT,
        SHARED_IMPORT,
        SHARED_LAYOUT,
        SHARED_LIMITS,
        SHARED_WORKBOOK,
        SHARED_RULES,
        SHARED_DISPLAY,
        SHARED_CHART,
        SHARED_TABLES,
        SHARED_PIVOT,
        SHARED_FORMULA,
        SHARED_FUNCTIONS,
        BROWSER_SOURCE / "app.py",
        BROWSER_SOURCE / "pages/workspace.py",
        BROWSER_SOURCE / "native_formula.py",
        *(Path(name) for name in FRONTEND_INPUTS),
    ):
        output = checkout / path
        output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / path, output)
    # 同一版の全登録CJSと案内対応表を合成配布のGit正本へ含める。
    for path in {GUIDE_MAP} | {name for stage in guide_sources(ROOT).values() for name in stage}:
        output = checkout / path
        output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / path, output)
    git("init", "-q")
    git("add", ".")
    git("commit", "-qm", "test: distribution reference")
    source = dict(repository="fixture/distribution", sha=git("rev-parse", "HEAD"), run="17", pr="", event="push")

    def receipt(origin):
        write(
            RUN_RECEIPT,
            dict(source=origin, workers=2, stages=[dict(id=key, result="成功", elapsed_ms=0) for key in COMMANDS]),
        )

    receipt(source)
    browser_files = browser_inventory(checkout)

    def trace_receipt(origin):
        write(
            BROWSER_TRACE,
            dict(
                format="chromium-pyodide-line-transitions-v1",
                source=origin,
                inventory=browser_files,
                stages={
                    stage: dict(
                        source=origin,
                        stage=stage,
                        port=port,
                        injections=1,
                        errors=0,
                        versions=["3.12.7"],
                        arcs={name: [[-1, 1], [1, -1]] for name in browser_files},
                    )
                    for stage, port in PORTS.items()
                },
            ),
        )

    trace_receipt(source)
    revision, input_inventory = inputs(checkout)
    lambda_measurement = lambda_receipt(revision, input_inventory, {"line": 90, "branch": 85})
    write(LAMBDA_REPORT, lambda_measurement)
    write(REPORT, report | {"source": source})
    write(PROBE, probe | {"journey": encoder_journey_fixture(source, probe["hashes"])})
    from tests.architecture.test_encoder_tools_guard import synthetic_encoder_tools_report

    write(ENCODER_TOOLS_REPORT, synthetic_encoder_tools_report(checkout, source))
    for name in json.loads((ROOT / "tests/e2e/screens.json").read_text()):
        write(f"build/evidence/screenshots/{name}.png", [])
    for name in FILES:
        write(f"build/evidence/screenshots/guide-images/{name}", [])
    from tests.distribution_fixtures import _png, demo_review_evidence, tablet_journey_evidence

    demo_review_evidence(checkout / "build/evidence/demo-review", source["sha"])
    for scene in ("desktop", "tablet", "mobile", "missing-attachment", "before-save-preview"):
        write(f"build/evidence/demo-intake/145-import-{scene}.png", [])
    tablet_journey_evidence(checkout / "build/evidence/demo-intake/tablet-journey")
    write("build/verified-site/release.json", {"sha": source["sha"]})
    for name in browser_files:
        (checkout / "build/verified-site" / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(
            checkout / (next((path for path in SHARED_MODELS if path.name == name), BROWSER_SOURCE / name)),
            checkout / "build/verified-site" / name,
        )
    from packages.tools.build_frontend import DIST
    from packages.tools.ci.guide_pages import PAGES
    from packages.tools.ci.native_distribution import CORE, INPUTS, NATIVE, product_files

    for name in PAGES:
        write(f"build/verified-site/guide-pages/{name}.html", [source["sha"], name])

    for image in FILES:
        source_guide = checkout / "build/evidence/screenshots/guide-images" / image
        target = checkout / "build/verified-site/guide-images" / image
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source_guide, target)
    site_files = inventory(checkout / "build/verified-site")
    for name in product_files(site_files):
        target = checkout / DIST / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(checkout / "build/verified-site" / name, target)
    write("build/frontend.json", {"sha": source["sha"], "files": site_files})
    frontend_measurement = frontend_build_receipt(
        checkout, source, (checkout / "build/frontend.json").read_bytes()
    )
    write(FRONTEND_BUILD_REPORT, frontend_measurement)
    from hashlib import sha256

    from tests.architecture.test_frontend_coverage_report import (
        chart_presentation_fixture,
        file_row,
        input_validation_fixture,
        membership_move_fixture,
        timing_fixture,
    )
    from tests.architecture.test_frontend_coverage_report import receipt as coverage_receipt

    fingerprint = sha256("\n".join(f"{name} {digest}" for name, digest in sorted(site_files.items())).encode())
    from packages.tools.ci.native_print_evidence import DIRECTORY as PRINT_DIRECTORY
    from tests.distribution_fixtures import native_emphasis_fixture, native_guide_evidence, native_print_fixture
    from tests.test_native_travel_journey import fixture_receipt

    travel_test_receipts = fixture_receipt()
    native_guides = native_guide_evidence(checkout / NATIVE_GUIDE_DIRECTORY, checkout)
    printed = native_print_fixture(checkout / PRINT_DIRECTORY)
    write(
        NATIVE_BROWSER,
        {
            **native_guides,
            **printed,
            "source": source,
            "distribution": sha256(
                "\n".join(
                    f"{name} {digest}" for name, digest in sorted(product_files(site_files).items())
                ).encode()
            ).hexdigest(),
            "script": sha256((checkout / NATIVE_SCRIPT).read_bytes()).hexdigest(),
            "capability": "native-spreadsheet-187-206",
            "emphasisCases": EMPHASIS_CASES,
            "emphasisObservations": EMPHASIS_OBSERVATIONS,
            "emphasisBrowser": "Chromium 141.0.0.0",
            "emphasisMeasurements": native_emphasis_fixture(printed["print_artifacts"]),
            "emphasis_script": sha256((checkout / EMPHASIS_SCRIPT).read_bytes()).hexdigest(),
            "emphasis_runner": sha256((checkout / EMPHASIS_RUNNER).read_bytes()).hexdigest(),
            "journeyCases": TRAVEL_CASES,
            "journeyMeasurements": travel_test_receipts,
            "journeyObservations": TRAVEL_OBSERVATIONS,
            "journeyBrowser": "Chromium 141.0.0.0",
            "nativeLifecycle": "verified",
            "portal": sha256((checkout / PORTAL).read_bytes()).hexdigest(),
            "lifecycle": sha256((checkout / LIFECYCLE).read_bytes()).hexdigest(),
            "journey_script": sha256((checkout / TRAVEL_SCRIPT).read_bytes()).hexdigest(),
            "journey_runner": sha256((checkout / TRAVEL_RUNNER).read_bytes()).hexdigest(),
            "journey_fixture": sha256((checkout / travel.FIXTURE).read_bytes()).hexdigest(),
            "journey_receipt": sha256((checkout / TRAVEL_RECEIPT).read_bytes()).hexdigest(),
            "perfCases": PERF_CASES,
            "perfObservations": PERF_OBSERVATIONS,
            "perfBrowser": "Chromium 141.0.0.0",
            "perfContract": perf.contract(checkout),
            "perfMeasurements": [
                {
                    "case": f"perf-{width}",
                    "width": width,
                    "height": height,
                    "input": [float(sample) for _ in range(30)],
                    "derived": [200.0] * 30,
                    "inputP95": float(sample),
                    "derivedP95": 200.0,
                    "candidateOriginalAdmissible": True,
                    "timeoutRecovery": {
                        "before": {"status": 504, "generation": None},
                        "after": {"status": 504, "generation": 1},
                        "retryAttempts": 7,
                        "retryStatus": 200,
                        "finalGeneration": 1,
                    },
                    "thresholdMetWithinLegalFixture": sample <= 100,
                    **perf.contract(checkout)["legal_fixture"],
                    "browser": "141.0.0.0",
                    "cpu": "Synthetic Test CPU",
                    "parallelism": 2,
                }
                for width, height, sample in ((1280, 1000, 90), (768, 1024, 120))
            ],
            "perf_script": sha256((checkout / PERF_SCRIPT).read_bytes()).hexdigest(),
            "perf_runner": sha256((checkout / PERF_RUNNER).read_bytes()).hexdigest(),
            "perf_fixture": sha256((checkout / perf.FIXTURE).read_bytes()).hexdigest(),
            "perf_contract": sha256((checkout / perf.CONTRACT).read_bytes()).hexdigest(),
            "perf_model": sha256((checkout / SHARED_LIMITS).read_bytes()).hexdigest(),
            "exportCases": EXPORT_CASES,
            "exportObservations": EXPORT_OBSERVATIONS,
            "exportBrowser": "Chromium 141.0.0.0",
            "export_script": sha256((checkout / EXPORT_SCRIPT).read_bytes()).hexdigest(),
            "export_runner": sha256((checkout / EXPORT_RUNNER).read_bytes()).hexdigest(),
            "export_fixture": sha256((checkout / EXPORT_FIXTURE).read_bytes()).hexdigest(),
            "export_model": sha256((checkout / SHARED_EXPORT).read_bytes()).hexdigest(),
            "importCases": IMPORT_CASES,
            "importObservations": IMPORT_OBSERVATIONS,
            "importBrowser": "Chromium 141.0.0.0",
            "import_script": sha256((checkout / IMPORT_SCRIPT).read_bytes()).hexdigest(),
            "import_runner": sha256((checkout / IMPORT_RUNNER).read_bytes()).hexdigest(),
            "import_fixture": sha256((checkout / IMPORT_FIXTURE).read_bytes()).hexdigest(),
            "import_model": sha256((checkout / SHARED_IMPORT).read_bytes()).hexdigest(),
            "sheetCases": SHEETS_CASES,
            "sheetObservations": SHEETS_OBSERVATIONS,
            "sheetBrowser": "Chromium 141.0.0.0",
            "sheets_script": sha256((checkout / SHEETS_SCRIPT).read_bytes()).hexdigest(),
            "sheets_runner": sha256((checkout / SHEETS_RUNNER).read_bytes()).hexdigest(),
            "layout_model": sha256((checkout / SHARED_LAYOUT).read_bytes()).hexdigest(),
            "workbook_model": sha256((checkout / SHARED_WORKBOOK).read_bytes()).hexdigest(),
            "rulesCases": RULES_CASES,
            "rulesObservations": RULES_OBSERVATIONS,
            "rulesBrowser": "Chromium 141.0.0.0",
            "rules_script": sha256((checkout / RULES_SCRIPT).read_bytes()).hexdigest(),
            "rules_runner": sha256((checkout / RULES_RUNNER).read_bytes()).hexdigest(),
            "rules_model": sha256((checkout / SHARED_RULES).read_bytes()).hexdigest(),
            "evidenceCases": EVIDENCE_CASES,
            "evidenceObservations": EVIDENCE_OBSERVATIONS,
            "evidenceBrowser": "Chromium 141.0.0.0",
            "evidence_script": sha256((checkout / EVIDENCE_SCRIPT).read_bytes()).hexdigest(),
            "evidence_runner": sha256((checkout / EVIDENCE_RUNNER).read_bytes()).hexdigest(),
            "evidence_model": sha256((checkout / EVIDENCE_MODEL).read_bytes()).hexdigest(),
            "display_model": sha256((checkout / SHARED_DISPLAY).read_bytes()).hexdigest(),
            "reviewCases": REVIEW_CASES,
            "reviewObservations": REVIEW_OBSERVATIONS,
            "reviewBrowser": "Chromium 141.0.0.0",
            "review_script": sha256((checkout / REVIEW_SCRIPT).read_bytes()).hexdigest(),
            "review_runner": sha256((checkout / REVIEW_RUNNER).read_bytes()).hexdigest(),
            "review_model": sha256((checkout / REVIEW_MODEL).read_bytes()).hexdigest(),
            "chartCases": CHART_CASES,
            "chartObservations": CHART_OBSERVATIONS,
            "chartPresentation": chart_presentation_fixture(),
            "chart_script": sha256((checkout / CHART_SCRIPT).read_bytes()).hexdigest(),
            "chart_model": sha256((checkout / SHARED_CHART).read_bytes()).hexdigest(),
            "pivotCases": PIVOT_CASES,
            "pivotObservations": PIVOT_OBSERVATIONS,
            "pivot_script": sha256((checkout / PIVOT_SCRIPT).read_bytes()).hexdigest(),
            "pivot_model": sha256((checkout / SHARED_PIVOT).read_bytes()).hexdigest(),
            "dataCases": DATA_CASES,
            "dataObservations": DATA_OBSERVATIONS,
            "data_script": sha256((checkout / DATA_SCRIPT).read_bytes()).hexdigest(),
            "data_model": sha256((checkout / SHARED_TABLES).read_bytes()).hexdigest(),
            "functionCases": FUNCTION_CASES,
            "functionObservations": FUNCTION_OBSERVATIONS,
            "function_script": sha256((checkout / FUNCTION_SCRIPT).read_bytes()).hexdigest(),
            "function_model": sha256((checkout / SHARED_FUNCTIONS).read_bytes()).hexdigest(),
            "formulaCases": FORMULA_CASES,
            "formulaObservations": FORMULA_OBSERVATIONS,
            "formula_script": sha256((checkout / FORMULA_SCRIPT).read_bytes()).hexdigest(),
            "formula_model": sha256((checkout / SHARED_FORMULA).read_bytes()).hexdigest(),
            "guideGapCases": GUIDE_GAP_CASES,
            "guide_gap_script": sha256((checkout / GUIDE_GAP_SCRIPT).read_bytes()).hexdigest(),
            "guide_atomic_fixture": sha256((checkout / GUIDE_ATOMIC_FIXTURE).read_bytes()).hexdigest(),
            "jointCases": JOINT_CASES,
            "joint_script": sha256((checkout / JOINT_SCRIPT).read_bytes()).hexdigest(),
            "jointExternalRequests": 0,
            "jointPageErrors": 0,
            "batchCases": BATCH_CASES,
            "batchObservations": BATCH_OBSERVATIONS,
            "batch_script": sha256((checkout / BATCH_SCRIPT).read_bytes()).hexdigest(),
            "formatCases": FORMAT_CASES,
            "formatObservations": FORMAT_OBSERVATIONS,
            "format_script": sha256((checkout / FORMAT_SCRIPT).read_bytes()).hexdigest(),
            "mergeCases": MERGE_CASES,
            "mergeObservations": MERGE_OBSERVATIONS,
            "merge_script": sha256((checkout / MERGE_SCRIPT).read_bytes()).hexdigest(),
            "borderCases": BORDER_CASES,
            "borderObservations": BORDER_OBSERVATIONS,
            "border_script": sha256((checkout / BORDER_SCRIPT).read_bytes()).hexdigest(),
            "gridCases": GRID_CASES,
            "gridObservations": {
                "touchHandles": "both-ends-CDP",
                "ime": "trusted-composition-start-and-Enter; synthetic-insertText-end",
                "inlineEditor": "1280/390/320; literal/IME/cancel/pending/no-write/revoked/expand-position",
                "pasteBounds": "5000 sparse/5002 reject; 5000 dense bytes reject; 100000/100001 input bytes; atomic/readback",
                "revokedWrite": 403,
                "restore": "new-version-same-table-and-body",
            },
            "grid_script": sha256((checkout / GRID_SCRIPT).read_bytes()).hexdigest(),
            "scope": "isolated-synthetic-only",
            "feature_flag": "on-for-fixture",
            "browser": "Chromium 141.0.0.0",
            "cases": CASES,
            "http": {"personalSaved": 200, "personalConflict": 409, "publicationConflict": 409},
            "externalRequests": 0,
            "pageErrors": 0,
        },
    )
    raw = {}
    for mode, phases in WORKFLOWS.items():
        row = coverage_receipt(mode, {1, 2}, {(2, 3)}) | {
            "sha": source["sha"],
            "workflow": mode,
            "production_gate": "not evaluated",
            "distribution": fingerprint.hexdigest(),
            "source_inventory": {
                name: {
                    "source": (
                        next((path for path in SHARED_MODELS if path.name == name), BROWSER_SOURCE / name)
                    ).as_posix(),
                    "sha256": data["sha256"],
                }
                for name, data in browser_files.items()
            },
            "measured": list(browser_files),
            "files": {name: file_row({1, 2}, {1}, {(1, 2), (1, -1)}, {(1, 2)}) for name in browser_files},
            "totals": {
                "num_statements": 2 * len(browser_files),
                "covered_lines": len(browser_files),
                "num_branches": 2 * len(browser_files),
                "covered_branches": len(browser_files),
            },
        }
        if mode == "usage" or mode in EXTENDED_PHASES:
            row["baseline_matched"] = True
        if mode == "usage":
            row["observations"] = membership_move_fixture()
        if mode == "input-validation":
            row["observations"] = input_validation_fixture()
        raw[mode] = row if mode == "reader" else row | {"phases": dict.fromkeys(phases, row)}
    summary = summarize(raw, source["sha"], site_files, checkout)
    write(BROWSER_COVERAGE, {"receipts": raw, "report": summary, "timing": timing_fixture(summary)})
    for name in (
        "build/evidence/recovery.json",
        "build/evidence/browser.jsonl",
    ):
        write(name, {})
    (checkout / "build/evidence/browser.jsonl").write_text('["initial","GET","/api/catalog",200,[]]\n')
    from packages.tools.ci.capacity import REPORT as CAPACITY_REPORT
    from tests.distribution_fixtures import capacity_evidence

    write(CAPACITY_REPORT, capacity_evidence(checkout, source))

    # 実workflowのCLIを隔離checkoutで起動する。依存は既にロック同期した検査runner自身を使い、
    # 合成checkoutに依存を再取得せず、同じインタープリターで証跡の実検査を行う。
    (checkout / ".venv").symlink_to(Path(sys.prefix), target_is_directory=True)
    env = {
        **os.environ,
        "PYTHONPATH": str(ROOT),
        "PATH": str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"],
        "UV_PROJECT_ENVIRONMENT": sys.prefix,
        "UV_NO_SYNC": "true",
        "UV_OFFLINE": "true",
        "UV_CACHE_DIR": str(tmp_path / "uv-cache"),
        "VERIFIED_COMMIT": source["sha"],
        "GITHUB_SHA": source["sha"],
        "GITHUB_REPOSITORY": source["repository"],
        "GITHUB_RUN_ID": source["run"],
        "SOURCE_RUN": source["run"],
        "GITHUB_EVENT_NAME": "push",
        "GITHUB_RUN_ATTEMPT": "1",
        "PR_NUMBER": "",
        "RUNNER_TEMP": str(run),
        "CORE_PRODUCER": json.dumps({"artifact": "11", "digest": "a" * 64, "attempt": "1"}),
        "NATIVE_BROWSER_PRODUCER": json.dumps({"artifact": "12", "digest": "b" * 64, "attempt": "1"}),
    }
    producer = [sys.executable, "-m", "packages.tools.ci.provenance"]

    def extract(archive, destination, *, changes=None):
        origin = env | (changes or {})
        # 実際の独立artifactの内容を別々に収録し、結合CLIで元と全量を照合する。
        (checkout / INPUTS).unlink(missing_ok=True)
        # 実captureの分離・取得・OCR拒否と最終証跡を、隔離された合成rawで検証する。
        from unittest.mock import patch

        from packages.tools.ci import core_capture as capture
        from tests.distribution_fixtures import _png

        capture_source = source | {"event": origin["GITHUB_EVENT_NAME"], "pr": origin["PR_NUMBER"]}
        capture_origin = {"artifact": "13", "digest": "c" * 64, "attempt": "1"}
        guide_origin = {"artifact": "14", "digest": "d" * 64, "attempt": "1"}
        # 四工程の撮影原本と一工程の案内実測を独立に封印する合成fixture。
        full = json.loads((checkout / RUN_RECEIPT).read_text())
        full_trace = json.loads((checkout / BROWSER_TRACE).read_text())
        primary = full | {"stages": [row for row in full["stages"] if row["id"] != "guides"]}
        guide = full | {"workers": 1, "stages": [row for row in full["stages"] if row["id"] == "guides"]}
        primary_trace = full_trace | {
            "stages": {key: row for key, row in full_trace["stages"].items() if key != "guides"}
        }
        guide_trace = full_trace | {"stages": {"guides": full_trace["stages"]["guides"]}}
        (checkout / RUN_RECEIPT).write_bytes(capture.encoded(primary, sort=False))
        (checkout / BROWSER_TRACE).write_bytes(capture.encoded(primary_trace, ascii=True))
        (checkout / RANGE_REPORT).write_bytes(
            capture.encoded(
                guide_range_fixture(
                    capture_source, checkout, (checkout / RUN_RECEIPT).read_bytes(), part="capture"
                )
            )
        )
        guide_http = '["initial","GET","/api/me",200,[]]\n'
        # 繰返しextractで案内HTTP行を二重追加しない。
        http = (checkout / capture.HTTP_LOG).read_bytes()
        if http.endswith(guide_http.encode()):
            (checkout / capture.HTTP_LOG).write_bytes(http[: -len(guide_http.encode())])
        recovery = {
            "source": capture_source,
            "environment": "ローカル配布E2E",
            "observations": ["配布版一致", "版不一致を拒否", "切り戻し後の版一致"],
            "browser_job": "distribution-capture",
        }
        write("build/evidence/recovery.json", recovery)
        (checkout / capture.CONTROL).write_bytes(_png(1280, 720))
        (checkout / capture.CAPTURE).unlink(missing_ok=True)
        (checkout / capture.PROOF).unlink(missing_ok=True)
        if changes is None:
            write("build/evidence/recovery.json", recovery | {"browser_job": "distribution-core"})
            with expected_error(ValueError, match="復旧実測生成元"):
                capture.seal(checkout, checkout, capture_source, 1)
            write("build/evidence/recovery.json", recovery)
        capture.seal(checkout, checkout, capture_source, 1)
        record = json.loads((checkout / capture.CAPTURE).read_text())
        captured_root = archive.parent / (archive.stem + "-capture")
        captured_root.mkdir()
        capture.copy_verified(checkout, captured_root, {capture.CAPTURE.as_posix(), *record["files"]})
        imported = archive.parent / (archive.stem + "-capture-checkout")
        subprocess.run(["git", "clone", "-q", "--shared", str(checkout), str(imported)], check=True)
        if changes is None:
            with expected_error(ValueError, match="成果物ID・digest・試行"):
                capture.import_capture(
                    captured_root, imported, capture_source, capture_origin | {"attempt": "2"}, 1
                )
            extra = captured_root / "extra.txt"
            extra.touch()
            with expected_error(ValueError, match="欠落・余剰"):
                capture.import_capture(captured_root, imported, capture_source, capture_origin, 1)
            extra.unlink()
            altered = captured_root / "build/evidence/recovery.json"
            original = altered.read_bytes()
            altered.write_bytes(original + b" ")
            with expected_error(ValueError, match="原本"):
                capture.import_capture(captured_root, imported, capture_source, capture_origin, 1)
            altered.write_bytes(original)
        capture.guide_input(captured_root, imported, capture_source, capture_origin, 1)
        # 実guide_checkがコピーする元画像。配布全バイトを案内封印時にも照合。
        shutil.copytree(imported / "build/evidence/screenshots/guide-images", imported / DIST / "guide-images")
        guide_reports = archive.parent / (archive.stem + "-guide-reports")
        guide_reports.mkdir()
        (guide_reports / RUN_RECEIPT.name).write_bytes(capture.encoded(guide, sort=False))
        (guide_reports / BROWSER_TRACE.name).write_bytes(capture.encoded(guide_trace, ascii=True))
        (guide_reports / capture.HTTP_LOG.name).write_text(guide_http)
        (guide_reports / RANGE_REPORT.name).write_bytes(
            capture.encoded(
                guide_range_fixture(
                    capture_source, imported, (guide_reports / RUN_RECEIPT.name).read_bytes(), part="guides"
                )
            )
        )
        if changes is None:
            (guide_reports / capture.HTTP_LOG.name).write_text("")
            with expected_error(ValueError, match="HTTP観測"):
                capture.seal_guides(imported, imported, capture_source, capture_origin, 1, guide_reports)
            (guide_reports / capture.HTTP_LOG.name).write_text(guide_http)
        capture.seal_guides(imported, imported, capture_source, capture_origin, 1, guide_reports)
        guide_archive = archive.parent / (archive.stem + "-guide-archive")
        guide_archive.mkdir()
        shutil.move(imported / capture.GUIDES, guide_archive / capture.GUIDES)
        # core側は案内資材をまだ含まない基底製品を合成する。
        shutil.rmtree(imported / DIST / "guide-images")
        shutil.rmtree(imported / DIST / "guide-pages")
        (imported / DIST / "release.json").unlink()
        if changes is None:
            for wrong_guide_origin in (guide_origin | {"attempt": "2"}, capture_origin):
                with expected_error(ValueError, match="成果物"):
                    capture.verify(
                        imported, imported, capture_source, capture_origin, 1, guide_archive, wrong_guide_origin
                    )
            guide_file = guide_archive / capture.GUIDES
            guide_bytes = guide_file.read_bytes()
            guide_data = json.loads(guide_bytes)
            guide_file.write_bytes(
                capture.encoded(guide_data | {"imported": guide_data["imported"] | {"capture_sha256": "0" * 64}})
            )
            with expected_error(ValueError, match="原本"):
                capture.verify(imported, imported, capture_source, capture_origin, 1, guide_archive, guide_origin)
            guide_file.write_bytes(guide_bytes)
            with expected_error(ValueError, match="上書き"):
                capture.import_capture(captured_root, imported, capture_source, capture_origin, 1)
            with patch.object(capture, "verify_privacy", side_effect=ValueError("OCR fixture blocked")):
                with expected_error(ValueError, match="OCR fixture blocked"):
                    capture.verify(
                        imported, imported, capture_source, capture_origin, 1, guide_archive, guide_origin
                    )
            assert not (imported / capture.PROOF).exists()
        with patch.object(capture, "verify_privacy") as ocr:
            capture.verify(imported, imported, capture_source, capture_origin, 1, guide_archive, guide_origin)
            assert [call.args for call in ocr.call_args_list] == [
                (imported / folder, imported / capture.CONTROL) for folder in capture.IMAGE_DIRS
            ]
        capture.check_proof(imported, imported, capture_source, 1)
        if changes is None:
            proof_file = imported / capture.PROOF
            original = proof_file.read_bytes()
            proof = json.loads(original)
            proof["privacy"]["images"].pop(next(iter(proof["privacy"]["images"])))
            proof_file.write_text(json.dumps(proof))
            with expected_error(ValueError, match="全画像OCR"):
                capture.check_proof(imported, imported, capture_source, 1)
            proof_file.write_bytes(original)
        shutil.copyfile(imported / capture.PROOF, checkout / capture.PROOF)
        for name in (RUN_RECEIPT, BROWSER_TRACE, capture.HTTP_LOG, RANGE_REPORT):
            shutil.copyfile(imported / name, checkout / name)
        # 結合後の同一原本を転記済み。後続で使わない撮影側合成コピーは解放する。
        for temporary in (captured_root, imported, guide_reports, guide_archive):
            shutil.rmtree(temporary)
        roots = {}
        for group in (CORE, NATIVE):
            subprocess.run([*producer, "stamp", group, "."], cwd=checkout, env=origin, check=True)
            manifest_source = checkout / (group + ".json")
            records = json.loads(manifest_source.read_text())["files"]
            folder = archive.parent / (archive.stem + "-" + group)
            folder.mkdir()
            for name in (*records, group + ".json"):
                target = folder / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(checkout / name, target)
            roots[group] = folder
        combined = archive.parent / (archive.stem + "-assembled")
        assemble = [
            sys.executable,
            "-m",
            "packages.tools.ci.native_distribution",
            str(roots[CORE]),
            str(roots[NATIVE]),
            str(combined),
        ]

        # 欠測、過去試行、重複producer、別source/assetを前段で拒否し出力も作らない。
        for override in (
            {"NATIVE_BROWSER_PRODUCER": json.dumps({"artifact": "12", "digest": "b" * 64, "attempt": "2"})},
            {"NATIVE_BROWSER_PRODUCER": origin["CORE_PRODUCER"]},
            {"GITHUB_RUN_ID": "18"},
            {"GITHUB_RUN_ATTEMPT": "2"},
        ):
            bad = subprocess.run(assemble, cwd=checkout, env=origin | override, capture_output=True, text=True)
            assert bad.returncode != 0 and not combined.exists(), bad.stderr
        path = roots[NATIVE] / NATIVE_BROWSER
        prior = path.read_bytes()
        path.unlink()
        missing = subprocess.run(assemble, cwd=checkout, env=origin, capture_output=True, text=True)
        assert missing.returncode != 0 and not combined.exists()
        path.write_bytes(prior)
        printed_pdf = roots[NATIVE] / PRINT_DIRECTORY / "export-1280.pdf"
        printed_bytes = printed_pdf.read_bytes()
        printed_pdf.unlink()
        missing_print = subprocess.run(assemble, cwd=checkout, env=origin, capture_output=True, text=True)
        assert missing_print.returncode != 0 and not combined.exists()
        printed_pdf.write_bytes(printed_bytes.replace(b"fixture", b"tampered"))
        wrong_print = subprocess.run(assemble, cwd=checkout, env=origin, capture_output=True, text=True)
        assert wrong_print.returncode != 0 and not combined.exists()
        printed_pdf.write_bytes(printed_bytes)
        # 隔離producer側のmanifest/receiptを整合させて改変しても、通常製品の全bytesと一致しなければ拒否。
        from packages.tools.ci.native_spreadsheet_browser import fingerprint as native_fingerprint
        from packages.tools.ci.provenance import digest

        inputs_path = roots[NATIVE] / INPUTS
        native_path = roots[NATIVE] / f"{NATIVE}.json"
        input_bytes, manifest_bytes = inputs_path.read_bytes(), native_path.read_bytes()
        modified = json.loads(input_bytes)
        asset = roots[NATIVE] / DIST / "app.py"
        original_asset = asset.read_bytes()
        asset.write_bytes(original_asset + b"\n# changed native product")
        modified["files"]["app.py"] = digest(asset)
        inputs_path.write_text(json.dumps(modified))
        observed = json.loads(prior)
        observed["distribution"] = native_fingerprint(modified["files"])
        path.write_text(json.dumps(observed))
        wrong = json.loads(manifest_bytes)
        for item in (INPUTS, NATIVE_BROWSER, DIST / "app.py"):
            wrong["files"][item.as_posix()] = digest(roots[NATIVE] / item)
        native_path.write_text(json.dumps(wrong))
        mismatch = subprocess.run(assemble, cwd=checkout, env=origin, capture_output=True, text=True)
        assert mismatch.returncode != 0 and "製品資材全量が不一致" in mismatch.stderr and not combined.exists()
        inputs_path.write_bytes(input_bytes)
        path.write_bytes(prior)
        native_path.write_bytes(manifest_bytes)
        asset.write_bytes(original_asset)

        # PR側では同じ結合入口を現在のCPythonからも実行し、独立したファイル検査の位置を記録する。
        from unittest.mock import patch

        from packages.tools.ci import native_distribution as fan
        from packages.tools.ci.provenance import manifest as manifest_check

        actual_source = source | {"event": origin["GITHUB_EVENT_NAME"], "pr": origin["PR_NUMBER"]}
        core_out, native_out = (json.loads(origin[key]) for key in ("CORE_PRODUCER", "NATIVE_BROWSER_PRODUCER"))
        with patch.dict(os.environ, origin):
            if changes:
                (checkout / INPUTS).unlink()
                manifest_check(NATIVE, checkout, actual_source, checkout=checkout)
                with expected_error(ValueError, match="成果物ID・digest・試行"):
                    fan.producer(native_out | {"artifact": "0"}, 1)
                with expected_error(ValueError, match="派生画像または版標識"):
                    fan.product_files(site_files | {"guide-images/unregistered.png": "a" * 64})
                with expected_error(ValueError, match="派生画像または版標識"):
                    fan.product_files(product_files(site_files))
                with expected_error(ValueError, match="製品資材が空"):
                    fan.product_files({name: value for name, value in site_files.items() if name in fan.DERIVED})
                with expected_error(ValueError, match="生成元が重複"):
                    fan.assemble(
                        roots[CORE], roots[NATIVE], combined, actual_source, checkout, core_out, core_out, 1
                    )
                with expected_error(ValueError, match="展開元・出力先を分離"):
                    fan.assemble(
                        roots[CORE], roots[NATIVE], checkout, actual_source, checkout, core_out, native_out, 1
                    )
                with expected_error(ValueError, match="版・製品資材一覧"):
                    fan.input_inventory(roots[NATIVE], actual_source | {"run": "different"})
                with patch.dict(os.environ, {"GITHUB_RUN_ATTEMPT": "0"}):
                    with expected_error(ValueError, match="試行が不正"):
                        fan.attempt()
                derived = checkout / DIST / "release.json"
                derived.write_text("{}")
                with expected_error(ValueError, match="派生資材が混入"):
                    fan.input_inventory(checkout, actual_source, stamp=True)
                derived.unlink()
                asset.write_bytes(original_asset + b"changed")
                with expected_error(ValueError, match="実資材全量が不一致"):
                    fan.native_assets(roots[NATIVE], actual_source, checkout)
                asset.write_bytes(original_asset)
                with expected_error(ValueError, match="過去試行を採用"):
                    fan.assemble(
                        roots[CORE],
                        roots[NATIVE],
                        combined,
                        actual_source,
                        checkout,
                        core_out | {"attempt": "2"},
                        native_out | {"attempt": "2"},
                        2,
                    )
                old_cwd = Path.cwd()
                try:
                    os.chdir(checkout)
                    with patch.object(sys, "argv", assemble[2:]):
                        fan.main()
                finally:
                    os.chdir(old_cwd)
                with expected_error(ValueError, match="上書きしません"):
                    fan.assemble(
                        roots[CORE], roots[NATIVE], combined, actual_source, checkout, core_out, native_out, 1
                    )
            else:
                subprocess.run(assemble, cwd=checkout, env=origin, check=True)
            with expected_error(ValueError, match="版・実行・試行が不一致"):
                fan.combined_record(combined, actual_source, checkout, expected_attempt=2)
            with expected_error(ValueError, match="成果物が不一致"):
                fan.combined_record(combined, actual_source, checkout, expected_producers=(native_out, core_out))
            fan.combined_record(combined, actual_source, checkout, expected_attempt=1)
            original_capture = (combined / capture.PROOF).read_bytes()
            proof_data = json.loads(original_capture)
            for duplicate in (
                proof_data["producer"] | {"artifact": core_out["artifact"]},
                proof_data["producer"] | {"digest": "sha256:" + native_out["digest"]},
            ):
                (combined / capture.PROOF).write_text(json.dumps(proof_data | {"producer": duplicate}))
                with expected_error(ValueError, match="成果物が重複"):
                    fan.combined_record(combined, actual_source, checkout, expected_attempt=1)
            (combined / capture.PROOF).write_bytes(original_capture)
            original_producer = (combined / fan.PRODUCERS).read_bytes()
            record = json.loads(original_producer)
            duplicate = record | {"native": record["core"]}
            (combined / fan.PRODUCERS).write_text(json.dumps(duplicate))
            with expected_error(ValueError, match="生成元が重複"):
                fan.combined_record(combined, actual_source, checkout)
            wrong = record | {"manifests": dict.fromkeys(record["manifests"], "0" * 64)}
            (combined / fan.PRODUCERS).write_text(json.dumps(wrong))
            with expected_error(ValueError, match="正本manifestが不一致"):
                fan.combined_record(combined, actual_source, checkout)
            old_native = (combined / f"{NATIVE}.json").read_bytes()
            (combined / f"{NATIVE}.json").write_text(json.dumps(json.loads(old_native) | {"attempt": 2}))
            wrong = record | {
                "manifests": record["manifests"] | {NATIVE: digest(combined / f"{NATIVE}.json")},
            }
            (combined / fan.PRODUCERS).write_text(json.dumps(wrong))
            with expected_error(ValueError, match="過去試行を採用"):
                fan.combined_record(combined, actual_source, checkout)
            (combined / f"{NATIVE}.json").write_bytes(old_native)
            (combined / fan.PRODUCERS).write_bytes(original_producer)
        # 合流元を使う全負例が終了した。最終展開に使うcombinedだけ保持。
        for temporary in roots.values():
            shutil.rmtree(temporary)
        with ZipFile(archive, "w") as bundle:
            for path in combined.rglob("*"):
                if path.is_file():
                    bundle.write(path, path.relative_to(combined).as_posix())
        shutil.rmtree(combined)
        with ZipFile(archive) as bundle:
            bundle.extractall(destination)
        assert not (destination / SOURCE).exists() and not (destination / "pyproject.toml").exists()
        # 後続の配備・reports・改変拒否は展開済原本を使用する。再実行の生成コピーは残さない。
        archive.unlink()

    assert not (run / "verified-distribution").exists()
    extracted = run / "verified-distribution"
    extract(tmp_path / "distribution.zip", extracted)

    deploy = yaml.safe_load((ROOT / ".github/workflows/deploy.yml").read_text(encoding="utf-8"))
    script = next(
        s["run"] for s in deploy["jobs"]["deploy"]["steps"] if s.get("name") == "検証時と配布時の内容を照合"
    )

    def verify(message=None):
        result = subprocess.run(
            ["bash", "-eu", "-c", script], cwd=checkout, env=env, capture_output=True, text=True
        )
        if message is None:
            assert result.returncode == 0, result.stderr
        else:
            assert result.returncode != 0 and message in result.stderr, result.stderr

    verify()
    encoder = extracted / PROBE
    original_encoder = encoder.read_bytes()
    altered_encoder = json.loads(original_encoder)
    altered_encoder.pop("journey")
    encoder.write_text(json.dumps(altered_encoder))
    verify("検索の実モデル・実行元・呼出し証跡")
    encoder.write_bytes(original_encoder)
    capacity = extracted / CAPACITY_REPORT
    original_capacity = capacity.read_bytes()
    capacity.unlink()
    verify("capacity.json")
    capacity.write_bytes(original_capacity)
    capacity.write_text(json.dumps(json.loads(original_capacity) | {"template_sha256": "0" * 64}))
    verify("容量証跡")
    capacity.write_bytes(original_capacity)
    lock = checkout / SOURCE / "uv.lock"
    before = lock.read_bytes()
    lock.unlink()
    verify("固定ロックがありません")
    lock.write_bytes(before + b"\n")
    verify("配布元・ロック・実行版が一致しません")
    lock.write_bytes(before)
    verify()
    git("commit", "--allow-empty", "-qm", "test: wrong checkout revision")
    verify("チェックアウトが配布元SHAと一致しません")
    git("checkout", "-q", "--detach", source["sha"])

    reports = tmp_path / "reports"
    subprocess.run(["git", "clone", "-q", "--local", checkout, reports], check=True, capture_output=True)
    prepare = next(i for i, step in enumerate(report_steps) if step.get("name") == "配布物の展開先を準備")
    downloads = [step["with"] for step in report_steps if step.get("with", {}).get("artifact-ids")]
    [download] = [step for step in downloads if "needs.distribution.outputs.artifact" in step["artifact-ids"]]
    assert report_steps[prepare + 1]["with"] == download
    assert download["path"] == "${{ runner.temp }}/verified-distribution"
    assert download["digest-mismatch"] == "error"
    stage = report_steps[prepare + 2]["run"]

    def run_reports(overrides=None, message=None):
        result = subprocess.run(
            ["bash", "-eu", "-c", stage],
            cwd=reports,
            env=env | (overrides or {}),
            capture_output=True,
            text=True,
        )
        if message:
            assert result.returncode != 0 and message in result.stderr, result.stderr
        else:
            assert result.returncode == 0, result.stderr

    source_files = {name: (reports / name).read_bytes() for name in git("ls-files").splitlines()}
    run_reports({"GITHUB_RUN_ID": "18"}, "配布結合の版・実行・試行が不一致")
    run_reports({"GITHUB_EVENT_NAME": "pull_request", "PR_NUMBER": "9"}, "配布結合の版・実行・試行が不一致")
    frontend = extracted / "build/frontend.json"
    original_frontend = frontend.read_bytes()
    stale = json.loads(original_frontend) | {"sha": "0" * 40}
    frontend.write_text(json.dumps(stale))
    run_reports(message="配布物が別の版です")
    frontend.write_bytes(original_frontend)
    release = extracted / "build/verified-site/release.json"
    original_release = release.read_bytes()
    release.write_text(json.dumps({"sha": "0" * 40}))
    run_reports(message="配布物と再生成結果が一致しません")
    release.write_bytes(original_release)
    (reports / SOURCE / "uv.lock").unlink()
    run_reports(message="固定ロックがありません")
    (reports / SOURCE / "uv.lock").write_bytes(before)
    file = extracted / "build/evidence/browser.jsonl"
    original = file.read_bytes()
    file.write_bytes(original + b"\n")
    run_reports(message="版・実行元・内容の不一致")
    file.write_bytes(original)
    preview = extracted / "build/evidence/demo-intake/145-import-before-save-preview.png"
    original_preview = preview.read_bytes()
    preview.write_bytes(original_preview + b"")
    run_reports(message="版・実行元・内容の不一致")
    preview.write_bytes(original_preview)
    tablet = extracted / "build/evidence/demo-intake/tablet-journey/same-document-tablet-citation-reload.png"
    original_tablet = tablet.read_bytes()
    tablet.write_bytes(_png(820, 1250))
    run_reports(message="版・実行元・内容の不一致")
    tablet.write_bytes(original_tablet)
    native = extracted / NATIVE_BROWSER
    native_original = native.read_bytes()
    native.write_text(json.dumps(json.loads(native_original) | {"cases": CASES[:-1]}))
    run_reports(message="ネイティブ表計算の検証元・能力・ブラウザー実測が一致しません")
    native.write_bytes(native_original)
    for asset in (
        "portal",
        "lifecycle",
        "nativeLifecycle",
        "journey_script",
        "journey_runner",
        "journey_fixture",
        "journey_receipt",
    ):
        altered = json.loads(native_original) | {asset: "0" * 64}
        native.write_text(json.dumps(altered))
        run_reports(message="ネイティブ表計算の検証元・能力・ブラウザー実測が一致しません")
    altered = json.loads(native_original)
    altered["journeyMeasurements"][0]["oldDraw"]["revision"] = altered["journeyMeasurements"][0]["newVersion"]
    native.write_text(json.dumps(altered))
    run_reports(message="旅費業務証跡: 描画版が一致しません")
    native.write_bytes(native_original)
    for asset in ("perf_contract", "perf_fixture", "perf_script", "perf_runner", "perf_model"):
        altered = json.loads(native_original) | {asset: "0" * 64}
        native.write_text(json.dumps(altered))
        run_reports(message="ネイティブ表計算の検証元・能力・ブラウザー実測が一致しません")
    altered = json.loads(native_original)
    altered["perfMeasurements"][1]["thresholdMetWithinLegalFixture"] = True
    native.write_text(json.dumps(altered))
    run_reports(message="表計算性能試験のp95・判定が実サンプルと不一致")
    native.write_bytes(native_original)
    isolated = next((extracted / NATIVE_GUIDE_DIRECTORY).glob("*.png"))
    previous_isolated = isolated.read_bytes()
    isolated.write_bytes(previous_isolated + b"changed")
    run_reports(message="隔離操作案内の版・実行・能力別証跡・画像が一致しません")
    isolated.write_bytes(previous_isolated)
    run_receipt = extracted / RUN_RECEIPT
    original_receipt = run_receipt.read_bytes()
    incomplete = json.loads(original_receipt)
    incomplete["stages"].pop()
    run_receipt.write_text(json.dumps(incomplete))
    run_reports(message="ブラウザー試験の工程に欠落または重複があります")
    run_receipt.write_bytes(original_receipt)
    coverage_report = extracted / BROWSER_COVERAGE
    before_coverage = coverage_report.read_bytes()
    incomplete = json.loads(before_coverage)
    incomplete["report"]["totals"]["branch"]["covered"] += 1
    coverage_report.write_text(json.dumps(incomplete))
    run_reports(message="集計が実行位置と一致しません")
    coverage_report.write_bytes(before_coverage)
    browser_trace = extracted / BROWSER_TRACE
    original_trace = browser_trace.read_bytes()
    incomplete = json.loads(original_trace)
    incomplete["stages"]["intake"]["arcs"].clear()
    browser_trace.write_text(json.dumps(incomplete))
    run_reports(message="ブラウザーPythonの正本に対する実行観測が不足しています")
    browser_trace.write_bytes(original_trace)
    range_receipt = extracted / RANGE_REPORT
    previous_ranges = range_receipt.read_bytes()
    range_receipt.unlink()
    run_reports(message=RANGE_REPORT.name)
    range_receipt.write_bytes(previous_ranges)
    altered_ranges = json.loads(previous_ranges)
    altered_ranges["summary"]["rows"][0]["status"] = "未計測"
    range_receipt.write_text(json.dumps(altered_ranges))
    run_reports(message="版・実行元・内容の不一致")
    range_receipt.write_bytes(previous_ranges)
    lambda_trace = extracted / LAMBDA_REPORT
    original_build = lambda_trace.read_bytes()
    lambda_trace.write_text(json.dumps(lambda_measurement | {"source": "0" * 40}))
    run_reports(message="配布生成の測定が別のソース")
    lambda_trace.write_bytes(original_build)
    frontend_trace = extracted / FRONTEND_BUILD_REPORT
    original_frontend_build = frontend_trace.read_bytes()
    incomplete = json.loads(original_frontend_build)
    del incomplete["stages"]["frontend-reproduce"]
    frontend_trace.write_text(json.dumps(incomplete))
    run_reports(message="実CLIの局面が不足")
    frontend_trace.write_bytes(original_frontend_build)
    assert not (reports / "build").exists() and not (reports / "cdk.out").exists()

    run_reports()
    source_records = json.loads((extracted / "distribution.json").read_text())["files"]
    expected = {
        path
        for path in source_records
        if path.startswith("build/evidence/") or path == "cdk.out/Fumitsugi.template.json"
    }
    for directory in ("build", "cdk.out"):
        assert {f.relative_to(reports).as_posix() for f in (reports / directory).rglob("*") if f.is_file()} == {
            p for p in expected if p.startswith(directory + "/")
        }
    for path in expected:
        assert (reports / path).read_bytes() == (extracted / path).read_bytes(), path
    assert {name: (reports / name).read_bytes() for name in source_files} == source_files
    assert not (reports / "distribution.json").exists()
    run_reports(message="上書きしません")
    for name in ("build", "cdk.out"):
        shutil.rmtree(reports / name)
    # push側の全検査完了後に限り、PR側とは別の展開済合成資材を解放する。
    shutil.copyfile(extracted / "distribution.json", tmp_path / "push-verified-distribution.json")
    shutil.rmtree(extracted)

    pr_env = {"GITHUB_EVENT_NAME": "pull_request", "PR_NUMBER": "9", "GITHUB_SHA": "0" * 40}
    write(REPORT, report | {"source": source | {"event": "pull_request", "pr": "9"}})
    write(
        PROBE,
        probe
        | {"journey": encoder_journey_fixture(source | {"event": "pull_request", "pr": "9"}, probe["hashes"])},
    )
    write(
        ENCODER_TOOLS_REPORT,
        synthetic_encoder_tools_report(checkout, source | {"event": "pull_request", "pr": "9"}),
    )
    receipt(source | {"event": "pull_request", "pr": "9"})
    trace_receipt(source | {"event": "pull_request", "pr": "9"})
    write(CAPACITY_REPORT, capacity_evidence(checkout, source | {"event": "pull_request", "pr": "9"}))
    write(
        FRONTEND_BUILD_REPORT,
        frontend_build_receipt(
            checkout,
            source | {"event": "pull_request", "pr": "9"},
            (checkout / "build/frontend.json").read_bytes(),
        ),
    )
    write(
        NATIVE_BROWSER,
        json.loads((checkout / NATIVE_BROWSER).read_text())
        | {"source": source | {"event": "pull_request", "pr": "9"}},
    )
    pr_run = tmp_path / "pr-run"
    pr_run.mkdir()
    subprocess.run(
        ["bash", "-eu", "-c", report_steps[prepare]["run"]],
        cwd=reports,
        env=env | {"RUNNER_TEMP": str(pr_run)},
        check=True,
    )
    extract(tmp_path / "pr-distribution.zip", pr_run / "verified-distribution", changes=pr_env)
    pr_env["RUNNER_TEMP"] = str(pr_run)
    run_reports(pr_env | {"PR_NUMBER": "10"}, "配布結合の版・実行・試行が不一致")
    run_reports(pr_env)
    assert json.loads((reports / REPORT).read_text())["source"]["pr"] == "9"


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
        for name in ("psycopg", "psycopg_binary", "certifi"):
            missing = tmp_path / "withheld-dependency"
            package = root / name
            package.rename(missing)
            with expected_error(ValueError, match=f"依存がありません。{name}$"):
                build_lambda.database_layer(root, archive)
            assert not archive.exists()
            missing.rename(package)
        cache = root / "psycopg" / "__pycache__"
        cache.mkdir()
        (cache / "__init__.cpython-314.pyc").touch()
        (root / "psycopg" / "stale.pyc").touch()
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


def test_reader_panel_distribution_provenance(tmp_path, expected_error):
    """出典の版・視点が一致し、AIの操作証跡に欠落・混入・差し替えがあれば配布しない。"""
    import json

    from packages.tools.ci.provenance import reader_panel_files
    from tests.distribution_fixtures import reader_panel_evidence

    source = "a" * 40
    directory = reader_panel_evidence(tmp_path, source)
    assert len(reader_panel_files(directory, source)) == 9

    required = directory / "drawer-deadline-390.png"
    data = required.read_bytes()
    required.unlink()
    with expected_error(ValueError, match="不足"):
        reader_panel_files(directory, source)
    required.write_bytes(data)
    extra = directory / "other.png"
    extra.write_bytes(data)
    with expected_error(ValueError, match="未登録"):
        reader_panel_files(directory, source)
    extra.unlink()
    required.write_bytes(data + b"tampered")
    with expected_error(ValueError, match="画像が不一致"):
        reader_panel_files(directory, source)
    required.write_bytes(data)
    with expected_error(ValueError, match="配布元の版"):
        reader_panel_files(directory, "b" * 40)
    manifest = directory / "manifest.json"
    original = json.loads(manifest.read_text())
    for key, changed, message in (
        ("overlaySha256", "1" * 64, "配布元の版"),
        ("evidence", original["evidence"][:-1] + original["evidence"][:1], "登録された場面"),
    ):
        manifest.write_text(json.dumps(original | {key: changed}))
        with expected_error(ValueError, match=message):
            reader_panel_files(directory, source)
    manifest.write_text(json.dumps(original))
    assert len(reader_panel_files(directory, source)) == 9


def test_demo_distribution_requires_viewport_and_image(tmp_path, expected_error):
    """デモの9場面を3つの幅で比べ、切り抜きや誤った版・差し替え画像を証跡に載せない。"""
    import hashlib
    import json
    import struct
    import zlib

    from packages.tools.ci.provenance import demo_files
    from tests.distribution_fixtures import _png, demo_review_evidence

    source = "a" * 40
    directory = demo_review_evidence(tmp_path / "review", source)
    manifest = directory / "manifest.json"
    original = json.loads(manifest.read_text())
    assert len(demo_files(directory, source)) == 38

    with expected_error(ValueError, match="別の版"):
        demo_files(directory, "b" * 40)
    row = next(r for r in original["captured"] if r["file"] == "intake-phone.png")
    image = directory / row["file"]
    data = image.read_bytes()
    image.unlink()
    with expected_error(ValueError, match="不足"):
        demo_files(directory, source)
    image.write_bytes(data + b"tampered")
    with expected_error(ValueError, match="画像が不一致"):
        demo_files(directory, source)

    chunk = b"tEXtLabel\0synthetic"
    alternate = (
        data[:-12] + struct.pack(">I", len(chunk) - 4) + chunk + struct.pack(">I", zlib.crc32(chunk)) + data[-12:]
    )
    image.write_bytes(alternate)
    with expected_error(ValueError, match="intake-phone.png"):
        demo_files(directory, source)

    for dimensions in ((358, 844), (390, 843), (390, 900)):
        cropped = _png(*dimensions)
        image.write_bytes(cropped)
        row["sha256"] = hashlib.sha256(cropped).hexdigest()
        manifest.write_text(json.dumps(original))
        with expected_error(ValueError, match="intake-phone.png"):
            demo_files(directory, source)
    image.write_bytes(data)
    row["sha256"] = hashlib.sha256(data).hexdigest()
    row["viewport"] = {"width": 390, "height": 812}
    manifest.write_text(json.dumps(original))
    with expected_error(ValueError, match="intake-phone.png"):
        demo_files(directory, source)
    row["viewport"] = {"width": 390, "height": 844}
    manifest.write_text(json.dumps(original))
    assert "intake-phone.png" in demo_files(directory, source)
    copy = tmp_path / "same-manifest.json"
    manifest.rename(copy)
    manifest.symlink_to(copy)
    with expected_error(ValueError, match="不足"):
        demo_files(directory, source)


def test_encoder_journey_evidence_guard(expected_error):
    """実配布モデルの順位・原本引用・異版の縮退を同一ソースの証跡で検査し、欠落や異なるモデルの未検証を拒む。"""
    import json
    from copy import deepcopy

    import yaml

    from packages.tools.testing.encoder_journey import FIXTURE, expected_calls, validate_report

    baseline = json.loads((ROOT / FIXTURE).read_text(encoding="utf-8"))
    source = {"sha": "a" * 40, "run": "1"}
    current = {k: baseline[k] for k in ("artifact", "healthy", "outage", "recovered")}
    current["version_change"] = baseline["outage"]
    probe = {"hashes": current["artifact"], "journey": encoder_journey_fixture(source, current["artifact"])}
    assert validate_report(ROOT, probe, source)
    for key, bad in (
        ("source", {"sha": "b" * 40}),
        ("calls", expected_calls()[:-1]),
        ("baseline", {}),
        ("current", current | {"artifact": {}}),
        ("condition", "KNOW-000"),
    ):
        with expected_error(ValueError, match="証跡"):
            validate_report(ROOT, probe | {"journey": probe["journey"] | {key: bad}}, source)
    with expected_error(ValueError, match="証跡"):
        validate_report(ROOT, {"hashes": current["artifact"]}, source)
    for key in ("healthy", "recovered", "outage", "version_change"):
        bad = deepcopy(probe)
        bad["journey"]["current"][key] = []
        with expected_error(ValueError, match="受入条件"):
            validate_report(ROOT, bad, source)
    with expected_error(ValueError, match="受入条件"):
        validate_report(ROOT, probe | {"journey": probe["journey"] | {"wrong_rate": 0.2}}, source)
    assert all(re.fullmatch(r"[0-9a-f]{64}", digest) for _, _, _, _, digest in build_encoder.ASSETS)

    jobs = yaml.safe_load((ROOT / ".github/workflows/check.yml").read_text(encoding="utf-8"))["jobs"]
    steps = jobs["distribution-core"]["steps"]
    scripts = [item["run"] for item in steps if "build_encoder" in item.get("run", "")]
    assert len(scripts) == 1
    script = scripts[0]
    assert script.index("build_encoder") < script.index("tests/encoder_tools_runner.py")
    runner = (ROOT / "tests/encoder_tools_runner.py").read_text()
    assert (
        runner.index("subprocess.run(")
        < runner.index("encoder_journey.main(")
        < runner.index("encoder_unit.main(")
    )
    assert "distribution-core" in jobs["distribution"]["needs"]
    assert "distribution" in jobs["reports"]["needs"]


def test_encoder_journey_archive_guard(expected_error):
    """公開時も実モデルの識別子と順位・誤案内・回答保留を別の指標として照合し、不足や改変を拒む。"""
    import hashlib
    import json
    from copy import deepcopy

    from packages.tools.testing.encoder_journey import FIXTURE, model_identity, validate_report

    baseline = json.loads((ROOT / FIXTURE).read_text(encoding="utf-8"))
    source = {"sha": "a" * 40, "run": "1"}
    probe = {"hashes": baseline["artifact"], "journey": encoder_journey_fixture(source, baseline["artifact"])}
    journey = probe["journey"]
    expected_healthy = dict(
        queries=7,
        positive=4,
        top_one=4,
        retrieved=4,
        supported_answers=3,
        positive_abstentions=1,
        wrong=0,
        wrong_rate=0,
    )
    expected_outage = expected_healthy | {"top_one": 3, "retrieved": 3}
    assert journey["metrics"] == {
        "healthy": expected_healthy,
        "version_change": expected_outage,
        "outage": expected_outage,
        "recovered": expected_healthy,
    }
    assert journey["baseline_metrics"]["version_change"] == expected_healthy
    assert model_identity("11") == hashlib.sha256(b"local-encoder:live:11").hexdigest()
    assert journey["models"]["query"]["outage"] is None
    assert journey["models"]["query"]["version_change"] != journey["models"]["index"]["勤務"]
    assert validate_report(ROOT, probe, source)
    for mutate, message in (
        (lambda r: r["models"]["index"].update({"勤務": model_identity("12")}), "証跡"),
        (lambda r: r["models"]["query"].update({"version_change": model_identity("11")}), "証跡"),
        (lambda r: r["models"]["query"].update({"outage": model_identity("11")}), "証跡"),
        (lambda r: r["metrics"]["healthy"].update({"supported_answers": 4}), "受入条件"),
        (lambda r: r["metrics"]["outage"].update({"retrieved": 4}), "受入条件"),
        (lambda r: r["baseline_metrics"].clear(), "受入条件"),
        (lambda r: r.pop("metrics"), "受入条件"),
    ):
        modified = deepcopy(probe)
        mutate(modified["journey"])
        with expected_error(ValueError, match=message):
            validate_report(ROOT, modified, source)
