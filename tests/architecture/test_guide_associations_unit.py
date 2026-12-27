"""案内画像と受入IDの対応を、単独の独立入力と実登録で検査する。"""


def test_guide_associations_independent_unit(tmp_path, monkeypatch, expected_error):
    """画像・受入ID・案内の別目的を混同せず、重複・不明条件・未登録画像を拒否する。"""
    from pathlib import Path

    from packages.tools.ci import guide_traceability as guide

    active = {
        "UI-001": ("tests/test_reader.py::test_read", "読者"),
        "UI-002": ("tests/test_writer.py::test_edit", "執筆者"),
    }
    screens = {"reader": "UI-001：読者", "writer": "執筆", "legacy": "旧画面"}
    followups = {"writer": ("執筆者", "編集", "/workspace", "UI-002")}
    links = {"tests/test_reader.py::test_read": ["reader"]}
    manifest = {"user": dict.fromkeys(active, {}), "legacy_screens": {"legacy": ["UI-002"]}}
    assert guide.associations(active, manifest, screens, followups, links) == {
        "UI-001": {"reader"},
        "UI-002": {"writer", "legacy"},
    }
    with expected_error(ValueError, match="対応する受入条件"):
        guide.associations(active, manifest, screens, followups, {"missing": ["reader"]})
    for legacy in ([], ["UI-002", "UI-002"]):
        with expected_error(ValueError, match="欠落または重複"):
            guide.associations(
                active, manifest | {"legacy_screens": {"legacy": legacy}}, screens, followups, links
            )
    with expected_error(ValueError, match="不明な受入条件"):
        guide.associations(
            active, manifest | {"legacy_screens": {"legacy": ["UI-999"]}}, screens, followups, links
        )
    with expected_error(ValueError, match="未対応画像"):
        guide.associations(active, manifest, screens | {"other": "unregistered"}, followups, links)
    path = tmp_path / "map.json"
    path.write_text('{"nested":{"id":"a","id":"b"}}')
    with expected_error(ValueError, match="重複"):
        guide.load(path)
    roles = guide.role_screens()
    assert roles["guest"] == {"login": "ログイン"}
    assert set(roles) == set(guide.ROLES)
    assert roles["writer"] != roles["guest"] and roles["admin"] != roles["guest"]

    # Static requires are followed exactly once even through a cycle; a dynamic
    # string or arbitrary sibling cannot constitute a registered guide source.
    entry = tmp_path / "tests/e2e/portal.cjs"
    entry.parent.mkdir(parents=True)
    entry.write_text('require("./flow.cjs"); require("./flow.cjs"); require(path);')
    flow = entry.with_name("flow.cjs")
    flow.write_text('require("./portal.cjs");')
    entry.with_name("unused.cjs").write_text("unused")
    monkeypatch.setattr(guide, "COMMANDS", {"portal": ("tests/e2e/portal.cjs",)})
    files = guide.browser_sources(tmp_path)
    assert set(files["portal"]) == {Path("tests/e2e/portal.cjs"), Path("tests/e2e/flow.cjs")}
    flow.unlink()
    with expected_error(FileNotFoundError):
        guide.browser_sources(tmp_path)


def test_full_guide_operation_and_result_binding(tmp_path, monkeypatch, expected_error):
    """全受入条件から案内・撮影元・操作名・実行計画・結果原本への対応を照合し、誤結合と未実行を拒否する。"""
    import json
    from copy import deepcopy
    from pathlib import Path
    from xml.etree import ElementTree

    from packages.tools.ci import guide_traceability as guide
    from packages.tools.ci.requirements import main
    from packages.tools.testing.evidence import item_name

    main(tmp_path)
    requirements = guide.load(tmp_path / "requirements.json")
    active, manifest, _, guides, _, _ = guide.validate(requirements)
    all_sources = guide.browser_sources()
    assert set(active) == set(manifest["user"]) | set(manifest["outside"])
    assert len(guides) == len(guide.load(Path("tests/e2e/guide_followups.json")))
    # 現行画面にある正しい操作名でも、同じ撮影元の試験に無関係なら拒否する。
    shot = "94-current-citation"
    related = guide.capture_sources(all_sources["portal"], shot)
    assert Path("tests/e2e/flows/operation_reader94.cjs") in related
    assert Path("tests/e2e/flows/reader145.cjs") in related
    assert Path("tests/e2e/portal.cjs") not in related
    guide.validate_capture_labels(all_sources["portal"], "100-audit-export", guides["100-audit-export"][2])
    wrong_label = "メタデータ項目を追加"
    assert any(f'"{wrong_label}"' in source for source in all_sources["portal"].values())
    assert not any(f'"{wrong_label}"' in source for source in related.values())
    bad = deepcopy(manifest)
    definitions = deepcopy(guide.GUIDES)
    for role, steps in definitions.items():
        definitions[role] = [
            (page, key, instruction.replace("質問する", wrong_label) if key == shot else instruction)
            for page, key, instruction in steps
        ]
    bad["manual_steps"][shot] = guides[shot][2].replace("質問する", wrong_label)
    with monkeypatch.context() as changed:
        changed.setattr(guide, "GUIDES", definitions)
        with expected_error(ValueError, match=shot):
            guide.validate(requirements, bad)
    capture_file = Path("tests/e2e/flows/operation_reader94.cjs")
    for duplicate in (False, True):
        sources = deepcopy(all_sources)
        original = sources["portal"][capture_file]
        sources["portal"][capture_file] = (
            original + '\nawait capture("94-current-citation",page.locator("body"));'
            if duplicate
            else original.replace('"94-current-citation"', '"unregistered-guide"')
        )
        with monkeypatch.context() as changed:
            changed.setattr(guide, "browser_sources", lambda: sources)
            with expected_error(ValueError, match=shot):
                guide.validate(requirements, manifest)
    sources = deepcopy(all_sources)
    sources["portal"].pop(Path("tests/e2e/flows/reader145.cjs"))
    with expected_error(ValueError, match="依存"):
        guide.capture_sources(sources["portal"], shot)

    # 全条件を使う集約器の合成fixture。実受入の実績を作成するものではない。
    source = {"sha": "synthetic-fixture", "run": "1"}
    cases, plan = {}, []
    suite = ElementTree.Element("testsuite")
    items = tmp_path / "items"
    items.mkdir()
    for cid, (node, claim) in active.items():
        item = "items/" + item_name(node)
        (tmp_path / item).write_text(f"# {claim}\n\n検査項目 `{node}`\n\n合成fixture\n")
        cases[cid] = {
            "status": "合格",
            "test": node.split("::")[-1],
            "cases": [{"node": node, "result": "合格", "item": item}],
        }
        plan.append(node)
        case = ElementTree.SubElement(suite, "testcase")
        props = ElementTree.SubElement(case, "properties")
        ElementTree.SubElement(props, "property", name="nodeid", value=node)
    retired = {cid for record in guide.catalog().values() for cid in record.get("retired", {})}
    cases.update({cid: {"status": "対象外", "test": None, "cases": []} for cid in retired})
    report = tmp_path / "condition-results.json"
    plan_path = tmp_path / "test-plan.json"
    junit = tmp_path / "tests.xml"

    def save(rows=cases, planned=plan, xml=suite):
        report.write_text(json.dumps({"source": source, "conditions": rows}))
        plan_path.write_text(json.dumps(planned))
        ElementTree.ElementTree(xml).write(junit, encoding="utf-8")

    save()
    assert set(guide.condition_items(tmp_path, active, source)) == set(active)
    cid = next(iter(active))
    node, claim = active[cid]
    key = "items/" + item_name(node)
    path = tmp_path / key
    other = next(k for k in active if k != cid)
    original = path.read_text()
    for content in ("", (tmp_path / cases[other]["cases"][0]["item"]).read_text()):
        path.write_text(content)
        with expected_error(ValueError, match="対応"):
            guide.condition_items(tmp_path, active, source)
    path.write_text(original)
    saved_path = tmp_path / "original.md"
    path.rename(saved_path)
    path.symlink_to(saved_path)
    with expected_error(ValueError, match="対応"):
        guide.condition_items(tmp_path, active, source)
    path.unlink()
    saved_path.rename(path)
    altered = deepcopy(cases)
    altered["UI-9999"] = cases[cid]
    save(rows=altered)
    with expected_error(ValueError, match="登録"):
        guide.condition_items(tmp_path, active, source)
    save(planned=[*plan, node])
    with expected_error(ValueError, match="計画"):
        guide.condition_items(tmp_path, active, source)
    modified = deepcopy(suite)
    modified.remove(modified[0])
    save(xml=modified)
    with expected_error(ValueError, match="欠落"):
        guide.condition_items(tmp_path, active, source)
    for tag in ("failure", "skipped", "error"):
        modified = deepcopy(suite)
        ElementTree.SubElement(modified[0], tag)
        save(xml=modified)
        with expected_error(ValueError, match="未実行または不合格"):
            guide.condition_items(tmp_path, active, source)
    modified = deepcopy(suite)
    modified.append(deepcopy(modified[0]))
    save(xml=modified)
    with expected_error(ValueError, match="重複"):
        guide.condition_items(tmp_path, active, source)
    extra = node + "[synthetic-second]"
    modified = deepcopy(suite)
    second = deepcopy(modified[0])
    second.find('./properties/property[@name="nodeid"]').set("value", extra)
    modified.append(second)
    save(planned=[*plan, extra], xml=modified)
    # 全工程は成功していても、同一テストの二つ目の実行ケースがリンクから落ちれば拒否する。
    with expected_error(ValueError, match="対応に実行済みケースの欠落"):
        guide.condition_items(tmp_path, active, source)
    altered = deepcopy(cases)
    extra_key = "items/" + item_name(extra)
    (tmp_path / extra_key).write_text(f"# {claim}\n\n検査項目 `{extra}`\n\n合成fixture\n")
    altered[cid]["cases"].append({"node": extra, "result": "合格", "item": extra_key})
    save(rows=altered, planned=[*plan, extra], xml=modified)
    assert guide.condition_items(tmp_path, active, source)[cid] == [key, extra_key]


def test_split_guide_range_evidence(tmp_path, monkeypatch, expected_error):
    """全案内の登録観測点を実Nodeの分割工程で計測し、未実行範囲・別版・欠測・改変を区別する。"""
    import json
    import subprocess
    from copy import deepcopy

    from packages.tools.ci import guide_stage_ranges as ranges
    from packages.tools.ci.browser_runs import COMMANDS, execute, run

    root = tmp_path / "checkout"
    root.mkdir()
    user = {}
    for index, (stage, (filename, *_)) in enumerate(COMMANDS.items(), 1):
        file = root / filename
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(
            f'const assert = require("node:assert/strict");\n'
            f'assert.equal(1,1,"LIVE-{stage}");\n'
            'function never(){assert.equal(1,1,"UNEXECUTED");}\n'
        )
        user[f"UI-{index:03d}"] = {"followups": [[stage, filename, f"LIVE-{stage}"]]}
    user["UI-006"] = {"followups": [["guides", COMMANDS["guides"][0], "UNEXECUTED"]]}
    (root / "tests/e2e/condition_guide_map.json").write_text(json.dumps({"user": user}))
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "add", "."], check=True)
    subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "-c",
            "user.email=synthetic@example.invalid",
            "-c",
            "user.name=Fixture",
            "-c",
            "core.hooksPath=/dev/null",
            "commit",
            "-qm",
            "guide ranges fixture",
        ],
        check=True,
    )
    sha = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
    source = {"sha": sha, "run": "fixture-304"}
    monkeypatch.chdir(root)
    measured, receipts = {}, {}
    for part, stages in ranges.PARTS.items():
        work = tmp_path / part
        work.mkdir()
        report_path, receipt_path = work / "ranges.json", work / "receipt.json"
        collector = ranges.GuideStageRanges(work, source, 1, root)
        run(source, 1, receipt_path, lambda stage: execute(stage, guide_ranges=collector), stages=stages)
        collector.write(report_path, receipt_path, part=part)
        receipts[part] = receipt_path.read_bytes()
        measured[part] = json.loads(report_path.read_text())
        assert set(ranges.check_part(measured[part], source, root, 1, receipts[part], part)) == set(stages)
        assert measured[part]["map_sha256"] == ranges.plan(root)["map_sha256"]

    a, b = json.loads(receipts["capture"]), json.loads(receipts["guides"])
    combined = a | {"stages": a["stages"] + b["stages"]}
    full_receipt = json.dumps(combined).encode()
    full = ranges.join_parts(
        measured["capture"],
        measured["guides"],
        source,
        root,
        1,
        receipts["capture"],
        receipts["guides"],
        full_receipt,
    )
    summary = ranges.check_report(full, source, root, 1, full_receipt)
    assert summary["conditions"] == {
        **dict.fromkeys([f"UI-{n:03d}" for n in range(1, 6)], ranges.ALL),
        "UI-006": ranges.NONE,
    }
    assert len(summary["rows"]) == 6
    assert f"{ranges.NONE} 1件" in "\n".join(ranges.markdown(summary))
    for mutation in ("missing", "swapped", "attempt", "sha", "map", "fake-summary", "unobserved-entry", "receipt"):
        first, second = deepcopy(measured["capture"]), deepcopy(measured["guides"])
        current_receipt = full_receipt
        if mutation == "missing":
            first["stage_samples"].pop("demo")
        elif mutation == "swapped":
            first, second = second, first
        elif mutation == "attempt":
            second["attempt"] = 2
        elif mutation == "sha":
            second["source"] = source | {"sha": "a" * 40}
        elif mutation == "map":
            first["map_sha256"] = "0" * 64
        elif mutation == "fake-summary":
            second["summary"] = {"conditions": {"UI-006": ranges.ALL}}
        elif mutation == "unobserved-entry":
            second["stage_samples"]["guides"]["ranges"][COMMANDS["guides"][0]] = []
        else:
            changed = deepcopy(combined)
            changed["stages"][0]["elapsed_ms"] += 1
            current_receipt = json.dumps(changed).encode()
        with expected_error(ValueError):
            ranges.join_parts(
                first, second, source, root, 1, receipts["capture"], receipts["guides"], current_receipt
            )
    with expected_error(ValueError, match="試行"):
        ranges.part_report(
            source, 0, ranges.plan(root), measured["guides"]["stage_samples"], "guides", receipts["guides"]
        )
    with expected_error(ValueError, match="工程"):
        ranges.part_report(source, 1, ranges.plan(root), {}, "unknown", receipts["guides"])
    (root / COMMANDS["guides"][0]).write_text("changed")
    with expected_error(ValueError, match="SHA"):
        ranges.check_report(full, source, root, 1, full_receipt)


def test_managed_removal_guide_unit(expected_error):
    """既存表の実削除に必要な案内・撮影・保存結果を削除や誤リンクから守る。"""
    from copy import deepcopy
    from pathlib import Path

    from packages.tools.ci import native_guide_index as guide

    rows, _ = guide.definitions()
    source = Path("tests/e2e/native_guide_gaps100.cjs").read_text(encoding="utf-8")
    guide.validate_managed_removal(rows, source)
    for attr, value in (
        ("images", guide.MANAGED_REMOVAL_SHOTS[0]),
        ("cases", guide.MANAGED_REMOVAL_CASE),
    ):
        missing = deepcopy(rows)
        missing["UI-188"][attr].remove(value)
        with expected_error(ValueError, match="UI-188"):
            guide.validate_managed_removal(missing, source)
    wrong = deepcopy(rows)
    wrong["UI-188"]["guide"] = wrong["UI-188"]["guide"].replace("グラフ削除を確定", "グラフを取消")
    with expected_error(ValueError, match="UI-188"):
        guide.validate_managed_removal(wrong, source)
    for marker in (
        '"native-managed-delete-saved"',
        "assert.deepEqual(after.removed_tables,[target])",
        "assert.deepEqual(archived.spreadsheet,initial.spreadsheet)",
    ):
        with expected_error(ValueError, match="UI-188"):
            guide.validate_managed_removal(rows, source.replace(marker, '"unrelated"'))
