# 必須ゲート・画面工程・証跡復旧の実際の入口で、欠落・失敗・別版・意図しない上書きを拒む。

検査項目 `tests/architecture/test_expanded_unit88.py::test_expanded_orchestration_unit_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 CalledProcessError → Command '['git', 'rev-parse', '--verify', 'HEAD^1']' returned non-zero exit status 128.
L953 git("rev-parse", "HEAD^1") == first → '3d1dc40ad112...c4b41b0af433a' == '3d1dc40ad112...c4b41b0af433a'
L960 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '15e1facc1a37...ac8f2792c0485' == '15e1facc1a37...ac8f2792c0485'
L972 impact["source"] == record["source"] == source → '15e1facc1a37...ac8f2792c0485' == '15e1facc1a37...ac8f2792c0485'
L973 impact["base"] == record["base"] == base → '3d1dc40ad112...c4b41b0af433a' == '3d1dc40ad112...c4b41b0af433a'
L974 impact["producer"] == record["producer"] == producer → None == None
L975 impact["attempt"] == record["attempt"] == attempt → None == None
L976 impact["declaration"] == record["declaration"]["status"] == status → 'PR\u672c\u65...9\u7528\u5916' == 'PR\u672c\u65...9\u7528\u5916'
L977 impact["changed_paths"] == len(record["paths"]) → 1 == 1
L978 impact["static_changes"] == len(record["full"]["changes"]) → 1 == 1
L979 impact["required"] == len(record["required"]) → 0 == 0
L984 baseline_record["paths"] == ["tests/helper.txt"] → ['tests/helper.txt'] == ['tests/helper.txt']
L985 baseline_record["declaration"]["body_sha256"] is None → None is None
L986 set(result["required"]) == {"G1", "G2", "G3", "G4", "G5"} → {'G1', 'G2', 'G3', 'G4', 'G5'} == {'G1', 'G2', 'G3', 'G4', 'G5'}
L987 (root / "build/evidence/objectives.md").read_text().count("QA-001") == 1 → 1 == 1
L988 reach_calls == [(None, None, None)] → [(None, None, None)] == [(None, None, None)]
L960 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '15e1facc1a37...ac8f2792c0485' == '15e1facc1a37...ac8f2792c0485'
L972 impact["source"] == record["source"] == source → '15e1facc1a37...ac8f2792c0485' == '15e1facc1a37...ac8f2792c0485'
L973 impact["base"] == record["base"] == base → '3d1dc40ad112...c4b41b0af433a' == '3d1dc40ad112...c4b41b0af433a'
L974 impact["producer"] == record["producer"] == producer → {'event': 'pu...n': '41', ...} == {'repository'...'pr': '', ...}
L975 impact["attempt"] == record["attempt"] == attempt → 1 == 1
L976 impact["declaration"] == record["declaration"]["status"] == status → 'PR\u672c\u65...9\u7528\u5916' == 'PR\u672c\u65...9\u7528\u5916'
L977 impact["changed_paths"] == len(record["paths"]) → 1 == 1
L978 impact["static_changes"] == len(record["full"]["changes"]) → 1 == 1
L979 impact["required"] == len(record["required"]) → 0 == 0
L1001 selected == result → {'changes': [...', 'G5'], ...} == {'changes': [...', 'G5'], ...}
L1002 saved["paths"] == baseline_record["paths"] → ['tests/helper.txt'] == ['tests/helper.txt']
L1003 saved["declaration"] == baseline_record["declaration"] → {'body_sha256...s': 'PR本文適用外'} == {'body_sha256...s': 'PR本文適用外'}
L1004 reach_calls[-1] == (None, producer, 1) → (None, {'repo...: '', ...}, 1) == (None, {'repo...: '', ...}, 1)
L960 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '15e1facc1a37...ac8f2792c0485' == '15e1facc1a37...ac8f2792c0485'
L972 impact["source"] == record["source"] == source → '15e1facc1a37...ac8f2792c0485' == '15e1facc1a37...ac8f2792c0485'
L973 impact["base"] == record["base"] == base → '3d1dc40ad112...c4b41b0af433a' == '3d1dc40ad112...c4b41b0af433a'
L974 impact["producer"] == record["producer"] == producer → {'event': 'sc...n': '41', ...} == {'repository'...'pr': '', ...}
L975 impact["attempt"] == record["attempt"] == attempt → 1 == 1
L976 impact["declaration"] == record["declaration"]["status"] == status → 'PR\u672c\u65...9\u7528\u5916' == 'PR\u672c\u65...9\u7528\u5916'
L977 impact["changed_paths"] == len(record["paths"]) → 1 == 1
L978 impact["static_changes"] == len(record["full"]["changes"]) → 1 == 1
L979 impact["required"] == len(record["required"]) → 0 == 0
L1001 selected == result → {'changes': [...', 'G5'], ...} == {'changes': [...', 'G5'], ...}
L1002 saved["paths"] == baseline_record["paths"] → ['tests/helper.txt'] == ['tests/helper.txt']
L1003 saved["declaration"] == baseline_record["declaration"] → {'body_sha256...s': 'PR本文適用外'} == {'body_sha256...s': 'PR本文適用外'}
L1004 reach_calls[-1] == (None, producer, 1) → (None, {'repo...: '', ...}, 1) == (None, {'repo...: '', ...}, 1)
L960 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '4a845e8b3e27...d83a0ff7ce424' == '4a845e8b3e27...d83a0ff7ce424'
L972 impact["source"] == record["source"] == source → '4a845e8b3e27...d83a0ff7ce424' == '4a845e8b3e27...d83a0ff7ce424'
L973 impact["base"] == record["base"] == base → '15e1facc1a37...ac8f2792c0485' == '15e1facc1a37...ac8f2792c0485'
L974 impact["producer"] == record["producer"] == producer → {'event': 'pu...n': '42', ...} == {'repository'...pr': '7', ...}
L975 impact["attempt"] == record["attempt"] == attempt → 2 == 2
L976 impact["declaration"] == record["declaration"]["status"] == status → '\u7167\u5408\u6e08\u307f' == '\u7167\u5408\u6e08\u307f'
L977 impact["changed_paths"] == len(record["paths"]) → 1 == 1
L978 impact["static_changes"] == len(record["full"]["changes"]) → 1 == 1
L979 impact["required"] == len(record["required"]) → 0 == 0
L1029 changed["changes"] == ["実装・要件"] → ['実装・要件'] == ['実装・要件']
L1030 reach_calls[-1] == (old, producer, 2) → ('15e1facc1a3... '7', ...}, 2) == ('15e1facc1a3... '7', ...}, 2)
L1031 pr_record["declaration"]["body_sha256"] == hashlib.sha256(body.encode()).hexdigest() → '94cdf118ed1b...9b24e9c51d59c' == '94cdf118ed1b...9b24e9c51d59c'
L1032 pr_record["declaration"]["links"] == {"QA-001": point} → {'QA-001': 't...test_fixture'} == {'QA-001': 't...test_fixture'}
L1033 "原本と保存後の値" in (root / "build/evidence/objectives.md").read_text() → '原本と保存後の値' in '# 要求と受入条件\n\n## QA\n文書の確認\n\n利用者\u3000読者  \n前提\u3000閲覧権  \n文書\u3000最新版\n\n- `GET /api/access-requests`\n- `GET /api/a.../api/profile`\n- `PUT /api/shelf/{key}`\n\n- **QA-001** 原本と保存後の値を照合する。\n  - 検査：`tests/test_fixture.py::test_fixture`\n'
L960 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '4a845e8b3e27...d83a0ff7ce424' == '4a845e8b3e27...d83a0ff7ce424'
期待した例外 ValueError → PR影響証跡の本文と比較版が不一致です。
L960 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '4a845e8b3e27...d83a0ff7ce424' == '4a845e8b3e27...d83a0ff7ce424'
期待した例外 ValueError → PR影響証跡の本文と比較版が不一致です。
L960 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '4a845e8b3e27...d83a0ff7ce424' == '4a845e8b3e27...d83a0ff7ce424'
期待した例外 ValueError → PR本文に「受入変更理由：」と変更内容の根拠を記載してください。
L960 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '4a845e8b3e27...d83a0ff7ce424' == '4a845e8b3e27...d83a0ff7ce424'
期待した例外 ValueError → 機能追加・変更には要件対応と検査先が必要です。
L960 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '89fabd38e757...c5ca887e3967a' == '89fabd38e757...c5ca887e3967a'
L972 impact["source"] == record["source"] == source → '89fabd38e757...c5ca887e3967a' == '89fabd38e757...c5ca887e3967a'
L973 impact["base"] == record["base"] == base → '89fabd38e757...c5ca887e3967a' == '89fabd38e757...c5ca887e3967a'
L974 impact["producer"] == record["producer"] == producer → {'event': 'pu...n': '42', ...} == {'repository'...pr': '7', ...}
L975 impact["attempt"] == record["attempt"] == attempt → 2 == 2
L976 impact["declaration"] == record["declaration"]["status"] == status → '\u7167\u5408\u6e08\u307f' == '\u7167\u5408\u6e08\u307f'
L977 impact["changed_paths"] == len(record["paths"]) → 0 == 0
L978 impact["static_changes"] == len(record["full"]["changes"]) → 0 == 0
L979 impact["required"] == len(record["required"]) → 0 == 0
L1054 result["required"] == ["G1", "G2", "G3", "G4", "G5"] → ['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
L960 read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD") → '1979db8e10a4...5d84baa65c652' == '1979db8e10a4...5d84baa65c652'
L972 impact["source"] == record["source"] == source → '1979db8e10a4...5d84baa65c652' == '1979db8e10a4...5d84baa65c652'
L973 impact["base"] == record["base"] == base → '1979db8e10a4...5d84baa65c652' == '1979db8e10a4...5d84baa65c652'
L974 impact["producer"] == record["producer"] == producer → {'event': 'pu...n': '42', ...} == {'repository'...pr': '7', ...}
L975 impact["attempt"] == record["attempt"] == attempt → 2 == 2
L976 impact["declaration"] == record["declaration"]["status"] == status → '\u7167\u5408\u6e08\u307f' == '\u7167\u5408\u6e08\u307f'
L977 impact["changed_paths"] == len(record["paths"]) → 0 == 0
L978 impact["static_changes"] == len(record["full"]["changes"]) → 0 == 0
L979 impact["required"] == len(record["required"]) → 0 == 0
L1062 result["required"] == ["G1", "G2", "G3", "G4", "G5"] → ['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
期待した例外 ValueError → 必須ジョブの構成が不一致: ['G1', 'G2', 'G3', 'G4', 'G5', 'references']
期待した例外 ValueError → 要件への影響は機能追加または機能変更を指定してください。
期待した例外 ValueError → 要件対応は固定条件IDと対応するテストノードを指定してください。
期待した例外 ValueError → 公開操作の追加・廃止・変更を影響なしと記載できません。
期待した例外 ValueError → 条件ID: QA
L1099 gates.selection(["pyproject.toml"])["changes"] == ["依存"] → ['依存'] == ['依存']
L1100 gates.selection(["docs/readme.md"])["changes"] == ["文書"] → ['文書'] == ['文書']
L1101 gates.selection(["unmapped"])["changes"] == ["影響不明"] → ['影響不明'] == ['影響不明']
L1103 gates.validate_impact_declaration("要件への影響なし：内部のみ", records, {point: "観測"}) == {
        "classification": "影響なし",
        "reason": "内部のみ",
        "links": {},
    } → {'classificat..., 'links': {}} == {'classificat..., 'links': {}}
期待した例外 ValueError → 影響なしの宣言と要件対応を混在できません。
L1113 gates.validate_impact_declaration(declared, records, {point: "観測"}, records)["links"] == {
        "QA-001": point
    } → {'QA-001': 't...test_fixture'} == {'QA-001': 't...test_fixture'}
L1116 gates.validate_impact_declaration(
        declared, records, {point: "観測"}, retired, {}, changed_tests=(point,)
    )["links"] == {"QA-001": point} → {'QA-001': 't...test_fixture'} == {'QA-001': 't...test_fixture'}
L1124 "tests/test_api.py" in affected["impacted_suites"] → 'tests/test_api.py' in ['packages/frontend/tests/test_articles.py', 'packages/frontend/tests/test_controls.py', 'packages/frontend/tests/test...ture/layout/test_boundaries.py', 'tests/architecture/test_api.py', 'tests/architecture/test_browser_boot_unit.py', ...]
L1125 "tests/architecture/test_portal.py" in affected["impacted_suites"] → 'tests/architecture/test_portal.py' in ['packages/frontend/tests/test_articles.py', 'packages/frontend/tests/test_controls.py', 'packages/frontend/tests/test...ture/layout/test_boundaries.py', 'tests/architecture/test_api.py', 'tests/architecture/test_browser_boot_unit.py', ...]
L1126 affected["required"] == ["G1", "G2", "G3", "G4", "G5"] → ['G1', 'G2', 'G3', 'G4', 'G5'] == ['G1', 'G2', 'G3', 'G4', 'G5']
L1174 receipt["source"] == source and receipt["workers"] == 1 → ({'repository'...pr': '7', ...} == {'repository'...pr': '7', ...}
L1175 tuple(r["id"] for r in receipt["stages"]) == ("lifecycle", "intake", "portal", "demo", "guides") → ('lifecycle',...mo', 'guides') == ('lifecycle',...mo', 'guides')
L1179 records_from_node["lifecycle"]["args"] == ["tests/e2e/lifecycle.cjs", "--local"] → ['tests/e2e/l...s', '--local'] == ['tests/e2e/l...s', '--local']
L1180 records_from_node["intake"]["comparison"] == "build/evidence/demo-intake" → 'build/evidence/demo-intake' == 'build/evidence/demo-intake'
L1181 records_from_node["portal"]["comparison"] is None and not records_from_node["portal"]["traced"] → (None is None and not False)
L1182 records_from_node["guides"]["port"] == "8042" and records_from_node["demo"]["port"] == "8043" → ('8042' == '8042'
L1183 all(v["python"] == sys.executable for v in records_from_node.values()) → True
L1186 set(verified["stages"]) == set(browser_runs.COMMANDS) → {'demo', 'gui...le', 'portal'} == {'demo', 'gui...le', 'portal'}
L1187 verified["source"] == source and verified["stages"]["portal"]["versions"] == ["3.12.7"] → ({'event': 'pu...n': '42', ...} == {'repository'...pr': '7', ...}
L1188 verified["inventory"]["app.py"]["sha256"] == hashlib.sha256((src / "app.py").read_bytes()).hexdigest() → 'ce6d3527261e...700ab9ae8d9a5' == 'ce6d3527261e...700ab9ae8d9a5'
L1189 json.loads((recorded / "intake.json").read_text())["traced"] → True
L1194 (
            tuple(row["id"] for row in json.loads((reports / browser_runs.RUN_RECEIPT.name).read_text())["stages"])
            == stages
        ) → ('lifecycle',...rtal', 'demo') == ('lifecycle',...rtal', 'demo')
L1198 set(json.loads((reports / browser_trace.REPORT.name).read_text())["stages"]) == set(stages) → {'demo', 'int...le', 'portal'} == {'demo', 'int...le', 'portal'}
L1194 (
            tuple(row["id"] for row in json.loads((reports / browser_runs.RUN_RECEIPT.name).read_text())["stages"])
            == stages
        ) → ('guides',) == ('guides',)
L1198 set(json.loads((reports / browser_trace.REPORT.name).read_text())["stages"]) == set(stages) → {'guides'} == {'guides'}
L1200 "| portal | 3.12.7 | 2/2 | 4 |" in capsys.readouterr().out → '| portal | 3.12.7 | 2/2 | 4 |' in 'Browser stage lifecycle start\nBrowser stage lifecycle complete (18 ms)\nBrowser stage intake start\nBrowser stage in...| 3.12.7 | 2/2 | 4 |\n| intake | 3.12.7 | 2/2 | 4 |\n| lifecycle | 3.12.7 | 2/2 | 4 |\n| portal | 3.12.7 | 2/2 | 4 |\n'
期待した例外 ValueError → ブラウザー試験の分割数は1または2です。
期待した例外 ValueError → 完了していないブラウザー試験があります。
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/demo_review.cjs']' returned non-zero exit status 9.
L1211 not browser_runs.RUN_RECEIPT.exists() and not browser_trace.REPORT.exists() → (not False and not False)
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/guide_check.cjs']' returned non-zero exit status 9.
L1211 not browser_runs.RUN_RECEIPT.exists() and not browser_trace.REPORT.exists() → (not False and not False)
期待した例外 ValueError → ブラウザーPythonの実行版を確定できません。
期待した例外 ValueError → ブラウザーPythonの実行版を確定できません。
期待した例外 ValueError → ブラウザーPythonの実行元、バンドル、工程または計測に不一致があります。
期待した例外 ValueError → ブラウザーPythonの実行明細がありません: app.py
L1245 measured["part"] == part → 'capture' == 'capture'
L1246 set(measured["stage_samples"]) == set(guide_stage_ranges.PARTS[part]) → {'demo', 'int...le', 'portal'} == {'demo', 'int...le', 'portal'}
L1245 measured["part"] == part → 'guides' == 'guides'
L1246 set(measured["stage_samples"]) == set(guide_stage_ranges.PARTS[part]) → {'guides'} == {'guides'}
L1250 range_report["source"]["sha"] == guide_source → '9b7ad0d3467f...d9ae3cf7c832f' == '9b7ad0d3467f...d9ae3cf7c832f'
L1251 range_report["attempt"] == 2 → 2 == 2
L1252 len(range_report["summary"]["rows"]) == len(browser_runs.COMMANDS) → 5 == 5
L1253 (
            range_report["browser_run_sha256"] == hashlib.sha256(browser_runs.RUN_RECEIPT.read_bytes()).hexdigest()
        ) → 'a39b8aca38e6...3c5c7422750d9' == 'a39b8aca38e6...3c5c7422750d9'
L1257 "Nodeの実行範囲" in capsys.readouterr().out → 'Nodeの実行範囲' in 'Browser stage lifecycle start\nBrowser stage lifecycle complete (18 ms)\nBrowser stage intake start\nBrowser stage in... | 0 | 0 | 0 |\n| demo | 1 | 0 | 0 | 0 |\n| guides | 1 | 0 | 0 | 0 |\n\n条件別内訳：全実行範囲あり 5件、一部実行範囲あり 0件、未実行範囲 0件、未計測 0件\n'
L1250 range_report["source"]["sha"] == guide_source → '9b7ad0d3467f...d9ae3cf7c832f' == '9b7ad0d3467f...d9ae3cf7c832f'
L1251 range_report["attempt"] == 2 → 2 == 2
L1252 len(range_report["summary"]["rows"]) == len(browser_runs.COMMANDS) → 5 == 5
L1253 (
            range_report["browser_run_sha256"] == hashlib.sha256(browser_runs.RUN_RECEIPT.read_bytes()).hexdigest()
        ) → '17b7a3a0e5c3...7f1fea1661f9a' == '17b7a3a0e5c3...7f1fea1661f9a'
L1257 "Nodeの実行範囲" in capsys.readouterr().out → 'Nodeの実行範囲' in 'Browser stage lifecycle start\nBrowser stage portal start\nBrowser stage lifecycle complete (38 ms)\nBrowser stage in... | 0 | 0 | 0 |\n| demo | 1 | 0 | 0 | 0 |\n| guides | 1 | 0 | 0 | 0 |\n\n条件別内訳：全実行範囲あり 5件、一部実行範囲あり 0件、未実行範囲 0件、未計測 0件\n'
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/markdown-intake.cjs']' returned non-zero exit status 9.
L1261 not guide_stage_ranges.REPORT.exists() and not browser_runs.RUN_RECEIPT.exists() → (not False and not False)
L1289 "4ファイル" in capsys.readouterr().out → '4ファイル' in 'Browser stage lifecycle start\nBrowser stage lifecycle complete (37 ms)\nBrowser stage intake start\n同一実行から確認した欠落は4ファイルです。\n'
L1291 (destination / "README.md").read_text() == "原本" → '\u539f\u672c' == '\u539f\u672c'
L1292 json.loads((destination / "merge.json").read_text()) == merged_source | {
        "head": "a" * 40,
        "merged_pr": 9,
    } → {'repository'...'pr': '', ...} == {'sha': 'bbbb...'pr': '', ...}
L1296 (archive / "README.md").read_text().count(merge_sha) == 2 → 2 == 2
L1298 "0ファイル" in capsys.readouterr().out → '0ファイル' in '同一実行から確認した欠落は0ファイルです。\n'
期待した例外 ValueError → 統合SHAが不正です。
期待した例外 ValueError → 既存の統合記録と実行元が異なります。
期待した例外 ValueError → 受入結果が不一致です。
期待した例外 ValueError → 保存に必要な証跡が不足しています。
期待した例外 ValueError → 成果物のリンクは保存できません。
期待した例外 ValueError → 保存先が不正です。
期待した例外 ValueError → 履歴のリンクを更新できません。
期待した例外 ValueError → 索引のリンクを更新できません。
L1341 external.read_text() == "保持" → '\u4fdd\u6301' == '\u4fdd\u6301'
```
