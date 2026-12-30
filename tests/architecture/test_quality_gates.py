"""実行・証跡・配備の正常例と拒否例を同じ検査で対照する。"""

import json
import os
import subprocess
import sys
from copy import deepcopy
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from xml.etree import ElementTree as ET

import pytest
import yaml

from packages.backend.src.api import app
from packages.tools.ci import gates, provenance
from packages.tools.ci.design_check import compare
from packages.tools.ci.objectives import catalog
from packages.tools.ci.release import check, marker
from packages.tools.ci.rollout import TASKS
from packages.tools.testing.condition_results import summarize


@pytest.mark.parametrize("bad", ["missing", "skipped", "cancelled", "failure"])
def test_gate_results(bad, expected_error):
    """レビュー担当者の必須ゲートは失敗・中断・未実行・欠落のどれでも止まる。"""
    results = {gate: {"result": "success"} for gate in gates.GATES}
    gates.passed(gates.GATES, results)
    if bad == "missing":
        del results["G5"]
    else:
        results["G5"]["result"] = bad
    with expected_error(ValueError):
        gates.passed(gates.GATES, results)


@pytest.mark.parametrize("change", ["sha", "pr", "run", "repository", "event", "file"])
def test_evidence_identity(tmp_path, change, expected_error):
    """異なる版・PR・実行・リポジトリの証跡や改変した成果物は受け入れない。"""
    source = dict(sha="a" * 40, pr="12", run="456", repository="owner/repo", event="pull_request")
    path = tmp_path / "audit-scale.json"
    path.write_text("{}")
    provenance.manifest("scale", tmp_path, source)
    provenance.manifest("scale", tmp_path, source, check=True)
    if change == "file":
        path.write_text("[]")
    else:
        source[change] = "other"
    with expected_error(ValueError, match="不一致"):
        provenance.manifest("scale", tmp_path, source, check=True)


@pytest.mark.parametrize("change", ["手編集", "欠落", "余剰"])
def test_reproducible_outputs(tmp_path, change, expected_error):
    """掲載版の手編集・欠落・余剰を、空の出力先から再生成した版との差分で特定する。"""
    left, right = tmp_path / "published", tmp_path / "rebuilt"
    for root in (left, right):
        root.mkdir()
        (root / "design.md").write_text("仕様")
    compare(left, right)
    if change == "手編集":
        (left / "design.md").write_text(change)
    elif change == "欠落":
        (left / "design.md").unlink()
    else:
        (left / "orphan.md").touch()
    with expected_error(ValueError, match="生成物の差分"):
        compare(left, right)


def test_requirement_changes(expected_error):
    """運用担当者はIDの再利用、公開操作の未対応、理由のない受入変更を検出できる。"""
    records = catalog()
    operations = gates.public_operations(app.routes)
    gates.validate_registry(records, operations)
    with expected_error(ValueError, match="公開操作"):
        from fastapi import FastAPI

        extra = FastAPI(openapi_url=None, docs_url=None, redoc_url=None)
        extra.add_api_route("/api/alias", app.routes[0].endpoint, methods=["GET"])
        gates.validate_registry(records, gates.public_operations([*app.routes, *extra.routes]))
    new = deepcopy(records)
    new["PUB"]["conditions"]["PUB-001"] = "different"
    with expected_error(ValueError, match="再利用"):
        gates.validate_registry(new, operations, records)
    new["PUB"]["conditions"]["PUB-001"] = None
    with expected_error(ValueError, match="代替確認"):
        gates.validate_registry(new, operations, records)
    with expected_error(ValueError, match="理由"):
        gates.reason_changed(records, new, "")
    with expected_error(ValueError, match="理由"):
        gates.reason_changed(records, new, "受入変更理由：\n\n## 次の欄")
    gates.reason_changed(records, new, "受入変更理由：再申請の境界を追加")
    from packages.tools.ci.formal_scope import BINDINGS, verify
    from packages.tools.ci.requirements import acceptance

    paths = {
        node.split("::")[-1]: node
        for path in [*Path("tests").rglob("test_*.py"), *Path("packages").glob("*/tests/**/test_*.py")]
        for node in acceptance(path.read_text(), path.as_posix())
    }
    conditions = {paths[records[c.split("-")[0]]["conditions"][c]]: "新版" for c in BINDINGS}
    previous = {k: "旧版" for k in conditions}
    with expected_error(ValueError, match="モデル・実装観測"):
        verify(records, conditions, previous, set(), lambda path: path.read_text())


def test_source_placement(expected_error):
    """未登録のパッケージと規約外の配置をパス付きで拒否し、全追跡ファイルを検査する。"""
    from packages.tools.ci.suite_layout import SUITES, validate

    paths = subprocess.check_output(["git", "ls-files"], text=True).splitlines()
    owners = set(gates.LAYOUT)
    gates.placement(paths)
    validate(paths, owners, SUITES)
    from packages.tools.ci.reachability import production
    from packages.tools.ci.suite_layout import in_tests, input_files
    from packages.tools.testing.coverage_gate import coverage_inventory

    local = "packages/frontend/tests/test_reader_state.py"
    assert Path(local) in input_files("test_*.py") and Path("conftest.py") in input_files()
    assert in_tests(local) and in_tests("tests/test_storage.py")
    assert not in_tests("packages/frontend/src/tests/test_fake.py")
    assert not in_tests("packages/unregistered/tests/test_misplaced.py")
    assert not in_tests("packages/backend/tests")
    assert local not in coverage_inventory(False)
    assert not production({local: "pass"})
    with expected_error(ValueError, match="担当"):
        validate(paths, owners, SUITES | {local: ("責務外", ("backend",))})
    with expected_error(ValueError, match="配置"):
        gates.placement(["packages/frontend/tests/unknown.py"])
    with expected_error(ValueError, match="配置"):
        gates.placement(["packages/frontend/tests/marker.json"])
    with expected_error(ValueError, match="test_misplaced.py"):
        validate([*paths, "packages/backend/src/test_misplaced.py"], owners, SUITES)
    with expected_error(ValueError, match="unknown"):
        validate(paths, owners | {"unknown"}, SUITES)
    for path in ["packages/unknown/src/start.py", "packages/backend/other/api.py"]:
        with expected_error(ValueError, match=path):
            gates.placement([path])


def test_release_selection(tmp_path, expected_error):
    """試験配備の成功、異なる版の公開失敗、直前版への復旧をHTTP応答で確認する。"""
    previous, current = "a" * 40, "b" * 40
    path = tmp_path / "release.json"
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=tmp_path)) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            url = f"http://127.0.0.1:{server.server_port}"
            path.write_text(json.dumps(marker(previous)))
            check(url, previous)
            path.write_text(json.dumps(marker(current)))
            check(url, current)
            with expected_error(ValueError, match="配備SHA"):
                check(url, previous)
            path.write_text(json.dumps(marker(previous)))
            check(url, previous)
            assert json.loads(path.read_text()) == marker(previous)
        finally:
            server.shutdown()
            worker.join()


@pytest.mark.parametrize("path", ["README.md", "uv.lock", "packages/infra/app.py", "tests/test_api.py", "unknown"])
def test_gate_layout(path):
    """全変更種別・不明なパスでも同じ版の必須検査が選ばれ、集約条件は実設定と一致する。"""
    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text())["jobs"]
    assert set(gates.selection([path])["required"]) == set(jobs["test"]["needs"])
    for gate, needs in gates.GATES.items():
        assert jobs[gate]["needs"] == list(needs)
        assert jobs[gate]["if"] == "always()"
        step = jobs[gate]["steps"][-1]
        assert f"length == {len(needs)}" in step["run"] and '.result == "success"' in step["run"]


def test_archive_lineage(tmp_path, monkeypatch, expected_error):
    """証跡公開は照合済みのチェックアウト・統合イベント・一件のマージ済みPRだけを受け入れる。"""
    monkeypatch.chdir(tmp_path)
    subprocess.run(["git", "init", "-q", "-b", "main"], check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=test",
            "-c",
            "user.email=test@example.invalid",
            "commit",
            "--allow-empty",
            "-qm",
            "test",
        ],
        check=True,
    )
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    for key, value in (
        ("VERIFIED_COMMIT", sha),
        ("GITHUB_REPOSITORY", "owner/repo"),
        ("GITHUB_RUN_ID", "4"),
        ("GITHUB_EVENT_NAME", "push"),
    ):
        monkeypatch.setenv(key, value)
    monkeypatch.delenv("PR_NUMBER", raising=False)
    source = {"repository": "owner/repo", "pr": "", "sha": sha, "run": "4", "event": "push"}
    assert provenance.identity() == source
    with monkeypatch.context() as mismatch:
        mismatch.setenv("VERIFIED_COMMIT", "0" * 40)
        with expected_error(ValueError, match="検査対象SHAが不一致"):
            provenance.identity()
    with monkeypatch.context() as preview:
        preview.setenv("PR_NUMBER", "5")
        preview.setenv("GITHUB_EVENT_NAME", "pull_request")
        assert provenance.identity() == {**source, "event": "pull_request", "pr": "5"}

    pr = dict(
        merged_at="now",
        merge_commit_sha=sha,
        number=5,
        head={"sha": "b" * 40},
        base={"ref": "main", "repo": {"full_name": source["repository"]}},
    )
    foreign = {**pr, "base": {"ref": "main", "repo": {"full_name": "other/repo"}}}
    side_branch = {**pr, "base": {**pr["base"], "ref": "staging"}}
    result = provenance.lineage([foreign, side_branch, pr], source)
    assert result == {**source, "head": pr["head"]["sha"], "merged_pr": 5}
    pulls_json = tmp_path / "pulls.json"
    pulls_json.write_text(json.dumps([foreign, side_branch, pr]))
    command = [sys.executable, "-m", "packages.tools.ci.provenance"]
    env = {**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[2])}
    published = subprocess.run(
        [*command, "lineage", str(pulls_json), "."], env=env, check=True, capture_output=True
    )
    assert json.loads(published.stdout) == result
    stage = subprocess.run(
        [*command, "stage-reports", "verification", "."], env=env, capture_output=True, text=True
    )
    assert stage.returncode == 2 and "stage-reports は distribution 専用" in stage.stderr
    with expected_error(ValueError, match="別の展開先"):
        provenance.stage_report_inputs(tmp_path, tmp_path, source)
    with expected_error(ValueError, match="unknown-group"):
        provenance.files(tmp_path, "unknown-group")
    for pulls in ([], [pr, pr], [{**pr, "merge_commit_sha": "wrong"}], [{**pr, "merged_at": None}]):
        with expected_error(ValueError, match="統合版とマージ済みPR"):
            provenance.lineage(pulls, source)
    for different in ({**source, "event": "pull_request"}, {**source, "pr": "5"}):
        with expected_error(ValueError, match="統合版とマージ済みPR"):
            provenance.lineage([pr], different)
    with expected_error(ValueError, match="PR先端SHAが不正"):
        provenance.lineage([{**pr, "head": {"sha": "short"}}], source)


def test_condition_results(tmp_path, monkeypatch):
    """運用担当者は条件ごとに未実行・部分実行・検査式未実行・不合格・対象外・成功を区別できる。"""
    monkeypatch.chdir(tmp_path)
    Path("tests").mkdir()
    Path("tests/test_a.py").write_text("def test_x(case):\n    assert case in {1, 2}\n")
    record = {"QA": {"conditions": {"QA-001": "test_x", "QA-002": None}}}
    plan = ["tests/test_a.py::test_x[1]", "tests/test_a.py::test_x[2]"]
    root = ET.Element("testsuite")
    path = tmp_path / "tests.xml"

    def status():
        ET.ElementTree(root).write(path)
        rows = summarize(record, plan, path)
        assert rows["QA-002"]["status"] == "対象外"
        return rows["QA-001"]["status"]

    assert status() == "未実行"
    for index, node in enumerate(plan):
        case = ET.SubElement(root, "testcase")
        props = ET.SubElement(case, "properties")
        ET.SubElement(props, "property", name="nodeid", value=node)
        assert status() == ("検査式未実行" if index else "部分実行")
    ET.SubElement(props, "property", name="assertion_line", value="2")
    assert status() == "合格"
    ET.SubElement(case, "failure")
    assert status() == "不合格"


@pytest.mark.parametrize("numbers, missing", [([1, 2], []), ([1, 1], [10])])
def test_assertion_execution(tmp_path, monkeypatch, numbers, missing):
    """実pytestで未到達の直接検査を拒み、補助関数の同じ行や期待例外を混同しない。"""
    import os
    import sys

    project = Path.cwd()
    (tmp_path / "conftest.py").write_bytes((project / "conftest.py").read_bytes())
    (tmp_path / "pytest.ini").write_text("[pytest]\nenable_assertion_pass_hook = true\n")
    (tmp_path / "side.py").write_text("\n" * 8 + "def verify(number):\n    assert number > 0\n")
    (tmp_path / "test_fixture.py").write_text(
        "import pytest\n"
        "pytest.register_assert_rewrite('side')\n"
        "from side import verify\n"
        f"@pytest.mark.parametrize('number', {numbers!r})\n"
        "def test_branch(number):\n"
        "    verify(number)\n"
        "    if number == 1:\n"
        "        assert number < 2\n"
        "    elif number == 2:\n"
        "        assert number > 1\n"
        f"@pytest.mark.parametrize('number', {numbers!r})\n"
        "def test_expected(expected_error, number):\n"
        "    for _ in range(2):\n"
        "        with expected_error(ValueError, match='synthetic'):\n"
        "            int('synthetic')\n"
        "    if number == 2:\n"
        "        with expected_error(TypeError):\n"
        "            int(None)\n"
    )
    report = tmp_path / "tests.xml"
    subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--junitxml", str(report), "test_fixture.py"],
        check=True,
        cwd=tmp_path,
        env={**os.environ, "PYTHONPATH": str(project)},
        capture_output=True,
        timeout=30,
    )
    cases = list(ET.parse(report).iter("testcase"))
    assert len(cases) == 4 and all(case.find("failure") is None for case in cases)
    helper = './properties/property[@name="observation"]'
    assert all(
        any(prop.get("value", "").startswith("L10 number > 0") for prop in c.findall(helper)) for c in cases[:2]
    )
    assert any("期待した例外" in prop.get("value", "") for prop in cases[2].findall(helper))
    plan = [case.find('./properties/property[@name="nodeid"]').get("value") for case in cases]
    monkeypatch.chdir(tmp_path)
    spec = {"QA": {"conditions": {"branch": "test_branch", "expected": "test_expected"}}}
    rows = summarize(spec, plan, report)
    assert rows["branch"]["status"] == ("検査式未実行" if missing else "合格")
    assert rows["branch"]["assertions"] == [
        {"test": "test_fixture.py::test_branch", "expected": [8, 10], "missing": missing}
    ]
    assert rows["expected"]["status"] == ("検査式未実行" if missing else "合格")
    assert not rows["expected"]["assertions"][0]["expected"]
    assert rows["expected"]["expected_errors"] == [
        {"test": "test_fixture.py::test_expected", "expected": [14, 17], "missing": [17] if missing else []}
    ]
    assert [
        prop.get("value") for prop in cases[2].findall('./properties/property[@name="expected_error_line"]')
    ] == ["14", "14"]


def test_policy_provenance(tmp_path, monkeypatch):
    """引き継ぎ表の17タスクは実在する正本を指し、定期検査と配備確認を追跡でき、同じmainの全検査成功を待ち、古い版は配備しない。"""
    assert len(TASKS) == 17 and all(Path(path).exists() for _, _, path, _ in TASKS)
    deploy = yaml.safe_load(Path(".github/workflows/deploy.yml").read_text())["jobs"]
    assert set(deploy["release"]["needs"]) == {"verify-merge", "verify-main", "deploy"}
    assert "schedule:" in Path(".github/workflows/check.yml").read_text()
    check_deploy_waits_only_for_exact_verify(tmp_path, monkeypatch)


@pytest.mark.parametrize(
    "scenario",
    [
        "正常",
        "条件欠落",
        "未実行",
        "部分実行",
        "検査式未実行",
        "別SHA",
        "行不足",
        "分岐不足",
        "単体分岐欠測",
        "全体分岐欠測",
        "全体ファイル欠落",
        "単体ファイル欠落",
        "全体で対象外補填",
        "単体で対象外補填",
        "ファイル重複",
        "全体の詳細欠落",
        "全体の行詳細不一致",
        "単体の分岐詳細重複",
        "単体個別分岐不足",
        "画面単体分岐不足",
        "検査器単体行不足",
        "画面全体分岐不足",
        "検査器全体行不足",
        "画面全体欠測",
        "検査器全体欠測",
        "画面単体欠測",
        "検査器単体欠測",
        "新規単体欠測",
        "本番編集許可欠測",
        "機能証跡欠測",
        "分割撮影単体欠測",
        "下書き再送証跡単体欠測",
        "下書き再送証跡全体欠測",
        "新規個別分岐不足",
        "空計画",
        "重複計画",
        "別実測元",
        "対応条件なし",
    ],
)
def test_acceptance_verdict(tmp_path, monkeypatch, scenario, expected_error, coverage_samples, capsys):
    """最終判定は部分実行・別版・未達と、測定対象の欠落や実行明細と集計値の不一致を拒否する。"""
    from packages.tools.ci import acceptance_verdict

    verdict = acceptance_verdict.verdict
    command = Path(acceptance_verdict.__file__).resolve()

    source = {"sha": "a" * 40}
    records = {"QA": {"conditions": {"QA-001": "test_example", "QA-002": None}}}
    limits = {"line": 90, "branch": 85}
    evidence = tmp_path / "evidence"
    evidence.mkdir()
    root = Path("pyproject.toml").read_bytes()
    checkout = tmp_path / "checkout"
    checkout.mkdir()
    monkeypatch.chdir(checkout)
    Path("pyproject.toml").write_bytes(root)
    Path("a.py").write_text("def test_example(number):\n    assert number >= 0\n")
    plan = [f"a.py::test_example[{i}]" for i in range(2)]
    (evidence / "test-plan.json").write_text(json.dumps(plan))
    suite = ET.Element("testsuite")
    for node in plan:
        case = ET.SubElement(suite, "testcase")
        props = ET.SubElement(case, "properties")
        ET.SubElement(props, "property", name="nodeid", value=node)
        if scenario != "検査式未実行":
            ET.SubElement(props, "property", name="assertion_line", value="2")
        if scenario == "未実行" or scenario == "部分実行" and node == plan[1]:
            ET.SubElement(case, "skipped")
    xml = evidence / "tests.xml"
    ET.ElementTree(suite).write(xml)
    conditions = summarize(records, plan, xml)
    if scenario == "条件欠落":
        del conditions["QA-001"]
    result_source = {"sha": "a" * 39 + "b"} if scenario == "別実測元" else source
    (evidence / "condition-results.json").write_text(
        json.dumps({"source": result_source, "conditions": conditions})
    )
    if scenario == "空計画":
        (evidence / "test-plan.json").write_text("[]")
    if scenario == "重複計画":
        (evidence / "test-plan.json").write_text(json.dumps([*plan, plan[0]]))
    if scenario == "対応条件なし":
        (evidence / "test-plan.json").write_text(json.dumps([*plan, "a.py::test_unregistered"]))
    counts = dict(
        num_statements=100,
        num_branches=100,
        covered_lines=89 if scenario == "行不足" else 90,
        covered_branches=84 if scenario == "分岐不足" else 85,
    )
    infra = "packages/infra/app.py"
    shared = "packages/infra/other.py"
    runtime = "packages/backend/src/unregistered_runtime_fixture.py"
    backend = "packages/backend/src/operations.py"
    agent = "packages/agent/src/embeddings.py"
    reviews = "packages/backend/src/reviews.py"
    frontend = "packages/frontend/src/web_app/actions/markdown_import.py"
    tools = "packages/tools/testing/coverage_gate.py"
    unit = [
        infra,
        shared,
        backend,
        "packages/backend/src/office.py",
        "packages/backend/src/office_letters.py",
        "packages/backend/src/office_versions.py",
        "packages/model/src/office_analysis.py",
        "packages/model/src/office_arrays.py",
        "packages/model/src/office_bibliography.py",
        "packages/model/src/office_book.py",
        "packages/model/src/office_catalog.py",
        "packages/model/src/office_changes.py",
        "packages/model/src/office_chart.py",
        "packages/model/src/office_chartx.py",
        "packages/model/src/office_clipboard.py",
        "packages/model/src/office_comparison.py",
        "packages/model/src/office_compatibility.py",
        "packages/model/src/office_create.py",
        "packages/model/src/office_document.py",
        "packages/model/src/office_drawing.py",
        "packages/model/src/office_elements.py",
        "packages/model/src/office_embedded.py",
        "packages/model/src/office_equation.py",
        "packages/model/src/office_external.py",
        "packages/model/src/office_field_update.py",
        "packages/model/src/office_fields.py",
        "packages/model/src/office_filter.py",
        "packages/model/src/office_footnotes.py",
        "packages/model/src/office_form.py",
        "packages/model/src/office_formula.py",
        "packages/model/src/office_functions.py",
        "packages/model/src/office_index.py",
        "packages/model/src/office_japanese.py",
        "packages/model/src/office_local.py",
        "packages/model/src/office_lookup.py",
        "packages/model/src/office_markdown.py",
        "packages/model/src/office_math_picture.py",
        "packages/model/src/office_media.py",
        "packages/model/src/office_merge.py",
        "packages/model/src/office_notes.py",
        "packages/model/src/office_opc.py",
        "packages/model/src/office_outline.py",
        "packages/model/src/office_package.py",
        "packages/model/src/office_paper.py",
        "packages/model/src/office_paste.py",
        "packages/model/src/office_pdf.py",
        "packages/model/src/office_pdf_page.py",
        "packages/model/src/office_pivot.py",
        "packages/model/src/office_pivot_fields.py",
        "packages/model/src/office_print.py",
        "packages/model/src/office_proof.py",
        "packages/model/src/office_protection.py",
        "packages/model/src/office_raster.py",
        "packages/model/src/office_recipients.py",
        "packages/model/src/office_references.py",
        "packages/model/src/office_review.py",
        "packages/model/src/office_rules.py",
        "packages/model/src/office_search.py",
        "packages/model/src/office_sections.py",
        "packages/model/src/office_sensitivity.py",
        "packages/model/src/office_shapes.py",
        "packages/model/src/office_sheet.py",
        "packages/model/src/office_slicer.py",
        "packages/model/src/office_sources.py",
        "packages/model/src/office_styles.py",
        "packages/model/src/office_table_paper.py",
        "packages/model/src/office_table_style.py",
        "packages/model/src/office_table_text.py",
        "packages/model/src/office_tables.py",
        "packages/model/src/office_template.py",
        "packages/model/src/office_tracking.py",
        "packages/model/src/office_typography.py",
        "packages/model/src/office_word.py",
        "packages/model/src/office_word_catalog.py",
        "packages/model/src/office_word_chart.py",
        "packages/model/src/office_word_paste.py",
        "packages/model/src/office_word_table.py",
        "packages/model/src/office_workspace.py",
        "packages/tools/ci/office_report.py",
        "packages/backend/src/catalog.py",
        "packages/backend/src/native_review.py",
        "packages/backend/src/publication_review_data.py",
        "packages/backend/src/native_evidence.py",
        "packages/backend/src/native_activation.py",
        "packages/backend/src/schemas.py",
        "packages/backend/src/outbox.py",
        "packages/backend/src/worker.py",
        "packages/backend/src/verification_cleanup.py",
        "packages/backend/src/messages.py",
        "packages/backend/src/activity.py",
        "packages/backend/src/directory.py",
        "packages/backend/src/insights.py",
        "packages/backend/src/organization_changes.py",
        "packages/backend/src/spreadsheet.py",
        "packages/backend/src/governance.py",
        "packages/backend/src/api.py",
        "packages/backend/src/authentication.py",
        "packages/backend/src/core/citations.py",
        "packages/backend/src/apis/profiles.py",
        "packages/backend/src/apis/approvals.py",
        "packages/backend/src/apis/organizations.py",
        "packages/backend/src/apis/documents.py",
        "packages/backend/src/apis/inquiries.py",
        "packages/backend/src/apis/knowledge.py",
        "packages/backend/src/apis/reports.py",
        "packages/backend/src/apis/publication.py",
        "packages/backend/src/apis/announcements.py",
        "packages/backend/src/apis/regulations.py",
        "packages/backend/src/wiki.py",
        "packages/tools/ci/native_spreadsheet_floor.py",
        "packages/tools/ci/approval_graph_rollout.py",
        "packages/tools/ci/native_perf_receipt.py",
        "packages/tools/ci/native_travel_receipt.py",
        "packages/tools/ci/production_receipt.py",
        "packages/tools/ci/feature_receipt.py",
        "packages/backend/src/responses/common.py",
        "packages/backend/src/responses/knowledge.py",
        "packages/backend/src/responses/documents.py",
        "packages/backend/src/responses/governance.py",
        agent,
        "packages/agent/src/candidates.py",
        reviews,
        "packages/backend/src/event_log.py",
        "packages/model/src/decision.py",
        "packages/model/src/spreadsheet_formula.py",
        "packages/model/src/spreadsheet_functions.py",
        "packages/model/src/spreadsheet_data_table.py",
        "packages/model/src/spreadsheet_pivot.py",
        "packages/model/src/spreadsheet_chart.py",
        "packages/database/src/objects.py",
        "packages/database/src/store.py",
        frontend,
        tools,
        "packages/agent/src/retrieval.py",
        "packages/agent/src/semantic.py",
        "packages/backend/src/browser_session.py",
        "packages/frontend/src/web_app/actions/attachment_download.py",
        "packages/frontend/src/web_app/runtime/dashboard_inputs.py",
        "packages/frontend/src/web_app/editor.py",
        "packages/frontend/src/web_app/native_grid.py",
        "packages/frontend/src/web_app/native_tables.py",
        "packages/frontend/src/web_app/routing/navigation.py",
        "packages/frontend/src/web_app/runtime/organization_inputs.py",
        "packages/frontend/src/web_app/runtime/reader_state.py",
        "packages/frontend/src/web_app/runtime/articles.py",
        "packages/frontend/src/web_app/components/controls.py",
        "packages/tools/testing/frontend_coverage_report.py",
        "packages/tools/ci/registry.py",
        "packages/tools/ci/source_policy.py",
        "packages/tools/ci/suite_layout.py",
        "packages/tools/testing/permission_inventory.py",
        "packages/tools/testing/regression.py",
        "packages/tools/testing/screen_source.py",
        "packages/backend/src/approval_graph.py",
        "packages/backend/src/cover_image.py",
        "packages/backend/src/errors.py",
        "packages/backend/src/responses/permissions.py",
        "packages/backend/src/responses/security.py",
        "packages/tools/ci/monthly.py",
        "packages/tools/ci/native_print_evidence.py",
        "packages/tools/ci/release.py",
        "packages/tools/ci/cognito/index.py",
        "packages/tools/ci/assurance.py",
        "packages/tools/ci/guide_images.py",
        "packages/tools/testing/recovery_evidence.py",
        "packages/tools/testing/authorization_cases.py",
        "packages/tools/testing/compare_lean.py",
        "packages/tools/testing/decision_orders.py",
        "packages/tools/testing/interruptions.py",
        "packages/tools/testing/publication_replay.py",
        "packages/tools/ci/alias_history.py",
        "packages/tools/ci/auth_smoke.py",
        "packages/tools/ci/guide_range_probe.py",
        "packages/tools/ci/guide_stage_ranges.py",
        "packages/tools/ci/browser_download.py",
        "packages/tools/testing/screen_routes.py",
        "packages/tools/testing/reader_actions99.py",
        "packages/tools/testing/admin_actions99.py",
        "packages/tools/testing/reader_journey99.py",
        "packages/tools/testing/access_actions99.py",
        "packages/tools/testing/writer_journey99.py",
        "packages/tools/testing/settings_actions99.py",
        "packages/tools/testing/review_actions99.py",
        "packages/tools/testing/inquiry_actions99.py",
        "packages/tools/testing/dashboard_actions99.py",
        "packages/tools/testing/draft_retry99.py",
        "packages/tools/testing/operations_policy96.py",
        "packages/tools/testing/lifecycle_policy96.py",
        "packages/tools/testing/remaining_policy96.py",
        "packages/tools/testing/archive_policy96.py",
        "packages/tools/testing/graph_policy96.py",
        "packages/tools/testing/native_policy96.py",
        "packages/tools/testing/cedar_observations.py",
        "packages/tools/testing/storage_trace.py",
        "packages/tools/testing/storage_evidence.py",
        "packages/tools/testing/storage_routes.py",
        "packages/tools/testing/paging_evidence.py",
        "packages/tools/testing/browser_contract.py",
        "packages/tools/testing/browser_actions.py",
        "packages/tools/testing/release_drill.py",
        "packages/tools/ci/native_distribution.py",
        "packages/tools/ci/native_guide_index.py",
        "packages/tools/ci/native_pyodide_unit.py",
        "packages/tools/ci/lifecycle.py",
        "packages/tools/ci/rollout.py",
        "packages/tools/testing/type_detection.py",
        "packages/tools/ci/quint_checks.py",
        "packages/tools/ci/dependencies.py",
        "packages/tools/build_encoder.py",
        "packages/tools/testing/tools_cli_coverage.py",
        "packages/tools/testing/frontend_build_coverage.py",
        "packages/tools/testing/lambda_build_coverage.py",
        "packages/tools/ci/capacity.py",
        "packages/tools/testing/audit_scale.py",
        "packages/tools/testing/wiki_scale.py",
        "packages/tools/log_inventory.py",
        "packages/tools/ci/browser_coverage.py",
        "packages/tools/ci/native_spreadsheet_coverage.py",
        "packages/tools/ci/native_spreadsheet_browser.py",
        "packages/tools/testing/evidence.py",
        "packages/tools/testing/mutation.py",
        "packages/tools/ci/reachability.py",
        "packages/tools/testing/frontend_pyodide_unit.py",
        "packages/tools/testing/frontend_coverage_boot.py",
        "packages/tools/ci/history.py",
        "packages/tools/ci/history_impact.py",
        "packages/tools/ci/guide_traceability.py",
        "packages/tools/ci/incident.py",
        "packages/tools/ci/objectives.py",
        "packages/tools/ci/screen_privacy.py",
        "packages/tools/ci/acceptance_verdict.py",
        "packages/tools/testing/condition_results.py",
        "packages/tools/testing/parameter_contract.py",
        "packages/tools/testing/storage_inventory.py",
        "packages/tools/testing/crypto_inventory.py",
        "packages/tools/ci/artifact_source.py",
        "packages/tools/ci/design_check.py",
        "packages/tools/ci/evidence_inputs.py",
        "packages/tools/ci/formal_scope.py",
        "packages/tools/ci/requirements.py",
        "packages/tools/ci/sanitize_evidence.py",
        "packages/tools/testing/provenance_coverage.py",
        "packages/tools/ci/gates.py",
        "packages/tools/ci/browser_runs.py",
        "packages/tools/ci/input_observations.py",
        "packages/tools/testing/manual_actions.py",
        "packages/tools/ci/account_capacity.py",
        "packages/tools/ci/capacity_estimates.py",
        "packages/tools/ci/entrypoints.py",
        "packages/tools/ci/developer_guide.py",
        "packages/tools/testing/local_portal.py",
        "packages/tools/ci/difference.py",
        "packages/tools/ci/architecture_matrix.py",
        "packages/tools/ci/review_check.py",
        "packages/tools/ci/guide_pages.py",
        "packages/tools/ci/manual_catalog.py",
        "packages/tools/ci/ui_controls.py",
        "packages/tools/ci/static_checks.py",
        "packages/tools/ci/static_receipt.py",
        "packages/tools/ci/python_policy.py",
        "packages/tools/ci/development.py",
        "packages/tools/ci/video.py",
        "packages/tools/ci/video_codec.py",
        "packages/tools/ci/video_manifest.py",
        "packages/tools/ci/sql_proofs.py",
        "packages/tools/testing/sql_meaning.py",
        "packages/tools/testing/sql_replay.py",
        "packages/tools/ci/lean_proofs.py",
        "packages/tools/ci/finite_check.py",
        "packages/tools/ci/finite_traces.py",
        "packages/tools/ci/migration_report.py",
        "packages/tools/ci/conflict_schedule.py",
        "packages/tools/ci/spec_coverage.py",
        "packages/tools/testing/sql_mutations.py",
        "packages/tools/testing/migration_lab.py",
        "packages/tools/testing/record_fields.py",
        "packages/tools/testing/operation_contract.py",
        "packages/tools/ci/operation_report.py",
        "packages/tools/ci/decision_space.py",
        "packages/tools/ci/decision_examples.py",
        "packages/tools/ci/decision_report.py",
        "packages/tools/ci/obligation_scope.py",
        "packages/tools/ci/obligations.py",
        "packages/tools/testing/obligation_runtime.py",
        "packages/tools/ci/portal_shards.py",
        "packages/tools/ci/core_capture.py",
        "packages/tools/design_docs.py",
        "packages/tools/testing/http_trace.py",
        "packages/tools/testing/recovery.py",
        "packages/tools/verify.py",
        "packages/tools/ci/browser_trace.py",
        "packages/tools/ci/recover_evidence.py",
        "packages/tools/ci/archive_storage.py",
        "packages/tools/testing/http_contracts.py",
        "packages/tools/testing/body_contract.py",
        "packages/tools/testing/request_contract.py",
    ]
    full = [*unit, runtime]
    for name in full:
        file = Path(name)
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text("value = 1")
    for filename, scope in (("coverage.json", full), ("unit-coverage.json", unit)):
        package_files = {name: {"summary": counts.copy()} for name in scope}
        for branchless in (
            "packages/agent/src/candidates.py",
            "packages/backend/src/responses/common.py",
            "packages/backend/src/responses/knowledge.py",
            "packages/backend/src/responses/documents.py",
            "packages/backend/src/apis/announcements.py",
            "packages/backend/src/apis/organizations.py",
            "packages/backend/src/apis/publication.py",
            "packages/backend/src/apis/regulations.py",
            "packages/backend/src/apis/reports.py",
        ):
            package_files[branchless]["summary"] = dict(
                num_statements=1, covered_lines=1, num_branches=0, covered_branches=0
            )

        if scenario == "単体分岐欠測" and scope == unit:
            package_files[agent]["summary"].update(covered_branches=0, num_branches=0)
        if scenario == "全体ファイル欠落" and scope == full:
            del package_files[runtime]
        if scope == full:
            if scenario == "画面全体分岐不足":
                package_files[frontend]["summary"]["covered_branches"] = 84
            if scenario == "検査器全体行不足":
                package_files[tools]["summary"]["covered_lines"] = 89
            if scenario == "画面全体欠測":
                del package_files[frontend]
            if scenario == "検査器全体欠測":
                del package_files[tools]
        if scenario == "下書き再送証跡全体欠測" and scope == full:
            del package_files["packages/tools/testing/draft_retry99.py"]
        if scenario == "単体ファイル欠落" and scope == unit:
            del package_files[shared]
        if scenario == "全体で対象外補填" and scope == full:
            package_files[runtime]["summary"]["covered_branches"] = 80
            package_files["packages/backend/src/not_in_checkout.py"] = {
                "summary": counts | {"covered_branches": 100}
            }
        if scenario == "単体個別分岐不足" and scope == unit:
            package_files[backend]["summary"]["covered_branches"] = 100
            package_files[reviews]["summary"]["covered_branches"] = 84
        if scope == unit:
            if scenario == "画面単体分岐不足":
                package_files[frontend]["summary"]["covered_branches"] = 84
            if scenario == "検査器単体行不足":
                package_files[tools]["summary"]["covered_lines"] = 89
            if scenario == "画面単体欠測":
                del package_files[frontend]
            if scenario == "検査器単体欠測":
                del package_files[tools]
            if scenario == "本番編集許可欠測":
                del package_files["packages/backend/src/native_activation.py"]
            if scenario == "分割撮影単体欠測":
                del package_files["packages/tools/ci/portal_shards.py"]
            if scenario == "機能証跡欠測":
                del package_files["packages/tools/ci/feature_receipt.py"]
            if scenario == "下書き再送証跡単体欠測":
                del package_files["packages/tools/testing/draft_retry99.py"]
            if scenario == "新規単体欠測":
                del package_files["packages/frontend/src/web_app/runtime/reader_state.py"]
            if scenario == "新規個別分岐不足":
                package_files["packages/frontend/src/web_app/native_grid.py"]["summary"]["covered_branches"] = 84
                package_files["packages/frontend/src/web_app/routing/navigation.py"]["summary"][
                    "covered_branches"
                ] = 100
        if scenario == "単体で対象外補填" and scope == unit:
            package_files[backend]["summary"]["covered_branches"] = 80
            package_files[runtime] = {"summary": counts | {"covered_branches": 100}}
        if scenario == "ファイル重複" and scope == full:
            package_files[backend.replace("/", chr(92))] = package_files[backend]
        branch_coverage = scenario != "全体分岐欠測" or scope != full
        rows = {name: coverage_samples(row["summary"]) for name, row in package_files.items()}
        if scope == full and scenario == "全体の詳細欠落":
            del rows[backend]["missing_lines"]
        if scope == full and scenario == "全体の行詳細不一致":
            rows[backend]["summary"]["covered_lines"] = 96
        if scope == unit and scenario == "単体の分岐詳細重複":
            rows[backend]["executed_branches"].append(rows[backend]["executed_branches"][0])
        report = {"meta": {"branch_coverage": branch_coverage}, "files": rows}
        (tmp_path / filename).write_text(json.dumps(report))
    (evidence / "mutations.json").write_text("[]")
    provenance.manifest("acceptance", tmp_path, source)
    if scenario == "別SHA":
        source["sha"] = "b" * 40
    if scenario == "正常":
        result = verdict(tmp_path, source, records, limits)
        assert result["実行件数"] == 2 and result["受入条件"] == {"合格": 1, "対象外": 1}
        overall = result["網羅率の通過数と総数"]["coverage.json"]
        assert set(overall) == {"backend", "database", "agent", "model", "infra", "frontend", "tools"}
        assert overall["frontend"] == {"line": (990, 1100), "branch": (935, 1100)}
        assert overall["tools"] == {"line": (13770, 15300), "branch": (13005, 15300)}
        assert result["網羅率の通過数と総数"]["unit-coverage.json"]["frontend"] == {
            "line": (990, 1100),
            "branch": (935, 1100),
        }
        assert result["網羅率の通過数と総数"]["unit-coverage.json"]["tools"] == {
            "line": (13770, 15300),
            "branch": (13005, 15300),
        }
        import runpy
        import sys

        from packages.tools.ci import registry

        monkeypatch.setattr(provenance, "identity", lambda: source)
        monkeypatch.setattr(registry, "catalog", lambda: records)
        monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "2")
        monkeypatch.setattr(sys, "argv", [str(command), str(tmp_path)])
        runpy.run_path(str(command), run_name="__main__")
        cli = json.loads(capsys.readouterr().out)
        assert cli["実行元"] == source and cli["実行件数"] == 2 and cli["試行"] == 2
        assert cli["配備後確認"] == "未実行（統合SHAのDeploy to AWSで判定）"
    else:
        errors = {
            "検査式未実行": "受入条件の未達: .*検査式未実行",
            "全体ファイル欠落": r"^coverage.json: 網羅率ファイル欠落: .*unregistered_runtime_fixture.py",
            "単体ファイル欠落": r"^unit-coverage.json: 網羅率ファイル欠落: .*infra/other.py",
            "全体で対象外補填": r"^coverage.json: 網羅率の対象外ファイル: .*not_in_checkout.py",
            "単体で対象外補填": r"^unit-coverage.json: 網羅率の対象外ファイル: .*unregistered_runtime_fixture.py",
            "ファイル重複": r"^coverage.json: 網羅率のファイル名が重複",
            "全体の詳細欠落": r"^coverage.json: .*missing_lines",
            "全体の行詳細不一致": r"^coverage.json: .*covered_lines",
            "単体の分岐詳細重複": r"^unit-coverage.json: .*executed_branches",
            "単体個別分岐不足": r"^unit-coverage.json: .*src/reviews\.py branch: 84/100",
            "画面単体分岐不足": r"^unit-coverage.json: frontend branch: 934/1100",
            "検査器単体行不足": r"^unit-coverage.json: tools line: 13769/15300",
            "画面全体分岐不足": r"^coverage.json: frontend branch: 934/1100",
            "検査器全体行不足": r"^coverage.json: tools line: 13769/15300",
            "画面全体欠測": r"^coverage.json: 網羅率ファイル欠落: .*markdown_import.py",
            "検査器全体欠測": r"^coverage.json: 網羅率ファイル欠落: .*coverage_gate.py",
            "画面単体欠測": r"^unit-coverage.json: 網羅率ファイル欠落: .*markdown_import.py",
            "検査器単体欠測": r"^unit-coverage.json: 網羅率ファイル欠落: .*coverage_gate.py",
            "本番編集許可欠測": r"^unit-coverage.json: 網羅率ファイル欠落: .*native_activation.py",
            "分割撮影単体欠測": r"^unit-coverage.json: 網羅率ファイル欠落: .*portal_shards.py",
            "機能証跡欠測": r"^unit-coverage.json: 網羅率ファイル欠落: .*feature_receipt.py",
            "下書き再送証跡単体欠測": r"^unit-coverage.json: 網羅率ファイル欠落: .*draft_retry99.py",
            "下書き再送証跡全体欠測": r"^coverage.json: 網羅率ファイル欠落: .*draft_retry99.py",
            "新規単体欠測": r"^unit-coverage.json: 網羅率ファイル欠落: .*reader_state.py",
            "新規個別分岐不足": r"^unit-coverage.json: .*native_grid\.py branch: 84/100",
            "空計画": "全件の実行計画",
            "重複計画": "全件の実行計画",
            "別実測元": "実行元または条件別",
            "対応条件なし": "条件に対応しない",
        }
        with expected_error(ValueError, match=errors.get(scenario)):
            verdict(tmp_path, source, records, limits)


def test_archive_recovery(tmp_path, expected_error, monkeypatch):
    """一時Git履歴への保存・無変更の再実行・欠落だけの復旧を区別し、別版や破損証跡を拒否する。"""
    from packages.tools.ci.recover_evidence import recover

    archive, artifact = tmp_path / "archive", tmp_path / "artifact"
    subprocess.run(["git", "init", "-q", str(archive)], check=True)
    artifact.mkdir()
    source = dict(sha="c" * 40, run="5", event="push", repository="org/repo", pr="")
    pull = dict(
        merged_at="now",
        merge_commit_sha=source["sha"],
        number=2,
        head={"sha": "a" * 40},
        base={"ref": "main", "repo": {"full_name": source["repository"]}},
    )
    (artifact / "condition-results.json").write_text(
        json.dumps({"source": source, "conditions": {"QA-001": {"status": "合格"}}})
    )
    for name in ("README.md", "evidence.md"):
        (artifact / name).write_text("検証結果")
    provenance.manifest("verification", artifact, source)
    assert len(recover(artifact, archive, source, [pull])) == 4
    subprocess.run(["git", "-C", str(archive), "add", "."], check=True)
    subprocess.run(
        [
            "git",
            "-C",
            str(archive),
            "-c",
            "user.name=test",
            "-c",
            "user.email=test@example.invalid",
            "commit",
            "-qm",
            "試験",
        ],
        check=True,
    )
    assert recover(artifact, archive, source, [pull]) == []
    report = archive / "commits" / source["sha"] / "evidence.md"
    report.unlink()
    assert recover(artifact, archive, source, [pull]) == ["evidence.md"]
    assert subprocess.check_output(["git", "-C", str(archive), "status", "--porcelain"]) == b""
    report.write_text("異なる記録")
    with expected_error(ValueError, match="既存証跡"):
        recover(artifact, archive, source, [pull])
    with expected_error(ValueError, match="不一致"):
        recover(artifact, archive, {**source, "run": "6"}, [pull])
    with expected_error(ValueError, match="統合版"):
        recover(artifact, archive, {**source, "sha": "e" * 40}, [pull])

    # 実Gitの上限だけを小さく注入。元artifact・manifest・画像のbytesを変えず、
    # 圧縮可能/非圧縮片・分割記録・旧raw・欠落復旧・読取専用の実shell経路も通す。
    import gzip
    import random
    import shutil

    from packages.tools.ci import archive_storage as storage
    from packages.tools.ci import recover_evidence

    limit = 256
    artifact = tmp_path / "large-artifact"
    artifact.mkdir()
    originals = {
        "README.md": b"README",
        "evidence.md": b"Evidence",
        "items/QA-001.md": b"actual item",
        "native-spreadsheet-coverage.json": b'{"rows":[' + b"1," * 400 + b"2]}",
        "pr-impact.json": json.dumps(
            {
                "source": source["sha"],
                "base": "a" * 40,
                "producer": source,
                "attempt": 1,
                "declaration": {
                    "status": "PR本文適用外",
                    "body_sha256": None,
                    "classification": None,
                    "links": {},
                },
                "full": {
                    "changes": {f"candidate{i}": "変更" for i in range(100)},
                    "links": {},
                    "untraced": [f"candidate{i}" for i in range(100)],
                    "unparsed": [],
                },
                "direct": {},
                "required": {},
                "direct_not_required": [],
            },
            ensure_ascii=False,
        ).encode(),
        "producers.json": json.dumps(
            {
                "source": source,
                "attempt": 1,
                "pr_impact": {"artifact": "12", "digest": "a" * 64, "attempt": "1"},
            }
        ).encode(),
        "tests.xml": b"<tests>" + b"<test/>" * 100 + b"</tests>",
        "raw.bin": random.Random(42).randbytes(700),
        "image.png": b"\x89PNG\r\n\x1a\n" + bytes(range(30)),
        "condition-results.json": json.dumps(
            {
                "source": source,
                "conditions": {
                    "QA-001": {"status": "合格", "cases": [{"result": "合格", "item": "items/QA-001.md"}]}
                },
            },
            ensure_ascii=False,
        ).encode(),
    }
    for name, content in originals.items():
        path = artifact / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    provenance.manifest("verification", artifact, source)
    before = (artifact / "verification.json").read_bytes()
    archive = tmp_path / "large-archive"
    dest = archive / "commits" / source["sha"]
    monkeypatch.setattr(recover_evidence, "store", partial(storage.store, limit=limit))
    impact = artifact / "pr-impact.json"
    origins = artifact / "producers.json"
    valid_impact, valid_origins = json.loads(impact.read_text()), json.loads(origins.read_text())
    for absent in (impact, origins):
        absent.unlink()
        provenance.manifest("verification", artifact, source)
        with expected_error(ValueError, match="対が不足"):
            recover(artifact, archive, source, [pull])
        absent.write_bytes(originals[absent.name])
    for changed in (
        valid_impact | {"source": "e" * 40},
        valid_impact | {"producer": source | {"run": "6"}},
        valid_impact | {"attempt": 2},
        valid_impact | {"declaration": {"status": "照合済み"}},
    ):
        impact.write_text(json.dumps(changed))
        provenance.manifest("verification", artifact, source)
        with expected_error(ValueError, match="検証元・試行"):
            recover(artifact, archive, source, [pull])
    impact.write_text(json.dumps(valid_impact | {"full": valid_impact["full"] | {"untraced": []}}))
    provenance.manifest("verification", artifact, source)
    with expected_error(ValueError, match="分母・未追跡"):
        recover(artifact, archive, source, [pull])
    impact.write_bytes(originals[impact.name])
    origins.write_text(json.dumps(valid_origins | {"pr_impact": valid_origins["pr_impact"] | {"attempt": "2"}}))
    provenance.manifest("verification", artifact, source)
    with expected_error(ValueError, match="検証元・試行"):
        recover(artifact, archive, source, [pull])
    origins.write_bytes(originals[origins.name])
    provenance.manifest("verification", artifact, source)
    assert (artifact / "verification.json").read_bytes() == before
    assert set(recover(artifact, archive, source, [pull])) == {*originals, "verification.json"}
    pointers = storage.verify(dest, limit=limit)
    assert pointers.keys() == {"native-spreadsheet-coverage.json", "pr-impact.json", "tests.xml", "raw.bin"} | (
        {"producers.json"} if len(originals["producers.json"]) > limit else set()
    )
    assert all(part["size"] <= limit for ptr in pointers.values() for part in ptr["parts"])
    assert {part["encoding"] for ptr in pointers.values() for part in ptr["parts"]} == {"gzip", "raw"}
    assert (dest / "verification.json").read_bytes() == before
    assert (artifact / "verification.json").read_bytes() == before
    assert (dest / "image.png").read_bytes() == originals["image.png"]
    for name, raw in originals.items():
        assert (artifact / name).read_bytes() == raw
        output = tmp_path / (name.replace("/", "_") + ".restored")
        storage.extract(dest, name, output, limit=limit)
        assert output.read_bytes() == raw
        with expected_error(FileExistsError):
            storage.extract(dest, name, output, limit=limit)
    with expected_error(ValueError, match="出力先"):
        storage.extract(dest, "image.png", dest / "replacement.png", limit=limit)
    with expected_error(ValueError, match="出力先"):
        storage.extract(dest, "unknown", tmp_path / "out", limit=limit)
    assert recover(artifact, archive, source, [pull]) == []

    key = "native-spreadsheet-coverage.json"
    pointer = dest / key
    encoded = pointer.read_bytes()
    data = pointers[key]
    first = data["parts"][0]
    part = dest / first["file"]
    chunk = part.read_bytes()
    part.unlink()
    with expected_error(ValueError, match="欠落"):
        storage.verify(dest, limit=limit)
    assert recover(artifact, archive, source, [pull]) == [key]
    assert part.read_bytes() == chunk
    pointer.unlink()
    with expected_error(ValueError, match="ありません"):
        storage.verify(dest, limit=limit)
    assert recover(artifact, archive, source, [pull]) == [key]
    assert pointer.read_bytes() == encoded
    for changed in (b"x" * len(chunk), chunk[:-1]):
        part.write_bytes(changed)
        with expected_error(ValueError, match="改変"):
            storage.verify(dest, limit=limit)
        with expected_error(ValueError, match="既存証跡"):
            recover(artifact, archive, source, [pull])
        assert part.read_bytes() == changed
    part.write_bytes(chunk)

    # descriptorが原本の代用品として通らず、別版・欠落・並び替え・破損を拒否。
    for field, value in (
        ("format", "other"),
        ("raw_size", True),
        ("raw_size", 1),
        ("raw_size", data["raw_size"] + limit),
        ("raw_sha256", "f" * 64),
        ("verification_sha256", "f" * 64),
        ("parts", data["parts"][:-1]),
        ("parts", list(reversed(data["parts"]))),
        ("chunk_bytes", limit - 1),
        ("logical_path", "elsewhere"),
    ):
        pointer.write_bytes(storage.canonical(dict(data, **{field: value})))
        with expected_error(ValueError, match="分割記録"):
            storage.verify(dest, limit=limit)
    for field, value in (
        ("file", "../elsewhere"),
        ("raw_size", True),
        ("size", True),
        ("size", 0),
        ("size", limit + 1),
        ("sha256", []),
        ("sha256", "wrong"),
        ("encoding", "unknown"),
        ("encoding", "raw"),
    ):
        bad = deepcopy(data)
        bad["parts"][0][field] = value
        pointer.write_bytes(storage.canonical(bad))
        with expected_error(ValueError, match="分割記録"):
            storage.verify(dest, limit=limit)
    for malformed in (b"{", b"[]", b"{}", b"x" * (storage.BUFFER + 1), encoded + b" "):
        pointer.write_bytes(malformed)
        with expected_error(ValueError):
            storage.verify(dest, limit=limit)
    for fake in (
        b"badgzip",
        gzip.compress(b"x" * (limit + 1), mtime=0),
        gzip.compress(b"x" * (limit - 1), mtime=0),
        gzip.compress(b"x" * limit, mtime=0),
    ):
        # 保存片のSHAを合わせただけでは元の原本にならない。
        altered = deepcopy(data)
        altered["parts"][0].update(size=len(fake), sha256=storage.bytes_sha(fake))
        part.write_bytes(fake)
        pointer.write_bytes(storage.canonical(altered))
        with expected_error(ValueError):
            storage.verify(dest, limit=limit)
    part.write_bytes(chunk)
    pointer.write_bytes(encoded)
    extra = dest / "unregistered.bin"
    extra.write_bytes(b"extra")
    with expected_error(ValueError, match="余剰"):
        storage.verify(dest, limit=limit)
    with expected_error(ValueError, match="既存証跡"):
        recover(artifact, archive, source, [pull])
    extra.unlink()
    pointer.write_bytes(originals[key])
    with expected_error(ValueError, match="二重表現"):
        storage.verify(dest, limit=limit)
    pointer.write_bytes(encoded)
    extra.symlink_to(part)
    with expected_error(ValueError, match="リンク"):
        storage.verify(dest, limit=limit)
    extra.unlink()

    legacy = tmp_path / "legacy"
    shutil.copytree(artifact, legacy)
    assert storage.verify(legacy, limit=limit) == {}
    assert storage.store(artifact, legacy, limit=limit) == []
    for invalid in (0, True, storage.PART_BYTES + 1):
        with expected_error(ValueError, match="上限"):
            storage.verify(dest, limit=invalid)
    for unsafe in (
        "../x",
        "/x",
        "x//z",
        "x/./z",
        ".git/config",
        "archive-parts/raw",
        "merge.json",
        "verification.json",
        "x\\y",
        "x\n",
    ):
        assert not storage.safe_key(unsafe)
    wrong = json.loads(before)
    wrong["files"]["../x"] = "0" * 64
    (legacy / "verification.json").write_bytes(storage.canonical(wrong))
    with expected_error(ValueError, match="論理ファイル一覧"):
        storage.verify(legacy, limit=limit)

    # publishのorphan checkoutとG6読取を、ネットに接続しないローカルGitで実際に実行する。
    helper = (
        Path("packages/tools/ci/archive_storage.py")
        .read_text()
        .replace("PART_BYTES = MANIFEST_BYTES", f"PART_BYTES = {limit}")
    )
    assert "PART_BYTES = MANIFEST_BYTES" not in helper
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "archive_storage.py").write_text(helper)
    (scripts / "readback.sh").write_bytes(Path("packages/tools/ci/readback.sh").read_bytes())
    checkout = tmp_path / "publish"
    bare = tmp_path / "origin.git"
    subprocess.run(["git", "init", "-q", "-b", "main", str(checkout)], check=True)
    subprocess.run(["git", "init", "-q", "--bare", str(bare)], check=True)
    older = tmp_path / "older"
    subprocess.run(["git", "init", "-q", "-b", "evidence", str(older)], check=True)
    (older / "commits/earlier").mkdir(parents=True)
    (older / "commits/earlier/item").write_text("保管済み")
    (older / "README.md").write_text("- 以前の記録\n")
    subprocess.run(["git", "-C", str(older), "add", "."], check=True)
    subprocess.run(
        [
            "git",
            "-C",
            str(older),
            "-c",
            "user.name=test",
            "-c",
            "user.email=test@example.invalid",
            "commit",
            "-qm",
            "earlier",
        ],
        check=True,
    )
    subprocess.run(["git", "-C", str(older), "push", str(bare), "evidence"], check=True)
    subprocess.run(["git", "-C", str(bare), "config", "uploadpack.allowFilter", "true"], check=True)
    shell_dir = checkout / "packages/tools/ci"
    shell_dir.mkdir(parents=True)
    (shell_dir / "archive_storage.py").write_text(helper)
    (shell_dir / "publish_evidence.sh").write_bytes(Path("packages/tools/ci/publish_evidence.sh").read_bytes())
    subprocess.run(["git", "-C", str(checkout), "add", "."], check=True)
    subprocess.run(
        [
            "git",
            "-C",
            str(checkout),
            "-c",
            "user.name=test",
            "-c",
            "user.email=test@example.invalid",
            "commit",
            "-qm",
            "source",
        ],
        check=True,
    )
    subprocess.run(["git", "-C", str(checkout), "remote", "add", "origin", str(bare)], check=True)
    runner = tmp_path / "runner"
    runner.mkdir()
    incoming = runner / "verification"
    shutil.copytree(artifact, incoming)
    (incoming / "merge.json").write_bytes((dest / "merge.json").read_bytes())
    env = {
        **os.environ,
        "GITHUB_SHA": source["sha"],
        "GITHUB_REPOSITORY": source["repository"],
        "RUNNER_TEMP": str(runner),
        "GITHUB_STEP_SUMMARY": str(runner / "summary"),
    }
    subprocess.run(["bash", str(shell_dir / "publish_evidence.sh")], cwd=checkout, env=env, check=True)
    assert not (checkout / "commits/earlier").exists()
    assert "- 以前の記録" in (checkout / "README.md").read_text()
    assert (
        subprocess.check_output(["git", "-C", str(bare), "show", "evidence:commits/earlier/item"], text=True)
        == "保管済み"
    )
    copied = checkout / "commits" / source["sha"]
    assert storage.verify(copied, limit=limit) == pointers
    assert not (shell_dir / "archive_storage.py").exists()
    helper_script = scripts / "archive_storage.py"
    subprocess.run([sys.executable, str(helper_script), "verify", str(copied)], check=True)
    subprocess.run(
        [sys.executable, str(helper_script), "extract", str(copied), key, str(tmp_path / "cli-restored")],
        check=True,
    )
    assert (tmp_path / "cli-restored").read_bytes() == originals[key]
    subprocess.run(["bash", str(scripts / "readback.sh")], cwd=checkout, env=env, check=True)
    assert subprocess.check_output(["git", "-C", str(checkout), "status", "--porcelain"]) == b""
    assert storage.verify(copied, limit=limit) == pointers

    # CLIも独立単体の計測対象として実入口から動かす。実shellの結果は先に別途検査済み。
    import runpy

    cli = tmp_path / "cli-archive"
    cli_out = tmp_path / "cli-raw"
    for args in (
        ("store", artifact, cli),
        ("verify", cli),
        ("first-part", cli),
        ("extract", cli, "image.png", cli_out),
    ):
        monkeypatch.setattr(sys, "argv", ["archive_storage.py", *map(str, args)])
        runpy.run_path(str(Path(storage.__file__).resolve()), run_name="__main__")
    assert cli_out.read_bytes() == originals["image.png"]
    with monkeypatch.context() as context:
        context.setattr(storage, "verify", partial(storage.verify, limit=limit))
        context.setattr(sys, "argv", ["archive_storage.py", "first-part", str(dest)])
        storage.main()
    with expected_error(ValueError, match="保存先"):
        storage.verify(tmp_path / "missing")
    with expected_error(ValueError, match="重複"):
        storage.unique_pairs([("key", 1), ("key", 2)])
    source_png = artifact / "image.png"
    source_png.write_bytes(b"mismatch")
    with expected_error(ValueError, match="原本が不一致"):
        storage.store(artifact, tmp_path / "bad-source", limit=limit)
    source_png.write_bytes(originals["image.png"])
    with monkeypatch.context() as context:
        context.setattr(storage, "MANIFEST_BYTES", 1)
        with expected_error(ValueError, match="manifestが保存上限"):
            storage.store(artifact, tmp_path / "big-manifest", limit=limit)
    normal_restore = storage.restore_bytes

    def interrupted(root, data, output=None):
        if output is not None:
            output.write(b"partial")
            raise OSError("合成転送中断")
        return normal_restore(root, data)

    with monkeypatch.context() as context:
        context.setattr(storage, "restore_bytes", interrupted)
        output = tmp_path / "partial"
        with expected_error(OSError, match="合成転送中断"):
            storage.extract(dest, key, output, limit=limit)
        assert not output.exists()


def test_evidence_write_permissions():
    """通常PRは読み取り専用とし、証跡の書き込みを統合版またはmain環境で確認した復旧に限定する。"""
    writers = []
    for workflow in sorted(Path(".github/workflows").glob("*.yml")):
        spec = yaml.safe_load(workflow.read_text())
        for name, job in spec["jobs"].items():
            if job.get("permissions", spec.get("permissions", {})).get("contents") == "write":
                writers.append((workflow.name, name))
    assert writers == [("check.yml", "publish"), ("recover-evidence.yml", "recover")]
    recovery = yaml.safe_load(Path(".github/workflows/recover-evidence.yml").read_text())
    assert set(recovery.get("on", recovery.get(True))) == {"workflow_dispatch"}
    assert recovery["jobs"]["recover"]["environment"] == "main"
    assert recovery["jobs"]["recover"]["needs"] == "validate"
    assert "refs/heads/main" in recovery["jobs"]["validate"]["if"]
    check = yaml.safe_load(Path(".github/workflows/check.yml").read_text())
    assert check["jobs"]["publish"]["if"] == "github.event_name == 'push' && github.ref == 'refs/heads/main'"


def test_dependency_artifacts(tmp_path, expected_error):
    """依存の通常・セキュリティ更新を区別し、画像・JUnit・受入JSONの欠落や改変を検出する。"""
    policy = yaml.safe_load(Path(".github/dependabot.yml").read_text())
    ecosystems = {item["package-ecosystem"]: item for item in policy["updates"]}
    assert set(ecosystems) == {"uv", "github-actions"}
    assert set(ecosystems["uv"]["directories"]) == {"/", "/packages/model/encoder"}
    for item in ecosystems.values():
        assert item["schedule"]["interval"] == "weekly"
        assert {g["applies-to"] for g in item["groups"].values()} == {"version-updates", "security-updates"}
    source = {"sha": "a" * 40, "run": "1"}
    for name, data in (
        ("screen.png", b"\x89PNG\r\n\x1a\n"),
        ("tests.xml", b"<testsuite/>"),
        ("condition-results.json", b"{}"),
    ):
        (tmp_path / name).write_bytes(data)
    provenance.manifest("verification", tmp_path, source)
    provenance.manifest("verification", tmp_path, source, check=True)
    xml = tmp_path / "tests.xml"
    xml.write_text("<changed/>")
    with expected_error(ValueError, match="不一致"):
        provenance.manifest("verification", tmp_path, source, check=True)
    xml.unlink()
    with expected_error(ValueError, match="不一致"):
        provenance.manifest("verification", tmp_path, source, check=True)


def test_quint_shard_plan(tmp_path, expected_error):
    """差分で影響する検査を追跡し、全件計画に対するシャードの欠落・重複・途中失敗を拒否する。"""
    from packages.tools.ci.quint_checks import (
        commands,
        implementation_bindings,
        implementation_nodes,
        passing_tests,
        storage_bindings,
        verify_shards,
    )
    from packages.tools.ci.suite_layout import SUITES

    for path in ("packages/database/src/store.py", "packages/backend/src/api.py", ".github/workflows/check.yml"):
        plan = gates.selection([path])
        assert plan["full_suites"] == sorted(SUITES) and plan["required"] == list(gates.GATES)
        assert "tests/test_api.py" in plan["impacted_suites"]
    models = list(Path("tests/formal").glob("*.qnt"))
    results = [{"model": str(m), "commands": commands(m), "exit_codes": [0, 0]} for m in models]
    verify_shards(models, results)
    for invalid in (results[1:], results + [results[0]], [{**results[0], "exit_codes": [1]}, *results[1:]]):
        with expected_error(ValueError):
            verify_shards(models, invalid)

    from packages.tools.testing.storage_inventory import FORMAL, INVARIANTS

    sha = "a" * 40
    assert passing_tests(
        "  ok interruptionTest passed 1 test(s)\n  failed fakeTest passed 1 test(s)\n  ok zeroTest passed 0 test(s)"
    ) == ["interruptionTest"]
    for row in results:
        row["passed_tests"] = sorted(
            {test for model, _, test, _, _ in FORMAL.values() if row["model"] == "tests/formal/" + model}
        )
    report = {"sha": sha, "shards": results}
    seen = storage_bindings(report, sha)
    assert (
        set(seen["verified"]) == FORMAL.keys() and set(seen["unregistered"]) == INVARIANTS.keys() - FORMAL.keys()
    )
    with expected_error(ValueError, match="SHA"):
        storage_bindings(report | {"sha": "b" * 40}, sha)
    with expected_error(ValueError, match="欠落"):
        storage_bindings(report | {"shards": results[1:]}, sha)
    incomplete = [
        {**row, "passed_tests": []} if row["model"] == "tests/formal/publication.qnt" else row for row in results
    ]
    with expected_error(ValueError, match="形式検査の実行が欠落"):
        storage_bindings(report | {"shards": incomplete}, sha)

    from xml.etree import ElementTree

    from packages.tools.testing.condition_results import CHECKS, check_inventory

    suite = ElementTree.Element("testsuite")
    for node in implementation_nodes():
        case = ElementTree.SubElement(suite, "testcase")
        props = ElementTree.SubElement(case, "properties")
        ElementTree.SubElement(props, "property", name="nodeid", value=node)
        for kind, points in check_inventory(node, {}).items():
            for line in sorted(points):
                ElementTree.SubElement(props, "property", name=CHECKS[kind], value=str(line))
    junit = tmp_path / "storage.xml"
    ElementTree.ElementTree(suite).write(junit)
    assert set(implementation_bindings(junit, sha, sha)["tests"]) == set(implementation_nodes())
    with expected_error(ValueError, match="SHA"):
        implementation_bindings(junit, "b" * 40, sha)
    last = suite[-1]
    suite.remove(last)
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="欠落"):
        implementation_bindings(junit, sha, sha)
    suite.append(last)
    skipped = ElementTree.SubElement(last, "skipped")
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="欠落"):
        implementation_bindings(junit, sha, sha)
    last.remove(skipped)
    props = last.find("properties")
    props.remove(props.find('property[@name="assertion_line"]'))
    ElementTree.ElementTree(suite).write(junit)
    with expected_error(ValueError, match="欠落"):
        implementation_bindings(junit, sha, sha)


def test_browser_run_inventory(tmp_path, expected_error, capsys):
    """ブラウザー試験は分割しても全工程を一度ずつ行い、画像の親工程を待ち、欠落・重複・別の実行を拒否する。"""
    from threading import Event

    from packages.tools.ci.browser_runs import COMMANDS, RUN_RECEIPT, check_receipt, run
    from packages.tools.ci.browser_trace import REPORT as BROWSER_TRACE
    from packages.tools.ci.design_check import INPUTS, copy_inputs

    workflow = yaml.safe_load(Path(".github/workflows/check.yml").read_text())
    script = "\n".join(step.get("run", "") for step in workflow["jobs"]["distribution-capture"]["steps"])
    assert script.count("-m packages.tools.ci.browser_runs") == 1
    assert not any(command[0] in script for command in COMMANDS.values())

    source = {"sha": "a" * 40, "run": "11"}
    report = tmp_path / "browser-run.json"
    inventories = []
    for workers in (1, 2):
        seen = set()
        portal_started = Event()

        def stage(name):
            if name == "portal":
                portal_started.set()
            if name == "lifecycle" and workers == 2:
                assert portal_started.wait(timeout=3), "独立したDBの工程を待ち合わせていない"
            if name == "intake":
                assert "lifecycle" in seen
            if name == "demo":
                assert seen == {"lifecycle", "intake", "portal"}
            if name == "guides":
                assert seen == {"lifecycle", "intake", "portal", "demo"}
            seen.add(name)
            return 0

        run(source, workers, report, stage)
        receipt = json.loads(report.read_text())
        assert receipt["workers"] == workers
        inventories.append(receipt["stages"])
        check_receipt(receipt, source)
    assert inventories[0] == inventories[1]
    assert tuple(row["id"] for row in inventories[0]) == tuple(COMMANDS)
    logs = capsys.readouterr().out.splitlines()
    for stage in COMMANDS:
        assert (
            logs.count(f"Browser stage {stage} start") == logs.count(f"Browser stage {stage} complete (0 ms)") == 2
        )

    captured, rebuilt = tmp_path / "captured", tmp_path / "rebuilt"
    captured.mkdir()
    rebuilt.mkdir()
    for name in INPUTS:
        (captured / name).write_text("{}", encoding="utf-8")
    (captured / RUN_RECEIPT.name).write_bytes(report.read_bytes())
    (captured / BROWSER_TRACE.name).write_text('{"stages":{"portal":{"arcs":2}}}', encoding="utf-8")
    copy_inputs(captured, rebuilt)
    compare(captured, rebuilt)
    (rebuilt / RUN_RECEIPT.name).write_text("{}", encoding="utf-8")
    with expected_error(ValueError, match=RUN_RECEIPT.name):
        compare(captured, rebuilt)

    first, *rest = receipt["stages"]
    for stages in (rest, [first, first, *rest], [first | {"result": "失敗"}, *rest]):
        with expected_error(ValueError, match="ブラウザー試験"):
            check_receipt(receipt | {"stages": stages}, source)
    with expected_error(ValueError, match="実行元"):
        check_receipt(receipt, source | {"run": "12"})

    for failed_stage in ("intake", "portal"):
        report.write_text(json.dumps(receipt))

        def failed(name):
            if name == failed_stage:
                raise RuntimeError("撮影失敗")
            assert name != "demo", "入力画像の生成失敗後にデモ比較を実行した"
            return 0

        with expected_error(RuntimeError, match="撮影失敗"):
            run(source, 2, report, failed)
        assert not report.exists()
        log = capsys.readouterr().out
        assert f"Browser stage {failed_stage} start" in log
        assert f"Browser stage {failed_stage} complete" not in log and "Browser stage demo start" not in log

    # 工程の時間切れも通常の失敗と同様に、前回の成功原本で置き換えられない。
    report.write_text(json.dumps(receipt))

    def timed_out(name):
        if name == "portal":
            raise subprocess.TimeoutExpired(["node", "portal.cjs"], 32 * 60)
        assert name != "demo", "撮影時間切れ後にデモ比較を実行した"
        return 0

    with expected_error(subprocess.TimeoutExpired):
        run(source, 2, report, timed_out)
    assert not report.exists()
    log = capsys.readouterr().out
    assert "Browser stage portal start" in log and "Browser stage portal complete" not in log
    assert "Browser stage demo start" not in log


def test_guide_range_probe(tmp_path, expected_error):
    """本物のNodeで案内の観測点を計測し、未実行分岐・重複の一部・未読込・別ソースを成功範囲から区別する。"""
    import subprocess

    from packages.tools.ci.guide_range_probe import digest, measure, range_status, ranges, spans

    program = tmp_path / "probe.cjs"
    original = """const assert=require("node:assert/strict");
const emoji="😀";
function called(enabled){
 assert.equal(emoji,"😀","LIVE");
 if(enabled){ assert.equal(1,1,"BRANCH"); } else { assert.equal(2,2,"DEAD-BRANCH"); }
 assert.equal(1,1,"DUPLICATED");
}
function never(){ assert.equal(9,9,"UNUSED"); assert.equal(1,1,"DUPLICATED"); }
called(true);
"""
    program.write_text(original, encoding="utf-8")
    unreachable = tmp_path / "unloaded.cjs"
    unreachable.write_text('throw Error("MISSING")', encoding="utf-8")
    names = ["LIVE", "BRANCH", "DEAD-BRANCH", "UNUSED", "DUPLICATED"]
    requested = [(name, program.name, f'"{name}"') for name in names] + [
        ("MISSING", unreachable.name, '"MISSING"')
    ]
    result = measure(["node", program.name], tmp_path, requested)
    assert result["files"] == {
        program.name: digest(program.read_bytes()),
        unreachable.name: digest(unreachable.read_bytes()),
    }
    assert [(row["condition"], row["status"], row["occurrences"]) for row in result["rows"]] == [
        ("LIVE", "全実行範囲あり", [True]),
        ("BRANCH", "全実行範囲あり", [True]),
        ("DEAD-BRANCH", "未実行範囲", [False]),
        ("UNUSED", "未実行範囲", [False]),
        ("DUPLICATED", "一部実行範囲あり", [True, False]),
        ("MISSING", "未計測", [None]),
    ]
    assert "assert式の評価結果" in result["scope"]
    assert spans("😀a日b", "日") == [(3, 4)]
    assert range_status((2, 7), [(0, 10, 1, True), (4, 6, 0, True)]) is False
    assert range_status((2, 7), [(0, 10, 1, False)]) is None
    assert range_status((2, 7), []) is None
    for item in (
        {"startOffset": 0, "endOffset": 0, "count": 0},
        {"startOffset": True, "endOffset": 3, "count": 1},
    ):
        with expected_error(ValueError, match="実行範囲"):
            ranges({"functions": [{"isBlockCoverage": True, "ranges": [item]}]})
    for invalid in ([], requested + [requested[0]]):
        with expected_error(ValueError, match="欠落または重複"):
            measure(["node", program.name], tmp_path, invalid)
    with expected_error(ValueError, match="存在しない観測点"):
        measure(["node", program.name], tmp_path, [("unknown", program.name, "not written")])
    with expected_error(ValueError, match="ソース"):
        measure(["node", program.name], tmp_path, [("outside", "../elsewhere.cjs", "moved")])
    with expected_error(subprocess.CalledProcessError):
        measure(["node", "-e", "process.exit(1)"], tmp_path, requested)
    program.write_text(original + 'require("node:fs").appendFileSync(__filename,"// changed");', encoding="utf-8")
    with expected_error(ValueError, match="前後"):
        measure(["node", program.name], tmp_path, requested)

    guide_stage_probe(tmp_path / "stage-fixture", expected_error)


def guide_stage_probe(root, expected_error):
    """各工程を本物のNodeに通し、局所計測と全工程の結果、範囲と合否を区別する。"""
    from packages.tools.ci.browser_runs import COMMANDS, execute
    from packages.tools.ci.guide_stage_ranges import (
        ALL,
        NONE,
        SOME,
        UNKNOWN,
        GuideStageRanges,
        check_report,
        collected,
        plan,
        report,
        sample_status,
    )

    root.mkdir()
    for stage, (file, *_) in COMMANDS.items():
        path = root / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            f'const assert = require("node:assert/strict");\n'
            'const shared = require("./shared.cjs");\n'
            f'assert.equal("{stage}", "{stage}", "LIVE-{stage}");\n'
            f'if (process.env.NO_RANGE_STAGE === "{stage}") process.exit(1);\n'
            + ("shared.live();\n" if stage == "portal" else ""),
            encoding="utf-8",
        )
    shared = root / "tests/e2e/shared.cjs"
    shared.write_text(
        'const assert = require("node:assert/strict");\n'
        'exports.live = function(){ assert.ok(true, "DUP"); };\n'
        'exports.dead = function(){ assert.ok(true, "DUP"); assert.ok(true, "DEAD"); };\n',
        encoding="utf-8",
    )
    unobserved = root / "tests/e2e/unobserved.cjs"
    unobserved.write_text('throw Error("UNLOADED")\n', encoding="utf-8")
    entry = root / COMMANDS["portal"][0]
    entry.write_text(entry.read_text() + 'if (false) require("./unobserved.cjs");\n', encoding="utf-8")
    user = {
        f"UI-{i:03d}": {"followups": [[stage, file, f"LIVE-{stage}"]]}
        for i, (stage, (file, *_)) in enumerate(COMMANDS.items(), 1)
    }
    user["UI-006"] = {
        "followups": [
            ["portal", "tests/e2e/shared.cjs", "DUP"],
            ["portal", "tests/e2e/shared.cjs", "DEAD"],
            ["intake", "tests/e2e/shared.cjs", "DUP"],
            ["portal", "tests/e2e/unobserved.cjs", "UNLOADED"],
        ]
    }
    user["UI-007"] = {"scope": "隔離", "followups": []}
    manifest = root / "tests/e2e/condition_guide_map.json"
    manifest.write_text(json.dumps({"user": user}), encoding="utf-8")

    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()

    git("init", "-q")
    git("add", ".")
    git("-c", "user.email=synthetic@example.invalid", "-c", "user.name=Fixture", "commit", "-qm", "fixture")
    source = {"sha": git("rev-parse", "HEAD"), "run": "synthetic"}
    receipt = root / "browser-run.json"
    receipt.write_text(
        json.dumps(
            {
                "source": source,
                "workers": 1,
                "stages": [{"id": stage, "result": "成功", "elapsed_ms": 1} for stage in COMMANDS],
            }
        ),
        encoding="utf-8",
    )
    receipt_bytes = receipt.read_bytes()
    expected = plan(root)
    for edit in (
        lambda bad: bad["user"]["UI-001"].update(followups=[]),
        lambda bad: bad["user"]["UI-001"]["followups"][0].__setitem__(1, "tests/e2e/missing.cjs"),
        lambda bad: bad["user"]["UI-001"]["followups"].append(bad["user"]["UI-001"]["followups"][0]),
        lambda bad: bad.update(user={}),
    ):
        changed = {"user": deepcopy(user)}
        edit(changed)
        manifest.write_text(json.dumps(changed), encoding="utf-8")
        with expected_error(ValueError):
            plan(root)
    manifest.write_text(json.dumps({"user": user}), encoding="utf-8")
    assert len(expected["conditions"]) == 6 and len(expected["observations"]) == 9
    assert sample_status((1, 8), [(0, 10, 1, True), (4, 6, 0, True)]) == SOME
    work = root / "measure"
    work.mkdir()
    stage_ranges = GuideStageRanges(work, source, 1, root)
    with expected_error(ValueError, match="実行範囲"):
        collected(work, root, expected["files"]["portal"])
    old = Path.cwd()
    try:
        os.chdir(root)
        for stage in ("portal", "intake", "lifecycle"):
            execute(stage, guide_ranges=stage_ranges)
        diagnostic = report(source, 1, expected, stage_ranges.stages, official=False)
        for number in (0, True):
            with expected_error(ValueError, match="試行"):
                report(source, number, expected, stage_ranges.stages, official=False)
        with expected_error(ValueError, match="混ぜられません"):
            report(source, 1, expected, stage_ranges.stages, official=False, browser_receipt=receipt_bytes)
        with expected_error(ValueError, match="実行記録"):
            report(source, 1, expected, stage_ranges.stages, official=True)
        with expected_error(ValueError, match="二重"):
            stage_ranges.complete("portal")
        assert diagnostic["mode"] == "局所診断"
        assert diagnostic["summary"]["conditions"] == {
            "UI-001": ALL,
            "UI-002": ALL,
            "UI-003": ALL,
            "UI-004": UNKNOWN,
            "UI-005": UNKNOWN,
            "UI-006": SOME,
        }
        rows = diagnostic["summary"]["rows"]
        assert [row["status"] for row in rows if row["condition"] == "UI-006"] == [SOME, NONE, NONE, UNKNOWN]
        assert [row["measurement"] for row in rows if row["condition"] == "UI-006"][-1] == "ソース未観測"
        assert next(row for row in rows if row["stage"] == "demo")["measurement"] == "工程未計測"
        with expected_error(ValueError, match="工程"):
            check_report(diagnostic, source, root, 1, receipt_bytes)
        assert not (work / "report.json").exists()
        with expected_error(ValueError, match="工程"):
            stage_ranges.write(work / "report.json", receipt)
        for stage in ("demo", "guides"):
            execute(stage, guide_ranges=stage_ranges)
        path = work / "report.json"
        before = stage_ranges.expected
        stage_ranges.expected = before | {"map_sha256": "0" * 64}
        with expected_error(ValueError, match="前後"):
            stage_ranges.write(path, receipt)
        stage_ranges.expected = before
        stage_ranges.write(path, receipt)
        full = json.loads(path.read_text())
        assert check_report(full, source, root, 1, receipt_bytes)["conditions"]["UI-006"] == SOME
        # すべての工程が正常終了しても、実行されなかった個別観測点を合格扱いしない。
        assert full["summary"]["conditions"]["UI-004"] == ALL
        with expected_error(ValueError, match="不一致"):
            check_report(full | {"mode": "局所診断"}, source, root, 1, receipt_bytes)
        with expected_error(ValueError, match="不一致"):
            check_report(full, source | {"run": "other"}, root, 1, receipt_bytes)
        with expected_error(ValueError, match="不一致"):
            check_report(full, source, root, 2, receipt_bytes)
        with expected_error(ValueError, match="不一致"):
            check_report(full, source, root, 1, receipt_bytes + b" ")
        failed_receipt = json.loads(receipt_bytes)
        failed_receipt["stages"][0]["result"] = "失敗"
        with expected_error(ValueError, match="完了していない"):
            check_report(full, source, root, 1, json.dumps(failed_receipt).encode())
        with expected_error(ValueError, match="SHA"):
            check_report(full, source | {"sha": "0" * 40}, root, 1, receipt_bytes)
        for edit in (
            lambda bad: bad["summary"]["rows"][0].update(status=NONE),
            lambda bad: bad["files"]["portal"].update({"tests/e2e/shared.cjs": "0" * 64}),
            lambda bad: bad.update(map_sha256="0" * 64),
            lambda bad: bad["stage_samples"].pop("demo"),
            lambda bad: bad["stage_samples"]["portal"].update(command=["node", "other.cjs"]),
            lambda bad: bad["stage_samples"]["portal"]["ranges"].update({"tests/e2e/portal.cjs": []}),
            lambda bad: bad["stage_samples"]["portal"]["ranges"].update({"tests/e2e/portal.cjs": {}}),
            lambda bad: bad["stage_samples"]["portal"]["ranges"].update({"tests/e2e/portal.cjs": [[]]}),
            lambda bad: bad["stage_samples"]["portal"]["ranges"].update({"tests/e2e/portal.cjs": [[[1, 2, 3]]]}),
            lambda bad: bad["stage_samples"]["portal"]["ranges"]["tests/e2e/shared.cjs"][0].append(
                [0, 999999, 1, True]
            ),
        ):
            changed = deepcopy(full)
            edit(changed)
            with expected_error(ValueError):
                check_report(changed, source, root, 1, receipt_bytes)
        entry.write_text(entry.read_text() + "\n// 違う版")
        with expected_error(ValueError, match="SHA"):
            check_report(full, source, root, 1, receipt_bytes)
        git("restore", COMMANDS["portal"][0])
        failed = root / "failed"
        failed.mkdir()
        another = GuideStageRanges(failed, source, 1, root)
        prior = os.environ.get("NO_RANGE_STAGE")
        os.environ["NO_RANGE_STAGE"] = "portal"
        try:
            with expected_error(subprocess.CalledProcessError):
                execute("portal", guide_ranges=another)
        finally:
            if prior is None:
                os.environ.pop("NO_RANGE_STAGE")
            else:
                os.environ["NO_RANGE_STAGE"] = prior
        assert another.stages == {} and not (failed / "report.json").exists()
    finally:
        os.chdir(old)


def test_mutation_judgement(expected_error, tmp_path):
    """変異を検出したと判定するのは同一ケースで指定した業務上の検査式が失敗した場合に限る。"""
    from xml.etree import ElementTree as ET

    from packages.tools.testing.mutation import copy_package_inputs, copy_tool_inputs, validate

    copy_package_inputs(tmp_path)
    assert (tmp_path / "conftest.py").read_bytes() == Path("conftest.py").read_bytes()
    for relative in (
        "backend/src/wiki.py",
        "model/src/spreadsheet_workbook.py",
        "agent/src/embeddings.py",
        "database/src/store.py",
        "frontend/src/web_app/native_tables.py",
        "frontend/src/web_app/native_data_model.py",
    ):
        path = Path("packages") / relative
        assert (tmp_path / path).read_bytes() == path.read_bytes()
    assert not list((tmp_path / "packages").rglob("__pycache__"))
    copy_tool_inputs(tmp_path)
    for name in ("http_trace.py", "body_contract.py", "request_contract.py", "storage_routes.py"):
        path = Path("packages/tools/testing") / name
        assert (tmp_path / path).read_bytes() == path.read_bytes()
    capacity = Path("packages/tools/ci/capacity.py")
    assert (tmp_path / capacity).read_bytes() == capacity.read_bytes()

    case = ET.fromstring('<testcase><properties><property name="nodeid" value="case"/></properties></testcase>')
    validate(case, "case", 0, "")
    with expected_error(ValueError):
        validate(case, "case", 0, "公開")
    failure = ET.SubElement(case, "failure", message="AssertionError: 公開\nassert 0 == 1")
    validate(case, "case", 1, "公開")
    for node, code, reason in [("other", 1, "公開"), ("case", 1, "権限"), ("case", 1, ""), ("case", 2, "公開")]:
        with expected_error(ValueError):
            validate(case, node, code, reason)
    failure.set("message", "AssertionError: 別の失敗\n公開")
    with expected_error(ValueError):
        validate(case, "case", 1, "公開")
    for tag in ["skipped", "error"]:
        entry = ET.SubElement(case, tag)
        with expected_error(ValueError):
            validate(case, "case", 1, "公開")
        case.remove(entry)
    with expected_error(ValueError):
        validate(ET.Element("empty"), "case", 1, "公開")
    assert failure.get("message").startswith("AssertionError: 別の失敗")


def test_repository_hooks(tmp_path, monkeypatch):
    """通常・浅い取得で部分ステージを検査し、mainの削除と履歴消失を送信前に拒否する。"""
    import os
    import shutil
    import subprocess

    for name in (
        "GIT_DIR",
        "GIT_WORK_TREE",
        "GIT_INDEX_FILE",
        "GIT_OBJECT_DIRECTORY",
        "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    ):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_ALLOW_PROTOCOL", "file")
    monkeypatch.setenv("GIT_TERMINAL_PROMPT", "0")

    def git(folder, *args, ok=True):
        result = subprocess.run(["git", *args], cwd=folder, capture_output=True)
        assert (result.returncode == 0) == ok, (args, result.stderr)
        return result.stdout.strip()

    bare = tmp_path / "local.git"
    git(tmp_path, "init", "--bare", "-b", "main", str(bare))
    seed = tmp_path / "seed"
    git(tmp_path, "init", "-b", "main", str(seed))
    git(seed, "config", "user.name", "Test")
    git(seed, "config", "user.email", "test@example.invalid")
    for n in range(2):
        git(seed, "commit", "--allow-empty", "-m", f"test: seed {n}")
    git(seed, "push", bare.as_uri(), "main")
    for depth in ("full", "shallow"):
        repo = tmp_path / depth
        git(tmp_path, "clone", *(["--depth=1"] if depth == "shallow" else []), bare.as_uri(), str(repo))
        assert git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false")
        git(repo, "config", "user.name", "Test")
        git(repo, "config", "user.email", "test@example.invalid")
        git(repo, "config", "core.autocrlf", "false")
        git(repo, "config", "core.hooksPath", ".githooks")
        git(repo, "switch", "-c", "work-" + depth)
        for folder in (".githooks", "packages/tools/vendor/git-secrets"):
            shutil.copytree(folder, repo / folder)
        checker = Path("packages/tools/ci/check_text.py")
        (repo / checker).parent.mkdir(parents=True)
        shutil.copy(checker, repo / checker)
        initial = git(repo, "rev-parse", "HEAD").decode()
        sample = repo / "example.txt"
        for raw in [b"bad\r\n", b"AK" + "IA".encode() + b"X" * 16 + b"\n"]:
            sample.write_bytes(raw)
            git(repo, "add", "example.txt")
            git(repo, "commit", "-m", "test: rejected", ok=False)
            assert git(repo, "rev-parse", "HEAD").decode() == initial
        sample.write_bytes(depth.encode() + b"\n")
        git(repo, "add", "example.txt")
        git(repo, "commit", "-m", "invalid", ok=False)
        sample.write_bytes(b"unstaged\r\n")
        git(repo, "commit", "-m", "test: accepted")
        assert git(repo, "show", "HEAD:example.txt") == depth.encode()
        git(repo, "push", "origin", "HEAD:refs/heads/work-" + depth)
        git(repo, "push", "origin", "HEAD:main")
        current = git(bare, "rev-parse", "main")
        assert current == git(repo, "rev-parse", "HEAD")
        if depth == "shallow":
            missing = git(bare, "rev-parse", "main~2").decode()
            refusal = subprocess.run(
                ["sh", ".githooks/pre-push"],
                cwd=repo,
                input=f"HEAD {current.decode()} refs/heads/main {missing}\n".encode(),
                capture_output=True,
            )
            assert refusal.returncode != 0 and "履歴が不足".encode() in refusal.stderr
        git(repo, "push", "origin", ":main", ok=False)
        git(repo, "push", "--force", "origin", initial + ":main", ok=False)
        assert git(bare, "rev-parse", "main") == current


def test_retry_selection(expected_error):
    """失敗分だけを再実行しても各ジョブの成功した試行だけを採用し、失効・別版・重複・失敗を拒否する。"""
    from packages.tools.ci.artifact_source import producers, select

    jobs = {
        key: dict(result="success", outputs=dict(artifact=str(i), digest="f" * 64, attempt="1"))
        for i, key in enumerate(("acceptance", "distribution", "scale"), 1)
    }
    assert len(producers(jobs, 1)) == 3
    jobs["distribution"]["outputs"]["attempt"] = "2"
    assert producers(jobs, 2)["scale"]["attempt"] == "1"
    with expected_error(ValueError):
        producers(jobs, 1)
    for changed in [dict(digest="missing"), dict(artifact="1"), dict(attempt="0")]:
        bad = deepcopy(jobs)
        bad["distribution"]["outputs"].update(changed)
        with expected_error(ValueError):
            producers(bad, 2)
    job = dict(name="distribution", conclusion="success", head_sha="v", run_attempt=2)
    item = dict(
        name="distribution-2",
        id=2,
        expired=False,
        digest="sha256:" + "f" * 64,
        workflow_run=dict(head_sha="v", id=1),
    )
    from packages.tools.ci.artifact_source import archived

    archive = {"jobs": producers(jobs, 2), "attempt": 2}
    assert archived(archive, "distribution", item) == 2
    for mismatch in [dict(id=3), dict(name="distribution-1"), dict(digest="sha256:" + "0" * 64)]:
        with expected_error(ValueError):
            archived(archive, "distribution", dict(item, **mismatch))
    previous = dict(item, name="distribution-1", id=3)
    assert select([job], [previous, item], "distribution", "v", "1") == 2
    for sources, files in [
        ([job], [previous]),
        ([job], [item, item]),
        ([job], [dict(item, expired=True)]),
        ([dict(job, conclusion="failure")], [item]),
        ([job], [dict(item, workflow_run=dict(head_sha="other", id=1))]),
        ([job], [dict(item, workflow_run=dict(head_sha="v", id=2))]),
    ]:
        with expected_error(ValueError):
            select(sources, files, "distribution", "v", "1")


def test_regression_control(expected_error):
    """同じ障害例で修正前後の検査式と既存の正常例を照合し、誤合格・誤不合格・証跡を別々に集計する。"""
    from packages.tools.testing.regression import benchmark, fixed

    results = benchmark()
    assert results["観測点照合"] == dict(evidence=1, correct=4, false_accept=0, false_reject=0)
    assert results["修正後のみ"]["false_accept"] == 2
    before = ET.fromstring(
        '<testsuite><testcase><properties><property name="nodeid" value="a"/></properties><failure message="AssertionError: 公開"/></testcase><testcase><properties><property name="nodeid" value="b"/></properties></testcase></testsuite>'
    )
    after = deepcopy(before)
    after[0].remove(after[0].find("failure"))
    assert fixed(85, "a", "公開", before, after)["preserved"] == 1
    ET.SubElement(after[1], "failure", message="別の失敗")
    with expected_error(ValueError):
        fixed(85, "a", "公開", before, after)
    after.remove(after[1])
    with expected_error(ValueError):
        fixed(85, "a", "公開", before, after)


def test_audit_outcomes(tmp_path, monkeypatch, expected_error):
    """固定依存の脆弱性と取得失敗を区別し、ブラウザーの一時的な取得障害だけを最大3回試す。"""
    workflow = yaml.safe_load(Path(".github/workflows/check.yml").read_text())
    (audit_step,) = (
        step for step in workflow["jobs"]["quality"]["steps"] if "AUDIT_PREREQUISITES" in step.get("env", {})
    )
    assert audit_step["if"] == "${{ !cancelled() }}"
    assert audit_step["env"]["AUDIT_PREREQUISITES"] == "${{ job.status == 'success' }}"

    check_browser_retries(tmp_path, expected_error)
    check_audit_receipts(tmp_path, monkeypatch, expected_error)


def check_browser_retries(tmp_path, expected_error):
    from unittest.mock import Mock, call

    from packages.tools.ci.dependencies import browser as actual_browser

    def browser(*args, **kwargs):
        states = iter(
            [
                {"platform": "fixture", "required": 1, "missing": ["fixture"]},
                {"platform": "fixture", "required": 1, "missing": []},
            ]
        )
        return actual_browser(
            *args, **kwargs, dependency_check=lambda _: next(states), launch_check=lambda _: {"version": "fixture"}
        )

    expected = (
        'python -m packages.tools.ci.dependencies "$RUNNER_TEMP/fumitsugi-browser/node_modules/.bin/playwright"'
        " install chromium --with-deps"
    )
    browser_jobs = {
        "check": {
            "tutorial",
            "distribution-capture",
            "distribution-guides",
            "distribution-core",
            "native-browser",
            "native-coverage-a",
            "native-coverage-b",
            "native-coverage-c",
        },
        "deploy": {"deploy"},
    }
    for name, jobs in browser_jobs.items():
        workflow = yaml.safe_load(Path(f".github/workflows/{name}.yml").read_text())
        installs = {
            job: [
                line.strip()
                for step in definition.get("steps", [])
                for line in step.get("run", "").splitlines()
                if "install chromium" in line
            ]
            for job, definition in workflow["jobs"].items()
        }
        assert {job for job, commands in installs.items() if commands} == jobs
        for job in jobs:
            command = expected if job in {"distribution-capture", "deploy"} else ".venv/bin/" + expected
            assert installs[job] == [command], job

    tool = str(tmp_path / "node_modules/.bin/playwright")
    command = [tool, "install", "chromium", "--with-deps"]
    label = "Chromium 141.0.7390.37 (playwright build v1194)"
    path = "/dbazure/download/playwright/builds/chromium/1194/chromium-linux.zip"
    first = "https://cdn.playwright.dev" + path
    second = "https://playwright.download.prss.microsoft.com" + path

    def opening(url):
        return f"Downloading {label} from {url}\n"

    def http(url, code, reason):
        return f"Error: Download failed: server returned code {code} body '{reason}'. URL: {url}\n"

    stack = (
        "    at IncomingMessage.handleError (/tmp/node_modules/playwright-core/lib/server/registry/"
        "oopDownloadBrowserMain.js:57:23)\n"
        "    at IncomingMessage.emit (node:events:518:28)\n"
    )
    recap = (
        f"Failed to install browsers\nError: Failed to download {label}, caused by\n"
        "Error: Download failure, code=1\n"
        "    at ChildProcess.<anonymous> (/tmp/node_modules/playwright-core/lib/server/registry/browserFetcher.js:94:32)\n"
    )
    temporary = (
        opening(first)
        + "|    |  0% of 141.5 MiB\n"
        + http(first, 502, "Bad Gateway")
        + stack
        + opening(second)
        + http(second, 503, "Service Unavailable")
        + stack
        + recap
    )
    setup = call(
        [tool, "install-deps", "chromium"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=180,
    )
    get = call(
        [tool, "install", "chromium"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=120
    )

    def result(code=0, text=""):
        return subprocess.CompletedProcess([], code, text)

    good = result()
    wait = Mock()
    run = Mock(side_effect=[good, good])
    browser(command, run, wait)
    assert run.call_args_list == [setup, get] and not wait.called

    alternative = (
        "Downloading FFMPEG playwright build v1011 from https://cdn.playwright.dev/builds/ffmpeg/1011/ffmpeg-linux.zip\n"
        "FFMPEG playwright build v1011 downloaded to /tmp/cache/ffmpeg-1011\n"
    )
    for retryable in (
        temporary,
        alternative + temporary,
        opening(first) + http(first, 504, "Gateway Timeout") + recap,
        opening(first) + f"Error: Request to {first} timed out after 30000ms\n" + recap,
        opening(first) + "Error: getaddrinfo EAI_AGAIN cdn.playwright.dev\n" + recap,
        opening(first) + "Error: read ECONNRESET\n" + recap,
        opening(first) + "Error: connect ETIMEDOUT 192.0.2.10:443\n" + recap,
    ):
        wait = Mock()
        run = Mock(side_effect=[good, result(1, retryable), good])
        browser(command, run, wait)
        assert run.call_args_list == [setup, get, get] and wait.call_args_list == [call(1)]

    wait = Mock()
    run = Mock(side_effect=[good, *[result(1, temporary)] * 3])
    with expected_error(RuntimeError, match="配布物の取得"):
        browser(command, run, wait)
    assert run.call_args_list == [setup, get, get, get] and wait.call_args_list == [call(1), call(2)]

    for denied in (
        "EAI_AGAIN",
        opening(first) + http(first, 502, "Bad Gateway"),
        temporary.replace(http(first, 502, "Bad Gateway"), http(first, 403, "Forbidden")),
        temporary.replace(http(second, 503, "Service Unavailable"), http(second, 404, "Not Found")),
        temporary.replace("Bad Gateway", "Forbidden and Gateway Timeout"),
        temporary.replace("Bad Gateway", "Bad Gateway\nERROR: audit violation"),
        temporary.replace(first, "https://example.invalid" + path),
        temporary.replace("/1194/", "/9999/"),
        temporary.replace("chromium-linux.zip", "other-artifact-linux.zip"),
        opening(first) + "Error: connect ETIMEDOUT 999.0.0.1:443\n" + recap,
        temporary.replace(http(first, 502, "Bad Gateway"), http(second, 502, "Bad Gateway")),
        temporary + "\nAssertionError: browser test failed after ECONNRESET",
        temporary + "\nERROR: checksum mismatch",
        temporary + "\nError: self-signed certificate",
        temporary + "\nE: package manager error (503 Service Unavailable)",
        temporary.replace(recap, recap.replace("code=1", "code=2")),
    ):
        wait = Mock()
        run = Mock(side_effect=[good, result(1, denied), good])
        with expected_error(RuntimeError, match="配布物の取得"):
            browser(command, run, wait)
        assert run.call_args_list == [setup, get] and not wait.called

    wait = Mock()
    permanent = opening(first) + http(first, 403, "Forbidden") + recap
    run = Mock(side_effect=[good, result(1, temporary), result(1, permanent), good])
    with expected_error(RuntimeError, match="配布物の取得"):
        browser(command, run, wait)
    assert run.call_args_list == [setup, get, get] and wait.call_args_list == [call(1)]

    run, wait = Mock(side_effect=[good, result(0, temporary)]), Mock()
    with expected_error(RuntimeError, match="終了コード"):
        browser(command, run, wait)
    assert run.call_args_list == [setup, get] and not wait.called

    for message in (temporary, "E: temporary failure resolving package source: EAI_AGAIN"):
        wait = Mock()
        run = Mock(return_value=result(1, message))
        with expected_error(RuntimeError, match="OS依存"):
            browser(command, run, wait)
        assert run.call_args_list == [setup] and not wait.called

    for unsupported in (
        [tool, "test", "chromium", "--with-deps"],
        [tool, "install", "firefox", "--with-deps"],
        [tool, "install", "chromium"],
        [str(tmp_path / "playwright"), *command[1:]],
    ):
        wait, run = Mock(), Mock()
        with expected_error(ValueError, match="取得コマンド"):
            browser(unsupported, run, wait)
        assert not run.called and not wait.called


def check_audit_receipts(tmp_path, monkeypatch, expected_error):
    import hashlib
    import runpy
    import sys
    import tomllib

    from packages.tools.ci import dependencies

    root = tmp_path
    monkeypatch.chdir(root)
    original_run = subprocess.run

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=root, text=True).strip()

    git("init", "-q")
    git("config", "user.name", "Fixture")
    git("config", "user.email", "fixture@example.invalid")
    version_by_commit = {}
    for version in ("1", "2"):
        for name, project, _ in dependencies.PROJECTS:
            (root / project).mkdir(parents=True, exist_ok=True)
            (root / project / "pyproject.toml").write_text(
                f'[project]\nname = "{name}-fixture"\nversion = "{version}"\n', encoding="utf-8"
            )
            (root / project / "uv.lock").write_text(
                f'[[package]]\nname = "{name}_sample"\nversion = "{version}"\n'
                '[[package]]\nname = "disabled"\nversion = "9"\n',
                encoding="utf-8",
            )
        git("add", ".")
        git("commit", "-qm", version)
        version_by_commit[version] = git("rev-parse", "HEAD")
    base, head = version_by_commit["1"], version_by_commit["2"]
    monkeypatch.setenv("VERIFIED_COMMIT", head)
    monkeypatch.setenv("AUDIT_BASE", base)
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setattr(sys, "argv", [dependencies.__file__])

    calls = []

    def run(args, **kwargs):
        if args[0] == "git":
            return original_run(args, **kwargs)
        if args[:2] == ["uv", "export"]:
            work, project = kwargs["cwd"], Path(args[args.index("--project") + 1])
            lock = tomllib.loads((work / project / "uv.lock").read_text())["package"]
            package, version = lock[0]["name"], lock[0]["version"]
            label = "head" if work == root else "base"
            calls.append((label, package, version))
            assert "--locked" in args and "--no-header" in args
            if outcome == "export-failure" and work == root and project == Path("."):
                raise subprocess.CalledProcessError(3, args)
            if outcome == "export-mismatch" and work == root and project == Path("."):
                package = "not-in-lock"
            Path(args[-1]).write_text(f"{package}=={version}\ndisabled==9 ; sys_platform == 'fixture-disabled'\n")
            return subprocess.CompletedProcess(args, 0)
        assert args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"]
        assert "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300
        package, version = Path(args[args.index("-r") + 1]).read_text().splitlines()[0].split("==")
        calls.append(("audit", package, version))
        row = {"name": package, "version": version, "vulns": []}
        records = [row]
        status = 0
        if package == "requirements_sample":
            if outcome == "timeout":
                raise subprocess.TimeoutExpired(args, 300)
            if outcome == "missing":
                return subprocess.CompletedProcess(args, 0)
            if outcome in {"vulnerability", "without-fix"}:
                row["vulns"] = [
                    dict(
                        id="FIXTURE-001",
                        fix_versions=["3"] if outcome == "vulnerability" else [],
                        description="DO_NOT_PUBLISH",
                    )
                ]
                status = 1
            if outcome == "malformed":
                row["vulns"] = None
            if outcome == "bad-fixes":
                row["vulns"] = [dict(id="FIXTURE-001", fix_versions="3")]
            if outcome == "different-version":
                row["version"] = "9"
            if outcome == "omitted":
                records = []
            if outcome == "duplicated":
                records.append(dict(row))
            if outcome == "skipped":
                row["skip_reason"] = "DO_NOT_PUBLISH"
        Path(args[-1]).write_text(json.dumps({"dependencies": records, "extra": "DO_NOT_PUBLISH"}))
        return subprocess.CompletedProcess(args, status)

    monkeypatch.setattr(subprocess, "run", run)
    dest = root / "build/dependencies"

    def step():
        runpy.run_path(dependencies.__file__, run_name="__main__")

    outcomes = {
        "clean": "合格",
        "vulnerability": "脆弱性",
        "without-fix": "脆弱性",
        "missing": "取得失敗",
        "timeout": "取得失敗",
        "malformed": "取得失敗",
        "bad-fixes": "取得失敗",
        "different-version": "取得失敗",
        "omitted": "取得失敗",
        "duplicated": "取得失敗",
        "skipped": "取得失敗",
        "export-failure": "取得失敗",
        "export-mismatch": "取得失敗",
    }
    for outcome, expected in outcomes.items():
        calls.clear()
        if expected == "合格":
            step()
        else:
            with expected_error(SystemExit, match="固定依存の監査"):
                step()
        candidate = json.loads((dest / "requirements-result.json").read_text())
        comparison = json.loads((dest / "comparison-result.json").read_text())
        encoder = json.loads((dest / "encoder-result.json").read_text())
        assert candidate["status"] == expected and candidate["commit"] == head
        assert encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"}
        assert comparison["status"] == "復元" and comparison["commit"] == base
        for name, project, _ in dependencies.PROJECTS:
            old = comparison["projects"][name]
            old_hash = hashlib.sha256(
                subprocess.check_output(["git", "show", f"{base}:{(project / 'uv.lock').as_posix()}"])
            ).hexdigest()
            assert old["lock"] == old_hash and old["requirements"]
            assert old["packages"] == {f"{name}-sample": "1"}
        assert ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls
        assert candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest()
        assert len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        )
        artifacts = dest / "requirements.json"
        assert artifacts.exists() == (expected != "取得失敗")
        assert all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json"))
        if expected == "脆弱性":
            audited = json.loads(artifacts.read_text())["dependencies"][0]
            assert audited["name"] == "requirements-sample" and audited["version"] == "2"
            assert audited["vulns"] == [
                dict(id="FIXTURE-001", fix_versions=["3"] if outcome == "vulnerability" else [])
            ]
        elif outcome == "export-failure":
            assert (
                candidate["stage"] == "固定一覧出力"
                and candidate["requirements"] is None
                and candidate["exit"] == 3
            )
        elif outcome in {"missing", "timeout"}:
            assert candidate["error"] == ("TimeoutExpired" if outcome == "timeout" else "FileNotFoundError")

    outcome = "clean"
    monkeypatch.setenv("AUDIT_BASE", "0" * 40)
    with expected_error(SystemExit, match="固定依存の監査"):
        step()
    assert json.loads((dest / "comparison-result.json").read_text())["status"] == "取得失敗"
    monkeypatch.delenv("AUDIT_BASE")
    with expected_error(SystemExit, match="固定依存の監査"):
        step()
    monkeypatch.setenv("GITHUB_EVENT_NAME", "push")
    step()
    assert json.loads((dest / "comparison-result.json").read_text())["status"] == "対象外"
    monkeypatch.setenv("AUDIT_BASE", base)
    monkeypatch.setenv("AUDIT_PREREQUISITES", "false")
    calls.clear()
    with expected_error(SystemExit, match="固定依存の監査"):
        step()
    assert not calls
    for name in ("requirements", "encoder"):
        blocked = json.loads((dest / f"{name}-result.json").read_text())
        assert blocked["status"] == "取得失敗" and blocked["stage"] == "前提条件"
        assert blocked["lock"] and blocked["requirements"] is None
        assert not (dest / f"{name}.json").exists()
    blocked_base = json.loads((dest / "comparison-result.json").read_text())
    assert blocked_base["status"] == "取得失敗" and blocked_base["projects"]["encoder"]["lock"]
    monkeypatch.setenv("AUDIT_PREREQUISITES", "true")
    current_lock = root / "uv.lock"
    current_lock.write_text(current_lock.read_text() + "# Changed outside the audited commit.\n")
    with expected_error(SystemExit, match="固定依存の監査"):
        step()
    failed = json.loads((dest / "requirements-result.json").read_text())
    assert failed["status"] == "取得失敗" and failed["stage"] == "チェックアウト照合"
    assert failed["commit"] == head and failed["lock"] and failed["requirements"] is None


def test_provenance_coverage_gate(tmp_path, expected_error, coverage_samples):
    """配布・公開証跡の照合だけを測り、同じ下限で行・分岐の未達と測定漏れを拒否する。"""
    from packages.tools.testing.provenance_coverage import TARGET, evaluate

    limits = {"line": 90, "branch": 85}
    counts = {"num_statements": 100, "covered_lines": 90, "num_branches": 100, "covered_branches": 85}
    report = {"meta": {"branch_coverage": True}, "files": {TARGET: coverage_samples(counts)}}
    assert evaluate(report, limits, tmp_path) == {
        "line": {"covered": 90, "total": 100, "minimum_percent": 90},
        "branch": {"covered": 85, "total": 100, "minimum_percent": 85},
    }
    for info, reason in (
        ({**report, "meta": {}}, "行と分岐"),
        ({**report, "files": {}}, "一意"),
        ({**report, "files": {"packages/tools/ci/other.py": coverage_samples(counts)}}, "照合ソース"),
        ({**report, "files": {**report["files"], str(tmp_path / TARGET): coverage_samples(counts)}}, "一意"),
    ):
        with expected_error(ValueError, match=reason):
            evaluate(info, limits, tmp_path)
    for change, reason in (
        ({"covered_lines": 89}, "line: 89/100"),
        ({"covered_branches": 84}, "branch: 84/100"),
        ({"num_branches": 0, "covered_branches": 0}, "branch: 0/0"),
    ):
        invalid = {**report, "files": {TARGET: coverage_samples(counts | change)}}
        with expected_error(ValueError, match=reason):
            evaluate(invalid, limits, tmp_path)
    wrong = deepcopy(report)
    wrong["files"][TARGET]["executed_lines"].pop()
    with expected_error(ValueError, match="計測明細と件数"):
        evaluate(wrong, limits, tmp_path)

    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text())["jobs"]
    check = next(
        step["run"] for step in jobs["architecture-tests"]["steps"] if "coverage run" in step.get("run", "")
    )
    combine = next(
        step["run"] for step in jobs["architecture"]["steps"] if "coverage combine" in step.get("run", "")
    )
    assert "coverage run --rcfile" in check and "pytest -q tests/architecture" in check
    assert "architecture_matrix measure" in check and "coverage combine --rcfile" in check
    assert "python -m packages.tools.testing.provenance_coverage" in combine
    assert "architecture_matrix combine" in combine and "--collect-only" in combine
    config = Path("packages/tools/ci/provenance_coverage.ini").read_text()
    assert "branch = True" in config and "subprocess" in config
    assert "relative_files = True" in config


def test_provenance_coverage_archive_rechecks_receipt(tmp_path, expected_error, coverage_samples):
    """独立計測の保存前に元データ・変更版・試行を再照合し、違う結果を証跡に入れない。"""
    from packages.tools.ci.artifact_source import report_sources
    from packages.tools.ci.design_check import INPUTS, copy_inputs
    from packages.tools.testing.provenance_coverage import TARGET, check_receipt, receipt

    code = tmp_path / TARGET
    code.parent.mkdir(parents=True)
    code.write_text("pass\n")
    (tmp_path / "pyproject.toml").write_text("[tool.fumitsugi.coverage]\nline = 90\nbranch = 85\n")
    counts = {"num_statements": 100, "covered_lines": 90, "num_branches": 100, "covered_branches": 85}
    raw = json.dumps({"meta": {"branch_coverage": True}, "files": {TARGET: coverage_samples(counts)}})
    data = raw.encode()
    source = {"repository": "example/fixture", "sha": "a" * 40, "run": "19", "pr": "7", "event": "pull_request"}
    accepted = receipt(data, source, 1, tmp_path)
    check_receipt(json.loads(json.dumps(accepted)), receipt(data, source, 1, tmp_path))

    actual, rebuilt = tmp_path / "actual", tmp_path / "rebuilt"
    actual.mkdir()
    rebuilt.mkdir()
    for name in INPUTS:
        (actual / name).write_text("{}", encoding="utf-8")
    # 生成元で検証した明細と判定を、再生成側にも同じバイト列で渡す。
    inputs = {
        "provenance-coverage-raw.json": data,
        "provenance-coverage.json": (json.dumps(accepted, ensure_ascii=False, indent=2) + "\n").encode(),
        "reachability.json": b'{"source":{"sha":"reachable"}}',
        "pr-impact.json": b'{"source":"impact","full":{"untraced":["unlinked"]}}',
        "native-spreadsheet-browser.json": b'{"source":{"sha":"native-browser"}}',
    }
    for name, contents in inputs.items():
        (actual / name).write_bytes(contents)
    copy_inputs(actual, rebuilt)
    compare(actual, rebuilt)
    for name, contents in inputs.items():
        path = rebuilt / name
        path.write_bytes(contents + b"\n")
        with expected_error(ValueError, match=name):
            compare(actual, rebuilt)
        path.write_bytes(contents)
        missing = actual / name
        missing.unlink()
        fresh = tmp_path / ("missing-" + name)
        fresh.mkdir()
        with expected_error(FileNotFoundError, match=name):
            copy_inputs(actual, fresh)
        missing.write_bytes(contents)
    (actual / "unregistered.json").write_text("{}", encoding="utf-8")
    with expected_error(ValueError, match="unregistered.json"):
        compare(actual, rebuilt)
    for other in (
        receipt(data + b"\n", source, 1, tmp_path),
        receipt(data, source | {"sha": "b" * 40}, 1, tmp_path),
        receipt(data, source | {"run": "20"}, 1, tmp_path),
        receipt(data, source, 2, tmp_path),
        accepted | {"attempt": True},
    ):
        with expected_error(ValueError, match="検証元・試行"):
            check_receipt(accepted, other)
    code.write_text("value = 1\n")
    with expected_error(ValueError, match="検証元・試行"):
        check_receipt(accepted, receipt(data, source, 1, tmp_path))
    with expected_error(ValueError, match="試行番号"):
        receipt(data, source, 0, tmp_path)

    producers = {
        key: {"result": "success", "outputs": {"artifact": str(i), "digest": "a" * 64, "attempt": "1"}}
        for i, key in enumerate(("acceptance", "distribution", "scale", "architecture", "replay", "references"), 1)
    }
    selected = report_sources(producers, 2)
    assert selected["provenance_coverage"] == producers["architecture"]["outputs"]
    assert selected["tools_cli_coverage"] == producers["replay"]["outputs"]
    assert selected["reachability"] == producers["references"]["outputs"]
    assert "pr_impact" not in selected  # 旧形式の参照互換
    with expected_error(ValueError, match="PR影響証跡の生成元が不足"):
        report_sources(producers, 2, require_pr_impact=True)
    modern = deepcopy(producers)
    modern["references"]["outputs"].update(attempt="2", impact_artifact="88", impact_digest="b" * 64)
    selected_modern = report_sources(modern, 2, require_pr_impact=True)
    assert selected_modern["pr_impact"] == {"artifact": "88", "digest": "b" * 64, "attempt": "2"}
    assert selected_modern["reachability"] == {"artifact": "6", "digest": "a" * 64, "attempt": "2"}
    for field in ("impact_artifact", "impact_digest"):
        missing_impact = deepcopy(modern)
        del missing_impact["references"]["outputs"][field]
        with expected_error(ValueError, match="PR影響証跡の生成元が不足"):
            report_sources(missing_impact, 2, require_pr_impact=True)
    for edits, message in (
        ({"attempt": "1"}, "過去試行"),
        ({"impact_artifact": "6"}, "重複"),
        ({"impact_digest": "a" * 64}, "ハッシュが重複"),
        ({"impact_digest": "bad"}, "ハッシュ不正"),
    ):
        invalid_impact = deepcopy(modern)
        invalid_impact["references"]["outputs"].update(edits)
        with expected_error(ValueError, match=message):
            report_sources(invalid_impact, 2, require_pr_impact=True)
    assert set(selected["jobs"]) == {"acceptance", "distribution", "scale"}
    for missing in ("architecture", "replay"):
        with expected_error(ValueError, match="独立計測の生成元が不足"):
            report_sources({key: job for key, job in producers.items() if key != missing}, 2)
    invalid = deepcopy(producers)
    invalid["replay"]["outputs"]["artifact"] = invalid["architecture"]["outputs"]["artifact"]
    with expected_error(ValueError, match="独立計測の生成元が重複"):
        report_sources(invalid, 2)
    with expected_error(ValueError, match="到達性の生成元が不足"):
        report_sources({key: job for key, job in producers.items() if key != "references"}, 2)
    for edits, msg in (({"artifact": "2"}, "重複"), ({"attempt": "3"}, "別試行"), ({"digest": ""}, "ハッシュ")):
        invalid = deepcopy(producers)
        invalid["architecture"]["outputs"].update(edits)
        with expected_error(ValueError, match=msg):
            report_sources(invalid, 2)

    for edits, msg in (({"artifact": "4"}, "重複"), ({"attempt": "3"}, "別試行"), ({"digest": ""}, "ハッシュ")):
        invalid = deepcopy(producers)
        invalid["references"]["outputs"].update(edits)
        with expected_error(ValueError, match=msg):
            report_sources(invalid, 2)
    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text())["jobs"]
    reports = jobs["reports"]
    assert {"architecture", "references"} <= set(reports["needs"])
    assert jobs["references"]["outputs"]["artifact"] == "${{ steps.reachability_upload.outputs.artifact-id }}"
    reference_download = [
        step["with"]
        for step in reports["steps"]
        if step.get("with", {}).get("artifact-ids") == "${{ needs.references.outputs.artifact }}"
    ]
    assert len(reference_download) == 1 and reference_download[0]["digest-mismatch"] == "error"
    reference_check = next(
        step for step in reports["steps"] if "packages.tools.ci.reachability" in step.get("run", "")
    )
    assert reference_check["env"]["PRODUCER_ATTEMPT"] == "${{ needs.references.outputs.attempt }}"
    assert reference_check["run"].index("--check-attempt") < reference_check["run"].index("cp --")
    assert jobs["references"]["outputs"]["impact_artifact"] == "${{ steps.impact_upload.outputs.artifact-id }}"
    impact_download = [
        step["with"]
        for step in reports["steps"]
        if step.get("with", {}).get("artifact-ids") == "${{ needs.references.outputs.impact_artifact }}"
    ]
    assert len(impact_download) == 1 and impact_download[0]["digest-mismatch"] == "error"
    assert impact_download[0]["path"] != reference_download[0]["path"]
    impact_check = next(step for step in reports["steps"] if "impact-readback" in step.get("run", ""))
    assert impact_check["env"] == reference_check["env"]
    assert impact_check["run"].index("--check-attempt") < impact_check["run"].index("cp --")
    assert any(step.get("env", {}).get("PR_IMPACT_PRODUCER_REQUIRED") == "1" for step in reports["steps"])
    assert jobs["architecture"]["outputs"]["artifact"] == "${{ steps.coverage_upload.outputs.artifact-id }}"
    downloaded = [
        step["with"]
        for step in reports["steps"]
        if step.get("with", {}).get("artifact-ids") == "${{ needs.architecture.outputs.artifact }}"
    ]
    assert len(downloaded) == 1 and downloaded[0]["digest-mismatch"] == "error"
    step = next(step for step in reports["steps"] if "provenance_coverage" in step.get("run", ""))
    assert step["env"]["PRODUCER_ATTEMPT"] == "${{ needs.architecture.outputs.attempt }}"
    assert step["run"].index("--check-attempt") < step["run"].index("cp --")
    assert step["run"].count("provenance-coverage-raw.json") == 2


def test_tools_cli_coverage_receipt(tmp_path, coverage_samples, expected_error, monkeypatch):
    """実CLIの各局面の文脈・実行位置・同版を独立照合し、別領域での相殺や子プロセスの欠測を拒否する。"""
    from copy import deepcopy

    from packages.tools.testing.tools_cli_coverage import (
        INPUTS,
        TARGETS,
        TEXT,
        TEXT_CASES,
        VERSION,
        aggregate,
        hashes,
        text_cases,
        verify_receipt,
    )

    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    for name in INPUTS:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        contents = "[tool.fumitsugi.coverage]\nline = 90\nbranch = 85\n" if name == "pyproject.toml" else "pass\n"
        path.write_text(contents)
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
    source = {"repository": "example/fixture", "sha": sha, "run": "11", "event": "pull_request", "pr": "5"}
    limits = {"line": 90, "branch": 85}
    counts = dict(num_statements=100, num_branches=100, covered_lines=90, covered_branches=85)

    def raw(context, target, values):
        row = coverage_samples(values)
        row["contexts"] = {str(line): [context] for line in row["executed_lines"]}
        return {"meta": {"branch_coverage": True}, "files": {target: row}}

    stages = {context: raw(context, target, counts) for context, target in TARGETS.items()}
    accepted = {
        "source": source,
        "attempt": 1,
        "base": sha,
        "hashes": hashes(tmp_path, sha),
        "version": {"previous": sha, "current": sha, "revisions": 3, "sequence": 7, "attachment": "verified"},
        "text": {
            context: {"status": status, "diagnostics": sorted(reasons)}
            for context, (status, reasons) in TEXT_CASES.items()
        },
        "stages": stages,
        "coverage": aggregate(stages, limits),
    }
    result = verify_receipt(accepted, tmp_path, source, 1)
    assert result[TEXT]["line"] == {"covered": 90, "total": 100, "minimum": 90}
    assert result[VERSION]["branch"] == {"covered": 85, "total": 100, "minimum": 85}
    with expected_error(ValueError, match="照合先SHA"):
        hashes(tmp_path, "0" * 40)
    child = "version-01-new-create"
    unmeasured = deepcopy(accepted)
    unmeasured["stages"][child]["meta"]["branch_coverage"] = False
    with expected_error(ValueError, match="分岐計測がありません"):
        verify_receipt(unmeasured, tmp_path, source, 1)
    missing = deepcopy(accepted)
    del missing["stages"][child]
    with expected_error(ValueError, match="局面が不足"):
        verify_receipt(missing, tmp_path, source, 1)
    wrong_context = deepcopy(accepted)
    wrong_context["stages"][child]["files"][VERSION]["contexts"]["1"] = ["version-main"]
    with expected_error(ValueError, match="実行文脈が一致しません"):
        verify_receipt(wrong_context, tmp_path, source, 1)
    wrong_source = deepcopy(accepted)
    wrong_source["stages"][child]["files"] = {TEXT: wrong_source["stages"][child]["files"][VERSION]}
    with expected_error(ValueError, match="網羅率ファイル欠落"):
        verify_receipt(wrong_source, tmp_path, source, 1)
    wrong_denominator = deepcopy(accepted)
    wrong_denominator["stages"][child] = raw(child, VERSION, counts | {"num_branches": 101})
    with expected_error(ValueError, match="分母・除外が異なります"):
        verify_receipt(wrong_denominator, tmp_path, source, 1)
    low = {
        context: raw(
            context,
            target,
            counts | ({"covered_branches": 84} if target == VERSION else {"covered_branches": 100}),
        )
        for context, target in TARGETS.items()
    }
    with expected_error(ValueError, match="version_compatibility.py branch: 84/100"):
        aggregate(low, limits)
    wrong_result = deepcopy(accepted)
    wrong_result["version"]["revisions"] = 2
    with expected_error(ValueError, match="版互換CLIの操作結果"):
        verify_receipt(wrong_result, tmp_path, source, 1)
    wrong_text = deepcopy(accepted)
    wrong_text["text"]["text-invalid"]["status"] = 0
    with expected_error(ValueError, match="Git検査CLIの判定"):
        verify_receipt(wrong_text, tmp_path, source, 1)
    changed = deepcopy(accepted)
    changed["coverage"][TEXT]["line"]["covered"] = 100
    with expected_error(ValueError, match="集計値と明細"):
        verify_receipt(changed, tmp_path, source, 1)
    with expected_error(ValueError, match="検査元または試行"):
        verify_receipt(accepted, tmp_path, source, 2)
    (tmp_path / TEXT).write_text("changed = 1\n")
    with expected_error(ValueError, match="確定コミットと実CLI入力"):
        verify_receipt(accepted, tmp_path, source, 1)

    # 子プロセスの応答受領に同じ判定器を使い、成功・拒否の誤採用を別々に拒否する。
    for label, status, stdout, stderr in (
        ("status", 1, "", ""),
        ("stdout", 0, "予期しない出力", ""),
        ("diagnostic", 0, "", "予期しない診断\n"),
    ):
        directory = tmp_path / label
        directory.mkdir()

        def child_result(args, **kwargs):
            assert "--context=text-checkout" in args and kwargs["capture_output"]
            return subprocess.CompletedProcess(args, status, stdout=stdout, stderr=stderr)

        with monkeypatch.context() as patch:
            patch.setattr(subprocess, "run", child_result)
            with expected_error(ValueError, match="text-checkout: CLIの判定が一致しません"):
                text_cases(tmp_path, directory)

    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text())["jobs"]
    replay = jobs["replay"]
    assert any("tools_cli_coverage --base" in step.get("run", "") for step in replay["steps"])
    reports = jobs["reports"]
    assert "replay" in reports["needs"]
    [download] = [
        step["with"]
        for step in reports["steps"]
        if step.get("with", {}).get("artifact-ids") == "${{ needs.replay.outputs.artifact }}"
    ]
    assert download["digest-mismatch"] == "error"
    step = next(step for step in reports["steps"] if "tools_cli_coverage --report" in step.get("run", ""))
    assert step["env"]["PRODUCER_ATTEMPT"] == "${{ needs.replay.outputs.attempt }}"
    assert step["run"].index("--check-attempt") < step["run"].index("cp --")


@pytest.mark.parametrize("metric,covered", [("line", 89), ("branch", 84)])
@pytest.mark.parametrize(
    "package,target",
    [
        ("backend", "packages/backend/src/reviews.py"),
        ("frontend", "packages/frontend/src/web_app/actions/markdown_import.py"),
        ("tools", "packages/tools/testing/coverage_gate.py"),
    ],
)
def test_independent_unit_coverage_cannot_be_offset(
    coverage_samples, expected_error, metric, covered, package, target
):
    """同じパッケージが合格しても、規程判定・文書取込み・網羅率検査器の単体計測が下限未満・未取得なら拒否する。"""
    from packages.tools.testing.coverage_gate import UNIT_PACKAGES, verify_measurements

    limits = {"line": 90, "branch": 85}
    totals = dict(num_statements=100, num_branches=100, covered_lines=100, covered_branches=100)
    files = {prefix + "enough.py": coverage_samples(totals) for prefix in UNIT_PACKAGES.values()}
    counts = totals | {f"covered_{'lines' if metric == 'line' else 'branches'}": covered}
    files[target] = coverage_samples(counts)
    expected = set(files)
    report = {"meta": {"branch_coverage": True}, "files": files}
    assert verify_measurements(report, limits, expected, is_unit=True)[package][metric] == (100 + covered, 200)
    with expected_error(ValueError, match=rf"{Path(target).stem}\.py {metric}: {covered}/100"):
        verify_measurements(report, limits, expected, independent={target}, is_unit=True)
    files[target] = coverage_samples(totals | dict(covered_lines=90, covered_branches=85))
    assert verify_measurements(report, limits, expected, independent={target}, is_unit=True)[package][
        "branch"
    ] == (
        185,
        200,
    )
    # 対象パッケージそのものの不足は独立対象を指定しなくても拒否する。
    files[UNIT_PACKAGES[package] + "enough.py"] = coverage_samples(counts)
    files[target] = coverage_samples(counts)
    with expected_error(ValueError, match=rf"{package} {metric}"):
        verify_measurements(report, limits, expected, is_unit=True)
    files[UNIT_PACKAGES[package] + "enough.py"] = coverage_samples(totals)
    del files[target]
    with expected_error(ValueError, match="独立単体計測の対象がありません"):
        verify_measurements(report, limits, set(files), independent={target}, is_unit=True)
    del files[UNIT_PACKAGES[package] + "enough.py"]
    with expected_error(ValueError, match=f"{package}: 測定値がありません"):
        verify_measurements(report, limits, set(files), is_unit=True)
    files[UNIT_PACKAGES[package] + "enough.py"] = coverage_samples(totals)
    files["packages/model/encoder/handler.py"] = coverage_samples(totals)
    with expected_error(ValueError, match="単体パッケージの計測範囲外: packages/model/encoder/handler.py"):
        verify_measurements(report, limits, set(files), is_unit=True)

    # 同一の計測原本に複数の下限違反があれば最初の1件だけで停止しない。
    # 合格基準は不変で、合格ファイル・パッケージを不足として表示しない。
    from packages.tools.testing.coverage_gate import require_floors

    backend = "packages/backend/src/reviews.py"
    frontend = "packages/frontend/src/web_app/actions/markdown_import.py"
    files = {prefix + "enough.py": coverage_samples(totals) for prefix in UNIT_PACKAGES.values()}
    files[backend] = coverage_samples(totals | dict(covered_lines=79, covered_branches=69))
    files[frontend] = coverage_samples(totals | dict(covered_lines=89, covered_branches=84))
    with expected_error(ValueError) as caught:
        verify_measurements(
            {"meta": {"branch_coverage": True}, "files": files},
            limits,
            set(files),
            independent={backend, frontend},
            is_unit=True,
        )
    assert str(caught.value).splitlines() == [
        "backend line: 179/200 が 90％を下回っています。",
        "backend branch: 169/200 が 85％を下回っています。",
        f"{backend} line: 79/100 が 90％を下回っています。",
        f"{backend} branch: 69/100 が 85％を下回っています。",
        f"{frontend} line: 89/100 が 90％を下回っています。",
        f"{frontend} branch: 84/100 が 85％を下回っています。",
    ]
    require_floors("fixture", {"line": (90, 100), "branch": (85, 100)}, limits)
    with expected_error(ValueError) as single:
        require_floors("fixture", {"line": (89, 100), "branch": (85, 100)}, limits)
    assert str(single.value) == "fixture line: 89/100 が 90％を下回っています。"
    with expected_error(ValueError) as both:
        require_floors("fixture", {"line": (0, 0), "branch": (84, 100)}, limits)
    assert str(both.value).splitlines() == [
        "fixture line: 測定の分母がありません。",
        "fixture branch: 84/100 が 85％を下回っています。",
    ]


def test_registered_branchless_unit(tmp_path, monkeypatch, expected_error, coverage_samples):
    """明示登録した分岐なし正本だけを実Coverage.pyと静的解析で照合し、C0不足・偽の0分岐・欠落を拒む。"""
    import hashlib
    import os
    import subprocess
    import sys
    from copy import deepcopy

    from packages.tools.testing.coverage_gate import (
        UNIT_PACKAGES,
        branchless_receipt,
        branchless_receipts,
        branchless_unit_files,
        verify_measurements,
    )

    monkeypatch.chdir(tmp_path)
    path = "packages/agent/src/fixture.py"
    file = Path(path)
    file.parent.mkdir(parents=True)
    original = "def identity(value):\n    return value\nvalue = identity(3)\n"
    file.write_text(original)
    module = "packages.agent.src.fixture"
    reason = "候補値の写像。条件分岐は委譲先で検査する。"
    config = '[tool.fumitsugi.unit]\nmodules = ["' + module + '"]\n'
    config_path = Path("pyproject.toml")
    valid_config = config + 'branchless = { "' + module + '" = "' + reason + '" }\n'
    config_path.write_text(valid_config)
    registered = branchless_unit_files()
    assert registered == {path: reason}
    for invalid in (
        config + "branchless = []\n",
        config + 'branchless = { "' + module + '" = "" }\n',
        config + 'branchless = { "packages.agent.src.elsewhere" = "理由" }\n',
    ):
        config_path.write_text(invalid)
        with expected_error(ValueError):
            branchless_unit_files()
    config_path.write_text(valid_config)
    config_path.write_text(config)
    assert branchless_unit_files() == {}
    config_path.write_text(valid_config)

    # 外側の独立単体計測を変更せず、別プロセスの実Coverage.pyから当該ソースの行・分岐明細を得る。
    env = {key: value for key, value in os.environ.items() if not key.startswith(("COV_CORE_", "COVERAGE_"))}
    env["COVERAGE_FILE"] = str(tmp_path / "branchless.cov")
    subprocess.run([sys.executable, "-m", "coverage", "run", "--branch", path], env=env, check=True)
    subprocess.run([sys.executable, "-m", "coverage", "json", "-o", "branchless.json"], env=env, check=True)
    measurement = json.loads(Path("branchless.json").read_text())["files"][path]
    assert measurement["summary"]["num_branches"] == 0 and measurement["summary"]["covered_lines"] == 3
    totals = dict(num_statements=100, covered_lines=100, num_branches=100, covered_branches=100)
    files = {prefix + "enough.py": coverage_samples(totals) for prefix in UNIT_PACKAGES.values()}
    files[path] = measurement
    limits = {"line": 90, "branch": 85}
    report = {"meta": {"branch_coverage": True}, "files": files}
    independent = {path}
    result = verify_measurements(
        report, limits, set(files), independent=independent, branchless=registered, is_unit=True
    )
    assert result["agent"] == {"line": (103, 103), "branch": (100, 100)}
    proof = branchless_receipts(report, registered)[path]
    assert proof == {
        "source_sha256": hashlib.sha256(file.read_bytes()).hexdigest(),
        "reason": reason,
        "line": [3, 3],
        "branch": [0, 0],
    }
    with expected_error(ValueError, match="分母がありません"):
        verify_measurements(report, limits, set(files), independent=independent, is_unit=True)
    with expected_error(ValueError, match="明示登録"):
        verify_measurements(report, limits, set(files), independent=set(), branchless=registered, is_unit=True)
    with expected_error(ValueError, match="明示登録"):
        verify_measurements(report, limits, set(files), independent=independent, branchless=registered)
    agent_path = UNIT_PACKAGES["agent"] + "enough.py"
    other = files.pop(agent_path)
    with expected_error(ValueError, match="agent branch: 測定の分母"):
        verify_measurements(
            report, limits, set(files), independent=independent, branchless=registered, is_unit=True
        )
    files[agent_path] = other
    missing = deepcopy(measurement)
    missing["executed_lines"].remove(2)
    missing["missing_lines"].append(2)
    missing["summary"]["covered_lines"] = 2
    files[path] = missing
    with expected_error(ValueError, match="fixture.py line: 2/3"):
        verify_measurements(
            report, limits, set(files), independent=independent, branchless=registered, is_unit=True
        )
    fake = deepcopy(measurement)
    fake["executed_lines"][-1] = 900
    with expected_error(ValueError, match="実行明細が不一致"):
        branchless_receipt(path, fake, reason)
    fake = deepcopy(measurement)
    fake["excluded_lines"] = [900]
    with expected_error(ValueError, match="実行明細が不一致"):
        branchless_receipt(path, fake, reason)
    fake = deepcopy(measurement)
    fake["executed_branches"] = [[1, 2]]
    fake["summary"].update(covered_branches=1, num_branches=1)
    with expected_error(ValueError, match="実行明細が不一致"):
        branchless_receipt(path, fake, reason)
    for changed in ("if allowed:\n    value = 3\n", "values = [v for v in (1,2) if v]\n"):
        file.write_text(changed)
        with expected_error(ValueError, match="条件・制御分岐"):
            branchless_receipt(path, measurement, reason)
    file.write_text("def unfinished(\n")
    with expected_error(ValueError, match="正本を解析"):
        branchless_receipt(path, measurement, reason)
    file.unlink()
    with expected_error(ValueError, match="正本を解析"):
        branchless_receipt(path, measurement, reason)
    file.write_text(original)
    with expected_error(ValueError, match="理由がありません"):
        branchless_receipt(path, measurement, "")
    del files[path]
    with expected_error(ValueError, match="独立単体計測の対象がありません"):
        verify_measurements(
            report, limits, set(files), independent=independent, branchless=registered, is_unit=True
        )
    files[path] = measurement
    assert branchless_receipt(path, measurement, reason) == proof


def test_coverage_inventory(expected_error):
    """配布対象の欠測と定数・自己比較・明らかに到達しない検査式を拒み、期待例外を区別する。"""
    from packages.tools.testing.coverage_gate import check_assertions, inventory

    for source, reason in (
        ("assert True", "定数の検査"),
        ("assert x == x", "自己比較"),
        ("assert item.name==item.name", "自己比較"),
        ("assert not (current is not current)", "自己比較"),
        ("assert not (row.key != row.key)", "自己比較"),
        ("assert not not (current == current)", "自己比較"),
        ("assert not (current is not current or False)", "自己比較"),
        ("assert not (state != state if True else active)", "自己比較"),
        ("assert x == x == x", "自己比較"),
        ("assert x is x is x", "自己比較"),
        ("assert True and state == state", "自己比較"),
        ("assert key is key and (1 < 2)", "自己比較"),
        ("assert observed or True", "定数の検査"),
        ("assert not (observed and False)", "定数の検査"),
        ("assert (value == expected) or True", "定数の検査"),
        ("assert [0]", "定数の検査"),
        ("assert (ready, '未完了')", "定数の検査"),
        ("assert (value == expected, '未完了')", "定数の検査"),
        ("assert [not disabled]", "定数の検査"),
        ("assert (state is None,)", "定数の検査"),
        ("assert None is not False", "定数の検査"),
        ("assert True is True", "定数の検査"),
        ("assert f'ok'", "定数の検査"),
        ("assert state == state or False", "自己比較"),
        ("assert x is x or y == y", "自己比較"),
        ("assert True and (state == state or False)", "自己比較"),
        ("assert actual == actual if True else ready", "自己比較"),
        ("assert ready if 3 < 1 else actual == actual", "自己比較"),
        ("for index in '':\n    assert index >= 0", "到達しない検査式: 2"),
        ("assert [enabled]", "定数の検査"),
        ("assert -1", "定数の検査"),
        ("assert +2", "定数の検査"),
        ("assert -2 < -1", "定数の検査"),
        ("assert 1 + 1 == 2", "定数の検査"),
        ("assert not (2 - 2)", "定数の検査"),
        ("assert 3 * (2 + 1)", "定数の検査"),
        ("assert 5 / 2 == 2.5", "定数の検査"),
        ("assert state == state or 2 % 2", "自己比較"),
        ("if 6 // 2 < 0:\n    assert observed", "到達しない検査式: 2"),
        ("assert 7 in (2, 7)", "定数の検査"),
        ("assert 'closed' not in {'open'}", "定数の検査"),
        ("assert result if False else True", "定数の検査"),
        ("assert True if 1 < 2 else observe()", "定数の検査"),
        ("assert (0,)", "定数の検査"),
        ("assert {0}", "定数の検査"),
        ("assert {'field': 0}", "定数の検査"),
        ("if observed or True:\n    observe()\nelse:\n    assert fallback", "到達しない検査式: 4"),
        ("assert not False", "定数の検査"),
        ("assert 40 < 45", "定数の検査"),
        ("assert 45 >= 40", "定数の検査"),
        ("assert 5 > 2", "定数の検査"),
        ("assert 'open' != 'closed'", "定数の検査"),
        ("assert 0 < 1 <= 1", "定数の検査"),
        ("if 7 < 3:\n    assert observed", "到達しない検査式: 2"),
        ("if 1 == 1:\n    observe()\nelse:\n    assert observed", "到達しない検査式: 4"),
        ("assert True or observe()", "定数の検査"),
        ("assert (False and observe()) or True", "定数の検査"),
        ("assert (0 or not None) and 'enabled'", "定数の検査"),
        ("if False:\n    assert observed == expected", "到達しない検査式: 2"),
        ("if True:\n    observe()\nelse:\n    assert observed", "到達しない検査式: 4"),
        ("while False:\n    assert observed", "到達しない検査式: 2"),
        ("for record in []:\n    assert record.ready", "到達しない検査式: 2"),
        ("for key in ():\n    assert lookup(key)", "到達しない検査式: 2"),
        ("if not -1:\n    assert observed", "到達しない検査式: 2"),
        ("while True:\n    break\nelse:\n    assert observed", "到達しない検査式: 4"),
        ("def test_route():\n    return\n    assert observed", "到達しない検査式: 3"),
        ("for row in rows:\n    continue\n    if row:\n        assert row.valid", "到達しない検査式: 4"),
        ("def test_error():\n    raise ValueError()\n    assert observed", "到達しない検査式: 3"),
        (
            "def test_branches():\n    if flag:\n        return\n    else:\n        raise ValueError()\n    assert observed",
            "到達しない検査式: 6",
        ),
        (
            "for value in values:\n    if value:\n        break\n    else:\n        continue\n    assert observed",
            "到達しない検査式: 6",
        ),
        ("def test_constant():\n    if 3 < 5:\n        return\n    assert observed", "到達しない検査式: 4"),
        (
            "def test_else():\n    if False:\n        observe()\n    else:\n        return\n    assert observed",
            "到達しない検査式: 6",
        ),
    ):
        with expected_error(ValueError, match=reason):
            check_assertions(source)
    for source in (
        "with pytest.raises(ValueError): parse('bad')",
        "with pytest.raises(AssertionError): assert False",
        "assert observe() or True",
        "assert item.value or True",
        "assert [observe()]",
        "assert (observe(), '結果')",
        "assert (observe() == expected, '結果')",
        "assert [not observe()]",
        "assert f'{message}'",
        "assert value or False",
        "assert current == current or observed",
        "assert actual == actual if enabled else ready",
        "with pytest.raises(AssertionError): assert None is True",
        "with pytest.raises(AssertionError): assert 1 is None",
        "with pytest.raises(TypeError):\n    for item in None:\n        assert item",
        "for value in 'ok':\n    assert observed",
        "assert [*values]",
        "assert not -observed",
        "assert measured + 1 == 2",
        "assert 3 * observed",
        "with pytest.raises(TypeError): assert 'a' - 1",
        "with pytest.raises(ZeroDivisionError): assert 1 / 0",
        "with pytest.raises(ZeroDivisionError): assert 1 % 0 == 1",
        "with pytest.raises(AssertionError): assert 2 - 2",
        "with pytest.raises(AssertionError): assert 1 + 1 == 3",
        "with pytest.raises(ValueError): assert 1 << -1",
        "assert 7 in observed",
        "assert value not in {0, 1}",
        "assert True if disabled else observed",
        "assert observed if True else False",
        "assert current == current and observed",
        "assert current is current and observed == expected",
        "for row in []:\n    observe()\nelse:\n    assert fallback",
        "for row in [0]:\n    assert not row\nelse:\n    assert saved",
        "with pytest.raises(TypeError): assert 0 in 2",
        "with pytest.raises(AssertionError): assert None is False",
        "with pytest.raises(AssertionError): assert -1 > 0",
        "assert observed or fallback",
        "assert {} or observed",
        "assert x == x == expected",
        "assert observe() == observe()",
        "assert not (fetch() != fetch())",
        "assert not (actual is not expected)",
        "assert not (current != current or failed)",
        "with pytest.raises(AssertionError): assert not (state is state)",
        "with pytest.raises(AssertionError): assert state != state",
        "assert 7 > observed",
        "assert observed is not None",
        "with pytest.raises(TypeError): assert 'incompatible' < 2",
        "with pytest.raises(AssertionError): assert 3 < 0",
        "assert (not False) and observed",
        "assert not (observed or False)",
        "assert True and observed == expected",
        "if enabled:\n    assert observed\nelse:\n    assert fallback",
        "while False:\n    observe()\nelse:\n    assert fallback",
        "def test_scope():\n    if disabled:\n        return\n    assert observed",
        "def test_return_else():\n    if disabled:\n        observe()\n    else:\n        return\n    assert observed",
        "def test_inner_branch():\n    if disabled:\n        if deferred:\n            return\n    else:\n        return\n    assert observed",
        "def test_sleep():\n    if False:\n        return\n    else:\n        observe()\n    assert observed",
        "def test_finally():\n    try:\n        return\n    finally:\n        assert observed",
        "with expected_error(ValueError):\n    raise ValueError()\nassert observed",
    ):
        check_assertions(source)
    for path in sorted([*Path("tests").rglob("test_*.py"), *Path("packages").glob("*/tests/**/test_*.py")]):
        try:
            check_assertions(path.read_text())
        except ValueError as error:
            raise ValueError(f"{path}: {error}") from error
    counts = dict(num_statements=100, num_branches=100, covered_lines=90, covered_branches=85)
    sources = {"a.py": {"summary": counts}}
    inventory(sources, {"a.py"})
    with expected_error(ValueError):
        inventory(sources, {"a.py", "b.py"})
    counts["covered_branches"] = 101
    with expected_error(ValueError):
        inventory(sources, {"a.py"})
    assert "b.py" not in sources


def test_requirement_catalog(expected_error):
    """型付き要求から全条件を復元し、重複、複合、空の観測点と理由のない廃止を検出する。"""
    from packages.tools.ci.objectives import CATALOG
    from packages.tools.ci.registry import REGISTRY, catalog, distinct, read_catalog

    assert read_catalog(CATALOG.read_text()) == catalog()
    first = REGISTRY[0]
    assert all(row.actor and row.term and row.prerequisite for row in REGISTRY)
    from packages.tools.ci.gates import reason_changed

    old = catalog([first])
    # CSVやJSONへ退避した正本でも廃止理由と代替条件が失われない。
    retired = catalog(
        [
            first._replace(
                conditions=[["PUB-001", None], ["PUB-999", "test_new"]],
                retirements=(("PUB-001", "承認の用語を更新", "PUB-999"),),
            )
        ]
    )
    assert retired["PUB"]["retired"] == {"PUB-001": {"reason": "承認の用語を更新", "alternative": "PUB-999"}}
    assert read_catalog(json.dumps(retired)) == retired
    with expected_error(ValueError, match="重複または空"):
        catalog([first, first])
    distinct(("公開版を読む。", "拒否した版を読まない。"))
    for field in ("actor", "term", "meaning", "prerequisite"):
        updated = catalog([first._replace(**{field: "変更した定義"})])
        assert updated[first.key][field] == "変更した定義"
        with expected_error(ValueError, match="受入変更理由"):
            reason_changed(old, updated, "")
        reason_changed(old, updated, "受入変更理由：役割や業務前提の変更を受入検査に反映する。")
    for invalid in [
        first._replace(conditions=[["PUB-001", ""]]),
        first._replace(conditions=[["PUB-001", None]]),
        first._replace(conditions=[["PUB-001", None]], retirements=(("PUB-001", "", "代替"),)),
    ]:
        with expected_error(ValueError):
            catalog([invalid])
    for texts in [("入力する。", "入力する"), ("保存する。また、編集する。",)]:
        with expected_error(ValueError):
            distinct(texts)


def test_rule_inventory(expected_error):
    """開発規則の検査先と実行を確認し、規則番号や理由のない抑止、合格扱いの未実行を拒否する。"""
    import subprocess

    from packages.tools.ci.assurance import RULES, rules, suppressions

    for name in subprocess.check_output(["git", "ls-files", "packages", "tests"], text=True).splitlines():
        if name.endswith(".py"):
            suppressions(Path(name).read_text())
    suppressions("x=1 # noqa: F401 # 外部に再公開するため")
    for bad in ["# noqa", "# type: ignore", "# noqa: F401"]:
        with expected_error(ValueError):
            suppressions(bad)
    results = {
        r.identifier: dict(test=r.test, status="合格", cases=[dict(result="合格", item="item")]) for r in RULES
    }
    assert len(list(rules(results))) == len(RULES)
    results[RULES[0].identifier]["cases"] = []
    with expected_error(ValueError):
        list(rules(results))
    with expected_error(ValueError):
        list(rules({}))


def test_replay_order(expected_error):
    """各公開操作の中断・逆順・重複と、認可の未知操作、古い所属と権限拡大を検出する。"""
    from packages.tools.testing.authorization_cases import permitted
    from packages.tools.testing.publication_replay import CASES, verify_steps

    for name, steps in CASES.items():
        verify_steps(name, steps)
        for invalid in (steps[:-1], steps[::-1], steps + steps):
            with expected_error(ValueError):
                verify_steps(name, invalid)
    assert not permitted("owner", "granted", "unknown")
    assert not permitted("owner", "draft", "publish_vote")
    assert permitted("reader", "granted", "attachment")
    assert not permitted("reader", "removed", "attachment")


def test_requirement_history(expected_error, tmp_path, monkeypatch):
    """第一親から形式仕様・DB移行・永続ストレージ配備・非掲載経路の検査先をたどり、履歴欠損と行移動を区別する。"""
    from packages.tools.ci.history import module, test_fingerprints, transition

    old = {"PUB-001": ("test_save", "a.py::test_save", "body")}
    assert list(transition(old, old)) == []
    assert list(transition({}, old)) == [("PUB-001", "追加", "a.py::test_save")]
    assert list(transition(old, {"PUB-001": ("test_save", "b.py::test_save", "body")})) == [
        ("PUB-001", "変更", "b.py::test_save")
    ]
    with expected_error(ValueError):
        list(transition(old, {"PUB-001": ("test_delete", "b.py::test_delete", "body")}))

    files = {
        "tests/test_sample.py": "from tests.helpers import helper as call\ndef test_save(store): return call(store)\n"
        "def test_other(): return 1",
        "tests/helpers.py": "def helper(x): return nested(x)\ndef nested(x): return x * 2",
        "tests/conftest.py": "import pytest\n@pytest.fixture\ndef store(): return 1",
    }

    def changes(path, source):
        modified = {**files, path: source}
        old_hash = test_fingerprints(files, load=module)
        new_hash = test_fingerprints(modified, load=module)
        return {name for name in old_hash if old_hash[name] != new_hash[name]}

    assert changes("tests/helpers.py", files["tests/helpers.py"].replace("* 2", "* 3")) == {"test_save"}
    assert changes("tests/conftest.py", files["tests/conftest.py"].replace("return 1", "return 2")) == {
        "test_save"
    }
    assert not changes("tests/helpers.py", "\n" + files["tests/helpers.py"])

    check_history_fixture(tmp_path, monkeypatch, expected_error)


def check_history_fixture(root, monkeypatch, expected_error):
    from packages.tools.ci.history import history

    def command(*args):
        return subprocess.check_output(["git", *args], text=True).strip()

    def commit(subject):
        command("add", ".")
        command("commit", "-qm", subject)
        return command("rev-parse", "HEAD")

    working = root / "history"
    working.mkdir()
    monkeypatch.chdir(working)
    command("init", "-qb", "main")
    command("config", "user.name", "Synthetic")
    command("config", "user.email", "synthetic@example.test")
    Path("README.md").write_text("Synthetic root\n", encoding="utf-8")
    initial = commit("Initial import")
    registry = Path("packages/tools/ci/conditions.json")
    registry.parent.mkdir(parents=True)
    catalog_source = '{"QA": {"conditions": {"QA-001": "test_sample"}}}'
    registry.write_text(catalog_source, encoding="utf-8")
    Path("tests").mkdir()
    test = Path("tests/test_example.py")
    test.write_text("def test_sample(): return 1\n", encoding="utf-8")
    introduced = commit("Introduce fixed test ID")
    registry.write_text("{", encoding="utf-8")
    gap = commit("Unrecognized historical catalog")
    registry.write_text(catalog_source, encoding="utf-8")
    test.write_text("def test_sample(): return 2\n", encoding="utf-8")
    recovered = commit("Recover catalog")
    command("checkout", "-qb", "feature")
    test.write_text("def test_sample(): return 3\n", encoding="utf-8")
    Path("deploy").mkdir()
    Path("deploy/rollback.json").write_text("{}\n", encoding="utf-8")
    branch = commit("Change test on side branch")
    command("checkout", "-q", "main")
    command("merge", "--no-ff", "-qm", "Merge side branch", "feature")
    merged = command("rev-parse", "HEAD")
    out = root / "checkout-evidence"
    out.mkdir()
    history(out)
    rows = json.loads((out / "history.json").read_text())
    assert [r["sha"] for r in rows] == [initial, introduced, gap, recovered, merged] and branch != merged
    assert rows[0]["status"] == "固定IDの導入前"
    assert rows[1]["changes"] == [["QA-001", "追加", "tests/test_example.py::test_sample"]]
    assert rows[2]["status"] == "旧形式を復元できず" and rows[2]["changes"] == []
    assert rows[3]["status"] == "第一親を復元できず比較不能" and rows[3]["changes"] == []
    assert [r["first_parent"] for r in rows] == [None, initial, introduced, gap, recovered]
    assert rows[4]["changes"] == [["QA-001", "変更", "tests/test_example.py::test_sample"]]
    assert rows[4]["paths"] == ["deploy/rollback.json", "tests/test_example.py"]
    assert rows[4]["reason"] == "Merge side branch" and rows[4]["reason_source"] == "git_subject"
    from packages.tools.ci.history import history_summary

    summary = "\n".join(history_summary(rows, merged, 5))
    assert "対象：全5版" in summary and initial in summary and merged in summary
    assert "固定IDの導入前 1版" in summary and "旧形式を復元できず 1版" in summary
    assert "Gitに明記なし（件名のみ） 5版" in summary
    assert summary in (out / "history.md").read_text()
    for damaged in (rows[:-1], rows + [rows[-1]], rows[:2] + rows[3:], rows[:2] + [rows[3], rows[2], rows[4]]):
        with expected_error(ValueError, match="第一親の履歴"):
            history_summary(damaged, merged, 5)

    check_publication_model_history(registry, test, commit, out, history)
    check_deployment_storage_history(registry, command, commit, out, history)
    check_database_migration_history(registry, test, command, commit, out, history)
    check_hidden_session_history(registry, command, commit, out, history)

    command("clone", "-q", "--no-local", "--depth=1", str(working), str(root / "shallow"))
    monkeypatch.chdir(root / "shallow")
    with expected_error(ValueError, match="履歴が不足"):
        history(out)


def check_publication_model_history(registry, test, commit, out, history):
    catalog_source = json.loads(registry.read_text())
    catalog_source["PUB"] = {"conditions": {"PUB-001": "test_publication", "PUB-099": "test_absent"}}
    registry.write_text(json.dumps(catalog_source), encoding="utf-8")
    with test.open("a", encoding="utf-8") as stream:
        stream.write("def test_publication(): return True\n")
    path = Path("tests/formal/publication.qnt")
    path.parent.mkdir()
    source = "module publication { val visible = true }\n"
    path.write_text(source, encoding="utf-8")
    initial = commit("Add independent formal model")
    path.write_text(source.replace("true", "false"), encoding="utf-8")
    unbound = commit("Change model before assigning IDs")
    scope = registry.with_name("formal_scope.py")
    scope.write_text(
        "BINDINGS = { "
        + ", ".join(f"{cid!r}: ({str(path)!r},)" for cid in ("PUB-001", "PUB-099", "PUB-999", "QA-001"))
        + " }\n",
        encoding="utf-8",
    )
    only_binding = commit("Add declared formal check bindings")
    path.write_text(source, encoding="utf-8")
    bound = commit("Change formal law after assigning IDs")
    path.write_text("\n" + source, encoding="utf-8")
    formatting = commit("Add empty line")
    path.with_name("unrelated.qnt").write_text("module unrelated {}\n", encoding="utf-8")
    unrelated = commit("Add unrelated formal model")
    scope.write_text("BINDINGS = unknown()\n", encoding="utf-8")
    path.write_text(source.replace("true", "false"), encoding="utf-8")
    uncertain = commit("Change model with unreadable correspondence")

    history(out)
    rows = {row["sha"]: row for row in json.loads((out / "history.json").read_text())}
    change = rows[bound].get("formal_publication")
    assert change and change["links"] == {"PUB-001": "tests/test_example.py::test_publication"}, (
        "公開モデルの明示対応"
    )
    assert rows[bound]["changes"] == [] and rows[bound]["status"] == "受入テスト定義の変更なし"
    assert change["path"] == str(path) and change["binding_source"] == str(scope)
    assert change["status"] == "関連する形式検査先が変更"
    assert rows[initial]["formal_publication"]["status"] == "モデルの追加・廃止で比較不能"
    assert rows[unbound]["formal_publication"]["status"] == "当時の対応を確認できず"
    assert rows[formatting]["formal_publication"]["status"] == "空行だけの変更"
    assert rows[uncertain]["formal_publication"]["status"] == "当時の対応を確認できず"
    for ref in (initial, unbound, formatting, uncertain):
        assert rows[ref]["formal_publication"]["links"] == {}
    for ref in (only_binding, unrelated):
        assert "formal_publication" not in rows[ref]
    markdown = (out / "history.md").read_text()
    assert "当時の明示対応" in markdown and "実行結果ではない" in markdown and "PUB-999" not in markdown


def check_deployment_storage_history(registry, command, commit, out, history):
    stack = Path("packages/infra/app.py")
    stack.parent.mkdir(parents=True)
    source = """from aws_cdk import Stack, RemovalPolicy
from aws_cdk import aws_s3 as s3, aws_dsql as dsql

class PortalStack(Stack):
    def __init__(self, scope, name):
        site, body = [
            s3.Bucket(self, key, versioned=True, removal_policy=RemovalPolicy.RETAIN,
                      block_public_access=s3.BlockPublicAccess.BLOCK_ALL)
            for key in ("Site", "Documents")
        ]
        cluster = dsql.CfnCluster(self, "Database", deletion_protection_enabled=True)
        cluster.apply_removal_policy(RemovalPolicy.RETAIN)

    def route(self):
        return "/unrelated"
"""
    stack.write_text(source)
    introduced = commit("Add CDK durable storage")
    source = source.replace("site, body =", "site, body, evidence =").replace(
        '"Site", "Documents"', '"Site", "Documents", "Evidence"'
    )
    stack.write_text(source)
    unregistered = commit("Expand bucket census before naming the check")
    records = json.loads(registry.read_text())
    records["OPS"] = {"conditions": {"OPS-011": "test_durable_storage"}}
    registry.write_text(json.dumps(records))
    test = Path("tests/architecture/test_infrastructure.py")
    test.parent.mkdir()
    assertion = """def test_durable_storage(template):
    buckets = template.find_resources("AWS::S3::Bucket")
    for r in buckets.values():
        assert r["DeletionPolicy"] == "Retain"
        assert r["Properties"]["VersioningConfiguration"]["Status"] == "Enabled"
        assert r["Properties"]["PublicAccessBlockConfiguration"]
    cluster, = template.find_resources("AWS::DSQL::Cluster").values()
    assert cluster["DeletionPolicy"] == "Retain"
    assert cluster["Properties"]["DeletionProtectionEnabled"] is True
"""
    test.write_text(assertion)
    parent = commit("Register existing synthesis assertions")
    command("checkout", "-qb", "deployment-adjustment")
    changed = source.replace("versioned=True", "versioned=False").replace(
        "cluster.apply_removal_policy(RemovalPolicy.RETAIN)", "cluster.apply_removal_policy(RemovalPolicy.DESTROY)"
    )
    stack.write_text(changed)
    branch = commit("Change versioning and the DSQL removal policy")
    command("checkout", "-q", "main")
    command("merge", "--no-ff", "-qm", "Integrate the storage change", "deployment-adjustment")
    merged = command("rev-parse", "HEAD")
    layout = (
        "\n# A comment and a moved line\n" + changed.replace('return "/unrelated"', 'return "/other-route"')
    ).replace(
        "versioned=False, removal_policy=RemovalPolicy.RETAIN",
        "removal_policy=RemovalPolicy.RETAIN, versioned=False",
    )
    stack.write_text(layout)
    unrelated = commit("Only move definitions and change a route")
    bucket_resources = ["AWS::S3::Bucket/Documents", "AWS::S3::Bucket/Evidence", "AWS::S3::Bucket/Site"]
    property_changes = {}
    revised = layout
    for original, replacement, affected in (
        ("s3.BlockPublicAccess.BLOCK_ALL", "s3.BlockPublicAccess.BLOCK_ACLS", bucket_resources),
        ("removal_policy=RemovalPolicy.RETAIN", "removal_policy=RemovalPolicy.DESTROY", bucket_resources),
        ("deletion_protection_enabled=True", "deletion_protection_enabled=False", ["AWS::DSQL::Cluster/Database"]),
    ):
        revised = revised.replace(original, replacement)
        stack.write_text(revised)
        property_changes[commit(f"Change {original} alone")] = affected
    stack.write_text(
        changed.replace("    def route", "        cluster.deletion_protection_enabled = False\n\n    def route")
    )
    override = commit("Keep an unsupported override")
    stack.write_text(changed.replace("deletion_protection_enabled=True", "deletion_protection_enabled=dynamic()"))
    unsupported = commit("Use a setting with no static value")
    stack.write_text("class PortalStack(\n")
    unreadable = commit("Keep an unreadable CDK definition")
    stack.write_text(changed)
    recovered = commit("Restore supported CDK definition")
    test.write_text(
        assertion.replace('        assert r["Properties"]["VersioningConfiguration"]["Status"] == "Enabled"\n', "")
    )
    commit("Keep the ID but remove the versioning assertion")
    stack.write_text(changed.replace("versioned=False", "versioned=True"))
    uncovered = commit("Change bucket versioning without the corresponding check")
    test.write_text(assertion)
    commit("Restore versioning assertion")

    history(out)
    rows = {row["sha"]: row for row in json.loads((out / "history.json").read_text())}
    assert branch not in rows and rows[merged]["first_parent"] == parent
    assert "deployment_storage" in rows[merged], "CDK配備の明示対応"
    result = rows[merged]["deployment_storage"]
    assert result["status"] == "永続ストレージ配備定義が変更"
    assert result["resources"] == [
        "AWS::DSQL::Cluster/Database",
        "AWS::S3::Bucket/Documents",
        "AWS::S3::Bucket/Evidence",
        "AWS::S3::Bucket/Site",
    ], "バケット設定とDSQL削除ポリシーの差分を検出"
    assert result["links"] == {"OPS-011": f"{test}::test_durable_storage"}, "CDK永続ストレージをOPS-011だけに結ぶ"
    assert not rows[merged]["changes"]
    assert rows[introduced]["deployment_storage"]["status"] == "配備定義の追加・廃止で比較不能"
    prior = rows[unregistered]["deployment_storage"]
    assert prior["status"] == "当時はOPS-011未登録" and not prior["links"]
    assert prior["resources"] == ["AWS::S3::Bucket/Evidence"]
    noise = rows[unrelated]["deployment_storage"]
    assert (
        noise["status"] == "既知の永続ストレージ配備定義の差分なし"
        and not noise["links"]
        and not noise["resources"]
    )
    for version, affected in property_changes.items():
        result = rows[version]["deployment_storage"]
        assert result["resources"] == affected, "公開遮断、削除保持、削除保護の各変更を個別に検出"
        assert result["links"] == {"OPS-011": f"{test}::test_durable_storage"}
    for version in (override, unsupported, unreadable, recovered):
        unknown = rows[version]["deployment_storage"]
        assert unknown["status"] == "永続ストレージ配備を静的に復元できず" and not unknown["links"], (
            "非対応の配備定義を差分なしとしない"
        )
    insufficient = rows[uncovered]["deployment_storage"]
    assert insufficient["status"] == "当時のOPS-011との対応を確認できず" and not insufficient["links"], (
        "名前だけのOPS-011に結ばない"
    )
    assert all("database_migration" not in rows[change] for change in (merged, unrelated, uncovered))
    assert "当時の明示対応　OPS-011" in (out / "history.md").read_text()


def check_database_migration_history(registry, test, command, commit, out, history):
    worker = Path("packages/backend/src/worker.py")
    store = Path("packages/database/src/store.py")
    for path in (worker, store):
        path.parent.mkdir(parents=True)
    migration = (
        "def migrate(event, context):\n"
        "    from packages.database.src.store import SCHEMA, connect\n"
        "    return connect(True).execute(SCHEMA)\n"
    )
    storage = (
        'SCHEMA = "CREATE TABLE sample (value INTEGER)"\n\n'
        "def connect(admin=False): return open_connection(admin)\n"
        "def open_connection(admin): return admin\n"
        "def browse(): return 1\n"
    )
    worker.write_text(migration)
    store.write_text(storage)
    introduced = commit("Add a migration implementation")
    changed_schema = storage.replace("INTEGER", "TEXT")
    store.write_text(changed_schema)
    unregistered = commit("Change SQL before introducing the condition")
    records = json.loads(registry.read_text())
    records["OPS"] = {"conditions": {"OPS-006": "test_migration", "OPS-011": "test_durable_storage"}}
    registry.write_text(json.dumps(records))
    with test.open("a", encoding="utf-8") as stream:
        stream.write("def test_migration(): return True\n")
    parent = commit("Register the migration and storage checks")
    command("checkout", "-qb", "database-migration-change")
    worker.write_text(migration.replace("connect(True)", "connect(admin=True)"))
    semantics = changed_schema.replace("TEXT", "BLOB").replace("return admin", "return not admin")
    store.write_text(semantics)
    side = commit("Change SQL and the administrative connection")
    command("checkout", "-q", "main")
    command("merge", "--no-ff", "-qm", "Integrate migration", "database-migration-change")
    merged = command("rev-parse", "HEAD")
    store.write_text("\n# Layout only\n" + semantics.replace("def browse(): return 1", "def browse(): return 2"))
    worker.write_text("# Comment only\n\n" + worker.read_text())
    unrelated = commit("Move definitions and revise an unrelated reader")
    store.write_text("SCHEMA = (\n")
    missing = commit("Keep an unreadable snapshot in history")
    store.write_text(semantics)
    recovered = commit("Restore the migration")
    store.write_text(semantics.replace("BLOB", "NUMERIC"))
    changed_again = commit("Change the schema after both versions are readable")
    history(out)
    rows = {row["sha"]: row for row in json.loads((out / "history.json").read_text())}
    assert side not in rows and rows[merged]["first_parent"] == parent
    assert "database_migration" in rows[merged], "DB移行の明示対応"
    migration_evidence = rows[merged]["database_migration"]
    assert migration_evidence["status"] == "移行定義が変更"
    assert migration_evidence["symbols"] == [
        f"{worker}::migrate",
        f"{store}::SCHEMA",
        f"{store}::connect",
    ], "移行コード・SQL・接続補助定義をすべて検出"
    assert migration_evidence["links"] == {"OPS-006": f"{test}::test_migration"}, "移行定義をOPS-006だけに結ぶ"
    assert not rows[merged]["changes"]
    assert rows[unregistered]["database_migration"] == {
        "status": "当時のOPS-006を確認できず",
        "links": {},
        "symbols": [f"{store}::SCHEMA"],
    }
    assert rows[unrelated]["database_migration"] == {"status": "移行定義の差分なし", "links": {}, "symbols": []}
    for version in (introduced, missing, recovered):
        assert rows[version]["database_migration"] == {
            "status": "移行定義の追加・廃止または復元不能で比較できず",
            "links": {},
            "symbols": [],
        }, "復元できない移行を差分なしとしない"
    assert rows[changed_again]["database_migration"]["links"] == {"OPS-006": f"{test}::test_migration"}
    assert "database_migration" not in rows[parent]
    output = (out / "history.md").read_text()
    assert "移行定義が変更" in output and "当時の明示対応　OPS-006" in output


def check_hidden_session_history(registry, command, commit, out, history):
    stack = Path("packages/infra/app.py")
    impl = Path("packages/backend/src/browser_session.py")
    source = """from aws_cdk import Stack
from aws_cdk import aws_apigatewayv2 as gw, aws_apigatewayv2_integrations as links, aws_lambda as fn

class PortalStack(Stack):
    def __init__(self, scope, name):
        def function(key, handler, **options):
            return fn.Function(self, key, handler=handler, **options)
        api = gw.HttpApi(self, "Api")
        api.add_routes(path="/api/other")
        login = function("BrowserSession", "packages.backend.src.browser_session.handler")
"""
    route = """        api.add_routes(
            path="/login/session", methods=[gw.HttpMethod.POST, gw.HttpMethod.DELETE],
            integration=links.HttpLambdaIntegration("LoginSession", login),
        )
"""
    handler = "def reply(): return 'first'\n\ndef handler(event, context): return reply()\n"
    stack.write_text(source)
    impl.write_text(handler)
    commit("Add known API with no session route")
    impl.write_text("# The handler has not been wired\n" + handler)
    before = commit("Move dormant handler before registration")
    stack.write_text(source + route)
    introduction = commit("Register a distinct session endpoint")
    registered_route = route.replace("path=", "authorizer=first_policy, path=")
    stack.write_text(source + registered_route)
    unregistered = commit("Change the route setting before registering fixed checks")

    records = json.loads(registry.read_text())
    records["ACCESS"] = {
        "conditions": {"ACCESS-018": "test_http_routes_require_jwt", "ACCESS-001": "test_browser_session_exchange"}
    }
    registry.write_text(json.dumps(records))
    route_test = Path("tests/architecture/test_infrastructure.py")
    implementation_test = Path("tests/test_operations.py")
    checkout = Path(__file__).resolve().parents[2]
    gateway_check = (checkout / route_test).read_text()
    implementation_check = (checkout / implementation_test).read_text()
    route_test.write_text("# Formatting does not change the verification\n" + gateway_check)
    implementation_test.write_text(implementation_check)
    check_source = commit("Record both already defined checks")

    command("checkout", "-qb", "session-history-change")
    changed = registered_route.replace("first_policy", "second_policy")
    changed_impl = handler.replace("'first'", "'second'")
    stack.write_text(source + changed)
    impl.write_text(changed_impl)
    branch = commit("Change only a registration setting and a local helper")
    command("checkout", "-q", "main")
    command("merge", "--no-ff", "-qm", "Integrate a change for the known session route", "session-history-change")
    merged = command("rev-parse", "HEAD")
    reflowed = changed.replace(
        "gw.HttpMethod.POST, gw.HttpMethod.DELETE", "gw.HttpMethod.DELETE, gw.HttpMethod.POST"
    )
    layout = "\n# Moved line\n" + source.replace("/api/other", "/api/unrelated") + reflowed
    stack.write_text(layout)
    impl.write_text('"""Documentation only."""\n\n' + changed_impl)
    unchanged = commit("Move declarations and revise an unrelated route")
    methods = layout.replace("gw.HttpMethod.DELETE, gw.HttpMethod.POST", "gw.HttpMethod.POST")
    stack.write_text(methods)
    new_method = commit("Change the registered methods alone")
    stack.write_text(methods.replace("packages.backend.src.browser_session.handler", "example.other.handler"))
    reroute = commit("Point the route at a different declared implementation")
    stack.write_text(layout)
    commit("Restore the known implementation")
    rejected = {}
    for i, (label, cid, altered) in enumerate(
        session_test_misattributions(gateway_check, implementation_check), start=1
    ):
        if cid == "ACCESS-018":
            route_test.write_text(altered)
        else:
            implementation_test.write_text(altered)
        stack.write_text(layout.replace("second_policy", f"layout_policy_{i}"))
        impl.write_text(changed_impl.replace("'second'", repr(f"variant-{i}")))
        rejected[commit(label)] = (label, cid)
        route_test.write_text(gateway_check)
        implementation_test.write_text(implementation_check)
        commit("Restore actual tests before the next unrelated test shape")
    stack.write_text(layout.replace('path="/login/session"', "path=dynamic()"))
    unknown = commit("Use a route path that cannot be recovered statically")
    stack.write_text(layout)
    restored = commit("Restore the known route declaration")
    impl.write_text("def handler(\n")
    broken = commit("Historical source is not readable")
    impl.write_text(changed_impl)
    recovered = commit("Restore the implementation")

    history(out)
    rows = {row["sha"]: row for row in json.loads((out / "history.json").read_text())}
    assert branch not in rows and rows[merged]["first_parent"] == check_source
    assert "session_route" in rows[merged], "非掲載経路の明示対応"
    result = rows[merged]["session_route"]
    assert result == {
        "path": "/login/session",
        "status": "既知の経路・参照実装が変更",
        "aspects": {"参照実装": "当時の明示対応", "認証設定": "当時の明示対応"},
        "links": {
            "ACCESS-018": f"{route_test}::test_http_routes_require_jwt",
            "ACCESS-001": f"{implementation_test}::test_browser_session_exchange",
        },
    }, "登録と依存する実装をそれぞれ当時の検査先に結ぶ"
    assert not rows[merged]["changes"] and "database_migration" not in rows[merged]
    assert rows[before]["session_route"]["status"] == "既知の非掲載経路の導入前"
    assert rows[introduction]["session_route"]["status"] == "非掲載経路の導入・廃止で比較不能"
    assert rows[unregistered]["session_route"]["aspects"] == {"認証設定": "当時はACCESS-018未登録"}
    assert rows[unchanged]["session_route"]["status"] == "既知の経路・参照実装の差分なし"
    assert rows[new_method]["session_route"]["aspects"] == {"HTTPメソッド": "検査との明示対応なし"}
    assert not rows[reroute]["session_route"]["links"], "参照先の切替を既知ハンドラの単体検査に結ばない"
    for version, (label, cid) in rejected.items():
        item = rows[version]["session_route"]
        aspect = "認証設定" if cid == "ACCESS-018" else "参照実装"
        other = "ACCESS-001" if cid == "ACCESS-018" else "ACCESS-018"
        assert item["aspects"][aspect] == f"当時の{cid}との対応を確認できず", label
        assert list(item["links"]) == [other], label
    for version in (unknown, restored, broken, recovered):
        item = rows[version]["session_route"]
        assert item["status"] == "経路または参照実装を静的に復元できず" and not item["links"], (
            "復元不能な経路・実装を差分なしにしない"
        )
    assert "当時の明示対応　ACCESS-018" in (out / "history.md").read_text()


def session_test_misattributions(gateway, implementation):
    def altered(source, old, new):
        assert source.count(old) == 1, old
        return source.replace(old, new)

    assertion = 'assert properties.get("AuthorizationType", "NONE") == "NONE"'
    return (
        (
            "反転した比較で明示対応にしない",
            "ACCESS-018",
            altered(gateway, assertion, assertion.replace(" == ", " != ")),
        ),
        (
            "反転した経路選択で明示対応にしない",
            "ACCESS-018",
            altered(
                gateway,
                'properties["RouteKey"] in {"POST /login/session", "DELETE /login/session"}',
                'properties["RouteKey"] not in {"POST /login/session", "DELETE /login/session"}',
            ),
        ),
        (
            "別のデータを検査しただけで明示対応にしない",
            "ACCESS-018",
            altered(gateway, assertion, 'assert {}.get("AuthorizationType", "NONE") == "NONE"'),
        ),
        (
            "実テンプレートを読まないfixtureで明示対応にしない",
            "ACCESS-018",
            altered(
                gateway,
                'Template.from_json(json.loads(output.read_text(encoding="utf-8")))',
                "Template.from_json({})",
            ),
        ),
        (
            "互換性床用の配布資材を実際のソースから取得しないfixtureで明示対応にしない",
            "ACCESS-018",
            altered(gateway, "shutil.copyfile(root / filename, destination)", "destination.write_text('sample')"),
        ),
        (
            "使用しないメソッドと無関係なassertで明示対応にしない",
            "ACCESS-001",
            """def test_browser_session_exchange():
    from packages.backend.src import browser_session as sessions

    unused = ("POST", "DELETE")
    sessions.handler({}, None)
    assert True
""",
        ),
    )


def check_deploy_waits_only_for_exact_verify(tmp_path, monkeypatch):
    """検査の未掲載は待ち、同じmainの検査成功だけを配備に引き渡す。"""
    deploy = yaml.safe_load(Path(".github/workflows/deploy.yml").read_text(encoding="utf-8"))
    script = next(step["run"] for step in deploy["jobs"]["verify-main"]["steps"] if step.get("id") == "verified")
    assert deploy["jobs"]["verify-main"]["timeout-minutes"] == 150
    assert "for attempt in {1..540}; do" in script
    assert deploy["jobs"]["verify-main"]["permissions"] == {"actions": "read"}
    assert set(deploy["jobs"]["deploy"]["needs"]) == {"verify-merge", "verify-main"}
    tools = tmp_path / "tools"
    tools.mkdir()
    gh = tools / "gh"
    gh.write_text(
        "#!/usr/bin/env bash\n"
        '[[ "$#" == 2 && "$1" == api && "$2" == '
        '"repos/test/example/actions/workflows/check.yml/runs?event=push&branch=main&head_sha=fixture" ]] || exit 20\n'
        'n=$(cat "$CALLS"); echo $((n+1)) > "$CALLS"\n'
        '[[ "$n" != "$GH_FAIL_AT" ]] || exit 21\n'
        'sed -n "$((n+1))p" "$RESPONSES"\n',
        encoding="utf-8",
    )
    sleep = tools / "sleep"
    sleep.write_text('#!/usr/bin/env bash\n[[ "$*" == 15 ]]\n', encoding="utf-8")
    for tool in (gh, sleep):
        tool.chmod(0o755)
    monkeypatch.setenv("PATH", f"{tools}:{os.environ['PATH']}")
    monkeypatch.setenv("GITHUB_SHA", "fixture")
    monkeypatch.setenv("GITHUB_REPOSITORY", "test/example")
    calls, responses, output = (tmp_path / name for name in ("calls", "responses", "output"))
    for key, path in (("CALLS", calls), ("RESPONSES", responses), ("GITHUB_OUTPUT", output)):
        monkeypatch.setenv(key, str(path))

    def runs(*entries):
        return json.dumps({"workflow_runs": entries})

    success = dict(
        head_sha="fixture", head_branch="main", event="push", status="completed", conclusion="success", id=42
    )
    for body, fail_at, expected_calls, accepted in (
        ([runs(), runs(success | {"status": "queued"}), runs(success)], -1, 3, True),
        ([runs(success | {"status": "in_progress"})] * 100 + [runs(success)], -1, 101, True),
        # 旧45分・90分を超える正常終了と最終照会の正常終了を、早期成功・上限拒否と区別する。
        ([runs(success | {"status": "in_progress"})] * 180 + [runs(success)], -1, 181, True),
        ([runs(success | {"status": "pending"})] * 360 + [runs(success)], -1, 361, True),
        ([runs(success | {"status": "waiting"})] * 539 + [runs(success)], -1, 540, True),
        ([runs()] * 540 + [runs(success)], -1, 540, False),
        (
            [runs(success | {"status": "queued", "id": 43}, success), runs(success | {"id": 43}, success)],
            -1,
            2,
            True,
        ),
        ([runs(success | {"status": "in_progress"}), runs(success | {"head_sha": "different"})], -1, 2, False),
        ([runs(success | {"status": "waiting"}), runs(success | {"conclusion": "cancelled"})], -1, 2, False),
        ([runs(success | {"head_sha": "different"}, success)], -1, 1, False),
        ([runs(success | {"head_branch": "feature"})], -1, 1, False),
        ([runs(success | {"event": "pull_request"})], -1, 1, False),
        ([runs(success | {"conclusion": "failure"}, success)], -1, 1, False),
        ([runs(success | {"id": None})], -1, 1, False),
        ([runs(success | {"status": None})], -1, 1, False),
        (['{"workflow_runs":null}'], -1, 1, False),
        (["not json"], -1, 1, False),
        ([runs(success)], 0, 1, False),
    ):
        responses.write_text("\n".join(body) + "\n", encoding="utf-8")
        calls.write_text("0", encoding="utf-8")
        output.write_text("", encoding="utf-8")
        monkeypatch.setenv("GH_FAIL_AT", str(fail_at))
        result = subprocess.run(["bash", "-e", "-o", "pipefail", "-c", script], capture_output=True, text=True)
        assert (result.returncode == 0) == accepted, result.stderr
        assert int(calls.read_text(encoding="utf-8")) == expected_calls
        expected_run_id = json.loads(body[-1])["workflow_runs"][0]["id"] if accepted else None
        assert output.read_text(encoding="utf-8") == (f"run_id={expected_run_id}\n" if accepted else "")
        if expected_calls == 540 and not accepted:
            assert "Verify did not succeed within the wait limit." in result.stderr

    # 検査待ちの間に別版がmainへ進んだ場合は、成功した旧検査であっても配備を始めない。
    current = next(step["run"] for step in deploy["jobs"]["deploy"]["steps"] if step.get("id") == "current")
    gh.write_text(
        "#!/usr/bin/env bash\n"
        '[[ "$#" == 4 && "$1" == api && "$2" == "repos/test/example/git/ref/heads/main" '
        '&& "$3" == --jq && "$4" == ".object.sha" ]] || exit 20\n'
        'printf "%s\\n" "$MAIN_TIP"\n',
        encoding="utf-8",
    )
    for tip, expected in (("fixture", "deploy=true\n"), ("new-main", "")):
        monkeypatch.setenv("MAIN_TIP", tip)
        output.write_text("", encoding="utf-8")
        result = subprocess.run(["bash", "-e", "-o", "pipefail", "-c", current], capture_output=True, text=True)
        assert result.returncode == 0 and output.read_text(encoding="utf-8") == expected
        if tip != "fixture":
            assert "Skipping the older deployment." in result.stdout


def test_browser_download_diagnostics(tmp_path, monkeypatch, expected_error, capsys):
    """成功・限定再試行・OS依存・恒久障害・終了コード不一致・時間切れを診断に保存し、失敗を成功と扱わない。"""
    from unittest.mock import Mock

    from packages.tools.ci.browser_download import DOWNLOAD_TIMEOUT, OS_TIMEOUT, safe_partial_output
    from packages.tools.ci.browser_download import browser as actual_browser

    def browser(*args, **kwargs):
        states = iter(
            [
                {"platform": "fixture", "required": 1, "missing": ["fixture"]},
                {"platform": "fixture", "required": 1, "missing": []},
            ]
        )
        return actual_browser(
            *args, **kwargs, dependency_check=lambda _: next(states), launch_check=lambda _: {"version": "fixture"}
        )

    source = {
        "repository": "fixture/repo",
        "sha": "a" * 40,
        "run": "17",
        "attempt": "2",
    }
    for key, name in (
        ("repository", "GITHUB_REPOSITORY"),
        ("sha", "VERIFIED_COMMIT"),
        ("run", "GITHUB_RUN_ID"),
        ("attempt", "GITHUB_RUN_ATTEMPT"),
    ):
        monkeypatch.setenv(name, source[key])
    command = [str(tmp_path / "node_modules/.bin/playwright"), "install", "chromium", "--with-deps"]
    label = "Chromium 141.0.7390.37 (playwright build v1194)"
    url = "https://cdn.playwright.dev/builds/chromium/1194/chromium-linux.zip"
    temporary = (
        f"Downloading {label} from {url}\n"
        f"Error: Download failed: server returned code 503 body 'Service Unavailable'. URL: {url}\n"
        f"Failed to install browsers\nError: Failed to download {label}, caused by\n"
        "Error: Download failure, code=1\n"
    )
    good = subprocess.CompletedProcess([], 0, "")
    failed = subprocess.CompletedProcess([], 1, temporary)
    wrong = subprocess.CompletedProcess([], 0, temporary)
    denied = subprocess.CompletedProcess([], 1, "Error: checksum mismatch")
    for index, (replies, expected, success) in enumerate(
        (
            ([good, failed, good], ["成功", "一時障害", "成功"], True),
            ([good, failed, failed, failed], ["成功", "一時障害", "一時障害", "一時障害"], False),
            ([good, denied], ["成功", "恒久または未分類"], False),
            ([good, wrong], ["成功", "終了コード不一致"], False),
            ([denied], ["OS依存失敗"], False),
        )
    ):
        report = tmp_path / f"result-{index}.json"
        waits = []
        run = Mock(side_effect=replies)
        if success:
            browser(command, run, waits.append, report=report)
        else:
            with expected_error(RuntimeError):
                browser(command, run, waits.append, report=report)
        observed = json.loads(report.read_text())
        assert observed["source"] == source and observed["status"] == ("成功" if success else "取得失敗")
        assert [row["result"] for row in observed["attempts"]] == expected
        assert [row["delay_seconds"] for row in observed["attempts"] if row["retry"]] == waits
        assert [row["exit"] for row in observed["attempts"]] == [reply.returncode for reply in replies]
        assert all(row["elapsed_ms"] >= 0 for row in observed["attempts"])
        assert all("stdout" not in row for row in observed["attempts"])
        assert [row["timeout_seconds"] for row in observed["attempts"]] == [
            OS_TIMEOUT,
            *([DOWNLOAD_TIMEOUT] * (len(observed["attempts"]) - 1)),
        ]
        assert [call.kwargs["timeout"] for call in run.call_args_list] == [
            row["timeout_seconds"] for row in observed["attempts"]
        ]
        before = report.read_bytes()
        with expected_error(ValueError, match="上書き"):
            browser(command, Mock(), waits.append, report=report)
        assert report.read_bytes() == before
    assert (OS_TIMEOUT, DOWNLOAD_TIMEOUT) == (180, 120)
    capsys.readouterr()
    # 確認できないハングは、固定取得先の進捗があっても再試行しない。
    start = f"Downloading {label} from {url}"
    progress = "| ■ | 50% of 1 MiB"
    private = "credential-fixture@example.invalid"
    log = "\n".join(
        (start, progress, private, f"{label} downloaded to /tmp/private-fixture", start + "?key=fixture")
    )
    for name, replies, stage, limits, expected_waits, safe in (
        (
            "os",
            [subprocess.TimeoutExpired(command, OS_TIMEOUT)],
            "OS依存",
            [OS_TIMEOUT],
            [],
            {"lines": [], "omitted": 0},
        ),
        (
            "archive",
            [good, subprocess.TimeoutExpired(command, DOWNLOAD_TIMEOUT, output=log.encode())],
            "配布資材",
            [OS_TIMEOUT, DOWNLOAD_TIMEOUT],
            [],
            {"lines": [start, progress], "omitted": 3},
        ),
        (
            "after-transient",
            [good, failed, subprocess.TimeoutExpired(command, DOWNLOAD_TIMEOUT, output=log)],
            "配布資材",
            [OS_TIMEOUT, DOWNLOAD_TIMEOUT, DOWNLOAD_TIMEOUT],
            [1],
            {"lines": [start, progress], "omitted": 3},
        ),
    ):
        report = tmp_path / f"timeout-{name}.json"
        waits = []
        run = Mock(side_effect=replies)
        with expected_error(subprocess.TimeoutExpired):
            browser(command, run, waits.append, report=report)
        observed = json.loads(report.read_text())
        assert observed["source"] == source and observed["status"] == "取得失敗"
        assert (observed["stage"], observed["error"]) == (stage, "TimeoutExpired")
        last = observed["attempts"][-1]
        assert last["result"] == "時間切れ" and last["exit"] is None
        assert not last["retry"] and last["delay_seconds"] is None and last["elapsed_ms"] >= 0
        assert last["partial_output"] == safe
        assert [call.kwargs["timeout"] for call in run.call_args_list] == limits and waits == expected_waits
        assert all(value not in report.read_text() for value in (private, "/tmp/private-fixture", "?key=fixture"))
        printed = capsys.readouterr().out
        assert "開始（上限" in printed and "終了（" in printed
        assert all(value not in printed for value in (private, "/tmp/private-fixture", "?key=fixture"))

    # 診断量を固定し、実際に停止した子プロセスでも終了状態と原本を残す。
    assert safe_partial_output("\n".join([start, *([progress] * 25)])) == {"lines": [progress] * 20, "omitted": 6}
    executable = Path(command[0])
    executable.parent.mkdir(parents=True)
    executable.write_text(f"#!{sys.executable}\nimport time\nprint({private!r}, flush=True)\ntime.sleep(30)\n")
    executable.chmod(0o755)
    report = tmp_path / "actual-timeout.json"

    def limited(args, **kwargs):
        assert kwargs["timeout"] == OS_TIMEOUT
        return subprocess.run(args, **(kwargs | {"timeout": 0.2}))

    with expected_error(subprocess.TimeoutExpired):
        browser(command, limited, report=report)
    recorded = json.loads(report.read_text())
    assert recorded["status"] == "取得失敗" and recorded["error"] == "TimeoutExpired"
    assert recorded["attempts"][0]["result"] == "時間切れ" and recorded["attempts"][0]["elapsed_ms"] >= 100
    assert private not in report.read_text() and private not in capsys.readouterr().out
    workflow = yaml.safe_load(Path(".github/workflows/check.yml").read_text())
    for job, report in (
        ("distribution-capture", "build/browser-download.json"),
        ("distribution-guides", "build/guide-browser-download.json"),
        ("distribution-core", "build/browser-coverage-download.json"),
    ):
        steps = workflow["jobs"][job]["steps"]
        assert any(step.get("env", {}).get("BROWSER_DOWNLOAD_REPORT") == report for step in steps)
        assert any(step.get("if") == "always()" and step.get("with", {}).get("path") == report for step in steps)


def test_browser_fixed_asset_cache(tmp_path, monkeypatch, expected_error):
    """キャッシュは固定資材の取得だけを省き、再取得・改変拒否・同じ配布・全検査を保つ。"""
    from hashlib import sha256

    from packages.tools import build_frontend

    data = {"pyscript": b"pyscript fixture", "pyodide": b"pyodide fixture"}
    urls = {f"https://example.invalid/{name}": value for name, value in data.items()}
    monkeypatch.setattr(
        build_frontend,
        "BUNDLES",
        {name: (f"https://example.invalid/{name}", sha256(value).hexdigest()) for name, value in data.items()},
    )
    workflow = yaml.safe_load(Path(".github/workflows/check.yml").read_text())
    checkout = tmp_path / "checkout"
    checkout.mkdir()
    monkeypatch.chdir(checkout)
    calls = []

    def fetch(url, archive):
        calls.append(url)
        archive.write_bytes(urls[url])

    monkeypatch.setattr(build_frontend.urllib.request, "urlretrieve", fetch)
    cache = build_frontend.prepare()
    before = {p.name: p.read_bytes() for p in cache.iterdir()}
    assert before == {name + ".tgz": value for name, value in data.items()}
    assert calls == list(urls)
    warm = build_frontend.prepare()
    assert warm == cache and {p.name: p.read_bytes() for p in warm.iterdir()} == before
    assert calls == list(urls)
    (warm / "pyscript.tgz").write_bytes(b"corrupt")
    with expected_error(ValueError, match="配布物のハッシュが一致しません。pyscript"):
        build_frontend.prepare()
    assert calls == list(urls)

    # 使用するキャッシュは取得資材のみ。二つの実行元の全ビルド・E2E・OCR・計測を保つ。
    for job, cache_path, required in (
        (
            "distribution-capture",
            "build/vendor",
            (
                "画面を固定資材からビルド",
                "ブラウザーで公開・引用・閲覧集計を確認",
                "画面操作の中間原本を同じ版で封印",
            ),
        ),
        (
            "distribution-core",
            "${{ runner.temp }}/pyodide-coverage-wheels",
            (
                "同版画面操作原本を独立照合して復元",
                "LambdaをビルドしCDKを合成",
                "全画面OCRと同一の配布原本を検査",
                "独立した合成データで画面の行と分岐を計測",
            ),
        ),
    ):
        steps = workflow["jobs"][job]["steps"]
        (asset_cache,) = [step for step in steps if step.get("uses", "").startswith("actions/cache@")]
        settings = asset_cache["with"]
        assert settings["path"] == cache_path
        assert "restore-keys" not in settings and "hashFiles" in settings["key"]
        for filename in ("packages/tools/build_frontend.py", "packages/tools/ci/browser_coverage.py"):
            assert filename in settings["key"]
        following = steps[steps.index(asset_cache) + 1 :]
        for name in required:
            (step,) = [step for step in following if step.get("name") == name]
            assert "if" not in step

    [capture_run] = [
        step["run"]
        for step in workflow["jobs"]["distribution-capture"]["steps"]
        if "--part capture" in step.get("run", "")
    ]
    [server_line] = [
        line for line in capture_run.splitlines() if "RECORD_BROWSER=1" in line and "tests.e2e.server" in line
    ]
    [runner_line] = [line for line in capture_run.splitlines() if "browser_runs --workers" in line]
    assert "RECORD_BROWSER=1" in server_line and runner_line.strip().startswith("RECORD_BROWSER=1 ")
    assert capture_run.index(runner_line) < capture_run.index("-m packages.tools.testing.settings_actions99")
    guide_steps = workflow["jobs"]["distribution-guides"]["steps"]
    assert not any("actions/cache@" in step.get("uses", "") for step in guide_steps)
    assert any("core_capture guide-input" in step.get("run", "") for step in guide_steps)
    assert any("core_capture seal-guides" in step.get("run", "") for step in guide_steps)
    (guide_run,) = [step["run"] for step in guide_steps if "--part guides" in step.get("run", "")]
    assert "FUMITSUGI_GUIDE_ISOLATED=1 " in guide_run and "--trace --guide-ranges --part guides" in guide_run
    assert 'WIKI_DB="$RUNNER_TEMP/guide.sqlite"' in guide_run
    assert 'WIKI_OBJECTS="$RUNNER_TEMP/guide-objects"' in guide_run
    assert all(
        "FUMITSUGI_GUIDE_ISOLATED" not in step.get("run", "")
        for name, job in workflow["jobs"].items()
        if name != "distribution-guides"
        for step in job.get("steps", [])
    )


def test_raw_evidence_inputs_match_verified_producers(tmp_path, expected_error, monkeypatch):
    """artifactのraw入力契約と台帳を独立照合し、正式生成前の欠測・余剰・誤分類を拒否する。"""
    import runpy
    import sys
    from copy import deepcopy

    from packages.tools.ci import design_check
    from packages.tools.ci.evidence_inputs import (
        check_actual,
        check_declared,
        check_distribution,
        names_for,
        projection,
    )

    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text())["jobs"]
    expected = check_declared(design_check.INPUTS, jobs)
    required = {
        "architecture-matrix.json",
        "native-browser-inputs.json",
        "distribution-producers.json",
        "native-spreadsheet-browser.json",
        "native-guides",
        "native-print",
        "native-spreadsheet-coverage.json",
        "native-pyodide-unit.json",
        "reachability.json",
        "pr-impact.json",
    }
    assert required <= expected.keys()
    assert expected["native-guides"] == "directory"
    assert expected["native-print"] == "directory"
    assert expected["reachability.json"] == expected["pr-impact.json"] == "file"
    part_names = ("native-coverage-a", "native-coverage-b", "native-coverage-c")
    assert (
        not {
            "native-spreadsheet-coverage-part-a.json",
            "native-spreadsheet-coverage-part-b.json",
            "native-spreadsheet-coverage-part-c.json",
        }
        & expected.keys()
    )
    for part in part_names:
        bad = deepcopy(jobs)
        bad["reports"]["needs"].remove(part)
        with expected_error(ValueError, match="生成元が不足"):
            check_declared(design_check.INPUTS, bad)
        bad = deepcopy(jobs)
        del bad[part]
        with expected_error(ValueError, match="分割の生成元が不足"):
            check_declared(design_check.INPUTS, bad)
        bad = deepcopy(jobs)
        bad[part]["steps"][-1]["with"]["path"] = "build/evidence/misplaced.json"
        with expected_error(ValueError, match="分割の生成元契約"):
            check_declared(design_check.INPUTS, bad)
        bad = deepcopy(jobs)
        download = next(
            step
            for step in bad["native-coverage"]["steps"]
            if step.get("with", {}).get("artifact-ids") == "${{ needs." + part + ".outputs.artifact }}"
        )
        download["with"]["digest-mismatch"] = "warn"
        with expected_error(ValueError, match="分割の取得契約"):
            check_declared(design_check.INPUTS, bad)
    for job, message in (("native-coverage", "結合検査が不足"), ("reports", "公開前照合が不足")):
        broken = deepcopy(jobs)
        step = next(step for step in broken[job]["steps"] if "PART_PRODUCERS" in step.get("env", {}))
        del step["env"]["PART_PRODUCERS"]
        with expected_error(ValueError, match=message):
            check_declared(design_check.INPUTS, broken)
    broken = deepcopy(jobs)
    broken["native-coverage"]["needs"].remove("native-coverage-b")
    with expected_error(ValueError, match="中間成果物を結合する契約"):
        check_declared(design_check.INPUTS, broken)
    with expected_error(ValueError, match="余分.*native-spreadsheet-coverage-part-a.json"):
        check_declared((*design_check.INPUTS, "native-spreadsheet-coverage-part-a.json"), jobs)
    for name in expected:
        with expected_error(ValueError, match=name):
            check_declared(tuple(key for key in design_check.INPUTS if key != name), jobs)
    with expected_error(ValueError, match="重複"):
        check_declared((*design_check.INPUTS, "reachability.json"), jobs)
    # 生成済みの設計資料や結果をrawへ混ぜると再生成を省略できるため、台帳登録を拒む。
    with expected_error(ValueError, match="余分.*coverage.md"):
        check_declared((*design_check.INPUTS, "coverage.md"), jobs)

    # producerに新しい正式receiptが追加された場合、手元のraw一覧を根拠に合格にしない。
    expanded = deepcopy(jobs)
    upload = next(step for step in expanded["architecture"]["steps"] if step.get("id") == "coverage_upload")
    upload["with"]["path"] += "\nbuild/formal-scope.json"
    assert names_for(expanded)["formal-scope.json"] == "file"
    with expected_error(ValueError, match="欠落.*formal-scope.json"):
        check_declared(design_check.INPUTS, expanded)
    assert check_declared((*design_check.INPUTS, "formal-scope.json"), expanded)["formal-scope.json"] == "file"

    for change, message in (
        (lambda j: j["reports"]["needs"].remove("references"), "生成元が不足"),
        (lambda j: j["reports"]["needs"].append("acceptance"), "生成元が不足または重複"),
        (lambda j: j["distribution"]["needs"].pop(), "独立生成元が不足"),
        (lambda j: j["references"]["outputs"].update(artifact="wrong"), "成果物IDが不足"),
        (lambda j: j["references"]["steps"].pop(), "uploadが不足"),
        (lambda j: j["reports"]["needs"].append("missing-job"), "jobが不足"),
        (
            lambda j: j["references"]["steps"][-1]["with"].update(
                path="build/evidence/reachability.json\nbuild/evidence/reachability.json"
            ),
            "pathが空または重複",
        ),
        (lambda j: j["references"]["steps"][-1]["with"].update({"if-no-files-found": "warn"}), "欠測拒否"),
        (lambda j: j["references"]["steps"][-1]["with"].update(path="build/evidence/../unsafe"), "名前が不正"),
        (lambda j: j["references"]["steps"][-1]["with"].update(path="build/old-report.json"), "未分類のpath"),
        (
            lambda j: j["references"]["steps"][-1]["with"].update(path="build/evidence/native-guides"),
            "名前が不正または重複",
        ),
    ):
        broken = deepcopy(jobs)
        change(broken)
        with expected_error(ValueError, match=message):
            check_declared(design_check.INPUTS, broken)

    for edit, message in (
        ("id", "成果物IDが不足"),
        ("digest", "生成元ハッシュが不足"),
        ("download", "取得契約"),
        ("readback", "公開前照合が不足"),
        ("path", "独立生成元契約"),
    ):
        broken = deepcopy(jobs)
        outputs = broken["references"]["outputs"]
        uptake = next(step for step in broken["references"]["steps"] if step.get("id") == "impact_upload")
        download = next(
            step
            for step in broken["reports"]["steps"]
            if step.get("with", {}).get("artifact-ids") == "${{ needs.references.outputs.impact_artifact }}"
        )
        readback = next(step for step in broken["reports"]["steps"] if "impact-readback" in step.get("run", ""))
        if edit == "id":
            del outputs["impact_artifact"]
        elif edit == "digest":
            del outputs["impact_digest"]
        elif edit == "download":
            download["with"]["digest-mismatch"] = "warn"
        elif edit == "readback":
            readback["run"] = "cp -- source build/evidence/pr-impact.json"
        else:
            uptake["with"]["path"] = "build/evidence/wrong.json"
        with expected_error(ValueError, match=message):
            check_declared(design_check.INPUTS, broken)

    root = tmp_path / "build/evidence"
    with expected_error(ValueError, match="配置先が不正"):
        check_actual(root, expected)
    root.mkdir(parents=True)
    for name, kind in expected.items():
        path = root / name
        if kind == "directory":
            path.mkdir()
            (path / "fixture.txt").write_bytes(b"original")
        else:
            path.write_bytes(b"raw")
    check_actual(root, expected)
    import hashlib

    artifact = tmp_path / "verified-artifact"
    artifact.mkdir()
    _, owners = projection(jobs)
    distributed = {
        name for name, owner in owners.items() if owner in {"distribution", "distribution-core", "native-browser"}
    }
    distributed_files = {
        "build/evidence/" + path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in root.rglob("*")
        if path.is_file() and path.relative_to(root).parts[0] in distributed
    }
    manifest = artifact / "distribution.json"
    with expected_error(ValueError, match="manifestがありません"):
        check_distribution(root, artifact, jobs)
    manifest.write_text(json.dumps({"files": distributed_files}))
    design_check.validate_raw(root, artifact)
    nested = root / "native-guides/fixture.txt"
    nested.unlink()
    with expected_error(ValueError, match="native-guides/fixture.txt"):
        check_distribution(root, artifact, jobs)
    nested.write_bytes(b"modified")
    with expected_error(ValueError, match="native-guides/fixture.txt"):
        check_distribution(root, artifact, jobs)
    nested.write_bytes(b"original")
    extra_distributed = root / "native-guides/extra.png"
    extra_distributed.write_bytes(b"unexpected")
    with expected_error(ValueError, match="native-guides/extra.png"):
        check_distribution(root, artifact, jobs)
    extra_distributed.unlink()
    manifest.write_text(
        json.dumps(
            {
                "files": {
                    key: value
                    for key, value in distributed_files.items()
                    if key != "build/evidence/distribution-producers.json"
                }
            }
        )
    )
    with expected_error(ValueError, match="生成元契約"):
        check_distribution(root, artifact, jobs)
    manifest.write_text(
        json.dumps({"files": distributed_files | {"build/evidence/native-guides/../bad": "a" * 64}})
    )
    with expected_error(ValueError, match="manifest名またはハッシュ"):
        check_distribution(root, artifact, jobs)
    manifest.write_text(json.dumps({"files": distributed_files}))
    # 正式CLIの--inputsも同じ正本に従い、生成処理を実行しない。
    with monkeypatch.context() as local:
        local.chdir(tmp_path)
        local.setattr(sys, "argv", ["design_check", "--inputs", str(artifact)])
        runpy.run_module("packages.tools.ci.design_check", run_name="__main__")

    for missing in required:
        path = root / missing
        alternate = tmp_path / missing
        path.rename(alternate)
        with expected_error(ValueError, match=missing):
            check_actual(root, expected)
        alternate.rename(path)
    extra = root / "unclassified-raw.json"
    extra.write_bytes(b"new")
    with expected_error(ValueError, match=extra.name):
        check_actual(root, expected)
    extra.unlink()
    guide = root / "native-guides"
    (guide / "fixture.txt").unlink()
    guide.rmdir()
    guide.write_bytes(b"not a directory")
    with expected_error(ValueError, match="native-guides"):
        check_actual(root, expected)
    guide.unlink()
    guide.mkdir()
    (guide / "fixture.txt").write_bytes(b"original")
    (guide / "shortcut").symlink_to(root / "reachability.json")
    with expected_error(ValueError, match="native-guides"):
        check_actual(root, expected)
    (guide / "shortcut").unlink()
    original = root / "reachability.json"
    original.unlink()
    original.symlink_to(root / "native-spreadsheet-browser.json")
    with expected_error(ValueError, match="reachability.json"):
        check_actual(root, expected)
    original.unlink()
    original.write_bytes(b"raw")

    # 再生成側はrawの全バイトを保持し、生成資料についても従来の完全比較を適用する。
    rebuilt = tmp_path / "rebuilt"
    rebuilt.mkdir()
    design_check.copy_inputs(root, rebuilt)
    design_check.compare(root, rebuilt)
    for name in (
        "native-browser-inputs.json",
        "distribution-producers.json",
        "native-pyodide-unit.json",
        "native-guides/fixture.txt",
    ):
        target = rebuilt / name
        before = target.read_bytes()
        target.write_bytes(before + b"modified")
        with expected_error(ValueError, match=name):
            design_check.compare(root, rebuilt)
        target.write_bytes(before)
    for parent in (root, rebuilt):
        (parent / "coverage.md").write_bytes(b"generated")
    design_check.compare(root, rebuilt)
    (rebuilt / "coverage.md").write_bytes(b"altered")
    with expected_error(ValueError, match="coverage.md"):
        design_check.compare(root, rebuilt)

    run = next(
        step["run"]
        for step in jobs["reports"]["steps"]
        if "packages.tools.ci.design_check --inputs" in step.get("run", "")
    )
    assert (
        run.index("design_check --inputs")
        < run.index("packages.tools.ci.requirements")
        < run.index("design_check\n")
    )


def test_registered_exception_observation_inventory(tmp_path, monkeypatch, expected_error):
    """受入条件の直接検査は正本と実観測位置へ接続し、例外観測を迂回した条件や直接検査なしを拒否する。"""
    from packages.tools.ci.objectives import catalog
    from packages.tools.ci.requirements import acceptance
    from packages.tools.testing.condition_results import check_inventory

    registered = {name for objective in catalog().values() for name in objective["conditions"].values() if name}
    actual = {}
    for path in sorted([*Path("tests").rglob("test_*.py"), *Path("packages").glob("*/tests/**/test_*.py")]):
        actual.update(acceptance(path.read_text(encoding="utf-8"), path.as_posix()))
    assert set(key.split("::")[-1] for key in actual) == registered
    assert len(registered) == len(actual)
    sources = {}
    inventories = {key: check_inventory(key, sources) for key in actual}
    assert all(any(record.values()) for record in inventories.values())
    assert (
        len(
            inventories["tests/test_native_travel_journey.py::test_native_travel_real_grid_and_derived"][
                "assertions"
            ]
        )
        == 5
    )
    monkeypatch.chdir(tmp_path)
    fixtures = {
        "raw_module.py": (
            "import pytest\ndef test_raw():\n    with pytest.raises(ValueError):\n        int('bad')\n",
            "expected_errorを使用",
        ),
        "raw_assert.py": (
            "import pytest\ndef test_raw():\n    assert pytest.raises(ValueError, int, 'bad')\n",
            "expected_errorを使用",
        ),
        "raw_star.py": (
            "from pytest import *\ndef test_raw():\n    with raises(ValueError):\n        int('bad')\n",
            "expected_errorを使用",
        ),
        "raw_alias.py": (
            "import pytest as pt\ndef test_raw():\n    with pt.raises(ValueError):\n        int('bad')\n",
            "expected_errorを使用",
        ),
        "raw_import.py": (
            "from pytest import raises as reject\ndef test_raw():\n    with reject(ValueError):\n        int('bad')\n",
            "expected_errorを使用",
        ),
        "naked_fixture.py": (
            "def test_raw(expected_error):\n    expected_error(ValueError)\n    assert True\n",
            "expected_errorを使用",
        ),
        "missing_fixture.py": (
            "def test_raw():\n    with expected_error(ValueError):\n        int('bad')\n",
            "観測fixtureがありません",
        ),
        "helper_only.py": (
            "def test_raw():\n    def helper():\n        assert False\n    helper()\n",
            "実観測点がありません",
        ),
    }
    for filename, (body, message) in fixtures.items():
        Path(filename).write_text(body)
        with expected_error(ValueError, match=message):
            check_inventory(f"{filename}::test_raw", {})
    Path("recorded.py").write_text(
        "def test_raw(expected_error):\n"
        "    def helper():\n"
        "        assert 2 > 1\n"
        "    with expected_error(ValueError, match='bad'):\n"
        "        int('bad')\n"
        "    assert 2 > 1\n"
    )
    assert check_inventory("recorded.py::test_raw", {}) == {"assertions": {6}, "expected_errors": {4}}


def test_browser_dependency_preflight(tmp_path, expected_error):
    """固定版の全OS依存を独立照合し、未導入の署名済み導入と実Chromium起動を必須にする。未知・欠落は成功にしない。"""
    from unittest.mock import Mock

    from packages.tools.ci import browser_download as tool

    root = tmp_path / "node_modules"
    exe = root / ".bin/playwright"
    exe.parent.mkdir(parents=True)
    for name in ("playwright", "playwright-core"):
        directory = root / name
        directory.mkdir()
        (directory / "package.json").write_text(json.dumps({"name": name, "version": "1.56.1"}))
    cli = root / "playwright/cli.js"
    cli.write_text("// fixture")
    exe.symlink_to(cli)
    metadata_path = root / "playwright-core/browsers.json"
    rows = [
        dict(name=name, revision="1194", browserVersion="141.0.7390.37", installByDefault=True)
        for name in ("chromium", "chromium-headless-shell")
    ]
    metadata_path.write_text(json.dumps({"browsers": rows}))
    tool.pinned_browser(str(exe))
    for bad in (
        rows[:1],
        [rows[0], rows[0]],
        [rows[0], rows[1] | {"revision": "wrong"}],
        [rows[0], rows[1] | {"browserVersion": "wrong"}],
        [rows[0], rows[1] | {"installByDefault": False}],
    ):
        metadata_path.write_text(json.dumps({"browsers": bad}))
        with expected_error(ValueError, match="事前確認"):
            tool.pinned_browser(str(exe))
    metadata_path.write_text(json.dumps({"browsers": rows}))
    bad_pkg = root / "playwright-core/package.json"
    bad_pkg.write_text(json.dumps({"name": "playwright-core", "version": "wrong"}))
    with expected_error(ValueError, match="事前確認"):
        tool.pinned_browser(str(exe))
    bad_pkg.write_text(json.dumps({"name": "playwright-core", "version": "1.56.1"}))
    exe.unlink()
    exe.symlink_to(bad_pkg)
    with expected_error(ValueError, match="事前確認"):
        tool.pinned_browser(str(exe))
    exe.unlink()
    exe.symlink_to(cli)

    ubuntu = {"ID": "ubuntu", "VERSION_ID": "24.04"}
    debian = {"ID": "debian", "VERSION_ID": "13"}
    platform_name, packages = tool.platform_packages(ubuntu, "x86_64")
    assert platform_name == "ubuntu24.04-x64" and len(packages) == len(set(packages)) == 33
    assert tool.platform_packages(debian, "x86_64")[1] == [p for p in packages if p != "xfonts-cyrillic"]
    for release, machine in ((ubuntu, "arm64"), ({"ID": "ubuntu", "VERSION_ID": "99"}, "x86_64")):
        with expected_error(ValueError, match="事前確認"):
            tool.platform_packages(release, machine)

    def completed(out="", code=0, err=""):
        return subprocess.CompletedProcess([], code, out, err)

    command = "apt-get update&& apt-get install -y --no-install-recommends " + " ".join(packages)
    plan = f'sudo -- sh -c "{command}"\n'
    for wrapper in ("sh -c", "sudo -- sh -c", "su root -c"):
        tool.check_dependency_plan(completed(f'{wrapper} "{command}"'), packages)
    for invalid in (
        completed(plan, 1),
        completed(plan, err="warning"),
        completed(command),
        completed(plan.replace(packages[0], "wrong-package")),
        completed(plan + "apt-get install extra"),
    ):
        with expected_error(ValueError, match="事前確認"):
            tool.check_dependency_plan(invalid, packages)

    present = [f"{p}:amd64\tamd64\tii \t1:2.3-4" for p in packages]
    present[-1] = f"{packages[-1]}\tall\tii \t1.0"
    full = "\n".join(present) + "\n"
    alternatives = [f"dpkg-query: no packages found matching {p}:all" for p in packages[:-1]]
    alternatives.append(f"dpkg-query: no packages found matching {packages[-1]}:amd64")
    absent = "\n".join(alternatives) + "\n"
    miss = f"dpkg-query: no packages found matching {packages[-1]}:all\n"
    ready_result = completed(full, 1, absent)
    assert tool.missing_dependency_packages(ready_result, packages) == []
    assert tool.missing_dependency_packages(completed("\n".join(present[:-1]), 1, absent + miss), packages) == [
        packages[-1]
    ]
    for status in ("rc ", "hi ", "iU ", "iiR", "un "):
        assert tool.missing_dependency_packages(
            completed(full.replace("ii ", status, 1), 1, absent), packages
        ) == [packages[0]]
    both = f"{packages[0]}\tall\tii \t1.0\n"
    invalids = (
        (completed(full, 2, absent), "query-exit"),
        (completed(full + "bad", 1, absent), "query-columns"),
        (completed(full + present[0], 1, absent), "query-duplicate"),
        (completed(full + both, 1, absent), "query-duplicate"),
        (completed(full.replace(packages[0], "extra", 1), 1, absent), "query-name"),
        (completed(full.replace("amd64", "i386", 1), 1, absent), "query-architecture"),
        (completed(full.replace("\tamd64\t", "\ti386\t", 1), 1, absent), "query-architecture"),
        (completed(full.replace("\tamd64\t", "\t\t", 1), 1, absent), "query-architecture"),
        (completed(full.replace("ii ", "unknown", 1), 1, absent), "query-status"),
        (completed(full.replace("1:2.3-4", "unknown", 1), 1, absent), "query-version"),
        (completed(full.replace("1:2.3-4", "", 1), 1, absent), "query-version"),
        (completed(full, 1, "unexpected"), "query-stderr"),
        (completed(full, 1, absent + miss), "query-stderr"),
        (completed(full, 1, absent + alternatives[0]), "query-stderr"),
        (completed(full, 1, absent.replace(":all", ":i386", 1)), "query-stderr"),
        (completed("\n".join(present[:-1]), 1, absent), "query-inventory"),
        (completed(full, 0, absent), "query-inventory"),
    )
    for invalid, reason in invalids:
        with expected_error(ValueError, match=rf"事前確認.*\[{reason}\]"):
            tool.missing_dependency_packages(invalid, packages)

    # 実dpkg-queryの隔離台帳で無修飾名の外国arch混入と明示archによる分離を再現する。
    db = tmp_path / "dpkg"
    db.mkdir()
    (db / "arch").write_text("amd64\ni386\n")

    def stanza(name, arch, *, status="install ok installed", multi=True):
        return (
            f"Package: {name}\nStatus: {status}\nArchitecture: {arch}\n"
            + ("Multi-Arch: same\n" if multi else "")
            + "Version: 1.0\nDescription: fixture\nMaintainer: Test <test@example.invalid>\n\n"
        )

    (db / "status").write_text(
        stanza(packages[0], "amd64")
        + stanza(packages[0], "i386")
        + stanza(packages[1], "i386")
        + stanza(packages[2], "amd64", status="hold ok installed")
        + stanza(packages[3], "amd64", status="purge ok not-installed")
        + stanza(packages[-1], "all", multi=False)
    )
    actual = [
        "dpkg-query",
        f"--admindir={db}",
        "--show",
        "--showformat=${binary:Package}\\t${Architecture}\\t${db:Status-Abbrev}\\t${Version}\\n",
        "--",
    ]
    options = dict(capture_output=True, text=True, timeout=tool.PROBE_TIMEOUT, env={**os.environ, "LC_ALL": "C"})
    unqualified = subprocess.run([*actual, *packages], **options)
    assert f"{packages[0]}:i386\ti386\tii " in unqualified.stdout
    observed = subprocess.run([*actual, *tool.dependency_selectors(packages)], **options)
    assert observed.returncode == 1 and "i386" not in observed.stdout
    assert tool.missing_dependency_packages(observed, packages) == sorted(
        set(packages) - {packages[0], packages[-1]}
    )

    run = Mock(side_effect=[completed("amd64\n"), completed(plan), ready_result])
    assert tool.dependency_preflight(str(exe), run, release=ubuntu, machine="x86_64") == {
        "platform": "ubuntu24.04-x64",
        "required": 33,
        "missing": [],
    }
    assert run.call_args_list[0].args[0] == ["dpkg", "--print-architecture"]
    assert run.call_args_list[1].args[0] == [str(exe), "install-deps", "chromium", "--dry-run"]
    selectors = [f"{p}:{arch}" for p in packages for arch in ("amd64", "all")]
    assert run.call_args_list[2].args[0][-len(selectors) :] == selectors
    assert all(call.kwargs["timeout"] == tool.PROBE_TIMEOUT for call in run.call_args_list)
    for invalid in (completed("amd64", 1), completed("i386"), completed("amd64", err="warning")):
        run = Mock(return_value=invalid)
        with expected_error(ValueError, match="事前確認"):
            tool.dependency_preflight(str(exe), run, release=ubuntu, machine="x86_64")
        assert run.call_count == 1

    launch_run = Mock(return_value=completed("chromium-smoke-ok\n"))
    assert tool.chromium_ready(str(exe), launch_run) == {
        "version": "141.0.7390.37",
        "revision": "1194",
        "default_and_channel": True,
    }
    script = launch_run.call_args.args[0][2]
    assert "chromium.launch(options)" in script and "browser.close()" in script and "channel:'chromium'" in script
    assert "文継の起動確認" in script and "browser.version()" in script and "page.route" in script
    for invalid in (
        completed("chromium-smoke-ok", 1),
        completed("wrong"),
        completed("chromium-smoke-ok", err="warning"),
    ):
        with expected_error(RuntimeError, match="実際に起動"):
            tool.chromium_ready(str(exe), Mock(return_value=invalid))

    command = [str(exe), "install", "chromium", "--with-deps"]
    ready = {"platform": platform_name, "required": 33, "missing": []}
    missing = ready | {"missing": [packages[-1]]}
    for checks, expected_stages in (((ready,), ["install"]), ((missing, ready), ["install-deps", "install"])):
        report = tmp_path / ("ready-" + str(len(checks)) + ".json")
        runner = Mock(return_value=completed())
        checker, launch = Mock(side_effect=checks), Mock(return_value={"version": "fixture"})
        tool.browser(command, runner, report=report, dependency_check=checker, launch_check=launch)
        assert [call.args[0][1] for call in runner.call_args_list] == expected_stages
        assert checker.call_count == len(checks) and launch.call_count == 1
        observed = json.loads(report.read_text())
        assert observed["status"] == "成功" and observed["stage"] == "起動確認"
        assert observed["dependency_checks"] == list(checks) and observed["browser_launch"] == {
            "version": "fixture"
        }
    for checks in (
        (missing, missing),
        (missing, ready | {"required": 32}),
        (missing, ready | {"platform": "other"}),
    ):
        runner, launch = Mock(return_value=completed()), Mock()
        with expected_error(RuntimeError, match="再確認"):
            tool.browser(command, runner, dependency_check=Mock(side_effect=checks), launch_check=launch)
        assert [call.args[0][1] for call in runner.call_args_list] == ["install-deps"]
        launch.assert_not_called()
    runner, launch = Mock(), Mock()
    with expected_error(ValueError, match="unknown"):
        tool.browser(
            command, runner, dependency_check=Mock(side_effect=ValueError("unknown")), launch_check=launch
        )
    runner.assert_not_called()
    launch.assert_not_called()
    report = tmp_path / "launch-failure.json"
    with expected_error(RuntimeError, match="launch"):
        tool.browser(
            command,
            Mock(return_value=completed()),
            report=report,
            dependency_check=Mock(return_value=ready),
            launch_check=Mock(side_effect=RuntimeError("launch")),
        )
    observed = json.loads(report.read_text())
    assert (
        observed["status"] == "取得失敗" and observed["stage"] == "起動確認" and "browser_launch" not in observed
    )
