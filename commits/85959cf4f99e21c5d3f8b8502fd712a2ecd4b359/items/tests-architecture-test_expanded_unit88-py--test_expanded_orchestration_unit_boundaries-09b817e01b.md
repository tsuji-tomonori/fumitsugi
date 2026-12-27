# 必須ゲート・画面工程・証跡復旧の実際の入口で、欠落・失敗・別版・意図しない上書きを拒む。

検査項目 `tests/architecture/test_expanded_unit88.py::test_expanded_orchestration_unit_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L951 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → 'e9b1c07133a3...b37d366489e6f' == 'e9b1c07133a3...b37d366489e6f'
L961 set(result["required"]) == {"G1", "G2", "G3", "G4", "G5"} → {'G1', 'G2', 'G3', 'G4', 'G5'} == {'G1', 'G2', 'G3', 'G4', 'G5'}
L962 (root / "build/evidence/objectives.md").read_text().count("QA-001") == 1 → 1 == 1
L963 reach_calls == [(None, None, None)] → [(None, None, None)] == [(None, None, None)]
L951 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → 'bac7db147691...412b500cc1a4a' == 'bac7db147691...412b500cc1a4a'
L981 changed["changes"] == ["実装・要件"] → ['実装・要件'] == ['実装・要件']
L982 reach_calls[-1] == (
        old,
        {"repository": "fixture/repo", "sha": current, "run": "42", "pr": "7", "event": "pull_request"},
        2,
    ) → ('e9b1c07133a... '7', ...}, 2) == ('e9b1c07133a... '7', ...}, 2)
L987 "原本と保存後の値" in (root / "build/evidence/objectives.md").read_text() → '原本と保存後の値' in '# 要求と受入条件\n\n## QA\n文書の確認\n\n利用者\u3000読者  \n前提\u3000閲覧権  \n文書\u3000最新版\n\n- `GET /api/access-requests`\n- `GET /api/a.../api/profile`\n- `PUT /api/shelf/{key}`\n\n- **QA-001** 原本と保存後の値を照合する。\n  - 検査：`tests/test_fixture.py::test_fixture`\n'
L951 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → 'bac7db147691...412b500cc1a4a' == 'bac7db147691...412b500cc1a4a'
期待した例外 ValueError → PR本文に「受入変更理由：」と変更内容の根拠を記載してください。
L951 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → 'bac7db147691...412b500cc1a4a' == 'bac7db147691...412b500cc1a4a'
期待した例外 ValueError → 機能追加・変更には要件対応と検査先が必要です。
L951 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '5e93a8967129...3db82c8b5b34c' == '5e93a8967129...3db82c8b5b34c'
L1002 json.loads(capsys.readouterr().out)["required"] == ["G1", "G2", "G3", "G4", "G5"] → ['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
L951 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '2306745942bc...7d9cd345c096b' == '2306745942bc...7d9cd345c096b'
L1008 json.loads(capsys.readouterr().out)["required"] == ["G1", "G2", "G3", "G4", "G5"] → ['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
期待した例外 ValueError → 必須ジョブの構成が不一致: ['G1', 'G2', 'G3', 'G4', 'G5', 'references']
期待した例外 ValueError → 要件への影響は機能追加または機能変更を指定してください。
期待した例外 ValueError → 要件対応は固定条件IDと対応するテストノードを指定してください。
期待した例外 ValueError → 公開操作の追加・廃止・変更を影響なしと記載できません。
期待した例外 ValueError → 条件ID: QA
L1045 gates.selection(["pyproject.toml"])["changes"] == ["依存"] → ['依存'] == ['依存']
L1046 gates.selection(["docs/readme.md"])["changes"] == ["文書"] → ['文書'] == ['文書']
L1047 gates.selection(["unmapped"])["changes"] == ["影響不明"] → ['影響不明'] == ['影響不明']
L1049 gates.validate_impact_declaration("要件への影響なし：内部のみ", records, {point: "観測"}) == {
        "classification": "影響なし",
        "reason": "内部のみ",
        "links": {},
    } → {'classificat..., 'links': {}} == {'classificat..., 'links': {}}
期待した例外 ValueError → 影響なしの宣言と要件対応を混在できません。
L1059 gates.validate_impact_declaration(declared, records, {point: "観測"}, records)["links"] == {
        "QA-001": point
    } → {'QA-001': 't...test_fixture'} == {'QA-001': 't...test_fixture'}
L1062 gates.validate_impact_declaration(
        declared, records, {point: "観測"}, retired, {}, changed_tests=(point,)
    )["links"] == {"QA-001": point} → {'QA-001': 't...test_fixture'} == {'QA-001': 't...test_fixture'}
L1070 "tests/test_api.py" in affected["impacted_suites"] → 'tests/test_api.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_browser_boot_unit.py', 'tests/architecture/test_browser_py...inputs.py', 'tests/architecture/test_compatibility_tools_guard.py', 'tests/architecture/test_dashboard_inputs.py', ...]
L1071 "tests/architecture/test_portal.py" in affected["impacted_suites"] → 'tests/architecture/test_portal.py' in ['tests/architecture/test_api.py', 'tests/architecture/test_browser_boot_unit.py', 'tests/architecture/test_browser_py...inputs.py', 'tests/architecture/test_compatibility_tools_guard.py', 'tests/architecture/test_dashboard_inputs.py', ...]
L1072 affected["required"] == ["G1", "G2", "G3", "G4", "G5"] → ['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
L1120 receipt["source"] == source and receipt["workers"] == 1 → ({'repository'...pr': '7', ...} == {'repository'...pr': '7', ...}
L1121 tuple(r["id"] for r in receipt["stages"]) == ("lifecycle", "intake", "portal", "demo", "guides") → ('lifecycle',...mo', 'guides') == ('lifecycle',...mo', 'guides')
L1125 records_from_node["lifecycle"]["args"] == ["tests/e2e/lifecycle.cjs", "--local"] → ['tests/e2e/l...s', '--local'] == ['tests/e2e/l...s', '--local']
L1126 records_from_node["intake"]["comparison"] == "build/evidence/demo-intake" → 'build/evidence/demo-intake' == 'build/evidence/demo-intake'
L1127 records_from_node["portal"]["comparison"] is None and not records_from_node["portal"]["traced"] → (None is None and not False)
L1128 records_from_node["guides"]["port"] == "8042" and records_from_node["demo"]["port"] == "8043" → ('8042' == '8042'
L1129 all(v["python"] == sys.executable for v in records_from_node.values()) → True
L1132 set(verified["stages"]) == set(browser_runs.COMMANDS) → {'demo', 'gui...le', 'portal'} == {'demo', 'gui...le', 'portal'}
L1133 verified["source"] == source and verified["stages"]["portal"]["versions"] == ["3.12.7"] → ({'event': 'pu...n': '42', ...} == {'repository'...pr': '7', ...}
L1134 verified["inventory"]["app.py"]["sha256"] == hashlib.sha256((src / "app.py").read_bytes()).hexdigest() → 'ce6d3527261e...700ab9ae8d9a5' == 'ce6d3527261e...700ab9ae8d9a5'
L1135 json.loads((recorded / "intake.json").read_text())["traced"] → True
L1140 (
            tuple(row["id"] for row in json.loads((reports / browser_runs.RUN_RECEIPT.name).read_text())["stages"])
            == stages
        ) → ('lifecycle',...rtal', 'demo') == ('lifecycle',...rtal', 'demo')
L1144 set(json.loads((reports / browser_trace.REPORT.name).read_text())["stages"]) == set(stages) → {'demo', 'int...le', 'portal'} == {'demo', 'int...le', 'portal'}
L1140 (
            tuple(row["id"] for row in json.loads((reports / browser_runs.RUN_RECEIPT.name).read_text())["stages"])
            == stages
        ) → ('guides',) == ('guides',)
L1144 set(json.loads((reports / browser_trace.REPORT.name).read_text())["stages"]) == set(stages) → {'guides'} == {'guides'}
L1146 "| portal | 3.12.7 | 2/2 | 4 |" in capsys.readouterr().out → '| portal | 3.12.7 | 2/2 | 4 |' in 'Browser stage lifecycle start\nBrowser stage lifecycle complete (24 ms)\nBrowser stage intake start\nBrowser stage in...| 3.12.7 | 2/2 | 4 |\n| intake | 3.12.7 | 2/2 | 4 |\n| lifecycle | 3.12.7 | 2/2 | 4 |\n| portal | 3.12.7 | 2/2 | 4 |\n'
期待した例外 ValueError → ブラウザー試験の分割数は1または2です。
期待した例外 ValueError → 完了していないブラウザー試験があります。
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/demo_review.cjs']' returned non-zero exit status 9.
L1157 not browser_runs.RUN_RECEIPT.exists() and not browser_trace.REPORT.exists() → (not False and not False)
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/guide_check.cjs']' returned non-zero exit status 9.
L1157 not browser_runs.RUN_RECEIPT.exists() and not browser_trace.REPORT.exists() → (not False and not False)
期待した例外 ValueError → ブラウザーPythonの実行版を確定できません。
期待した例外 ValueError → ブラウザーPythonの実行版を確定できません。
期待した例外 ValueError → ブラウザーPythonの実行元、バンドル、工程または計測に不一致があります。
期待した例外 ValueError → ブラウザーPythonの実行明細がありません: app.py
L1191 measured["part"] == part → 'capture' == 'capture'
L1192 set(measured["stage_samples"]) == set(guide_stage_ranges.PARTS[part]) → {'demo', 'int...le', 'portal'} == {'demo', 'int...le', 'portal'}
L1191 measured["part"] == part → 'guides' == 'guides'
L1192 set(measured["stage_samples"]) == set(guide_stage_ranges.PARTS[part]) → {'guides'} == {'guides'}
L1196 range_report["source"]["sha"] == guide_source → '833cd2b3b94c...9e93920a76707' == '833cd2b3b94c...9e93920a76707'
L1197 range_report["attempt"] == 2 → 2 == 2
L1198 len(range_report["summary"]["rows"]) == len(browser_runs.COMMANDS) → 5 == 5
L1199 (
            range_report["browser_run_sha256"] == hashlib.sha256(browser_runs.RUN_RECEIPT.read_bytes()).hexdigest()
        ) → 'd2a5a3876b1c...79996677cc225' == 'd2a5a3876b1c...79996677cc225'
L1203 "Nodeの実行範囲" in capsys.readouterr().out → 'Nodeの実行範囲' in 'Browser stage lifecycle start\nBrowser stage lifecycle complete (23 ms)\nBrowser stage intake start\nBrowser stage in... | 0 | 0 | 0 |\n| demo | 1 | 0 | 0 | 0 |\n| guides | 1 | 0 | 0 | 0 |\n\n条件別内訳：全実行範囲あり 5件、一部実行範囲あり 0件、未実行範囲 0件、未計測 0件\n'
L1196 range_report["source"]["sha"] == guide_source → '833cd2b3b94c...9e93920a76707' == '833cd2b3b94c...9e93920a76707'
L1197 range_report["attempt"] == 2 → 2 == 2
L1198 len(range_report["summary"]["rows"]) == len(browser_runs.COMMANDS) → 5 == 5
L1199 (
            range_report["browser_run_sha256"] == hashlib.sha256(browser_runs.RUN_RECEIPT.read_bytes()).hexdigest()
        ) → 'd7aaa3644c3e...d2a52ea8ff055' == 'd7aaa3644c3e...d2a52ea8ff055'
L1203 "Nodeの実行範囲" in capsys.readouterr().out → 'Nodeの実行範囲' in 'Browser stage lifecycle start\nBrowser stage portal start\nBrowser stage portal complete (49 ms)\nBrowser stage lifec... | 0 | 0 | 0 |\n| demo | 1 | 0 | 0 | 0 |\n| guides | 1 | 0 | 0 | 0 |\n\n条件別内訳：全実行範囲あり 5件、一部実行範囲あり 0件、未実行範囲 0件、未計測 0件\n'
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/markdown-intake.cjs']' returned non-zero exit status 9.
L1207 not guide_stage_ranges.REPORT.exists() and not browser_runs.RUN_RECEIPT.exists() → (not False and not False)
L1235 "4ファイル" in capsys.readouterr().out → '4ファイル' in 'Browser stage lifecycle start\nBrowser stage lifecycle complete (50 ms)\nBrowser stage intake start\n同一実行から確認した欠落は4ファイルです。\n'
L1237 (destination / "README.md").read_text() == "原本" → '\u539f\u672c' == '\u539f\u672c'
L1238 json.loads((destination / "merge.json").read_text()) == merged_source | {
        "head": "a" * 40,
        "merged_pr": 9,
    } → {'repository'...'pr': '', ...} == {'sha': 'bbbb...'pr': '', ...}
L1242 (archive / "README.md").read_text().count(merge_sha) == 2 → 2 == 2
L1244 "0ファイル" in capsys.readouterr().out → '0ファイル' in '同一実行から確認した欠落は0ファイルです。\n'
期待した例外 ValueError → 統合SHAが不正です。
期待した例外 ValueError → 既存の統合記録と実行元が異なります。
期待した例外 ValueError → 受入結果が不一致です。
期待した例外 ValueError → 保存に必要な証跡が不足しています。
期待した例外 ValueError → 成果物のリンクは保存できません。
期待した例外 ValueError → 保存先が不正です。
期待した例外 ValueError → 履歴のリンクを更新できません。
期待した例外 ValueError → 索引のリンクを更新できません。
L1287 external.read_text() == "保持" → '\u4fdd\u6301' == '\u4fdd\u6301'
```
