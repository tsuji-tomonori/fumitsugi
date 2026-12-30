"""マージ条件と生成する仕様の出典を検証する。"""

import json
import shutil
from pathlib import Path

import yaml

from packages.backend.src.api import app
from packages.tools.verify import generate

ROOT = Path(__file__).resolve().parents[2]


def test_required_verification_jobs(tmp_path):
    """マージ判定には品質・受入・Quint・Lean・配布の各検証結果がすべて届き、固定依存環境で最終判定する。"""
    import subprocess
    import tomllib

    jobs = yaml.safe_load((ROOT / ".github/workflows/check.yml").read_text(encoding="utf-8"))["jobs"]
    pending = ["test"]
    required = set()
    while pending:
        name = pending.pop()
        if name not in required:
            required.add(name)
            needs = jobs[name].get("needs", [])
            pending.extend([needs] if isinstance(needs, str) else needs)
    assert {"quality", "acceptance", "quint", "lean", "distribution"} <= required
    cache, proof = jobs["lean"]["steps"][-2:]
    assert cache["with"]["path"] == "${{ runner.temp }}/lean.tar.zst"
    assert "hashFiles('lean-toolchain')" in cache["with"]["key"]
    setup_lean, verify_lean = proof["run"].split("uv run --no-project", 1)
    assert "--retry 3" in setup_lean and "sha256sum --check --strict" in setup_lean
    assert "packages.tools.testing.compare_lean" in verify_lean
    assert all(
        f"-DwarningAsError=true tests/formal/proofs/{name}.lean" in verify_lean
        for name in ("Contracts", "SqlSpec")
    )
    (tmp_path / "sha256sum").symlink_to(shutil.which("sha256sum"))
    toolchain = tmp_path / "lean-toolchain"
    toolchain.write_bytes((ROOT / "lean-toolchain").read_bytes())

    def prepare():
        stub = 'curl() { echo download; echo invalid > "$archive"; }\ntar() { echo extract; }\n'
        return subprocess.run(
            ["/bin/bash", "-e", "-c", stub + setup_lean],
            cwd=tmp_path,
            env={"RUNNER_TEMP": str(tmp_path), "PATH": str(tmp_path)},
            capture_output=True,
            text=True,
            timeout=10,
        )

    for cold in (True, False):
        invalid = prepare()
        assert invalid.returncode != 0 and "extract" not in invalid.stdout
        assert ("download" in invalid.stdout) is cold
        assert "lean.tar.zst" in invalid.stdout
    toolchain.write_text("leanprover/lean4:v0.0.0\n")
    wrong = prepare()
    assert wrong.returncode != 0 and not wrong.stdout
    final = jobs["test"]
    assert final["needs"] == ["G1", "G2", "G3", "G4", "G5"] and final["if"] == "always()"
    check, checkout, setup, download, verdict = final["steps"]
    assert check["run"] == '''jq -e 'length == 5 and all(.[]; .result == "success")' <<< "$RESULTS"'''
    assert checkout["with"] == {"ref": "${{ env.VERIFIED_COMMIT }}", "persist-credentials": False}
    assert setup["uses"] == "astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951"
    assert download["with"] == {
        "artifact-ids": "${{ needs.G4.outputs.accepted }}",
        "merge-multiple": True,
        "path": "build",
    }
    assert verdict["run"].splitlines() == [
        'uv run --locked --group dev python -m packages.tools.ci.acceptance_verdict build > "$RUNNER_TEMP/verdict.json"',
        'cat "$RUNNER_TEMP/verdict.json" >> "$GITHUB_STEP_SUMMARY"',
    ]
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
    assert "pytest-cov" in project["dependency-groups"]["dev"]
    [pytest_cov] = [package for package in lock["package"] if package["name"] == "pytest-cov"]
    [coverage] = [package for package in lock["package"] if package["name"] == "coverage"]
    assert "coverage" in {dependency["name"] for dependency in pytest_cov["dependencies"]}
    assert coverage["version"] and coverage["source"]["registry"]


def test_generated_contracts(tmp_path, monkeypatch, expected_error):
    """仕様生成は登録済みAPIの契約とテストに記載した受入条件を出力する。"""
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("PR_BASE", raising=False)
    for relative in ("pyproject.toml", ".github/workflows/check.yml"):
        path = Path(relative)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes((ROOT / path).read_bytes())
    case = Path("tests/test_generated_example.py")
    for source in [ROOT / "tests", *ROOT.glob("packages/*/tests")]:
        shutil.copytree(source, source.relative_to(ROOT), ignore=shutil.ignore_patterns("__pycache__"))
    claim = "追加した受入条件を仕様に反映する。"
    case.write_text(f'def test_example():\n    """{claim}"""\n    assert 1 + 1 == 2\n', encoding="utf-8")
    with expected_error(ValueError, match="登録されていない受入テスト"):
        generate()
    case.unlink()
    generate()
    evidence = Path("build/evidence")
    assert "backend --> database" in (evidence / "architecture.md").read_text(encoding="utf-8")
    assert "[リポジトリの責務と実配置](repository-layout.md)" in (evidence / "README.md").read_text()
    assert "packages/backend/src/api.py" in (evidence / "repository-layout.md").read_text()
    assert json.loads((evidence / "openapi.json").read_text(encoding="utf-8")) == app.openapi()
    requirements = json.loads((evidence / "requirements.json").read_text(encoding="utf-8"))
    assert requirements["tests/architecture/test_verification.py::test_generated_contracts"]
    assert requirements["packages/frontend/tests/test_reader_state.py::test_reader_state_scope"]
    assert not any(key.startswith(case.as_posix()) for key in requirements)
    assert "[全受入条件と操作ガイド・画面追試](guide-traceability.md)" in (evidence / "README.md").read_text()
    assert "[形式仕様の検証条件](formal.md)" in (evidence / "README.md").read_text(encoding="utf-8")
    completion = (evidence / "completion.md").read_text(encoding="utf-8")
    assert "## distribution" in completion and "先行ジョブ：acceptance、distribution" in completion
    assert "## publish" not in completion
    assert "(evidence.md)" not in (evidence / "README.md").read_text(encoding="utf-8")
    (evidence / "evidence.md").write_text("# 実行結果", encoding="utf-8")
    generate()
    assert "[受入条件別の証跡](evidence.md)" in (evidence / "README.md").read_text(encoding="utf-8")


def test_evidence_fan_in():
    """配布・受入・負荷・独立計測を並列で実行し、同じ実行の成果物だけを証跡に集約する。"""
    jobs = yaml.safe_load((ROOT / ".github/workflows/check.yml").read_text(encoding="utf-8"))["jobs"]
    workflow = yaml.safe_load((ROOT / ".github/workflows/check.yml").read_text(encoding="utf-8"))
    assert workflow["env"]["VERIFIED_COMMIT"] == "${{ github.event.pull_request.head.sha || github.sha }}"
    checkouts = [
        step for job in jobs.values() for step in job["steps"] if "actions/checkout@" in step.get("uses", "")
    ]
    assert all(step["with"]["ref"] == "${{ env.VERIFIED_COMMIT }}" for step in checkouts)
    deploy = yaml.safe_load((ROOT / ".github/workflows/deploy.yml").read_text(encoding="utf-8"))
    browser_jobs = [
        jobs["distribution-capture"],
        jobs["distribution-guides"],
        jobs["distribution-core"],
        jobs["native-browser"],
        jobs["tutorial"],
        deploy["jobs"]["deploy"],
    ]
    for job in browser_jobs:
        assert job["runs-on"] == "ubuntu-24.04"
        assert any("playwright" in step.get("run", "") for step in job["steps"])
    sources = (
        "distribution",
        "acceptance",
        "scale",
        "architecture",
        "replay",
        "references",
        "tutorial",
        "quality",
        "native-coverage",
        "native-pyodide-unit",
    )
    independent = (set(sources[1:-2]) - {"architecture"}) | {"distribution-capture", "native-browser"}
    assert all(not jobs[name].get("needs") for name in independent)
    assert jobs["architecture-tests"]["needs"] == ["references"]
    assert jobs["architecture"]["needs"] == ["references", "architecture-tests"]
    assert jobs["architecture-tests"]["strategy"] == {
        "fail-fast": False,
        "matrix": "${{ fromJSON(needs.references.outputs.matrix) }}",
    }
    assert jobs["distribution-guides"]["needs"] == ["distribution-capture"]
    assert jobs["distribution-core"]["needs"] == ["distribution-capture", "distribution-guides"]
    capture_job = jobs["distribution-capture"]
    assert capture_job["timeout-minutes"] == 35
    assert jobs["distribution-guides"]["timeout-minutes"] == 25
    (capture_step,) = [step for step in capture_job["steps"] if "--part capture" in step.get("run", "")]
    assert capture_step["timeout-minutes"] == 32
    assert capture_job["timeout-minutes"] - capture_step["timeout-minutes"] == 3
    (seal,) = [step for step in capture_job["steps"] if "core_capture seal ." in step.get("run", "")]
    (upload,) = [step for step in capture_job["steps"] if step.get("id") == "upload"]
    assert (
        capture_job["steps"].index(capture_step)
        < capture_job["steps"].index(seal)
        < capture_job["steps"].index(upload)
    )
    # 時間切れでも中間証跡を成功扱いせず、封印・正式原本の転送に進まない。
    assert all("if" not in step and "continue-on-error" not in step for step in (capture_step, seal, upload))
    assert "continue-on-error" not in capture_job
    assert upload["with"]["if-no-files-found"] == "error"
    assert set(jobs["distribution"]["needs"]) == {"distribution-core", "native-browser"}
    assert jobs["distribution-core"]["timeout-minutes"] == jobs["native-browser"]["timeout-minutes"] == 25
    parts = ("native-coverage-a", "native-coverage-b", "native-coverage-c")
    for name in ("native-browser", *parts):
        commands = "\n".join(step.get("run", "") for step in jobs[name]["steps"])
        assert "pdftotext" in commands and "poppler-utils" in commands
        assert "fonts-noto-cjk" in commands and "fc-list :lang=ja" in commands
    assert jobs["native-pyodide-unit"]["needs"] == ["distribution-core"]
    assert all(
        jobs[name]["needs"] == ["distribution-capture"] and jobs[name]["timeout-minutes"] == 25 for name in parts
    )
    assert jobs["native-coverage"]["needs"] == ["distribution-core", *parts]
    assert jobs["native-coverage"]["timeout-minutes"] == 10
    assert {
        "distribution-capture",
        "distribution-guides",
        "distribution-core",
        "native-browser",
        "distribution",
    } <= set(jobs["G4"]["needs"])
    assert set(jobs["reports"]["needs"]) == set(sources) | set(parts)
    assert set(jobs["G5"]["needs"]) == {"reports", "native-pyodide-unit", "native-coverage", *parts}
    assert "G5" in jobs["test"]["needs"]
    downloads = [
        step["with"] for step in jobs["reports"]["steps"] if "actions/download-artifact@" in step.get("uses", "")
    ]
    impact_id = "${{ needs.references.outputs.impact_artifact }}"
    expected_ids = {"${{ needs." + name + ".outputs.artifact }}" for name in sources} | {impact_id}
    assert len(downloads) == len(expected_ids)
    assert {item["artifact-ids"] for item in downloads} == expected_ids
    [impact_download] = [item for item in downloads if item["artifact-ids"] == impact_id]
    assert impact_download == {
        "artifact-ids": impact_id,
        "path": "${{ runner.temp }}/verified-pr-impact",
        "digest-mismatch": "error",
    }
    references = jobs["references"]
    assert references["outputs"]["impact_artifact"] == "${{ steps.impact_upload.outputs.artifact-id }}"
    assert references["outputs"]["impact_digest"] == "${{ steps.impact_upload.outputs.artifact-digest }}"
    assert references["outputs"]["attempt"] == "${{ github.run_attempt }}"
    [impact_upload] = [step for step in references["steps"] if step.get("id") == "impact_upload"]
    assert impact_upload["with"] == {
        "name": "pr-impact-${{ github.run_attempt }}",
        "if-no-files-found": "error",
        "path": "build/evidence/pr-impact.json",
    }
    [impact_readback] = [step for step in jobs["reports"]["steps"] if "impact-readback" in step.get("run", "")]
    assert impact_readback["env"] == {
        "PR_BASE": "${{ github.event.pull_request.base.sha }}",
        "PRODUCER_ATTEMPT": "${{ needs.references.outputs.attempt }}",
    }
    assert impact_readback["run"].splitlines() == [
        'source="$RUNNER_TEMP/verified-pr-impact/pr-impact.json"',
        'uv run --locked python -m packages.tools.ci.gates impact-readback "$source" --check-attempt "$PRODUCER_ATTEMPT"',
        'cp -- "$source" build/evidence/pr-impact.json',
    ]
    for name in (
        *sources,
        *parts,
        "reports",
        "distribution-capture",
        "distribution-guides",
        "distribution-core",
        "native-browser",
    ):
        identity = {"architecture": "coverage_upload", "references": "reachability_upload"}.get(name, "upload")
        assert jobs[name]["outputs"]["artifact"] == "${{ steps." + identity + ".outputs.artifact-id }}"
        [upload] = [step for step in jobs[name]["steps"] if step.get("id") == identity]
        assert upload["with"]["name"].endswith("-${{ github.run_attempt }}")
    assert all("run-id" not in item and "repository" not in item for item in downloads)
    capture = jobs["distribution-capture"]
    core = jobs["distribution-core"]
    [capture_upload] = [step for step in capture["steps"] if step.get("id") == "upload"]
    [capture_download] = [
        step
        for step in core["steps"]
        if step.get("with", {}).get("artifact-ids") == "${{ needs.distribution-capture.outputs.artifact }}"
    ]
    assert capture_download["with"]["digest-mismatch"] == "error"
    assert "distribution-capture.json" in capture_upload["with"]["path"]
    assert "build/privacy-control.png" in capture_upload["with"]["path"]
    assert any("core_capture seal ." in step.get("run", "") for step in capture["steps"])
    assert any("core_capture import " in step.get("run", "") for step in core["steps"])
    assert any("core_capture verify " in step.get("run", "") for step in core["steps"])
    for name, source in (
        ("distribution-guides", "distribution-capture"),
        ("distribution-core", "distribution-guides"),
    ):
        [download] = [
            step
            for step in jobs[name]["steps"]
            if step.get("with", {}).get("artifact-ids") == "${{ needs." + source + ".outputs.artifact }}"
        ]
        assert download["with"]["digest-mismatch"] == "error"
    assert all(
        step["env"]["CAPTURE_PRODUCER"] == "${{ toJSON(needs.distribution-capture.outputs) }}"
        for step in core["steps"]
        if "core_capture" in step.get("run", "")
    )
    [core_upload] = [step for step in core["steps"] if step.get("id") == "upload"]
    assert "distribution-capture-proof.json" in core_upload["with"]["path"]
    assert "build/privacy-control.png" not in core_upload["with"]["path"]

    # The normalized storage contract uses the actual locked Pydantic Workbook.
    for name in ("distribution", "native-coverage"):
        job = jobs[name]
        assert any(step.get("uses", "").startswith("astral-sh/setup-uv@") for step in job["steps"])
        assert any(step.get("run") == "uv sync --locked --all-groups" for step in job["steps"])
    checks = {
        "native-browser": ".venv/bin/python -m packages.tools.ci.provenance stamp native-browser",
        "distribution": ".venv/bin/python -m packages.tools.ci.native_distribution ",
        "native-coverage": ".venv/bin/python -m packages.tools.ci.native_spreadsheet_coverage ",
        "reports": "uv run --locked --all-groups python -m packages.tools.ci.provenance stage-reports distribution ",
    }
    for name, command in checks.items():
        assert any(command in step.get("run", "") for step in jobs[name]["steps"])
    for module in ("native_spreadsheet_coverage", "native_pyodide_unit"):
        assert any(
            f"uv run --locked --all-groups python -m packages.tools.ci.{module}" in step.get("run", "")
            for step in jobs["reports"]["steps"]
        )
    assert any(
        ".venv/bin/python - <<'PY'" in step.get("run", "") and 'manifest("distribution"' in step.get("run", "")
        for step in deploy["jobs"]["deploy"]["steps"]
    )


def test_deploy_browser_preflight():
    """本番の確認に使うChromiumをAWS認証前に起動し、準備失敗時は配備を始めない。"""
    deploy = yaml.safe_load((ROOT / ".github/workflows/deploy.yml").read_text(encoding="utf-8"))
    steps = deploy["jobs"]["deploy"]["steps"]
    [prepare] = [step for step in steps if "install chromium --with-deps" in step.get("run", "")]
    [auth] = [step for step in steps if "aws-actions/configure-aws-credentials@" in step.get("uses", "")]
    [deploy_app] = [step for step in steps if "aws-cdk@" in step.get("run", "")]
    [smoke] = [step for step in steps if step.get("id") == "smoke"]
    assert steps.index(prepare) < steps.index(auth) < steps.index(deploy_app) < steps.index(smoke)
    assert prepare["if"] == deploy_app["if"] == smoke["if"] == "steps.current.outputs.deploy == 'true'"
    assert not prepare.get("continue-on-error") and not deploy["jobs"]["deploy"].get("continue-on-error")
    assert prepare["env"]["NODE_PATH"] == smoke["env"]["NODE_PATH"]
    assert "await chromium.launch()" in prepare["run"]
    assert "await page.goto('about:blank')" in prepare["run"]
    assert "process.exitCode = 1" in prepare["run"]
    assert "node tests/e2e/deployed.cjs" in smoke["run"]
    assert "packages.tools.ci.lifecycle" in smoke["run"]
    assert "npm install" not in smoke["run"]


def test_deployed_output_requires_stack_result(tmp_path):
    """配備対象の判定だけを成功とせず、スタックの実行・出力と同じ版の本番確認がそろった時だけ完了にする。"""
    import os
    import subprocess

    jobs = yaml.safe_load((ROOT / ".github/workflows/deploy.yml").read_text(encoding="utf-8"))["jobs"]
    steps = jobs["deploy"]["steps"]
    [stack] = [step for step in steps if step.get("id") == "stack"]
    assert jobs["deploy"]["outputs"]["deployed"] == "${{ steps.stack.outputs.deployed }}"
    assert jobs["deploy"]["outputs"]["deployed_sha"] == "${{ steps.stack.outputs.deployed_sha }}"
    [gate] = [step for step in jobs["release"]["steps"] if step.get("name", "").startswith("同じ版")]
    assert gate["env"]["DEPLOYED_SHA"] == "${{ needs.deploy.outputs.deployed_sha }}"
    assert gate["env"]["LIFECYCLE_SHA"] == "${{ needs.deploy.outputs.lifecycle_sha }}"
    assert all(f'test "${key}" = "$GITHUB_SHA"' in gate["run"] for key in ("DEPLOYED_SHA", "LIFECYCLE_SHA"))
    assert 'all(.[]; .result == "success")' in gate["run"]

    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name, source in {
        "uv": "exit 0",
        "npx": """case "$FIXTURE" in
            failed) exit 12 ;;
            missing) exit 0 ;;
            incorrect) printf '{"Fumitsugi":{"PortalUrl":""}}' > "$RUNNER_TEMP/outputs.json" ;;
            confirmed) printf '{"Fumitsugi":{"PortalUrl":"https://fixture.invalid/"}}' > "$RUNNER_TEMP/outputs.json" ;;
            *) exit 13 ;;
        esac""",
    }.items():
        tool = bin_dir / name
        tool.write_text("#!/bin/bash\n" + source + "\n", encoding="utf-8")
        tool.chmod(0o755)
    sha = "a" * 40
    for scenario in ("failed", "missing", "incorrect", "confirmed"):
        folder = tmp_path / scenario
        folder.mkdir()
        (folder / "packages/frontend").mkdir(parents=True)
        (folder / "verified-distribution/build/verified-site").mkdir(parents=True)
        receipt = folder / "state.out"
        env = os.environ | {
            "PATH": f"{bin_dir}:" + os.environ["PATH"],
            "FIXTURE": scenario,
            "INVOKER": "fixture-only",
            "GITHUB_SHA": sha,
            "RUNNER_TEMP": str(folder),
            "GITHUB_OUTPUT": str(receipt),
        }
        status = subprocess.run(["bash", "-euo", "pipefail", "-c", stack["run"]], env=env, cwd=folder, check=False)
        if scenario == "confirmed":
            assert status.returncode == 0
            assert receipt.read_text(encoding="utf-8").splitlines() == ["deployed=true", f"deployed_sha={sha}"]
        else:
            assert status.returncode != 0, "[deploy-invalid-stack-output]"
            assert not receipt.exists(), "[deploy-proof-before-success]"


def test_objective_mapping(tmp_path, expected_error):
    """すべての受入条件を利用者の要求に対応させ、孤立したケースや削除された検査を検出する。"""
    from packages.tools.ci.objectives import trace
    from packages.tools.ci.requirements import acceptance

    conditions = {}
    for path in [*Path("tests").rglob("test_*.py"), *Path("packages").glob("*/tests/**/test_*.py")]:
        conditions.update(acceptance(path.read_text(encoding="utf-8"), path.as_posix()))
    trace(tmp_path, conditions, verify=True)
    assert "閲覧承認" in (tmp_path / "objectives.md").read_text(encoding="utf-8")
    with expected_error(ValueError, match="対応先"):
        trace(tmp_path, {**conditions, "test_missing": "未対応"}, verify=True)
    conditions.pop(next(iter(conditions)))
    with expected_error(ValueError, match="存在"):
        trace(tmp_path, conditions, verify=True)


def test_sdk_type_detection(tmp_path):
    """Lambda呼出しの正常例を通し、SDKの引数・戻り値の誤りを両検査器で検出して比較できる。"""
    from packages.tools.testing.type_detection import compare

    results = compare(tmp_path)
    assert results.keys() == {"ty", "Pyright"}
    for diagnostics in results.values():
        assert {"typed_argument", "typed_result"} <= set(diagnostics)
        assert not any("valid" in case for case in diagnostics)


def test_verify_orchestration_independent_inputs(tmp_path, monkeypatch, expected_error):
    """公開生成器の独立境界試験。各別検査器は既知入力に対する結果を返し、本物のG5成功とは区別する。"""
    from copy import deepcopy

    from packages.tools import verify as generator
    from packages.tools.ci import (
        browser_coverage,
        capacity,
        native_pyodide_unit,
        native_spreadsheet_coverage,
    )
    from packages.tools.testing import (
        coverage_gate,
        encoder_unit,
        frontend_build_coverage,
        lambda_build_coverage,
        synthetic_lifecycle,
        tools_cli_coverage,
    )

    monkeypatch.chdir(tmp_path)
    out = Path("build/evidence")
    for relative in ("pyproject.toml", ".github/workflows/check.yml"):
        path = Path(relative)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes((ROOT / path).read_bytes())
    source = {"sha": "a" * 40, "run": "fixture", "event": "local"}
    calls = []
    requirements = {"fixture::test": [{"id": "FIX-001"}]}
    plan = ["fixture plan"]
    spec = app.openapi()

    def write(name, value):
        file = out / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(json.dumps(value))

    def make_requirements(path):
        assert path == out
        write("requirements.json", requirements)

    monkeypatch.setattr("packages.tools.ci.requirements.main", make_requirements)

    def office_fixture(path, actual):
        assert path == out and actual == requirements
        write("office.json", {"complete": False})
        (path / "office.md").write_text("未検証")

    monkeypatch.setattr("packages.tools.ci.office_report.write", office_fixture)
    monkeypatch.setattr("packages.tools.ci.provenance.identity", lambda: source)
    monkeypatch.setattr(generator, "GUIDES", {"fixture役割": [("操作名", "fixture", "確認して進む")]})

    def bind(target, label, args, result=None, kwargs=None):
        """各検査器に渡された原本・実行・配布位置を独立した固定値と照合する。"""

        def check(*actual, **actual_kwargs):
            assert actual == args, (label, actual)
            assert actual_kwargs == (kwargs or {}), label
            calls.append(label)
            return deepcopy(result)

        monkeypatch.setattr(target, check) if isinstance(target, str) else monkeypatch.setattr(*target, check)

    bind("packages.tools.ci.entrypoints.check_generated", "links", (out,))
    bind("packages.tools.testing.permission_inventory.inventory", "permissions", (spec,), ["fixture permissions"])
    for name, args in (
        ("api_docs", (out, spec)),
        ("database_docs", (out,)),
        ("log_dictionary", (out,)),
        ("architecture_docs", (out,)),
        ("boundary_docs", (out, ROOT / "packages")),
        ("formal_docs", (out, Path("tests/formal"))),
    ):
        bind((generator, name), name, args)

    def trace_call(path, actual, steps, *, verify):
        assert path == out and actual == requirements
        assert steps == (plan if (out / "evidence.md").exists() else [])
        calls.append("trace-verify" if verify else "trace-design")

    def guide_call(path, actual, *, verify):
        assert path == out and actual == requirements
        calls.append("guide-verify" if verify else "guide-design")

    monkeypatch.setattr(generator, "trace", trace_call)
    monkeypatch.setattr("packages.tools.ci.guide_traceability.write", guide_call)
    write("test-plan.json", plan)
    generator.generate(False, out)
    assert "操作案内の画像" not in (out / "quickstart.md").read_text()
    assert "確認して進む" in (out / "quickstart.md").read_text()
    assert not (out / "coverage.md").exists()
    assert "trace-design" in calls and "guide-design" in calls

    template = Path("cdk.out/Fumitsugi.template.json")
    template.parent.mkdir()
    infrastructure = {"Resources": {"fixture": {"Type": "AWS::S3::Bucket"}}}
    template.write_text(json.dumps(infrastructure))
    cap_record = {"fixture": "capacity"}
    cap_result = {"validated": "capacity"}

    def infra(path, config, evidence):
        assert path == out and config == infrastructure
        assert evidence == (cap_result if (out / capacity.REPORT.name).exists() else None)
        calls.append("infra")

    monkeypatch.setattr(generator, "infra_docs", infra)
    bind("packages.tools.testing.crypto_inventory.generate", "crypto", (out, infrastructure, ROOT))
    bind("packages.tools.log_inventory.write_log_inventory", "logs", (out, infrastructure, spec))
    bind(
        "packages.tools.ci.capacity.validate_report",
        "capacity",
        (infrastructure, cap_record, source, capacity.sha_file(template)),
        cap_result,
    )
    write("demo-review/manifest.json", {"fixture": "demo"})
    generator.generate(False, out)
    assert "demo-review/manifest.json" in (out / "README.md").read_text()
    assert calls.count("infra") == 1
    write(capacity.REPORT.name, cap_record)
    with expected_error(ValueError, match="受入条件別の証跡"):
        generator.generate(True, out)
    write("evidence.md", {"fixture": "evidence"})
    bind("packages.tools.ci.assurance.write", "assurance", (out,))
    bind("packages.tools.ci.history.history", "history", (out,))
    bind("packages.tools.ci.obligations.write", "obligations", (out, infrastructure), {"case": 1})
    bind("packages.tools.ci.spec_coverage.write", "spec_coverage", (out, {"case": 1}))
    bind("packages.tools.ci.conflict_schedule.write", "conflict_schedule", (out, {"case": 1}))
    bind("packages.tools.ci.migration_report.write", "migration_report", (out, {"case": 1}))
    bind("packages.tools.ci.finite_check.write", "finite_check", (out, {"case": 1}))
    bind("packages.tools.ci.lean_proofs.write", "lean_proofs", (out, {"case": 1}))
    bind("packages.tools.ci.sql_proofs.write", "sql_proofs", (out, {"case": 1}))
    bind("packages.tools.ci.video.write", "tutorial", (out, {"case": 1}))
    bind("packages.tools.ci.development.write", "development", (out, {"case": 1}))
    bind("packages.tools.ci.static_receipt.write", "static-analysis", (out, {"case": 1}))
    bind("packages.tools.ci.input_observations.write", "input-observations", (out,))
    bind("packages.tools.ci.decision_report.write", "decisions", (out, {"case": 1}))
    bind("packages.tools.testing.browser_contract.report", "browser-contract", (out, spec))
    bind((generator, "contract_docs"), "http-contracts", (out, spec))

    encoder = {"fixture": "encoder"}
    encoder_metrics = {"line": (94, 100, 90), "branch": (90, 100, 85)}
    bind("packages.tools.ci.operation_report.write", "operation-contract", (out, {"case": 1}, encoder_metrics))
    probe = {"fixture": "probe"}
    encoder_tools = {"fixture": "encoder-tools"}
    synthetic = {"attempt": 7, "fixture": "synthetic"}
    synthetic_tools = {"fixture": "synthetic-tools"}
    failure_tools = {"fixture": "failure-tools"}
    compat = {"attempt": 7, "base": "b" * 40, "fixture": "compat"}
    cli = {"attempt": 7, "fixture": "cli"}
    lambda_record = {"fixture": "lambda"}
    frontend = {"fixture": "frontend"}
    measurement = {
        "encoder-source": {"line": (91, 100), "branch": (87, 100)},
        "compat-source": {"line": (92, 100), "branch": (88, 100)},
        "synthetic-source": {"line": (93, 100), "branch": (89, 100)},
        "failure-source": {"line": (95, 100), "branch": (92, 100)},
    }
    for name, value in (
        (encoder_unit.REPORT.name, encoder),
        (encoder_unit.PROBE.name, probe),
        (coverage_gate.ENCODER_TOOLS_REPORT.name, encoder_tools),
        (coverage_gate.COMPATIBILITY_TOOLS_REPORT.name, compat),
        (coverage_gate.SYNTHETIC_TOOL_REPORT.name, synthetic_tools),
        (coverage_gate.FAILURE_TOOL_REPORT.name, failure_tools),
        ("failure-delivery.json", {"fixture": "failure-delivery"}),
        (synthetic_lifecycle.REPORT, synthetic),
        (synthetic_lifecycle.TEMPLATE, infrastructure),
        (tools_cli_coverage.REPORT.name, cli),
        (lambda_build_coverage.REPORT.name, lambda_record),
        (frontend_build_coverage.REPORT.name, frontend),
        (browser_coverage.REPORT.name, {"report": {"fixture": "browser"}}),
        (native_spreadsheet_coverage.REPORT.name, {"measurements": {"report": {"fixture": "native"}}}),
        (native_pyodide_unit.REPORT.name, {"report": {"fixture": "wasm"}}),
    ):
        write(name, value)
    bind(
        "packages.tools.testing.synthetic_lifecycle.verify",
        "synthetic",
        (synthetic, out / synthetic_lifecycle.TEMPLATE, source, 7, template),
        synthetic,
    )
    bind(
        "packages.tools.testing.coverage_gate.verify_synthetic_tools",
        "synthetic-tools",
        (tmp_path, out, synthetic_tools, source, 7),
        {"synthetic-source": measurement["synthetic-source"]},
    )
    bind(
        "packages.tools.testing.coverage_gate.verify_failure_tools",
        "failure-tools",
        (tmp_path, out, failure_tools, source, 7),
        {"failure-source": measurement["failure-source"]},
    )
    bind(
        "packages.tools.testing.encoder_unit.check_report",
        "encoder",
        (tmp_path, encoder, probe, source),
        encoder_metrics,
    )
    bind(
        "packages.tools.testing.coverage_gate.verify_encoder_tools",
        "encoder-tools",
        (tmp_path, out, encoder_tools, source),
        {"encoder-source": measurement["encoder-source"]},
    )
    bind(
        "packages.tools.testing.coverage_gate.verify_compatibility_tools",
        "compat",
        (tmp_path, out, compat, source, 7, compat["base"]),
        {"compat-source": measurement["compat-source"]},
    )
    bind(
        "packages.tools.testing.lambda_build_coverage.verify_checkout_receipt",
        "lambda",
        (tmp_path, lambda_record, source["sha"]),
    )
    bind(
        "packages.tools.testing.tools_cli_coverage.verify_receipt",
        "cli",
        (cli, tmp_path, source, 7),
        {"fixture": "cli-validated"},
    )
    bind(
        "packages.tools.testing.frontend_build_coverage.verify_receipt",
        "frontend",
        (frontend, tmp_path, source),
        {"fixture": "frontend-validated"},
    )
    bind(
        "packages.tools.testing.lambda_build_coverage.summary",
        "lambda-summary",
        (lambda_record,),
        ["Lambda fixture"],
    )
    bind(
        "packages.tools.testing.tools_cli_coverage.summary",
        "cli-summary",
        ({"fixture": "cli-validated"},),
        ["CLI fixture"],
    )
    bind(
        "packages.tools.testing.frontend_build_coverage.summary",
        "frontend-summary",
        ({"fixture": "frontend-validated"},),
        ["Frontend fixture"],
    )
    bind(
        "packages.tools.ci.browser_coverage.markdown",
        "browser-summary",
        ({"fixture": "browser"},),
        ["Browser fixture"],
    )
    bind(
        "packages.tools.ci.native_spreadsheet_coverage.markdown",
        "native-summary",
        ({"fixture": "native"},),
        ["Native fixture"],
    )
    bind(
        "packages.tools.ci.native_pyodide_unit.markdown", "wasm-summary", ({"fixture": "wasm"},), ["Wasm fixture"]
    )

    def coverage_fixture(*args, **options):
        if args:
            assert args == ("build/unit-coverage.json",) and not options
            calls.append("unit-coverage")
        else:
            assert options == {"require_registered": True}
            calls.append("strict-full-coverage")
        return ["header1", "header2", "coverage fixture"]

    monkeypatch.setattr(generator, "coverage_report", coverage_fixture)
    write("screenshots/fixture.png", {"synthetic": "image marker, tested only for existence here"})
    write("demo-review/index.html", {"fixture": "comparison"})
    start = len(calls)
    generator.generate(True, out)
    seen = calls[start:]
    assert seen.index("synthetic") < seen.index("synthetic-tools") < seen.index("encoder")
    assert (
        seen.index("encoder")
        < seen.index("operation-contract")
        < seen.index("encoder-tools")
        < seen.index("compat")
    )
    assert seen.index("lambda") < seen.index("lambda-summary")
    assert seen.index("strict-full-coverage") < seen.index("unit-coverage")
    assert (
        seen.index("history")
        < seen.index("obligations")
        < seen.index("spec_coverage")
        < seen.index("conflict_schedule")
        < seen.index("migration_report")
        < seen.index("finite_check")
        < seen.index("lean_proofs")
        < seen.index("sql_proofs")
        < seen.index("tutorial")
        < seen.index("development")
        < seen.index("static-analysis")
        < seen.index("decisions")
        < seen.index("browser-contract")
    )
    assert seen[-1] == "links"
    assert seen.index("guide-verify") > seen.index("wasm-summary")
    assert seen.index("input-observations") > seen.index("guide-verify")
    report = (out / "coverage.md").read_text()
    assert all(
        f"| {name} | {row['line'][0]}/100 | {row['branch'][0]}/100 |" in report
        for name, row in measurement.items()
    )
    assert "94.00％" in report and "90.00％" in report
    assert "Lambda fixture" in report and "Wasm fixture" in report
    index = (out / "README.md").read_text()
    assert "demo-review/index.html" in index and "demo-review/manifest.json" not in index
    assert "合成AWS経路の実測・未実行（本番G6とは別）" in index
    assert "screenshots/fixture.png" in (out / "quickstart.md").read_text()
    (out / "screenshots/fixture.png").unlink()
    with expected_error(ValueError, match="操作案内の画像"):
        generator.generate(True, out)
    (out / coverage_gate.SYNTHETIC_TOOL_REPORT.name).unlink()
    (out / "coverage.md").unlink()
    with expected_error(FileNotFoundError):
        generator.generate(True, out)
    assert not (out / "coverage.md").exists()
