# 要件変更の履歴

各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。
要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、共通試験・各パッケージの単体試験内のインポート、名前で指定した fixture を含む。
変更ファイルは参照用であり、要件との対応や実際に検証したことを示すものではない。
公開モデルの欄は、両版の明示対応から形式検査先の差分を示す。要件の意味が変わったことや検査の実行結果ではない。
DB移行の欄は、migrateと静的に参照するSCHEMA・connectの差分を示す。同じファイルの補助定義を含み、行位置・コメントは比較しない。検査の実行結果ではない。
永続ストレージ配備の欄は、既知のCDK構文からS3の公開遮断・世代管理・保持とDSQLの削除保護・保持だけを比較する。合成結果・実際の配備・検査の実行結果ではない。
非掲載経路の欄は、既知の /login/session のCDK登録と直接参照するハンドラ定義を比較する。稼働時の認証設定や検査の実行結果ではない。
実装・資材影響候補は当時の静的な検査参照と公開操作の登録に基づく。動的実行、要件の意味変更、検査成功は推定しない。
固定Pathのソース読取と明示比較、CJSの固定撮影ID・明示操作要素を区別する。固定引数の操作helper、明示的なPython子処理、NodeVisitorの訪問候補も静的に辿る。動的・曖昧な参照は推定しない。
原本SHA照合の候補は、定義の変更がファイル原本の照合に影響することを示す。個々の関数の実行・動作合格を示さない。パッケージ用の明示importと配布登録の正本を照合する。
Gitの本文に明記された理由だけを根拠とし、記載がない時期は未記録として残す。
読取可能な全版で同じ固定IDの再利用を拒否する。比較不能な版を挟んでも既知の検査を別名に置き換えない。同名検査が複数ある場合は検査先不明とする。
[受入条件から統合SHAを逆引き](history-by-condition.md)

## 全第一親履歴の集計

- 対象：全283版、最初のSHA `9cc210572a68662693392a24c80c1cedfc924e98`、検証対象SHA `405a64c44b16677b8ea1f538502304734b41a47b`。
- 状態：受入テスト定義の変更なし 76版、固定IDの導入前 13版、変更あり 194版。
- 変更理由：Gitに明記なし（件名のみ） 272版、Gitコミット本文の明記 11版。
- 静的未追跡：延べ470件（異なる識別子342件）。復元不能：延べ0ファイル。
- 最新統合差分の未追跡：54件、復元不能：0ファイル。
- 過去の未記録・未追跡を推定で埋めない。延べ件数を現行の未テスト件数に読み替えない。

### 歴史的未追跡の現行版との照合

現行版の静的参照に限る。対応候補は当時の影響・理由・実行成功を証明しない。同一識別子が見つからない場合も廃止・改名・復元不能を推定で区別しない。

- 同じ現行識別子に静的対応候補あり：147件。
- 現行定義あり・静的対応候補未特定：183件。
- 現行定義あり・条件台帳復元不能のため判定なし：0件。
- 現行に同じ識別子を確認できない：12件。

#### 同じ現行識別子に静的対応候補あり

`.github/workflows/recovery.yml`、`Taskfile.yml`、`deploy/aws/github-actions-oidc.yml`、`deploy/aws/verify-failure-filter.json`、`deploy/aws/verify-release-versions.json`、`packages.backend.src.api.unexpected`、`packages.backend.src.responses.security.session_contract`、`packages.backend.src.verification_cleanup.handler`、`packages.database.src.store.Store.window`、`packages.frontend.src.web_app.app.start`、`packages.frontend.src.web_app.app.visibility_changed`、`packages.frontend.src.web_app.native_data_model.__all__`、`packages.infra.app.PortalStack.__init__`、`packages.tools.build_frontend.build`、`packages.tools.build_frontend.prepare`、`packages.tools.ci.alias_history.snapshot`、`packages.tools.ci.artifact_source.lookup`、`packages.tools.ci.browser_coverage.HARNESS`、`packages.tools.ci.browser_coverage.LOCAL_SERVER`、`packages.tools.ci.browser_coverage.LOCK`、`packages.tools.ci.browser_coverage.RUNTIME_ENV`、`packages.tools.ci.browser_coverage.fixture`、`packages.tools.ci.browser_coverage.measure`、`packages.tools.ci.capacity.main`、`packages.tools.ci.dependencies.AUDITOR`、`packages.tools.ci.dependencies.AuditInputError`、`packages.tools.ci.dependencies.FAILURES`、`packages.tools.ci.dependencies.audit_checkout`、`packages.tools.ci.dependencies.comparison`、`packages.tools.ci.dependencies.diagnose`、`packages.tools.ci.dependencies.export`、`packages.tools.ci.dependencies.findings`、`packages.tools.ci.dependencies.git`、`packages.tools.ci.dependencies.record`、`packages.tools.ci.dependencies.scope`、`packages.tools.ci.dependencies.write`、`packages.tools.ci.design_check.INPUTS`、`packages.tools.ci.design_check.check`、`packages.tools.ci.gates.git`、`packages.tools.ci.gates.references`、`packages.tools.ci.guide_images.verify_public`、`packages.tools.ci.guide_stage_ranges.markdown`、`packages.tools.ci.history_impact.DEFS`、`packages.tools.ci.incident.execute`、`packages.tools.ci.lifecycle.diagnostic`、`packages.tools.ci.lifecycle.exercise`、`packages.tools.ci.lifecycle.run`、`packages.tools.ci.native_distribution.assemble`、`packages.tools.ci.native_distribution.main`、`packages.tools.ci.native_spreadsheet_browser.SAFE_ENV`、`packages.tools.ci.native_spreadsheet_browser.run`、`packages.tools.ci.provenance.identity`、`packages.tools.ci.provenance.stage_report_inputs`、`packages.tools.ci.quint_checks.run_all`、`packages.tools.ci.quint_checks.run_implementation`、`packages.tools.ci.reachability.check`、`packages.tools.ci.rollout.BASE`、`packages.tools.ci.rollout.REPO`、`packages.tools.ci.rollout.handoff`、`packages.tools.ci.screen_privacy.FIXTURES`、`packages.tools.ci.screen_privacy.inspect`、`packages.tools.testing.approval_graph_compatibility.DRIVER`、`packages.tools.testing.approval_graph_compatibility.audit_storage_has_index`、`packages.tools.testing.approval_graph_compatibility.compare`、`packages.tools.testing.approval_graph_compatibility.read_observation`、`packages.tools.testing.approval_graph_compatibility.read_observation_contract`、`packages.tools.testing.approval_graph_compatibility.step`、`packages.tools.testing.archive_policy96.extract_archive96`、`packages.tools.testing.authorization_cases.generate`、`packages.tools.testing.browser_contract.current`、`packages.tools.testing.browser_contract.lock`、`packages.tools.testing.browser_contract.observe`、`packages.tools.testing.cedar_observations.extract`、`packages.tools.testing.compare_lean.main`、`packages.tools.testing.coverage_gate.main`、`packages.tools.testing.decision_orders.check`、`packages.tools.testing.encoder_journey.main`、`packages.tools.testing.encoder_journey.replay`、`packages.tools.testing.encoder_journey.sha`、`packages.tools.testing.encoder_journey.summarize`、`packages.tools.testing.encoder_unit.main`、`packages.tools.testing.encoder_unit.run_cases`、`packages.tools.testing.failure_delivery.check_filter`、`packages.tools.testing.failure_delivery.filter_samples`、`packages.tools.testing.failure_delivery.run`、`packages.tools.testing.frontend_build_coverage.fixture_cases`、`packages.tools.testing.frontend_build_coverage.invoke`、`packages.tools.testing.frontend_build_coverage.main`、`packages.tools.testing.frontend_build_coverage.receipt`、`packages.tools.testing.frontend_pyodide_unit.Patch`、`packages.tools.testing.frontend_pyodide_unit.Patch.__init__`、`packages.tools.testing.frontend_pyodide_unit.Patch.context`、`packages.tools.testing.frontend_pyodide_unit.Patch.restore`、`packages.tools.testing.frontend_pyodide_unit.Patch.setattr`、`packages.tools.testing.frontend_pyodide_unit.digest`、`packages.tools.testing.frontend_pyodide_unit.execute`、`packages.tools.testing.frontend_pyodide_unit.run`、`packages.tools.testing.http_trace.STATUS_ASSERTION`、`packages.tools.testing.interruptions.trace`、`packages.tools.testing.lambda_build_coverage.CASES`、`packages.tools.testing.lambda_build_coverage.CONFIG`、`packages.tools.testing.lambda_build_coverage.RUNTIME`、`packages.tools.testing.lambda_build_coverage.SUITE`、`packages.tools.testing.lambda_build_coverage.actual`、`packages.tools.testing.lambda_build_coverage.git`、`packages.tools.testing.lambda_build_coverage.inputs`、`packages.tools.testing.lambda_build_coverage.main`、`packages.tools.testing.lambda_build_coverage.sha`、`packages.tools.testing.lambda_build_coverage.unit`、`packages.tools.testing.mutation.CASES`、`packages.tools.testing.mutation.check`、`packages.tools.testing.mutation.main`、`packages.tools.testing.native_spreadsheet_compatibility.DRIVER`、`packages.tools.testing.native_spreadsheet_compatibility.LEGACY`、`packages.tools.testing.native_spreadsheet_compatibility.LEGACY_READER`、`packages.tools.testing.native_spreadsheet_compatibility.REPORT`、`packages.tools.testing.native_spreadsheet_compatibility.actor_step`、`packages.tools.testing.native_spreadsheet_compatibility.compare`、`packages.tools.testing.native_spreadsheet_compatibility.sha`、`packages.tools.testing.native_spreadsheet_compatibility.synthetic_book`、`packages.tools.testing.publication_replay.CASES`、`packages.tools.testing.publication_replay.MODEL`、`packages.tools.testing.publication_replay.main`、`packages.tools.testing.publication_replay.replay_model`、`packages.tools.testing.recovery.main`、`packages.tools.testing.synthetic_lifecycle.exercise`、`packages.tools.testing.synthetic_lifecycle.handler_event`、`packages.tools.testing.synthetic_lifecycle.receipt`、`packages.tools.testing.tools_cli_coverage.coverage_command`、`packages.tools.testing.tools_cli_coverage.main`、`packages.tools.testing.tools_cli_coverage.measure`、`packages.tools.testing.tools_cli_coverage.stage_details`、`packages.tools.testing.tools_cli_coverage.text_cases`、`packages.tools.testing.type_detection.main`、`packages/frontend/public/index.html`、`packages/frontend/public/ui.css`、`packages/model/encoder/uv.lock`、`packages/tools/ci/readback.sh`、`packages/tools/testing/failure_delivery.py.lock`、`packages/tools/testing/frontend_browser_coverage.cjs`、`packages/tools/testing/synthetic_lifecycle.py.lock`、`tests.architecture.test_expanded_unit88.UnitActor.listing`、`tests.e2e.server.browser_actor`、`tests.paging125.VersionCursor.fetchall`、`tests/formal/cedar/package-lock.json`、`tests/formal/cedar/package.json`、`tests/formal/decision_race.qnt`

#### 現行定義あり・静的対応候補未特定

`conftest.direct_assertion`、`conftest.evidence_case`、`conftest.pytest_addoption`、`conftest.pytest_assertion_pass`、`conftest.pytest_collection_finish`、`packages.backend.src.api.__all__`、`packages.backend.src.apis.announcements.register`、`packages.backend.src.apis.approvals.register`、`packages.backend.src.apis.documents.register`、`packages.backend.src.apis.inquiries.register`、`packages.backend.src.apis.knowledge.register`、`packages.backend.src.apis.organizations.register`、`packages.backend.src.apis.profiles.register`、`packages.backend.src.apis.publication.register`、`packages.backend.src.apis.regulations.register`、`packages.backend.src.apis.reports.register`、`packages.backend.src.office.OfficeBinding`、`packages.backend.src.office.OfficeResult`、`packages.frontend.src.web_app.app.Portal`、`packages.frontend.src.web_app.app.Portal.on_ready`、`packages.frontend.src.web_app.app.back`、`packages.frontend.src.web_app.app.restore`、`packages.frontend.src.web_app.app.unload`、`packages.frontend.src.web_app.native_format.__all__`、`packages.frontend.src.web_app.native_formula.NumericDependencies.edit`、`packages.frontend.src.web_app.pages.intake_ui.IntakeFile.read`、`packages.frontend.src.web_app.pages.intake_ui.file_bytes`、`packages.frontend.src.web_app.rich_editor.reveal_editor_selection`、`packages.model.src.office_analysis.Steps.evaluate`、`packages.model.src.office_arrays.XDA`、`packages.model.src.office_arrays.enclosing_table`、`packages.model.src.office_arrays.metadata`、`packages.model.src.office_arrays.unavailable`、`packages.model.src.office_book.Book.change_value`、`packages.model.src.office_book.Book.projection`、`packages.model.src.office_book.Book.put`、`packages.model.src.office_book.Book.report`、`packages.model.src.office_book.Book.view`、`packages.model.src.office_changes.unique_id`、`packages.model.src.office_document.Document.append`、`packages.model.src.office_document.Document.edit`、`packages.model.src.office_document.Document.markdown`、`packages.model.src.office_document.Document.replace`、`packages.model.src.office_document.Document.view`、`packages.model.src.office_formula.Calculator.invalidate`、`packages.model.src.office_formula.Calculator.limit`、`packages.model.src.office_functions.FUNCTION_INDEX`、`packages.model.src.office_japanese.visible`、`packages.model.src.office_media.describe`、`packages.model.src.office_media.features`、`packages.model.src.office_package.Package.attach_image`、`packages.model.src.office_package.Package.remove_part`、`packages.model.src.office_package.Package.saved_values`、`packages.model.src.office_references.Field.assign`、`packages.model.src.office_review.Review.add_comment`、`packages.model.src.office_review.Review.entry`、`packages.model.src.office_review.Review.open_threads`、`packages.model.src.office_review.Review.part`、`packages.model.src.office_review.Review.propose`、`packages.model.src.office_review.Review.resolve`、`packages.model.src.office_review.Review.summary`、`packages.model.src.office_search.groups`、`packages.model.src.office_search.replace`、`packages.model.src.office_search.segments`、`packages.model.src.spreadsheet_formula.Calculator.limit`、`packages.model.src.spreadsheet_rules.RuleCalculator.lookup`、`packages.model.src.spreadsheet_workbook.Context.find`、`packages.model.src.spreadsheet_workbook.SheetCalculator.external_reference`、`packages.model.src.spreadsheet_workbook.SheetCalculator.lookup`、`packages.model.src.spreadsheet_workbook.SheetCalculator.spend`、`packages.tools.build_frontend.reproduce`、`packages.tools.ci.decision_space.Rule.matches`、`packages.tools.ci.guide_stage_ranges.GuideStageRanges.environment`、`packages.tools.ci.guide_traceability.workflow_refs`、`packages.tools.ci.obligation_scope.Statements.register_sql`、`packages.tools.ci.source_policy.Entry.handle_starttag`、`packages.tools.testing.body_contract.BodyCase.body`、`packages.tools.testing.body_contract.BodyCase.key`、`packages.tools.testing.body_contract.BodyCase.location`、`packages.tools.testing.encoder_probe.main`、`packages.tools.testing.encoder_probe.serve`、`packages.tools.testing.frontend_coverage_boot.measure`、`packages.tools.testing.frontend_coverage_boot.normalize_points`、`packages.tools.testing.http_trace.GOVERNANCE_SETUP`、`packages.tools.testing.http_trace.MODEL_PREPARATION`、`packages.tools.testing.http_trace.NegativeObservation`、`packages.tools.testing.http_trace.NegativeObservation.assertions`、`packages.tools.testing.http_trace.Operation.assertions`、`packages.tools.testing.http_trace.decision_operations`、`packages.tools.testing.http_trace.model_operations`、`packages.tools.testing.http_trace.model_setup`、`packages.tools.testing.http_trace.model_status`、`packages.tools.testing.obligation_runtime.Observation.pytest_runtest_call`、`packages.tools.testing.obligation_runtime.Observation.pytest_runtestloop`、`packages.tools.testing.obligation_runtime.Recorder.case`、`packages.tools.testing.obligation_runtime.Recorder.monitor`、`packages.tools.testing.obligation_runtime.TOOL`、`packages.tools.testing.operation_contract.Cursor.__iter__`、`packages.tools.testing.operation_contract.Cursor.fetchall`、`packages.tools.testing.operation_contract.Cursor.fetchone`、`packages.tools.testing.parameter_contract.Parameter.keys`、`packages.tools.testing.parameter_contract.Parameter.location_for`、`packages.tools.testing.provenance_coverage.main`、`packages.tools.testing.sql_replay.Observe.execute`、`packages.tools.testing.version_compatibility.DRIVER`、`packages.tools.testing.version_compatibility.actor_step`、`packages.tools.testing.version_compatibility.compare`、`packages.tools.testing.version_compatibility.replay`、`packages.tools.testing.wiki_scale.MeasuredStore.decode`、`packages.tools.testing.wiki_scale.MeasuredStore.sql`、`packages/model/encoder/pyproject.toml`、`tests.architecture.layout.http_replay.actor`、`tests.architecture.layout.http_replay.replay`、`tests.architecture.test_expanded_unit88.UnitActor.access_requests`、`tests.architecture.test_expanded_unit88.UnitActor.assignee_candidates`、`tests.architecture.test_expanded_unit88.UnitActor.audience_for`、`tests.architecture.test_expanded_unit88.UnitActor.fence`、`tests.architecture.test_expanded_unit88.UnitActor.groups`、`tests.architecture.test_expanded_unit88.UnitActor.member`、`tests.architecture.test_expanded_unit88.UnitActor.policy`、`tests.architecture.test_expanded_unit88.UnitActor.readable_revision`、`tests.architecture.test_expanded_unit88.UnitActor.row`、`tests.architecture.test_expanded_unit88.UnitActor.scopes`、`tests.architecture.test_expanded_unit88.UnitRecords.document_audit`、`tests.architecture.test_expanded_unit88.UnitRecords.indexed_audit`、`tests.architecture.test_expanded_unit88.UnitRecords.prefetch`、`tests.architecture.test_expanded_unit88.UnitRecords.remove`、`tests.e2e.browser_trace._TRACE_MARK`、`tests.e2e.browser_trace._trace_call`、`tests.e2e.browser_trace._trace_output`、`tests.e2e.browser_trace._trace_prefix`、`tests.e2e.browser_trace._trace_seen`、`tests.e2e.browser_trace.trace_start`、`tests.e2e.legacy_revision100.legacy`、`tests.e2e.native_atomic_fixture100.HEADING`、`tests.e2e.native_atomic_fixture100.TEXT`、`tests.e2e.native_atomic_fixture100.install`、`tests.e2e.operation_snapshot94.fingerprint`、`tests.e2e.server.ORIGIN`、`tests.e2e.server.PORT`、`tests.e2e.server.Portal.do_GET`、`tests.e2e.server.Portal.do_POST`、`tests.e2e.server.Portal.forward`、`tests.e2e.server.Portal.traced_app`、`tests.e2e.server.native_atomic`、`tests.e2e.trace99_invite.EMAIL`、`tests.e2e.trace99_invite.LocalInvitation`、`tests.e2e.trace99_invite.LocalInvitation.invoke`、`tests.e2e.trace99_invite.PAYLOAD`、`tests.e2e.trace99_invite.SUBJECT`、`tests.e2e.trace99_invite.client`、`tests.e2e.trace99_invite.install`、`tests.e2e.video_server.session`、`tests.local.http_assertion_isolation.OPERATION`、`tests.local.http_assertion_isolation.ROUTE`、`tests.local.http_assertion_isolation.TRACE`、`tests.local.http_assertion_isolation.test_http_assertions_still_fail_when_own_checklist_differs`、`tests.local.http_assertion_isolation.test_only_own_assertions_join_the_http_receipt`、`tests.local.http_assertion_isolation.unrelated`、`tests.migration_apps419.run_app`、`tests.migration_stops419.Admin.__enter__`、`tests.migration_stops419.Admin.__exit__`、`tests.migration_stops419.Admin.execute`、`tests.office_boundary.probe`、`tests.office_capacity.run`、`tests.office_trials.SDK`、`tests.office_trials.VALIDATOR`、`tests.office_trials.main`、`tests.paging125.VersionCursor.__iter__`、`tests.test_native_grid.pyodide_format_type_and_css_boundaries`、`tests.test_native_grid.pyodide_grid_empty_history_and_hidden_boundary`、`tests.test_native_grid.pyodide_merged_perimeter_is_not_internal_border`、`tests.test_native_grid.pyodide_tsv_errors_and_atomic_boundaries`、`tests/local/office_excel.ps1`、`tests/local/office_functions.ps1`、`tests/local/office_pages.ps1`、`tests/local/office_release.ps1`、`tests/local/office_reverse.ps1`、`tests/local/office_review.ps1`、`tests/local/office_round.ps1`、`tests/local/office_source.ps1`、`tests/local/office_validate.ps1`、`tests/local/office_word.ps1`

#### 現行に同じ識別子を確認できない

`packages.frontend.src.web_app.intake_ui.IntakeFile.read`、`packages.frontend.src.web_app.intake_ui.file_bytes`、`packages.frontend.src.web_app.session.bind_session`、`packages.frontend.src.web_app.session.callback`、`packages.frontend.src.web_app.ui.mark_dirty`、`packages.tools.ci.objectives.OBJECTIVES`、`tests.conftest.direct_assertion`、`tests.conftest.evidence_case`、`tests.conftest.pytest_addoption`、`tests.conftest.pytest_assertion_pass`、`tests.conftest.pytest_collection_finish`、`tests.e2e.server.api`

- 読取可能な全版で既知の固定ID 769 件（現行参照 769 件）。再利用拒否。

## 9cc210572a68662693392a24c80c1cedfc924e98

第一親：なし
Gitの件名：chore(git): テキストの文字コードと改行を統一

固定IDの導入前

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：当時の固定IDまたは第一親の比較不能
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

## 62d4bd0df11e535b401ec72d0daf570dcf40ccb2

第一親：9cc210572a68662693392a24c80c1cedfc924e98
Gitの件名：chore(git): 文継の開発手順と安全設定を継承

固定IDの導入前

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：当時の固定IDまたは第一親の比較不能
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

## a880055b1f29c7acfacb99aefa448687d11ac367

第一親：62d4bd0df11e535b401ec72d0daf570dcf40ccb2
Gitの件名：Merge pull request #1 from tsuji-tomonori/feat/document-portal

固定IDの導入前

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：当時の固定IDまたは第一親の比較不能
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

公開モデル `tests/formal/publication.qnt`：モデルの追加・廃止で比較不能

DB移行：移行定義の追加・廃止または復元不能で比較できず

永続ストレージ配備 `packages/infra/app.py`：配備定義の追加・廃止で比較不能

非掲載経路 `/login/session`：既知の非掲載経路の導入前

## 4fb775fab0c1d9fd38fbde0a149d96e83f40fc0e

第一親：a880055b1f29c7acfacb99aefa448687d11ac367
Gitの件名：Merge pull request #2 from tsuji-tomonori/fix/migration-diagnostics

固定IDの導入前

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：当時の固定IDまたは第一親の比較不能
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

## 8c11403f104b8c24754abeb10e113703438b1c39

第一親：4fb775fab0c1d9fd38fbde0a149d96e83f40fc0e
Gitの件名：Merge pull request #3 from tsuji-tomonori/fix/dsql-migration

固定IDの導入前

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：当時の固定IDまたは第一親の比較不能
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

DB移行：当時のOPS-006を確認できず
- 対象定義　`packages/backend/src/worker.py::migrate`

## 7e9072beea9c4269dd6c459504e997e02e5f8044

第一親：8c11403f104b8c24754abeb10e113703438b1c39
Gitの件名：Merge pull request #5 from tsuji-tomonori/test/architecture-boundaries

固定IDの導入前

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：当時の固定IDまたは第一親の比較不能
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

## 8cabf96683e6c435b3c636c54185340ad8061164

第一親：7e9072beea9c4269dd6c459504e997e02e5f8044
Gitの件名：Merge pull request #4 from tsuji-tomonori/feat/generated-evidence-docs

固定IDの導入前

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：当時の固定IDまたは第一親の比較不能
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

## ef31a4f9f71a0d8409def6254f6f726e49d92728

第一親：8cabf96683e6c435b3c636c54185340ad8061164
Gitの件名：feat: 文書メタデータと公開・閲覧申請の多段承認を追加 (#6)

固定IDの導入前

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：当時の固定IDまたは第一親の比較不能
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

公開モデル `tests/formal/publication.qnt`：当時の対応を確認できず

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の非掲載経路の導入前

## 68066f424b8b90d52aed4d3ec8c1a9cc949586a6

第一親：ef31a4f9f71a0d8409def6254f6f726e49d92728
Gitの件名：Merge pull request #7 from tsuji-tomonori/feat/approval-summary-formal-guide

固定IDの導入前

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：当時の固定IDまたは第一親の比較不能
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

公開モデル `tests/formal/publication.qnt`：当時の対応を確認できず

## 3fa814d69cb482916a6e0fa27104e8f41d0f2481

第一親：68066f424b8b90d52aed4d3ec8c1a9cc949586a6
Gitの件名：Merge pull request #8 from tsuji-tomonori/test/http-contracts-verification-reports

固定IDの導入前

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：当時の固定IDまたは第一親の比較不能
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

## 85759e5fa4e032e9d535e9ab14c6ce55422a1c6f

第一親：3fa814d69cb482916a6e0fa27104e8f41d0f2481
Gitの件名：Merge pull request #8 from tsuji-tomonori/test/http-contracts-verification-reports

固定IDの導入前

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：当時の固定IDまたは第一親の比較不能
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

## 7baab0208ccce954e43d2536cef590c90633e4d2

第一親：85759e5fa4e032e9d535e9ab14c6ce55422a1c6f
Gitの件名：Merge pull request #9 from tsuji-tomonori/feat/portal-acceptance

固定IDの導入前

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：当時の固定IDまたは第一親の比較不能
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

DB移行：移行定義の差分なし

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：非掲載経路の導入・廃止で比較不能

## 9ae3cd0ac3febcce9f6a3563c17fc9761e2e880d

第一親：7baab0208ccce954e43d2536cef590c90633e4d2
Gitの件名：Merge pull request #10 from tsuji-tomonori/fix/deploy-browser-runner

固定IDの導入前

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：当時の固定IDまたは第一親の比較不能
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

## 626631640e62924d91c645c61602ed9f585d4e32

第一親：9ae3cd0ac3febcce9f6a3563c17fc9761e2e880d
Gitの件名：Merge pull request #11 from tsuji-tomonori/feat/quality-gates

- 追加　ACCESS-001　`tests/test_operations.py::test_browser_session_exchange`
- 追加　ACCESS-002　`tests/test_api.py::test_validation`
- 追加　ACCESS-003　`tests/test_publication.py::test_visibility`
- 追加　ACCESS-004　`tests/test_publication.py::test_policy_changes`
- 追加　ACCESS-005　`tests/test_controls.py::test_claims`
- 追加　ACCESS-006　`tests/test_controls.py::test_group_controls`
- 追加　ACCESS-007　`tests/test_governance.py::test_field_visibility`
- 追加　ACCESS-008　`tests/test_governance.py::test_access_route`
- 追加　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 追加　ACCESS-010　`tests/test_governance.py::test_reassigned_reviewer`
- 追加　ACCESS-011　`tests/test_governance.py::test_inherited_access_policy`
- 追加　ACCESS-012　`tests/test_governance.py::test_conditional_approval`
- 追加　ACCESS-013　`tests/test_governance.py::test_metadata_descendants`
- 追加　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 追加　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 追加　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 追加　ACCESS-017　`tests/architecture/test_api.py::test_api_routes`
- 追加　ACCESS-018　`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`
- 追加　ACCESS-019　`tests/architecture/test_infrastructure.py::test_portal_origins`
- 追加　KNOW-001　`tests/test_embeddings.py::test_encoder`
- 追加　KNOW-002　`tests/test_embeddings.py::test_semantic_retrieval`
- 追加　KNOW-003　`tests/test_publication.py::test_answer`
- 追加　KNOW-004　`tests/test_publication.py::test_grounded_review`
- 追加　KNOW-005　`tests/test_http_contracts.py::test_approval_and_review_contract`
- 追加　KNOW-006　`tests/test_api.py::test_portal_journey`
- 追加　KNOW-007　`tests/test_controls.py::test_decision_table`
- 追加　OPS-001　`tests/architecture/test_infrastructure.py::test_individual_rollback`
- 追加　OPS-002　`tests/test_operations.py::test_api_trace`
- 追加　OPS-003　`tests/test_operations.py::test_error_notification`
- 追加　OPS-004　`tests/test_storage.py::test_store_concurrency`
- 追加　OPS-005　`tests/test_storage.py::test_aws_adapters`
- 追加　OPS-006　`tests/test_storage.py::test_migration`
- 追加　OPS-007　`tests/test_storage.py::test_worker_retries`
- 追加　OPS-008　`tests/test_storage.py::test_document_audit_scale`
- 追加　OPS-009　`tests/test_storage.py::test_document_listing_query_budget`
- 追加　OPS-010　`tests/architecture/test_infrastructure.py::test_releases_and_errors`
- 追加　OPS-011　`tests/architecture/test_infrastructure.py::test_durable_storage`
- 追加　OPS-012　`tests/architecture/test_distribution.py::test_lambda_sources`
- 追加　OPS-013　`tests/architecture/test_distribution.py::test_encoder_assets`
- 追加　OPS-014　`tests/test_storage.py::test_store_records`
- 追加　PUB-001　`tests/test_publication.py::test_publication`
- 追加　PUB-002　`tests/test_publication.py::test_revision_conflict`
- 追加　PUB-003　`tests/test_governance.py::test_publication_roles_and_history`
- 追加　PUB-004　`tests/test_controls.py::test_revision_limits`
- 追加　PUB-005　`tests/test_controls.py::test_queue_publication`
- 追加　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 追加　QA-001　`tests/architecture/test_dependencies.py::test_all_packages_have_dependency_rules`
- 追加　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 追加　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 追加　QA-004　`tests/architecture/test_item_evidence.py::test_item_evidence`
- 追加　QA-005　`tests/architecture/test_item_evidence.py::test_sanitized_observations`
- 追加　QA-006　`tests/architecture/test_design_docs.py::test_generated_design`
- 追加　QA-007　`tests/architecture/test_design_docs.py::test_formal_docs`
- 追加　QA-008　`tests/architecture/test_verification.py::test_required_verification_jobs`
- 追加　QA-009　`tests/architecture/test_verification.py::test_generated_contracts`
- 追加　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 追加　QA-011　`tests/architecture/test_http_evidence.py::test_contract_evidence`
- 追加　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 追加　QA-013　`tests/architecture/test_verification.py::test_objective_mapping`
- 追加　QA-014　`tests/architecture/test_quality_gates.py::test_gate_results`
- 追加　QA-015　`tests/architecture/test_quality_gates.py::test_evidence_identity`
- 追加　QA-016　`tests/architecture/test_quality_gates.py::test_reproducible_outputs`
- 追加　QA-017　`tests/architecture/test_quality_gates.py::test_requirement_changes`
- 追加　QA-018　`tests/architecture/test_quality_gates.py::test_source_placement`
- 追加　QA-019　`tests/architecture/test_quality_gates.py::test_release_selection`
- 追加　QA-020　`tests/architecture/test_quality_gates.py::test_gate_layout`
- 追加　QA-021　`tests/architecture/test_quality_gates.py::test_archive_lineage`
- 追加　QA-022　`tests/architecture/test_quality_gates.py::test_condition_results`
- 追加　QA-023　`tests/architecture/test_quality_gates.py::test_policy_provenance`
- 追加　UI-001　`tests/architecture/test_portal.py::test_required_fields_match_models`
- 追加　UI-002　`tests/architecture/test_portal.py::test_guide_steps_have_browser_evidence`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：固定ID導入時（第一親に固定IDなし）
- 静的変更 69 件、影響候補 20 条件、未追跡 19 件、復元不能 0 ファイル。
- 候補条件：KNOW-007、OPS-014、PUB-006、QA-005、QA-008、QA-009、QA-010、QA-012、QA-013、QA-014、QA-015、QA-016、QA-017、QA-018、QA-019、QA-020、QA-021、QA-022、QA-023、UI-002

## 2c40aea2c96680e84beabdc95891531ffe7d6db7

第一親：626631640e62924d91c645c61602ed9f585d4e32
Gitの件名：Merge pull request #13 from tsuji-tomonori/fix/contract-gate-bindings

- 変更　ACCESS-001　`tests/test_operations.py::test_browser_session_exchange`
- 変更　ACCESS-002　`tests/test_api.py::test_validation`
- 変更　ACCESS-003　`tests/test_publication.py::test_visibility`
- 変更　ACCESS-004　`tests/test_publication.py::test_policy_changes`
- 変更　ACCESS-005　`tests/test_controls.py::test_claims`
- 変更　ACCESS-006　`tests/test_controls.py::test_group_controls`
- 変更　ACCESS-007　`tests/test_governance.py::test_field_visibility`
- 変更　ACCESS-008　`tests/test_governance.py::test_access_route`
- 変更　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 変更　ACCESS-010　`tests/test_governance.py::test_reassigned_reviewer`
- 変更　ACCESS-011　`tests/test_governance.py::test_inherited_access_policy`
- 変更　ACCESS-012　`tests/test_governance.py::test_conditional_approval`
- 変更　ACCESS-013　`tests/test_governance.py::test_metadata_descendants`
- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-017　`tests/architecture/test_api.py::test_api_routes`
- 変更　ACCESS-018　`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`
- 変更　ACCESS-019　`tests/architecture/test_infrastructure.py::test_portal_origins`
- 変更　KNOW-001　`tests/test_embeddings.py::test_encoder`
- 変更　KNOW-002　`tests/test_embeddings.py::test_semantic_retrieval`
- 変更　KNOW-003　`tests/test_publication.py::test_answer`
- 変更　KNOW-004　`tests/test_publication.py::test_grounded_review`
- 変更　KNOW-005　`tests/test_http_contracts.py::test_approval_and_review_contract`
- 変更　KNOW-006　`tests/test_api.py::test_portal_journey`
- 変更　KNOW-007　`tests/test_controls.py::test_decision_table`
- 変更　OPS-001　`tests/architecture/test_infrastructure.py::test_individual_rollback`
- 変更　OPS-002　`tests/test_operations.py::test_api_trace`
- 変更　OPS-003　`tests/test_operations.py::test_error_notification`
- 変更　OPS-004　`tests/test_storage.py::test_store_concurrency`
- 変更　OPS-005　`tests/test_storage.py::test_aws_adapters`
- 変更　OPS-006　`tests/test_storage.py::test_migration`
- 変更　OPS-007　`tests/test_storage.py::test_worker_retries`
- 変更　OPS-008　`tests/test_storage.py::test_document_audit_scale`
- 変更　OPS-009　`tests/test_storage.py::test_document_listing_query_budget`
- 変更　OPS-010　`tests/architecture/test_infrastructure.py::test_releases_and_errors`
- 変更　OPS-011　`tests/architecture/test_infrastructure.py::test_durable_storage`
- 変更　OPS-012　`tests/architecture/test_distribution.py::test_lambda_sources`
- 変更　OPS-013　`tests/architecture/test_distribution.py::test_encoder_assets`
- 変更　OPS-014　`tests/test_storage.py::test_store_records`
- 変更　PUB-001　`tests/test_publication.py::test_publication`
- 変更　PUB-002　`tests/test_publication.py::test_revision_conflict`
- 変更　PUB-003　`tests/test_governance.py::test_publication_roles_and_history`
- 変更　PUB-004　`tests/test_controls.py::test_revision_limits`
- 変更　PUB-005　`tests/test_controls.py::test_queue_publication`
- 変更　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 変更　QA-017　`tests/architecture/test_quality_gates.py::test_requirement_changes`
- 変更　QA-018　`tests/architecture/test_quality_gates.py::test_source_placement`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 9 件、影響候補 5 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：QA-009、QA-013、QA-017、QA-018、QA-023

## a11a6509a385cfe13c6dc50714896f9fa51aa71d

第一親：2c40aea2c96680e84beabdc95891531ffe7d6db7
Gitの件名：Merge pull request #14 from tsuji-tomonori/fix/purpose-navigation

- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 追加　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 84 件、影響候補 52 条件、未追跡 9 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、KNOW-004、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、QA-002、QA-003、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、UI-002、UI-003

## 2ed97e48df5c5d401dfa85ee44513c2f21c962c4

第一親：a11a6509a385cfe13c6dc50714896f9fa51aa71d
Gitの件名：Merge pull request #45 from tsuji-tomonori/feat/43-boundary-docstrings

- 追加　QA-024　`tests/architecture/test_design_docs.py::test_public_module_descriptions`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 5 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-009、QA-013、QA-017、QA-023、QA-024

DB移行：移行定義の差分なし

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## 7720a7ae5667f041deaf87ce27288f953b833e2c

第一親：2ed97e48df5c5d401dfa85ee44513c2f21c962c4
Gitの件名：Merge pull request #46 from tsuji-tomonori/ci/18-acceptance-verdict

- 追加　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 4 件、影響候補 8 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-013、QA-017、QA-020、QA-023、QA-025

## c7b90b20eb5d833ccc0c6d76f9377cec5343b50a

第一親：7720a7ae5667f041deaf87ce27288f953b833e2c
Gitの件名：Merge pull request #47 from tsuji-tomonori/test/16-deployed-login

- 変更　ACCESS-018　`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`
- 変更　ACCESS-019　`tests/architecture/test_infrastructure.py::test_portal_origins`
- 追加　ACCESS-020　`tests/architecture/test_infrastructure.py::test_smoke_identities`
- 追加　ACCESS-021　`tests/architecture/test_infrastructure.py::test_smoke_authentication_wait`
- 追加　ACCESS-022　`tests/architecture/test_infrastructure.py::test_smoke_cleanup`
- 変更　OPS-001　`tests/architecture/test_infrastructure.py::test_individual_rollback`
- 変更　OPS-010　`tests/architecture/test_infrastructure.py::test_releases_and_errors`
- 変更　OPS-011　`tests/architecture/test_infrastructure.py::test_durable_storage`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 12 件、影響候補 17 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、OPS-001、OPS-010、OPS-011、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、UI-002

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## da9b9ba3aa4f227ebc51846252c1bfe06727e8a2

第一親：c7b90b20eb5d833ccc0c6d76f9377cec5343b50a
Gitの件名：Merge pull request #48 from tsuji-tomonori/ci/19-recover-evidence

- 追加　QA-026　`tests/architecture/test_quality_gates.py::test_archive_recovery`
- 追加　QA-027　`tests/architecture/test_quality_gates.py::test_evidence_write_permissions`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 6 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：QA-009、QA-013、QA-017、QA-023、QA-026、QA-027

## a4ea22b62706e357ebe829c5b41b0b5ce2fca760

第一親：da9b9ba3aa4f227ebc51846252c1bfe06727e8a2
Gitの件名：Merge pull request #52 from tsuji-tomonori/ci/20-full-ci-plan

- 追加　QA-032　`tests/architecture/test_quality_gates.py::test_quint_shard_plan`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 9 件、影響候補 9 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-013、QA-017、QA-020、QA-023、QA-027、QA-032

## 32abf466cb724355b0f0de14eabc72c2d62040b6

第一親：a4ea22b62706e357ebe829c5b41b0b5ce2fca760
Gitの件名：Merge pull request #54 from tsuji-tomonori/feat/17-release-lifecycle

- 追加　OPS-016　`tests/test_storage.py::test_lifecycle_cleanup`
- 追加　OPS-017　`tests/test_storage.py::test_lifecycle_verdict`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 19 件、影響候補 15 条件、未追跡 5 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-006、OPS-016、OPS-017、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、QA-027、QA-032

DB移行：移行定義が変更
- 対象定義　`packages/backend/src/worker.py::migrate`
- 当時の明示対応　OPS-006　`tests/test_storage.py::test_migration`

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## 4cd474ac07e9056bedbf36a241932acb928cb921

第一親：32abf466cb724355b0f0de14eabc72c2d62040b6
Gitの件名：Merge pull request #51 from tsuji-tomonori/feat/22-http-contracts

- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 追加　QA-029　`tests/test_http_contracts.py::test_concurrent_update_contract`
- 追加　QA-030　`tests/architecture/test_api.py::test_response_schema_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 61 件、影響候補 58 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-016、OPS-017、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、QA-009、QA-011、QA-013、QA-017、QA-023、QA-029、QA-030

## b2d73e1dd81b74e599c42ba8713373d8b3910e3b

第一親：4cd474ac07e9056bedbf36a241932acb928cb921
Gitの件名：Merge pull request #55 from tsuji-tomonori/feat/23-browser-session

- 追加　ACCESS-023　`tests/test_operations.py::test_tab_session_binding`
- 変更　OPS-017　`tests/test_storage.py::test_lifecycle_verdict`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 16 件、影響候補 16 条件、未追跡 5 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-023、OPS-017、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、QA-027、QA-030、QA-032、UI-002

## 70c66edbbf18c2c5f8bd63ed3143dc8bced0851b

第一親：b2d73e1dd81b74e599c42ba8713373d8b3910e3b
Gitの件名：Merge pull request #53 from tsuji-tomonori/ci/21-dependabot

- 追加　QA-031　`tests/architecture/test_quality_gates.py::test_dependency_artifacts`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 4 件、影響候補 11 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-013、QA-017、QA-020、QA-023、QA-027、QA-030、QA-031、QA-032

## 5ac34c1d7ec6a82397dba7446af38fbc515dc572

第一親：70c66edbbf18c2c5f8bd63ed3143dc8bced0851b
Gitの件名：Merge pull request #56 from tsuji-tomonori/feat/24-group-directory

- 変更　ACCESS-001　`tests/test_operations.py::test_browser_session_exchange`
- 変更　ACCESS-002　`tests/test_api.py::test_validation`
- 変更　ACCESS-003　`tests/test_publication.py::test_visibility`
- 変更　ACCESS-004　`tests/test_publication.py::test_policy_changes`
- 変更　ACCESS-005　`tests/test_controls.py::test_claims`
- 変更　ACCESS-006　`tests/test_controls.py::test_group_controls`
- 変更　ACCESS-007　`tests/test_governance.py::test_field_visibility`
- 変更　ACCESS-008　`tests/test_governance.py::test_access_route`
- 変更　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 変更　ACCESS-010　`tests/test_governance.py::test_reassigned_reviewer`
- 変更　ACCESS-011　`tests/test_governance.py::test_inherited_access_policy`
- 変更　ACCESS-012　`tests/test_governance.py::test_conditional_approval`
- 変更　ACCESS-013　`tests/test_governance.py::test_metadata_descendants`
- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-017　`tests/architecture/test_api.py::test_api_routes`
- 変更　ACCESS-018　`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`
- 変更　ACCESS-019　`tests/architecture/test_infrastructure.py::test_portal_origins`
- 変更　ACCESS-020　`tests/architecture/test_infrastructure.py::test_smoke_identities`
- 変更　ACCESS-021　`tests/architecture/test_infrastructure.py::test_smoke_authentication_wait`
- 変更　ACCESS-022　`tests/architecture/test_infrastructure.py::test_smoke_cleanup`
- 変更　ACCESS-023　`tests/test_operations.py::test_tab_session_binding`
- 追加　ACCESS-024　`tests/test_governance.py::test_directory_membership`
- 追加　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 追加　ACCESS-026　`tests/test_governance.py::test_cognito_invitation_retry`
- 変更　OPS-010　`tests/architecture/test_infrastructure.py::test_releases_and_errors`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 24 件、影響候補 61 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、KNOW-006、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-016、OPS-017、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、QA-027、QA-030、QA-032、UI-002

DB移行：移行定義の差分なし

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## 5044e6850dc5672aa53739d3d3f9a3b4a4cf6ba3

第一親：5ac34c1d7ec6a82397dba7446af38fbc515dc572
Gitの件名：Merge pull request #58 from tsuji-tomonori/feat/25-governance-changes

- 変更　ACCESS-001　`tests/test_operations.py::test_browser_session_exchange`
- 変更　ACCESS-002　`tests/test_api.py::test_validation`
- 変更　ACCESS-003　`tests/test_publication.py::test_visibility`
- 変更　ACCESS-004　`tests/test_publication.py::test_policy_changes`
- 変更　ACCESS-005　`tests/test_controls.py::test_claims`
- 変更　ACCESS-006　`tests/test_controls.py::test_group_controls`
- 変更　ACCESS-007　`tests/test_governance.py::test_field_visibility`
- 変更　ACCESS-008　`tests/test_governance.py::test_access_route`
- 変更　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 変更　ACCESS-010　`tests/test_governance.py::test_reassigned_reviewer`
- 変更　ACCESS-011　`tests/test_governance.py::test_inherited_access_policy`
- 変更　ACCESS-012　`tests/test_governance.py::test_conditional_approval`
- 変更　ACCESS-013　`tests/test_governance.py::test_metadata_descendants`
- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-017　`tests/architecture/test_api.py::test_api_routes`
- 変更　ACCESS-018　`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`
- 変更　ACCESS-019　`tests/architecture/test_infrastructure.py::test_portal_origins`
- 変更　ACCESS-020　`tests/architecture/test_infrastructure.py::test_smoke_identities`
- 変更　ACCESS-021　`tests/architecture/test_infrastructure.py::test_smoke_authentication_wait`
- 変更　ACCESS-022　`tests/architecture/test_infrastructure.py::test_smoke_cleanup`
- 変更　ACCESS-023　`tests/test_operations.py::test_tab_session_binding`
- 変更　ACCESS-024　`tests/test_governance.py::test_directory_membership`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-026　`tests/test_governance.py::test_cognito_invitation_retry`
- 追加　ACCESS-027　`tests/test_governance.py::test_move_and_remove_group`
- 追加　ACCESS-028　`tests/test_governance.py::test_admin_role_change`
- 追加　ACCESS-029　`tests/test_governance.py::test_notification_organizations`
- 追加　PUB-007　`tests/test_governance.py::test_revoked_publication_approver`
- 変更　QA-017　`tests/architecture/test_quality_gates.py::test_requirement_changes`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 37 件、影響候補 71 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-016、OPS-017、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、QA-027、QA-030、QA-032、UI-002

## 887d30eca23684e28c6811a25c27a451344d9eeb

第一親：5044e6850dc5672aa53739d3d3f9a3b4a4cf6ba3
Gitの件名：Merge pull request #59 from tsuji-tomonori/test/26-model-authorization

- 追加　ACCESS-030　`tests/test_model_authorization.py::test_authorization_decisions`
- 追加　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 追加　ACCESS-032　`tests/test_model_authorization.py::test_model_case_coverage`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 19 件、影響候補 14 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：ACCESS-030、ACCESS-031、ACCESS-032、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、QA-027、QA-030、QA-032

## 84d64eb58c21d46661caf0e9ad93187c0bcd1611

第一親：887d30eca23684e28c6811a25c27a451344d9eeb
Gitの件名：Merge pull request #60 from tsuji-tomonori/test/27-cedar-comparison

- 変更　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 追加　ACCESS-033　`tests/architecture/test_api.py::test_openapi_permission_inventory`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 14 件、影響候補 13 条件、未追跡 4 件、復元不能 0 ファイル。
- 候補条件：ACCESS-031、ACCESS-032、ACCESS-033、QA-008、QA-009、QA-010、QA-013、QA-017、QA-020、QA-023、QA-027、QA-030、QA-032

## aa94318ec8792f657b5bc676e0deb19fab40325c

第一親：84d64eb58c21d46661caf0e9ad93187c0bcd1611
Gitの件名：Merge pull request #57 from tsuji-tomonori/feat/28-structured-logs

- 変更　OPS-002　`tests/test_operations.py::test_api_trace`
- 変更　OPS-003　`tests/test_operations.py::test_error_notification`
- 追加　OPS-018　`tests/test_operations.py::test_publication_log_chain`
- 追加　OPS-019　`tests/architecture/test_design_docs.py::test_log_dictionary_and_writers`
- 変更　PUB-005　`tests/test_controls.py::test_queue_publication`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 23 件、影響候補 21 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-004、ACCESS-032、KNOW-006、OPS-002、OPS-003、OPS-007、OPS-018、OPS-019、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、QA-009、QA-013、QA-017、QA-023、QA-030

DB移行：移行定義の差分なし

## 822c1252c197d9a5dbe452a619df1dff53248a4d

第一親：aa94318ec8792f657b5bc676e0deb19fab40325c
Gitの件名：Merge pull request #63 from tsuji-tomonori/feat/29-failure-delivery

- 変更　OPS-003　`tests/test_operations.py::test_error_notification`
- 変更　OPS-018　`tests/test_operations.py::test_publication_log_chain`
- 追加　OPS-020　`tests/test_operations.py::test_failure_categories`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 25 件、影響候補 31 条件、未追跡 6 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-004、ACCESS-021、ACCESS-022、ACCESS-032、KNOW-006、OPS-002、OPS-003、OPS-007、OPS-018、OPS-019、OPS-020、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、QA-027、QA-030、QA-032、UI-002

DB移行：移行定義の差分なし

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## 11d6759335dfba500edc9dccb2670cdea7790bde

第一親：822c1252c197d9a5dbe452a619df1dff53248a4d
Gitの件名：Merge pull request #77 from tsuji-tomonori/integration/remaining-issues

- 追加　ACCESS-040　`tests/test_model_authorization.py::test_attachment_revocation_window`
- 追加　OPS-040　`tests/architecture/test_infrastructure.py::test_bucket_protection`
- 追加　OPS-041　`tests/test_operations.py::test_production_receipt`
- 追加　OPS-044　`tests/architecture/test_infrastructure.py::test_crypto_inventory`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 20 件、影響候補 44 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-040、OPS-040、OPS-041、OPS-044、QA-006、QA-009、QA-010、QA-013、QA-017、QA-023、QA-030

永続ストレージ配備 `packages/infra/app.py`：永続ストレージ配備定義が変更
- 対象リソース　`AWS::S3::Bucket/Evidence`
- 当時の明示対応　OPS-011　`tests/architecture/test_infrastructure.py::test_durable_storage`

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## 6f2a26e35d3ab9854f20e916fb16dee736006872

第一親：11d6759335dfba500edc9dccb2670cdea7790bde
Gitの件名：Merge pull request #78 from tsuji-tomonori/integration/remaining-work

- 変更　ACCESS-002　`tests/test_api.py::test_validation`
- 変更　ACCESS-003　`tests/test_publication.py::test_visibility`
- 変更　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-018　`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`
- 変更　ACCESS-019　`tests/architecture/test_infrastructure.py::test_portal_origins`
- 変更　ACCESS-023　`tests/test_operations.py::test_tab_session_binding`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-028　`tests/test_governance.py::test_admin_role_change`
- 変更　ACCESS-029　`tests/test_governance.py::test_notification_organizations`
- 変更　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 追加　ACCESS-035　`tests/architecture/test_portal.py::test_task_share_routes`
- 変更　ACCESS-040　`tests/test_model_authorization.py::test_attachment_revocation_window`
- 変更　KNOW-001　`tests/test_embeddings.py::test_encoder`
- 変更　KNOW-005　`tests/test_http_contracts.py::test_approval_and_review_contract`
- 変更　KNOW-006　`tests/test_api.py::test_portal_journey`
- 追加　KNOW-035　`tests/test_model_authorization.py::test_search_revocation_projection`
- 追加　KNOW-036　`tests/test_governance.py::test_answer_handoff_requires_owner`
- 追加　KNOW-037　`tests/test_embeddings.py::test_model_failure_falls_back`
- 追加　KNOW-038　`tests/test_model_authorization.py::test_answer_candidate_boundary`
- 変更　OPS-001　`tests/architecture/test_infrastructure.py::test_individual_rollback`
- 変更　OPS-002　`tests/test_operations.py::test_api_trace`
- 変更　OPS-003　`tests/test_operations.py::test_error_notification`
- 変更　OPS-004　`tests/test_storage.py::test_store_concurrency`
- 変更　OPS-005　`tests/test_storage.py::test_aws_adapters`
- 変更　OPS-006　`tests/test_storage.py::test_migration`
- 変更　OPS-007　`tests/test_storage.py::test_worker_retries`
- 変更　OPS-008　`tests/test_storage.py::test_document_audit_scale`
- 変更　OPS-009　`tests/test_storage.py::test_document_listing_query_budget`
- 変更　OPS-010　`tests/architecture/test_infrastructure.py::test_releases_and_errors`
- 変更　OPS-011　`tests/architecture/test_infrastructure.py::test_durable_storage`
- 変更　OPS-012　`tests/architecture/test_distribution.py::test_lambda_sources`
- 変更　OPS-013　`tests/architecture/test_distribution.py::test_encoder_assets`
- 変更　OPS-014　`tests/test_storage.py::test_store_records`
- 追加　OPS-015　`tests/architecture/test_distribution.py::test_dsql_layer`
- 変更　OPS-016　`tests/test_storage.py::test_lifecycle_cleanup`
- 変更　OPS-017　`tests/test_storage.py::test_lifecycle_verdict`
- 変更　OPS-018　`tests/test_operations.py::test_publication_log_chain`
- 変更　OPS-019　`tests/architecture/test_design_docs.py::test_log_dictionary_and_writers`
- 変更　OPS-020　`tests/test_operations.py::test_failure_categories`
- 追加　OPS-030　`tests/test_governance.py::test_activity_inquiry_access`
- 追加　OPS-039　`tests/test_operations.py::test_alias_source_history`
- 変更　OPS-040　`tests/architecture/test_infrastructure.py::test_bucket_protection`
- 変更　OPS-041　`tests/test_operations.py::test_production_receipt`
- 追加　OPS-042　`tests/test_storage.py::test_wiki_scale_distribution_and_budget`
- 変更　OPS-044　`tests/architecture/test_infrastructure.py::test_crypto_inventory`
- 追加　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 追加　PUB-032　`tests/test_publication.py::test_legacy_vote_replay`
- 追加　PUB-033　`tests/architecture/test_portal.py::test_editor_preview_contract`
- 追加　PUB-034　`tests/test_publication.py::test_editor_old_revision`
- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 追加　QA-028　`tests/architecture/test_verification.py::test_sdk_type_detection`
- 変更　QA-029　`tests/test_http_contracts.py::test_concurrent_update_contract`
- 変更　UI-001　`tests/architecture/test_portal.py::test_required_fields_match_models`
- 追加　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 133 件、影響候補 106 条件、未追跡 19 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、QA-002、QA-003、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-027、QA-028、QA-029、QA-030、QA-031、QA-032、UI-001、UI-002、UI-003、UI-034

DB移行：移行定義の差分なし

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## d09a60b4851a02348ad10c2610ba442095f1bb4d

第一親：6f2a26e35d3ab9854f20e916fb16dee736006872
Gitの件名：Merge pull request #79 from tsuji-tomonori/fix/verify-release-read-policy

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：影響候補を特定できず
- 静的変更 1 件、影響候補 0 条件、未追跡 1 件、復元不能 0 ファイル。

## a3b74762d4ecd34faebdd5ad30359324cacd618d

第一親：d09a60b4851a02348ad10c2610ba442095f1bb4d
Gitの件名：Merge pull request #80 from tsuji-tomonori/fix/verified-dependency-updates

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 7 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-020、QA-023、QA-027、QA-032

## 241f750ad662c32e1acf4fadd7f6117ef8371d14

第一親：a3b74762d4ecd34faebdd5ad30359324cacd618d
Gitの件名：Merge pull request #82 from tsuji-tomonori/fix/deployment-version-read

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：影響候補を特定できず
- 静的変更 1 件、影響候補 0 条件、未追跡 1 件、復元不能 0 ファイル。

## 454416c7cfc629d828613d8313adcffd34ed0524

第一親：241f750ad662c32e1acf4fadd7f6117ef8371d14
Gitの件名：Merge pull request #83 from tsuji-tomonori/fix/lifecycle-stage-report

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 8 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032

## 4d43daa309904300641afaf79bde9e6029202e09

第一親：454416c7cfc629d828613d8313adcffd34ed0524
Gitの件名：Merge pull request #129 from tsuji-tomonori/fix/84-publication-and-access

- 変更　ACCESS-040　`tests/test_model_authorization.py::test_attachment_revocation_window`
- 追加　ACCESS-041　`tests/test_model_authorization.py::test_revocation_during_read`
- 変更　KNOW-004　`tests/test_publication.py::test_grounded_review`
- 変更　OPS-004　`tests/test_storage.py::test_store_concurrency`
- 変更　OPS-005　`tests/test_storage.py::test_aws_adapters`
- 変更　OPS-018　`tests/test_operations.py::test_publication_log_chain`
- 変更　PUB-005　`tests/test_controls.py::test_queue_publication`
- 変更　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 追加　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 追加　PUB-036　`tests/test_publication.py::test_rejected_vote_state`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 追加　QA-033　`tests/architecture/test_quality_gates.py::test_mutation_judgement`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 32 件、影響候補 102 条件、未追跡 4 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-020、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-033、UI-034

公開モデル `tests/formal/publication.qnt`：関連する形式検査先が変更
- 当時の明示対応　PUB-001　`tests/test_publication.py::test_publication`
- 当時の明示対応　PUB-006　`tests/test_publication.py::test_model_publication_replay`

DB移行：移行定義の差分なし

## 09d0501aa1e2717c609d65696b7fe077c8cc865e

第一親：4d43daa309904300641afaf79bde9e6029202e09
Gitの件名：Merge pull request #130 from tsuji-tomonori/feat/84-artifact-and-editor

- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 追加　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 追加　QA-035　`tests/architecture/test_quality_gates.py::test_repository_hooks`
- 追加　QA-036　`tests/architecture/test_quality_gates.py::test_retry_selection`
- 追加　UI-035　`tests/architecture/test_portal.py::test_editor_table_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 23 件、影響候補 20 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、PUB-033、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、QA-027、QA-030、QA-032、QA-034、QA-035、QA-036、UI-002、UI-035

## 87eda7de8612216e01769d999c932c479afa3a61

第一親：09d0501aa1e2717c609d65696b7fe077c8cc865e
Gitの件名：Merge pull request #131 from tsuji-tomonori/feat/84-replay-and-delivery

- 変更　ACCESS-002　`tests/test_api.py::test_validation`
- 変更　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-028　`tests/test_governance.py::test_admin_role_change`
- 変更　ACCESS-029　`tests/test_governance.py::test_notification_organizations`
- 変更　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 変更　ACCESS-040　`tests/test_model_authorization.py::test_attachment_revocation_window`
- 変更　ACCESS-041　`tests/test_model_authorization.py::test_revocation_during_read`
- 変更　KNOW-005　`tests/test_http_contracts.py::test_approval_and_review_contract`
- 変更　KNOW-006　`tests/test_api.py::test_portal_journey`
- 変更　KNOW-035　`tests/test_model_authorization.py::test_search_revocation_projection`
- 変更　KNOW-036　`tests/test_governance.py::test_answer_handoff_requires_owner`
- 変更　KNOW-038　`tests/test_model_authorization.py::test_answer_candidate_boundary`
- 変更　OPS-030　`tests/test_governance.py::test_activity_inquiry_access`
- 変更　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 変更　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 追加　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 変更　QA-029　`tests/test_http_contracts.py::test_concurrent_update_contract`
- 変更　QA-036　`tests/architecture/test_quality_gates.py::test_retry_selection`
- 追加　QA-037　`tests/architecture/test_distribution.py::test_offline_inventory`
- 追加　QA-038　`tests/architecture/test_quality_gates.py::test_regression_control`
- 追加　QA-039　`tests/architecture/test_quality_gates.py::test_audit_outcomes`
- 追加　QA-040　`tests/architecture/test_quality_gates.py::test_coverage_inventory`
- 追加　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 47 件、影響候補 45 条件、未追跡 7 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-032、ACCESS-040、ACCESS-041、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、PUB-031、PUB-035、PUB-037、QA-004、QA-008、QA-009、QA-010、QA-012、QA-013、QA-015、QA-017、QA-020、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-036、QA-037、QA-038、QA-039、QA-040、QA-041、UI-034

公開モデル `tests/formal/publication.qnt`：関連する形式検査先が変更
- 当時の明示対応　PUB-001　`tests/test_publication.py::test_publication`
- 当時の明示対応　PUB-006　`tests/test_publication.py::test_model_publication_replay`

## 87094d0511c053ae4a888f19e68e21d49d01262a

第一親：87eda7de8612216e01769d999c932c479afa3a61
Gitの件名：Merge pull request #132 from tsuji-tomonori/feat/84-work-and-inquiries

- 変更　ACCESS-001　`tests/test_operations.py::test_browser_session_exchange`
- 変更　ACCESS-002　`tests/test_api.py::test_validation`
- 変更　ACCESS-003　`tests/test_publication.py::test_visibility`
- 変更　ACCESS-004　`tests/test_publication.py::test_policy_changes`
- 変更　ACCESS-005　`tests/test_controls.py::test_claims`
- 変更　ACCESS-006　`tests/test_controls.py::test_group_controls`
- 変更　ACCESS-007　`tests/test_governance.py::test_field_visibility`
- 変更　ACCESS-008　`tests/test_governance.py::test_access_route`
- 変更　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 変更　ACCESS-010　`tests/test_governance.py::test_reassigned_reviewer`
- 変更　ACCESS-011　`tests/test_governance.py::test_inherited_access_policy`
- 変更　ACCESS-012　`tests/test_governance.py::test_conditional_approval`
- 変更　ACCESS-013　`tests/test_governance.py::test_metadata_descendants`
- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-017　`tests/architecture/test_api.py::test_api_routes`
- 変更　ACCESS-018　`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`
- 変更　ACCESS-019　`tests/architecture/test_infrastructure.py::test_portal_origins`
- 変更　ACCESS-020　`tests/architecture/test_infrastructure.py::test_smoke_identities`
- 変更　ACCESS-021　`tests/architecture/test_infrastructure.py::test_smoke_authentication_wait`
- 変更　ACCESS-022　`tests/architecture/test_infrastructure.py::test_smoke_cleanup`
- 変更　ACCESS-023　`tests/test_operations.py::test_tab_session_binding`
- 変更　ACCESS-024　`tests/test_governance.py::test_directory_membership`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-026　`tests/test_governance.py::test_cognito_invitation_retry`
- 変更　ACCESS-027　`tests/test_governance.py::test_move_and_remove_group`
- 変更　ACCESS-028　`tests/test_governance.py::test_admin_role_change`
- 変更　ACCESS-029　`tests/test_governance.py::test_notification_organizations`
- 変更　ACCESS-030　`tests/test_model_authorization.py::test_authorization_decisions`
- 変更　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 変更　ACCESS-032　`tests/test_model_authorization.py::test_model_case_coverage`
- 変更　ACCESS-033　`tests/architecture/test_api.py::test_openapi_permission_inventory`
- 変更　ACCESS-035　`tests/architecture/test_portal.py::test_task_share_routes`
- 変更　ACCESS-040　`tests/test_model_authorization.py::test_attachment_revocation_window`
- 変更　ACCESS-041　`tests/test_model_authorization.py::test_revocation_during_read`
- 追加　ACCESS-042　`tests/test_governance.py::test_access_withdrawal`
- 追加　KNOW-039　`tests/test_governance.py::test_dictionary_scope`
- 変更　OPS-001　`tests/architecture/test_infrastructure.py::test_individual_rollback`
- 変更　OPS-002　`tests/test_operations.py::test_api_trace`
- 変更　OPS-003　`tests/test_operations.py::test_error_notification`
- 変更　OPS-004　`tests/test_storage.py::test_store_concurrency`
- 変更　OPS-005　`tests/test_storage.py::test_aws_adapters`
- 変更　OPS-006　`tests/test_storage.py::test_migration`
- 変更　OPS-007　`tests/test_storage.py::test_worker_retries`
- 変更　OPS-008　`tests/test_storage.py::test_document_audit_scale`
- 変更　OPS-009　`tests/test_storage.py::test_document_listing_query_budget`
- 変更　OPS-010　`tests/architecture/test_infrastructure.py::test_releases_and_errors`
- 変更　OPS-011　`tests/architecture/test_infrastructure.py::test_durable_storage`
- 変更　OPS-012　`tests/architecture/test_distribution.py::test_lambda_sources`
- 変更　OPS-013　`tests/architecture/test_distribution.py::test_encoder_assets`
- 変更　OPS-014　`tests/test_storage.py::test_store_records`
- 変更　OPS-015　`tests/architecture/test_distribution.py::test_dsql_layer`
- 変更　OPS-016　`tests/test_storage.py::test_lifecycle_cleanup`
- 変更　OPS-017　`tests/test_storage.py::test_lifecycle_verdict`
- 変更　OPS-018　`tests/test_operations.py::test_publication_log_chain`
- 変更　OPS-019　`tests/architecture/test_design_docs.py::test_log_dictionary_and_writers`
- 変更　OPS-020　`tests/test_operations.py::test_failure_categories`
- 変更　OPS-030　`tests/test_governance.py::test_activity_inquiry_access`
- 変更　OPS-039　`tests/test_operations.py::test_alias_source_history`
- 変更　OPS-040　`tests/architecture/test_infrastructure.py::test_bucket_protection`
- 変更　OPS-041　`tests/test_operations.py::test_production_receipt`
- 変更　OPS-042　`tests/test_storage.py::test_wiki_scale_distribution_and_budget`
- 変更　OPS-044　`tests/architecture/test_infrastructure.py::test_crypto_inventory`
- 追加　OPS-045　`tests/test_governance.py::test_inquiry_thread`
- 変更　PUB-001　`tests/test_publication.py::test_publication`
- 変更　PUB-002　`tests/test_publication.py::test_revision_conflict`
- 変更　PUB-003　`tests/test_governance.py::test_publication_roles_and_history`
- 変更　PUB-004　`tests/test_controls.py::test_revision_limits`
- 変更　PUB-005　`tests/test_controls.py::test_queue_publication`
- 変更　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 変更　PUB-007　`tests/test_governance.py::test_revoked_publication_approver`
- 変更　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 変更　PUB-032　`tests/test_publication.py::test_legacy_vote_replay`
- 変更　PUB-033　`tests/architecture/test_portal.py::test_editor_preview_contract`
- 変更　PUB-034　`tests/test_publication.py::test_editor_old_revision`
- 変更　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 変更　PUB-036　`tests/test_publication.py::test_rejected_vote_state`
- 変更　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 追加　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 追加　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 追加　UI-036　`tests/architecture/test_portal.py::test_task_board`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 67 件、影響候補 95 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、KNOW-039、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、QA-027、QA-030、QA-032、UI-001、UI-002、UI-036

公開モデル `tests/formal/publication.qnt`：関連する形式検査先が変更
- 当時の明示対応　PUB-001　`tests/test_publication.py::test_publication`
- 当時の明示対応　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 当時の明示対応　PUB-037　`tests/test_storage.py::test_publication_interruptions`

## d2aee2cd5b7ee091e9bc651b164aab08e20b0e58

第一親：87094d0511c053ae4a888f19e68e21d49d01262a
Gitの件名：Merge pull request #133 from tsuji-tomonori/feat/84-typed-requirements-and-evidence

- 変更　ACCESS-001　`tests/test_operations.py::test_browser_session_exchange`
- 変更　ACCESS-002　`tests/test_api.py::test_validation`
- 変更　ACCESS-003　`tests/test_publication.py::test_visibility`
- 変更　ACCESS-004　`tests/test_publication.py::test_policy_changes`
- 変更　ACCESS-005　`tests/test_controls.py::test_claims`
- 変更　ACCESS-006　`tests/test_controls.py::test_group_controls`
- 変更　ACCESS-007　`tests/test_governance.py::test_field_visibility`
- 変更　ACCESS-008　`tests/test_governance.py::test_access_route`
- 変更　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 変更　ACCESS-010　`tests/test_governance.py::test_reassigned_reviewer`
- 変更　ACCESS-011　`tests/test_governance.py::test_inherited_access_policy`
- 変更　ACCESS-012　`tests/test_governance.py::test_conditional_approval`
- 変更　ACCESS-013　`tests/test_governance.py::test_metadata_descendants`
- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-017　`tests/architecture/test_api.py::test_api_routes`
- 変更　ACCESS-018　`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`
- 変更　ACCESS-019　`tests/architecture/test_infrastructure.py::test_portal_origins`
- 変更　ACCESS-020　`tests/architecture/test_infrastructure.py::test_smoke_identities`
- 変更　ACCESS-021　`tests/architecture/test_infrastructure.py::test_smoke_authentication_wait`
- 変更　ACCESS-022　`tests/architecture/test_infrastructure.py::test_smoke_cleanup`
- 変更　ACCESS-023　`tests/test_operations.py::test_tab_session_binding`
- 変更　ACCESS-024　`tests/test_governance.py::test_directory_membership`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-026　`tests/test_governance.py::test_cognito_invitation_retry`
- 変更　ACCESS-027　`tests/test_governance.py::test_move_and_remove_group`
- 変更　ACCESS-028　`tests/test_governance.py::test_admin_role_change`
- 変更　ACCESS-029　`tests/test_governance.py::test_notification_organizations`
- 変更　ACCESS-030　`tests/test_model_authorization.py::test_authorization_decisions`
- 変更　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 変更　ACCESS-032　`tests/test_model_authorization.py::test_model_case_coverage`
- 変更　ACCESS-033　`tests/architecture/test_api.py::test_openapi_permission_inventory`
- 変更　ACCESS-035　`tests/architecture/test_portal.py::test_task_share_routes`
- 変更　ACCESS-040　`tests/test_model_authorization.py::test_attachment_revocation_window`
- 変更　ACCESS-041　`tests/test_model_authorization.py::test_revocation_during_read`
- 変更　ACCESS-042　`tests/test_governance.py::test_access_withdrawal`
- 変更　KNOW-001　`tests/test_embeddings.py::test_encoder`
- 変更　KNOW-002　`tests/test_embeddings.py::test_semantic_retrieval`
- 変更　KNOW-003　`tests/test_publication.py::test_answer`
- 変更　KNOW-004　`tests/test_publication.py::test_grounded_review`
- 変更　KNOW-005　`tests/test_http_contracts.py::test_approval_and_review_contract`
- 変更　KNOW-006　`tests/test_api.py::test_portal_journey`
- 変更　KNOW-007　`tests/test_controls.py::test_decision_table`
- 変更　KNOW-035　`tests/test_model_authorization.py::test_search_revocation_projection`
- 変更　KNOW-036　`tests/test_governance.py::test_answer_handoff_requires_owner`
- 変更　KNOW-037　`tests/test_embeddings.py::test_model_failure_falls_back`
- 変更　KNOW-038　`tests/test_model_authorization.py::test_answer_candidate_boundary`
- 変更　KNOW-039　`tests/test_governance.py::test_dictionary_scope`
- 変更　OPS-001　`tests/architecture/test_infrastructure.py::test_individual_rollback`
- 変更　OPS-002　`tests/test_operations.py::test_api_trace`
- 変更　OPS-003　`tests/test_operations.py::test_error_notification`
- 変更　OPS-004　`tests/test_storage.py::test_store_concurrency`
- 変更　OPS-005　`tests/test_storage.py::test_aws_adapters`
- 変更　OPS-006　`tests/test_storage.py::test_migration`
- 変更　OPS-007　`tests/test_storage.py::test_worker_retries`
- 変更　OPS-008　`tests/test_storage.py::test_document_audit_scale`
- 変更　OPS-009　`tests/test_storage.py::test_document_listing_query_budget`
- 変更　OPS-010　`tests/architecture/test_infrastructure.py::test_releases_and_errors`
- 変更　OPS-011　`tests/architecture/test_infrastructure.py::test_durable_storage`
- 変更　OPS-012　`tests/architecture/test_distribution.py::test_lambda_sources`
- 変更　OPS-013　`tests/architecture/test_distribution.py::test_encoder_assets`
- 変更　OPS-014　`tests/test_storage.py::test_store_records`
- 変更　OPS-015　`tests/architecture/test_distribution.py::test_dsql_layer`
- 変更　OPS-016　`tests/test_storage.py::test_lifecycle_cleanup`
- 変更　OPS-017　`tests/test_storage.py::test_lifecycle_verdict`
- 変更　OPS-018　`tests/test_operations.py::test_publication_log_chain`
- 変更　OPS-019　`tests/architecture/test_design_docs.py::test_log_dictionary_and_writers`
- 変更　OPS-020　`tests/test_operations.py::test_failure_categories`
- 変更　OPS-030　`tests/test_governance.py::test_activity_inquiry_access`
- 変更　OPS-039　`tests/test_operations.py::test_alias_source_history`
- 変更　OPS-040　`tests/architecture/test_infrastructure.py::test_bucket_protection`
- 変更　OPS-041　`tests/test_operations.py::test_production_receipt`
- 変更　OPS-042　`tests/test_storage.py::test_wiki_scale_distribution_and_budget`
- 変更　OPS-044　`tests/architecture/test_infrastructure.py::test_crypto_inventory`
- 変更　OPS-045　`tests/test_governance.py::test_inquiry_thread`
- 変更　PUB-001　`tests/test_publication.py::test_publication`
- 変更　PUB-002　`tests/test_publication.py::test_revision_conflict`
- 変更　PUB-003　`tests/test_governance.py::test_publication_roles_and_history`
- 変更　PUB-004　`tests/test_controls.py::test_revision_limits`
- 変更　PUB-005　`tests/test_controls.py::test_queue_publication`
- 変更　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 変更　PUB-007　`tests/test_governance.py::test_revoked_publication_approver`
- 変更　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 変更　PUB-032　`tests/test_publication.py::test_legacy_vote_replay`
- 変更　PUB-033　`tests/architecture/test_portal.py::test_editor_preview_contract`
- 変更　PUB-034　`tests/test_publication.py::test_editor_old_revision`
- 変更　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 変更　PUB-036　`tests/test_publication.py::test_rejected_vote_state`
- 変更　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 変更　QA-001　`tests/architecture/test_dependencies.py::test_all_packages_have_dependency_rules`
- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-004　`tests/architecture/test_item_evidence.py::test_item_evidence`
- 変更　QA-005　`tests/architecture/test_item_evidence.py::test_sanitized_observations`
- 変更　QA-006　`tests/architecture/test_design_docs.py::test_generated_design`
- 変更　QA-007　`tests/architecture/test_design_docs.py::test_formal_docs`
- 変更　QA-008　`tests/architecture/test_verification.py::test_required_verification_jobs`
- 変更　QA-009　`tests/architecture/test_verification.py::test_generated_contracts`
- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 変更　QA-011　`tests/architecture/test_http_evidence.py::test_contract_evidence`
- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 変更　QA-013　`tests/architecture/test_verification.py::test_objective_mapping`
- 変更　QA-014　`tests/architecture/test_quality_gates.py::test_gate_results`
- 変更　QA-015　`tests/architecture/test_quality_gates.py::test_evidence_identity`
- 変更　QA-016　`tests/architecture/test_quality_gates.py::test_reproducible_outputs`
- 変更　QA-017　`tests/architecture/test_quality_gates.py::test_requirement_changes`
- 変更　QA-018　`tests/architecture/test_quality_gates.py::test_source_placement`
- 変更　QA-019　`tests/architecture/test_quality_gates.py::test_release_selection`
- 変更　QA-020　`tests/architecture/test_quality_gates.py::test_gate_layout`
- 変更　QA-021　`tests/architecture/test_quality_gates.py::test_archive_lineage`
- 変更　QA-022　`tests/architecture/test_quality_gates.py::test_condition_results`
- 変更　QA-023　`tests/architecture/test_quality_gates.py::test_policy_provenance`
- 変更　QA-024　`tests/architecture/test_design_docs.py::test_public_module_descriptions`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-026　`tests/architecture/test_quality_gates.py::test_archive_recovery`
- 変更　QA-027　`tests/architecture/test_quality_gates.py::test_evidence_write_permissions`
- 変更　QA-028　`tests/architecture/test_verification.py::test_sdk_type_detection`
- 変更　QA-029　`tests/test_http_contracts.py::test_concurrent_update_contract`
- 変更　QA-030　`tests/architecture/test_api.py::test_response_schema_contract`
- 変更　QA-031　`tests/architecture/test_quality_gates.py::test_dependency_artifacts`
- 変更　QA-032　`tests/architecture/test_quality_gates.py::test_quint_shard_plan`
- 変更　QA-033　`tests/architecture/test_quality_gates.py::test_mutation_judgement`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 変更　QA-035　`tests/architecture/test_quality_gates.py::test_repository_hooks`
- 変更　QA-036　`tests/architecture/test_quality_gates.py::test_retry_selection`
- 変更　QA-037　`tests/architecture/test_distribution.py::test_offline_inventory`
- 変更　QA-038　`tests/architecture/test_quality_gates.py::test_regression_control`
- 変更　QA-039　`tests/architecture/test_quality_gates.py::test_audit_outcomes`
- 変更　QA-040　`tests/architecture/test_quality_gates.py::test_coverage_inventory`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 追加　QA-042　`tests/architecture/test_quality_gates.py::test_requirement_catalog`
- 追加　QA-043　`tests/architecture/test_quality_gates.py::test_rule_inventory`
- 追加　QA-044　`tests/architecture/test_quality_gates.py::test_replay_order`
- 追加　QA-045　`tests/architecture/test_quality_gates.py::test_requirement_history`
- 追加　QA-046　`tests/architecture/test_design_docs.py::test_browser_contract`
- 追加　QA-047　`tests/test_http_contracts.py::test_openapi_boundaries`
- 追加　QA-048　`tests/test_http_contracts.py::test_openapi_error_shapes`
- 変更　UI-001　`tests/architecture/test_portal.py::test_required_fields_match_models`
- 変更　UI-002　`tests/architecture/test_portal.py::test_guide_steps_have_browser_evidence`
- 変更　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`
- 変更　UI-035　`tests/architecture/test_portal.py::test_editor_table_contract`
- 変更　UI-036　`tests/architecture/test_portal.py::test_task_board`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 64 件、影響候補 46 条件、未追跡 11 件、復元不能 0 ファイル。
- 候補条件：ACCESS-030、ACCESS-031、ACCESS-032、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、QA-004、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-037、QA-042、QA-043、QA-044、QA-045、QA-046、QA-047、QA-048、UI-001、UI-002、UI-034

## 8dc3f750eecf2d614671c442626c299a662dfe27

第一親：d2aee2cd5b7ee091e9bc651b164aab08e20b0e58
Gitの件名：Merge pull request #135 from tsuji-tomonori/feat/84-observability-and-rehearsal

- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-026　`tests/test_governance.py::test_cognito_invitation_retry`
- 変更　KNOW-001　`tests/test_embeddings.py::test_encoder`
- 変更　OPS-003　`tests/test_operations.py::test_error_notification`
- 変更　OPS-005　`tests/test_storage.py::test_aws_adapters`
- 追加　OPS-046　`tests/test_operations.py::test_incident_tracking`
- 追加　OPS-047　`tests/test_embeddings.py::test_inference_budget`
- 追加　OPS-048　`tests/test_operations.py::test_monthly_results`
- 追加　OPS-049　`tests/architecture/test_infrastructure.py::test_stack_capacity`
- 追加　OPS-050　`tests/architecture/test_infrastructure.py::test_isolated_recovery`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 52 件、影響候補 111 条件、未追跡 8 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、QA-006、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、QA-027、QA-030、QA-032、QA-042、QA-047

DB移行：移行定義が変更
- 対象定義　`packages/database/src/store.py::connect`
- 当時の明示対応　OPS-006　`tests/test_storage.py::test_migration`

## 2ab5cf6003234ae1df2dcea548f56a6a45904ad4

第一親：8dc3f750eecf2d614671c442626c299a662dfe27
Gitの件名：Merge pull request #137 from tsuji-tomonori/feat/84-portal-flow-and-checks

- 追加　QA-049　`tests/architecture/test_dependencies.py::test_packaged_references`
- 変更　UI-001　`tests/architecture/test_portal.py::test_required_fields_match_models`
- 変更　UI-036　`tests/architecture/test_portal.py::test_task_board`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 34 件、影響候補 23 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-049、PUB-033、QA-006、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、QA-027、QA-030、QA-032、QA-037、QA-042、QA-049、UI-001、UI-002、UI-036

## c03b6d55dfb5c4626f743c105736920ccd966a94

第一親：2ab5cf6003234ae1df2dcea548f56a6a45904ad4
Gitの件名：Merge pull request #142 from tsuji-tomonori/chore/concept-video

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：定義・資材差分なし
- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。

## 3adb33d2737547f32dbb112eeb3853663648312a

第一親：c03b6d55dfb5c4626f743c105736920ccd966a94
Gitの件名：Merge pull request #136 from tsuji-tomonori/fix/84-quality-evidence-integrity

- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-039　`tests/architecture/test_quality_gates.py::test_audit_outcomes`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 10 件、影響候補 5 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-009、QA-012、QA-025、QA-039、QA-040

## 7f30106bb830b2e4440ff02e3c88996e1eb18335

第一親：3adb33d2737547f32dbb112eeb3853663648312a
Gitの件名：Merge pull request #143 from tsuji-tomonori/feat/84-infra-unit-coverage

- 変更　ACCESS-018　`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`
- 変更　ACCESS-019　`tests/architecture/test_infrastructure.py::test_portal_origins`
- 変更　OPS-001　`tests/architecture/test_infrastructure.py::test_individual_rollback`
- 変更　OPS-010　`tests/architecture/test_infrastructure.py::test_releases_and_errors`
- 変更　OPS-011　`tests/architecture/test_infrastructure.py::test_durable_storage`
- 変更　OPS-040　`tests/architecture/test_infrastructure.py::test_bucket_protection`
- 変更　OPS-044　`tests/architecture/test_infrastructure.py::test_crypto_inventory`
- 変更　OPS-049　`tests/architecture/test_infrastructure.py::test_stack_capacity`
- 変更　OPS-050　`tests/architecture/test_infrastructure.py::test_isolated_recovery`
- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 追加　QA-050　`tests/architecture/test_infrastructure.py::test_infra_in_process`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 13 件、影響候補 19 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-018、ACCESS-019、ACCESS-032、OPS-001、OPS-010、OPS-011、OPS-040、OPS-044、OPS-049、OPS-050、QA-006、QA-009、QA-012、QA-013、QA-017、QA-025、QA-030、QA-042、QA-050

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## c871aecb2e2da8d9743502f04fbc01db33ef66a6

第一親：7f30106bb830b2e4440ff02e3c88996e1eb18335
Gitの件名：Merge pull request #139 from tsuji-tomonori/feat/84-inbox-usage-and-windows

- 追加　OPS-051　`tests/test_governance.py::test_usage_and_audit_export`
- 変更　PUB-001　`tests/test_publication.py::test_publication`
- 変更　PUB-002　`tests/test_publication.py::test_revision_conflict`
- 変更　PUB-003　`tests/test_governance.py::test_publication_roles_and_history`
- 変更　PUB-004　`tests/test_controls.py::test_revision_limits`
- 変更　PUB-005　`tests/test_controls.py::test_queue_publication`
- 変更　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 変更　PUB-007　`tests/test_governance.py::test_revoked_publication_approver`
- 変更　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 変更　PUB-032　`tests/test_publication.py::test_legacy_vote_replay`
- 変更　PUB-033　`tests/architecture/test_portal.py::test_editor_preview_contract`
- 変更　PUB-034　`tests/test_publication.py::test_editor_old_revision`
- 変更　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 変更　PUB-036　`tests/test_publication.py::test_rejected_vote_state`
- 変更　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 追加　PUB-040　`tests/test_governance.py::test_personal_notices`
- 追加　PUB-041　`tests/test_storage.py::test_document_windows`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 47 件、影響候補 116 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、QA-006、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、QA-027、QA-030、QA-032、QA-042、QA-046、QA-047、UI-002

DB移行：移行定義の差分なし

## c12cafc0ae6ce576200cd096e60be9b3ad7c7e86

第一親：c871aecb2e2da8d9743502f04fbc01db33ef66a6
Gitの件名：Merge pull request #140 from tsuji-tomonori/feat/84-publication-control-and-identity

- 追加　ACCESS-043　`tests/test_governance.py::test_profile_suspension`
- 変更　PUB-001　`tests/test_publication.py::test_publication`
- 変更　PUB-002　`tests/test_publication.py::test_revision_conflict`
- 変更　PUB-003　`tests/test_governance.py::test_publication_roles_and_history`
- 変更　PUB-004　`tests/test_controls.py::test_revision_limits`
- 変更　PUB-005　`tests/test_controls.py::test_queue_publication`
- 変更　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 変更　PUB-007　`tests/test_governance.py::test_revoked_publication_approver`
- 変更　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 変更　PUB-032　`tests/test_publication.py::test_legacy_vote_replay`
- 変更　PUB-033　`tests/architecture/test_portal.py::test_editor_preview_contract`
- 変更　PUB-034　`tests/test_publication.py::test_editor_old_revision`
- 変更　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 変更　PUB-036　`tests/test_publication.py::test_rejected_vote_state`
- 変更　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 変更　PUB-040　`tests/test_governance.py::test_personal_notices`
- 変更　PUB-041　`tests/test_storage.py::test_document_windows`
- 追加　PUB-042　`tests/test_governance.py::test_publication_control`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 53 件、影響候補 120 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、QA-006、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、QA-027、QA-030、QA-032、QA-037、QA-042、QA-046、QA-047、UI-001、UI-002

公開モデル `tests/formal/publication.qnt`：関連する形式検査先が変更
- 当時の明示対応　PUB-001　`tests/test_publication.py::test_publication`
- 当時の明示対応　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 当時の明示対応　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 当時の明示対応　PUB-038　`tests/test_governance.py::test_publication_withdrawal`

DB移行：移行定義の差分なし

## a09cfabc5edca374f5f2a519e019f549339edcf8

第一親：c12cafc0ae6ce576200cd096e60be9b3ad7c7e86
Gitの件名：Merge pull request #146 from tsuji-tomonori/feat/145-demo-editor-and-reader

- 追加　KNOW-040　`tests/test_embeddings.py::test_deadline_evidence`
- 追加　PUB-045　`tests/test_publication.py::test_review_comparison`
- 追加　PUB-046　`tests/test_governance.py::test_personal_draft_attachments`
- 追加　PUB-047　`tests/test_api.py::test_revision_cover_roundtrip`
- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`
- 追加　UI-037　`tests/architecture/test_portal.py::test_space_navigation_preserves_visible_scope`
- 追加　UI-052　`tests/architecture/test_markdown_intake.py::test_markdown_intake`
- 追加　UI-053　`tests/architecture/test_portal.py::test_rich_editor_roundtrip_contract`
- 追加　UI-054　`tests/test_api.py::test_reader_citation_scope_and_revision`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 191 件、影響候補 108 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、OPS-009、OPS-042、OPS-049、OPS-050、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、QA-002、QA-003、QA-004、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-037、QA-042、QA-046、UI-001、UI-002、UI-034、UI-035、UI-036、UI-037、UI-052、UI-053、UI-054

## 664b223c0fbe003f3c746f1708d454ad724bb3d0

第一親：a09cfabc5edca374f5f2a519e019f549339edcf8
Gitの件名：Merge pull request #147 from tsuji-tomonori/feat/145-attachment-retry

- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 追加　UI-055　`tests/architecture/test_portal.py::test_attachment_failure_then_retry_uses_same_revision`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 12 件、影響候補 26 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-049、QA-002、QA-003、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-042、UI-002、UI-034、UI-055

## 0ed90f10ad4c88ceccf65627b32f1e9358bdea2e

第一親：664b223c0fbe003f3c746f1708d454ad724bb3d0
Gitの件名：Merge pull request #144 from tsuji-tomonori/feat/84-lifecycle-http-receipt

- 追加　OPS-052　`tests/test_operations.py::test_lifecycle_http_receipt`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 16 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、OPS-052、QA-006、QA-008、QA-009、QA-010、QA-013、QA-017、QA-018、QA-020、QA-023、QA-027、QA-030、QA-032、QA-042

## c10f79d6dc234e80840aa6e6d46705f96067bdcb

第一親：0ed90f10ad4c88ceccf65627b32f1e9358bdea2e
Gitの件名：Merge pull request #148 from tsuji-tomonori/fix/145-mobile-editor-focus

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 9 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、UI-002

## 2b05aabc05cef94a3a83763b6f7bf2c5b2c66064

第一親：c10f79d6dc234e80840aa6e6d46705f96067bdcb
Gitの件名：Merge pull request #149 from tsuji-tomonori/feat/84-encoder-unit-coverage

- 追加　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 18 件、影響候補 21 条件、未追跡 3 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、QA-006、QA-008、QA-009、QA-010、QA-012、QA-013、QA-015、QA-017、QA-020、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-042、QA-051、UI-034

## a25ca6a678b214e099078bf436c5e8521c890b37

第一親：2b05aabc05cef94a3a83763b6f7bf2c5b2c66064
Gitの件名：Merge pull request #151 from tsuji-tomonori/fix/149-verified-distribution-checkout

- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 9 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-009、QA-010、QA-015、QA-023、QA-025、QA-026、QA-031、QA-051、UI-034

## 157337fe02c21084a1f38e3f8834aa9965aab1e2

第一親：a25ca6a678b214e099078bf436c5e8521c890b37
Gitの件名：Merge pull request #138 from tsuji-tomonori/fix/84-requirements-history-integrity

- 変更　QA-042　`tests/architecture/test_quality_gates.py::test_requirement_catalog`
- 変更　QA-045　`tests/architecture/test_quality_gates.py::test_requirement_history`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 11 件、影響候補 7 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、QA-009、QA-013、QA-017、QA-030、QA-042、QA-045

## 3817452a7495a40d1cd49c7f5a60a683a0ec20ac

第一親：157337fe02c21084a1f38e3f8834aa9965aab1e2
Gitの件名：Merge pull request #153 from tsuji-tomonori/fix/145-empty-rich-draft-editing

- 変更　UI-053　`tests/architecture/test_portal.py::test_rich_editor_roundtrip_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 21 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-004、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-037、QA-051、UI-002、UI-034、UI-053

## e4a7cddca072a665a52e8d3cb64b5fa253bf40c5

第一親：3817452a7495a40d1cd49c7f5a60a683a0ec20ac
Gitの件名：Merge pull request #154 from tsuji-tomonori/fix/145-revoked-citations

- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 追加　QA-052　`tests/architecture/test_distribution.py::test_reader_panel_distribution_provenance`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 17 件、影響候補 26 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-049、OPS-052、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-042、QA-051、QA-052、UI-002、UI-034

## 0b2b53d0c70d3b7f11e0baa670ea9a15a97b78fd

第一親：e4a7cddca072a665a52e8d3cb64b5fa253bf40c5
Gitの件名：Merge pull request #155 from tsuji-tomonori/fix/88-isolated-distribution-evidence

- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 12 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-015、QA-020、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-051

## aa8d7240d8677c3f074a6aa1485e689304a24013

第一親：0b2b53d0c70d3b7f11e0baa670ea9a15a97b78fd
Gitの件名：Merge pull request #156 from tsuji-tomonori/fix/88-final-coverage-inventory

- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 7 件、影響候補 8 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-009、QA-012、QA-015、QA-025、QA-026、QA-031、QA-040、QA-051

## d4aa684a0329a39148c1e5e9768ec24d76012b93

第一親：aa8d7240d8677c3f074a6aa1485e689304a24013
Gitの件名：Merge pull request #157 from tsuji-tomonori/test/145-browser-release-regressions

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 11 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-051、UI-002

## 2121b5b49dbd556347975401cfd6cbcc5a64237b

第一親：d4aa684a0329a39148c1e5e9768ec24d76012b93
Gitの件名：Merge pull request #158 from tsuji-tomonori/fix/94-denied-http-evidence

- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 37 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、OPS-045、OPS-051、PUB-031、PUB-035、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、QA-004、QA-029、QA-041、QA-047、QA-048、UI-054

## 4c01be441123fac67e8a56356d6fa14e1f0b2fdf

第一親：2121b5b49dbd556347975401cfd6cbcc5a64237b
Gitの件名：Merge pull request #159 from tsuji-tomonori/fix/ui145-same-document-citation

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 13 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-051、UI-002

## ce8a7618ce9b53e05eab4d2537d0bdd57b0e6c77

第一親：4c01be441123fac67e8a56356d6fa14e1f0b2fdf
Gitの件名：Merge pull request #160 from tsuji-tomonori/fix/ui145-reader-position-and-deep-citation

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 14 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-037、QA-051、UI-002

## 86fdb3cde27f7af0e4c3292cd6287f7e781347bb

第一親：ce8a7618ce9b53e05eab4d2537d0bdd57b0e6c77
Gitの件名：Merge pull request #161 from tsuji-tomonori/fix/ui145-relevant-deadline-answer

- 変更　KNOW-040　`tests/test_embeddings.py::test_deadline_evidence`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 13 件、影響候補 22 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-051

## bb10c9238fe9b179d70723225b9f9caff6c24474

第一親：86fdb3cde27f7af0e4c3292cd6287f7e781347bb
Gitの件名：Merge pull request #162 from tsuji-tomonori/test/qa053-published-image-privacy

- 追加　QA-053　`tests/architecture/test_distribution.py::test_published_image_privacy`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 9 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、QA-006、QA-009、QA-013、QA-017、QA-030、QA-042、QA-053

## cf7e90e6d836bbdbcfa49932c9f155f148709dd2

第一親：bb10c9238fe9b179d70723225b9f9caff6c24474
Gitの件名：Merge pull request #163 from tsuji-tomonori/fix/history-first-parent-and-publication

- 変更　QA-045　`tests/architecture/test_quality_gates.py::test_requirement_history`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 9 件、影響候補 2 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-009、QA-045

## d340c086c1a93779df88a7a94ae8ee76c23ba46a

第一親：cf7e90e6d836bbdbcfa49932c9f155f148709dd2
Gitの件名：Merge pull request #164 from tsuji-tomonori/fix/ui145-mobile-reader-panels

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 21 件、影響候補 14 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-037、QA-051、UI-002

## 573169f80c55ad86e918954bf6bc18d6dea69dfb

第一親：d340c086c1a93779df88a7a94ae8ee76c23ba46a
Gitの件名：Merge pull request #165 from tsuji-tomonori/fix/112-document-list-return

- 変更　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 14 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-051、UI-002、UI-003

## e182ae15c20189cc9f7d650cd1eee396379904a1

第一親：573169f80c55ad86e918954bf6bc18d6dea69dfb
Gitの件名：Merge pull request #166 from tsuji-tomonori/test/88-isolated-browser-coverage

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：影響候補を特定できず
- 静的変更 2 件、影響候補 0 条件、未追跡 2 件、復元不能 0 ファイル。

## ac80c74f88944bbb42ab7012c295381faf54ce0a

第一親：e182ae15c20189cc9f7d650cd1eee396379904a1
Gitの件名：Merge pull request #167 from tsuji-tomonori/fix/145-editor-format-history

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 7 件、影響候補 14 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-051、UI-002、UI-003

## f3e1609b2d7b2b85d595280fec164da1f01ce702

第一親：ac80c74f88944bbb42ab7012c295381faf54ce0a
Gitの件名：Merge pull request #168 from tsuji-tomonori/test/94-http-operation-evidence

- 変更　ACCESS-002　`tests/test_api.py::test_validation`
- 変更　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-028　`tests/test_governance.py::test_admin_role_change`
- 変更　ACCESS-029　`tests/test_governance.py::test_notification_organizations`
- 変更　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 変更　ACCESS-040　`tests/test_model_authorization.py::test_attachment_revocation_window`
- 変更　ACCESS-041　`tests/test_model_authorization.py::test_revocation_during_read`
- 変更　ACCESS-042　`tests/test_governance.py::test_access_withdrawal`
- 変更　ACCESS-043　`tests/test_governance.py::test_profile_suspension`
- 変更　KNOW-005　`tests/test_http_contracts.py::test_approval_and_review_contract`
- 変更　KNOW-006　`tests/test_api.py::test_portal_journey`
- 変更　KNOW-035　`tests/test_model_authorization.py::test_search_revocation_projection`
- 変更　KNOW-036　`tests/test_governance.py::test_answer_handoff_requires_owner`
- 変更　KNOW-038　`tests/test_model_authorization.py::test_answer_candidate_boundary`
- 変更　OPS-030　`tests/test_governance.py::test_activity_inquiry_access`
- 変更　OPS-045　`tests/test_governance.py::test_inquiry_thread`
- 変更　OPS-051　`tests/test_governance.py::test_usage_and_audit_export`
- 変更　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 変更　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 変更　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 変更　PUB-040　`tests/test_governance.py::test_personal_notices`
- 変更　PUB-041　`tests/test_storage.py::test_document_windows`
- 変更　PUB-042　`tests/test_governance.py::test_publication_control`
- 変更　PUB-046　`tests/test_governance.py::test_personal_draft_attachments`
- 変更　PUB-047　`tests/test_api.py::test_revision_cover_roundtrip`
- 変更　QA-029　`tests/test_http_contracts.py::test_concurrent_update_contract`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　QA-047　`tests/test_http_contracts.py::test_openapi_boundaries`
- 変更　QA-048　`tests/test_http_contracts.py::test_openapi_error_shapes`
- 変更　UI-054　`tests/test_api.py::test_reader_citation_scope_and_revision`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 16 件、影響候補 37 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、OPS-045、OPS-051、PUB-031、PUB-035、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、QA-004、QA-029、QA-041、QA-047、QA-048、UI-054

## 28c76b3e06bccd79202eac0d22aad94a0e7bbb48

第一親：f3e1609b2d7b2b85d595280fec164da1f01ce702
Gitの件名：Merge pull request #169 from tsuji-tomonori/fix/145-publication-confirmation-busy

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 7 件、影響候補 14 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-051、UI-002、UI-003

## 3735a8f1ffe2776e902924483a5b2dd3dda7b026

第一親：28c76b3e06bccd79202eac0d22aad94a0e7bbb48
Gitの件名：Merge pull request #171 from tsuji-tomonori/fix/88-static-short-circuit-check

- 変更　QA-040　`tests/architecture/test_quality_gates.py::test_coverage_inventory`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-040

## 557870aa5c1e2e940a5fa063d2f2800dbba8be59

第一親：3735a8f1ffe2776e902924483a5b2dd3dda7b026
Gitの件名：Merge pull request #172 from tsuji-tomonori/fix/145-review-inline-difference

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 15 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-037、QA-051、UI-002、UI-003

## 154a107582bc1d4aeb4f5c36c7ace15f8a148b96

第一親：557870aa5c1e2e940a5fa063d2f2800dbba8be59
Gitの件名：Merge pull request #173 from tsuji-tomonori/test/88-editor-browser-save-restore

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 11 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-051、UI-002、UI-003

## 2f3c2ac59b3a9bf203f54747da88955c52a7a0e0

第一親：154a107582bc1d4aeb4f5c36c7ace15f8a148b96
Gitの件名：Merge pull request #174 from tsuji-tomonori/fix/145-intake-attachment-read-retry

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 11 件、影響候補 14 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-051、UI-002、UI-003

## d8c39a4cb5cd951ceaa97d3100ff38548d373a88

第一親：2f3c2ac59b3a9bf203f54747da88955c52a7a0e0
Gitの件名：Merge pull request #175 from tsuji-tomonori/test/94-access-revocation-http-evidence

- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　QA-029　`tests/test_http_contracts.py::test_concurrent_update_contract`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 18 件、影響候補 4 条件、未追跡 3 件、復元不能 0 ファイル。
- 候補条件：ACCESS-014、QA-004、QA-029、QA-041

## 00739a598bc16b3822bad7157da0a8b2d6001313

第一親：d8c39a4cb5cd951ceaa97d3100ff38548d373a88
Gitの件名：Merge pull request #176 from tsuji-tomonori/test/92-first-parent-migration-requirement

- 変更　QA-045　`tests/architecture/test_quality_gates.py::test_requirement_history`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 10 件、影響候補 2 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-009、QA-045

## 384568f80ee972af1b0774fcc260dbabbeb7bf14

第一親：00739a598bc16b3822bad7157da0a8b2d6001313
Gitの件名：Merge pull request #177 from tsuji-tomonori/fix/145-attachment-download-feedback

- 変更　UI-055　`tests/architecture/test_portal.py::test_attachment_failure_then_retry_uses_same_revision`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 7 件、影響候補 16 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-037、QA-051、UI-002、UI-003、UI-055

## 550a574dfb0dac731c873a6ed1be964b20d2629f

第一親：384568f80ee972af1b0774fcc260dbabbeb7bf14
Gitの件名：Merge pull request #178 from tsuji-tomonori/test/88-lambda-distribution-coverage

- 変更　OPS-012　`tests/architecture/test_distribution.py::test_lambda_sources`
- 変更　OPS-015　`tests/architecture/test_distribution.py::test_dsql_layer`
- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 16 件、影響候補 3 条件、未追跡 10 件、復元不能 0 ファイル。
- 候補条件：OPS-012、OPS-015、QA-012

## 0833a81f2a15e24be75a33b5282cf00a6ffdce2b

第一親：550a574dfb0dac731c873a6ed1be964b20d2629f
Gitの件名：Merge pull request #179 from tsuji-tomonori/fix/145-draft-save-feedback

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 4 件、影響候補 15 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-051、UI-002、UI-003、UI-055

## 8e352f61a3c1d21797935e034616a42532ea49a5

第一親：0833a81f2a15e24be75a33b5282cf00a6ffdce2b
Gitの件名：Merge pull request #180 from tsuji-tomonori/test/92-cdk-storage-first-parent-history

- 変更　QA-045　`tests/architecture/test_quality_gates.py::test_requirement_history`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 14 件、影響候補 2 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-009、QA-045

## bfeb47050de796e0c17a4694154598a84b7f75f3

第一親：8e352f61a3c1d21797935e034616a42532ea49a5
Gitの件名：Merge pull request #181 from tsuji-tomonori/verify/92-reviewed-session-route-history

- 変更　QA-045　`tests/architecture/test_quality_gates.py::test_requirement_history`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 16 件、影響候補 2 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-009、QA-045

## 524ce05263ebfaa6cd7267427f5327f1e906594a

第一親：bfeb47050de796e0c17a4694154598a84b7f75f3
Gitの件名：Merge pull request #182 from tsuji-tomonori/fix/145-reader-inline-attachment-transfer

- 変更　UI-055　`tests/architecture/test_portal.py::test_attachment_failure_then_retry_uses_same_revision`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 8 件、影響候補 16 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-037、QA-051、UI-002、UI-003、UI-055

## 373163616f9de85a75164308f35cb70f6b09148f

第一親：524ce05263ebfaa6cd7267427f5327f1e906594a
Gitの件名：Merge pull request #183 from tsuji-tomonori/fix/103-locked-dependency-audit-receipts

- 変更　QA-039　`tests/architecture/test_quality_gates.py::test_audit_outcomes`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 17 件、影響候補 9 条件、未追跡 12 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-020、QA-023、QA-027、QA-032、QA-039、QA-051

## 6a9356c4da85ee21d435839e759c38dacec6d71d

第一親：373163616f9de85a75164308f35cb70f6b09148f
Gitの件名：Merge pull request #184 from tsuji-tomonori/fix/103-chromium-download-retry-scope

- 変更　QA-039　`tests/architecture/test_quality_gates.py::test_audit_outcomes`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 18 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-039

## 5f7cbd75ef134cba9caf4855e9b79f96798ba490

第一親：6a9356c4da85ee21d435839e759c38dacec6d71d
Gitの件名：Merge pull request #185 from tsuji-tomonori/fix/112-clear-filters-within-document-scope

- 変更　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 16 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-039、QA-051、UI-002、UI-003、UI-055

## 23c41c4694a9c9b00c3e03b9323ada723edc61aa

第一親：5f7cbd75ef134cba9caf4855e9b79f96798ba490
Gitの件名：Merge pull request #207 from tsuji-tomonori/fix/112-return-from-vanished-page

- 変更　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 16 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-008、QA-009、QA-010、QA-018、QA-020、QA-023、QA-027、QA-032、QA-039、QA-051、UI-002、UI-003、UI-055

## 765f347184ab916917cfd74a724c1f00114bf83a

第一親：23c41c4694a9c9b00c3e03b9323ada723edc61aa
Gitの件名：Merge pull request #208: ブラウザー検証を分割し実行証跡をそろえる

- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 追加　QA-054　`tests/architecture/test_quality_gates.py::test_browser_run_inventory`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 15 件、影響候補 23 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-020、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、UI-034

## d647b25e91b704f6fd4c3b18eeed8a9c0f4b89d1

第一親：765f347184ab916917cfd74a724c1f00114bf83a
Gitの件名：Merge pull request #210: 到達しない受入検査式を拒否する

- 変更　QA-040　`tests/architecture/test_quality_gates.py::test_coverage_inventory`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-040

## 12c7f722b8c1a7dd605e51c7d0e1e09cf7b2fd0c

第一親：d647b25e91b704f6fd4c3b18eeed8a9c0f4b89d1
Gitの件名：Merge pull request #209: 遠いページへの移動と閲覧失効後の棚を確認する

- 変更　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 4 件、影響候補 14 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：OPS-052、QA-009、QA-015、QA-018、QA-020、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、UI-002、UI-003、UI-055

## 5f6c0808288740477b381e856ccdde52fb6334b4

第一親：12c7f722b8c1a7dd605e51c7d0e1e09cf7b2fd0c
Gitの件名：Merge pull request #211 from tsuji-tomonori/fix/115-required-whitespace

- 変更　UI-001　`tests/architecture/test_portal.py::test_required_fields_match_models`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 19 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-009、QA-010、QA-015、QA-018、QA-020、QA-023、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、UI-001、UI-002、UI-003、UI-055

## 063710428985caf87fdd58aac148a9b6fec593be

第一親：5f6c0808288740477b381e856ccdde52fb6334b4
Gitの件名：Merge pull request #212 from tsuji-tomonori/test/88-coverage-file-details

- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 7 件、影響候補 3 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-009、QA-012、QA-025

## c9e30c21c8f9a6b1d9422c8cb2bb9cffb0c5841b

第一親：063710428985caf87fdd58aac148a9b6fec593be
Gitの件名：Merge pull request #213 from tsuji-tomonori/test/88-browser-python-observations

- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-054　`tests/architecture/test_quality_gates.py::test_browser_run_inventory`
- 追加　QA-055　`tests/architecture/test_browser_python_trace.py::test_browser_python_trace_rejects_stale_or_incomplete_measurements`
- 追加　QA-056　`tests/architecture/test_browser_python_trace.py::test_browser_python_trace_keeps_source_and_runtime_separate`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 34 件、影響候補 29 条件、未追跡 8 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、QA-055、QA-056、UI-002、UI-003、UI-034、UI-055

## 4b1feec58682bb2c992b2f5fca3c4583759c035a

第一親：c9e30c21c8f9a6b1d9422c8cb2bb9cffb0c5841b
Gitの件名：Merge pull request #214 from tsuji-tomonori/test/88-lambda-build-coverage-ci

- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 追加　QA-057　`tests/architecture/test_distribution.py::test_lambda_build_coverage_keeps_runtime_and_unit_separate`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 17 件、影響候補 25 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、QA-006、QA-008、QA-009、QA-010、QA-012、QA-013、QA-015、QA-017、QA-020、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、UI-034

## 22f4132d8f788f652216bd79bfbfa8800938ffe1

第一親：4b1feec58682bb2c992b2f5fca3c4583759c035a
Gitの件名：Merge pull request #215 from tsuji-tomonori/test/126-multi-document-usage

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 16 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：OPS-051、QA-004、QA-009、QA-015、QA-018、QA-020、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、UI-002、UI-003、UI-034、UI-055

## c4ea778d59a735f6b804d6951f6a51b00c8578c6

第一親：22f4132d8f788f652216bd79bfbfa8800938ffe1
Gitの件名：Merge pull request #216 from tsuji-tomonori/test/88-assertion-execution

- 変更　QA-022　`tests/architecture/test_quality_gates.py::test_condition_results`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 追加　QA-058　`tests/architecture/test_quality_gates.py::test_assertion_execution`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 9 件、影響候補 12 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、QA-006、QA-009、QA-013、QA-017、QA-022、QA-025、QA-030、QA-042、QA-045、QA-058

## 5b03a0f675ea9c9df4fdc5c1fbc3a6a2e6601481

第一親：c4ea778d59a735f6b804d6951f6a51b00c8578c6
Gitの件名：Merge pull request #219 from tsuji-tomonori/test/94-grounded-review-http-evidence

- 変更　KNOW-005　`tests/test_http_contracts.py::test_approval_and_review_contract`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 37 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、OPS-045、OPS-051、PUB-031、PUB-035、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、QA-004、QA-029、QA-041、QA-047、QA-048、UI-054

## 124c248b62b70ec0e03e95d00c3bd20bd751b3a2

第一親：5b03a0f675ea9c9df4fdc5c1fbc3a6a2e6601481
Gitの件名：Merge pull request #217 from tsuji-tomonori/test/126-usage-after-membership-move

- 追加　OPS-053　`tests/test_governance.py::test_usage_after_membership_move`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 10 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、OPS-053、QA-006、QA-009、QA-013、QA-017、QA-030、QA-042、QA-045

## efa94ab30a58cf31db9166a7b1d28cc488a1cfdd

第一親：124c248b62b70ec0e03e95d00c3bd20bd751b3a2
Gitの件名：Merge pull request #218 from tsuji-tomonori/test/126-focused-audit-evidence

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 14 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：OPS-051、QA-009、QA-015、QA-018、QA-020、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、UI-002、UI-003、UI-055

## 8a46ddf9e040b43c40e9b2b77dff348b6abe9e60

第一親：efa94ab30a58cf31db9166a7b1d28cc488a1cfdd
Gitの件名：Merge pull request #220 from tsuji-tomonori/fix/145-attachment-unavailable-guidance

- 変更　UI-055　`tests/architecture/test_portal.py::test_attachment_failure_then_retry_uses_same_revision`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 11 件、影響候補 21 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-004、QA-009、QA-010、QA-015、QA-018、QA-020、QA-023、QA-025、QA-026、QA-031、QA-032、QA-037、QA-051、QA-054、UI-002、UI-003、UI-034、UI-055

## 777440a1f55e48a190982c8d45bb1fd2b960c5be

第一親：8a46ddf9e040b43c40e9b2b77dff348b6abe9e60
Gitの件名：Merge pull request #221 from tsuji-tomonori/test/88-literal-assertion

- 変更　QA-040　`tests/architecture/test_quality_gates.py::test_coverage_inventory`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 4 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-040

## 03773d30ca0bf7f2bbff43dfbf9c4971b2378ce7

第一親：777440a1f55e48a190982c8d45bb1fd2b960c5be
Gitの件名：Merge pull request #222 from tsuji-tomonori/test/88-expected-error-receipts

- 変更　ACCESS-003　`tests/test_publication.py::test_visibility`
- 変更　ACCESS-004　`tests/test_publication.py::test_policy_changes`
- 変更　ACCESS-005　`tests/test_controls.py::test_claims`
- 変更　ACCESS-006　`tests/test_controls.py::test_group_controls`
- 変更　ACCESS-020　`tests/architecture/test_infrastructure.py::test_smoke_identities`
- 変更　ACCESS-022　`tests/architecture/test_infrastructure.py::test_smoke_cleanup`
- 変更　ACCESS-023　`tests/test_operations.py::test_tab_session_binding`
- 変更　ACCESS-024　`tests/test_governance.py::test_directory_membership`
- 変更　ACCESS-026　`tests/test_governance.py::test_cognito_invitation_retry`
- 変更　ACCESS-027　`tests/test_governance.py::test_move_and_remove_group`
- 変更　ACCESS-033　`tests/architecture/test_api.py::test_openapi_permission_inventory`
- 変更　ACCESS-035　`tests/architecture/test_portal.py::test_task_share_routes`
- 変更　KNOW-001　`tests/test_embeddings.py::test_encoder`
- 変更　KNOW-004　`tests/test_publication.py::test_grounded_review`
- 変更　KNOW-039　`tests/test_governance.py::test_dictionary_scope`
- 変更　OPS-004　`tests/test_storage.py::test_store_concurrency`
- 変更　OPS-006　`tests/test_storage.py::test_migration`
- 変更　OPS-012　`tests/architecture/test_distribution.py::test_lambda_sources`
- 変更　OPS-015　`tests/architecture/test_distribution.py::test_dsql_layer`
- 変更　OPS-016　`tests/test_storage.py::test_lifecycle_cleanup`
- 変更　OPS-017　`tests/test_storage.py::test_lifecycle_verdict`
- 変更　OPS-018　`tests/test_operations.py::test_publication_log_chain`
- 変更　OPS-039　`tests/test_operations.py::test_alias_source_history`
- 変更　OPS-040　`tests/architecture/test_infrastructure.py::test_bucket_protection`
- 変更　OPS-041　`tests/test_operations.py::test_production_receipt`
- 変更　OPS-044　`tests/architecture/test_infrastructure.py::test_crypto_inventory`
- 変更　OPS-047　`tests/test_embeddings.py::test_inference_budget`
- 変更　OPS-048　`tests/test_operations.py::test_monthly_results`
- 変更　OPS-049　`tests/architecture/test_infrastructure.py::test_stack_capacity`
- 変更　OPS-050　`tests/architecture/test_infrastructure.py::test_isolated_recovery`
- 変更　PUB-001　`tests/test_publication.py::test_publication`
- 変更　PUB-002　`tests/test_publication.py::test_revision_conflict`
- 変更　PUB-004　`tests/test_controls.py::test_revision_limits`
- 変更　PUB-007　`tests/test_governance.py::test_revoked_publication_approver`
- 変更　PUB-032　`tests/test_publication.py::test_legacy_vote_replay`
- 変更　PUB-033　`tests/architecture/test_portal.py::test_editor_preview_contract`
- 変更　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 変更　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 変更　PUB-045　`tests/test_publication.py::test_review_comparison`
- 変更　QA-004　`tests/architecture/test_item_evidence.py::test_item_evidence`
- 変更　QA-011　`tests/architecture/test_http_evidence.py::test_contract_evidence`
- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 変更　QA-013　`tests/architecture/test_verification.py::test_objective_mapping`
- 変更　QA-014　`tests/architecture/test_quality_gates.py::test_gate_results`
- 変更　QA-015　`tests/architecture/test_quality_gates.py::test_evidence_identity`
- 変更　QA-016　`tests/architecture/test_quality_gates.py::test_reproducible_outputs`
- 変更　QA-017　`tests/architecture/test_quality_gates.py::test_requirement_changes`
- 変更　QA-018　`tests/architecture/test_quality_gates.py::test_source_placement`
- 変更　QA-019　`tests/architecture/test_quality_gates.py::test_release_selection`
- 変更　QA-021　`tests/architecture/test_quality_gates.py::test_archive_lineage`
- 変更　QA-024　`tests/architecture/test_design_docs.py::test_public_module_descriptions`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-026　`tests/architecture/test_quality_gates.py::test_archive_recovery`
- 変更　QA-030　`tests/architecture/test_api.py::test_response_schema_contract`
- 変更　QA-031　`tests/architecture/test_quality_gates.py::test_dependency_artifacts`
- 変更　QA-032　`tests/architecture/test_quality_gates.py::test_quint_shard_plan`
- 変更　QA-033　`tests/architecture/test_quality_gates.py::test_mutation_judgement`
- 変更　QA-037　`tests/architecture/test_distribution.py::test_offline_inventory`
- 変更　QA-038　`tests/architecture/test_quality_gates.py::test_regression_control`
- 変更　QA-039　`tests/architecture/test_quality_gates.py::test_audit_outcomes`
- 変更　QA-040　`tests/architecture/test_quality_gates.py::test_coverage_inventory`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　QA-042　`tests/architecture/test_quality_gates.py::test_requirement_catalog`
- 変更　QA-043　`tests/architecture/test_quality_gates.py::test_rule_inventory`
- 変更　QA-044　`tests/architecture/test_quality_gates.py::test_replay_order`
- 変更　QA-045　`tests/architecture/test_quality_gates.py::test_requirement_history`
- 変更　QA-046　`tests/architecture/test_design_docs.py::test_browser_contract`
- 変更　QA-050　`tests/architecture/test_infrastructure.py::test_infra_in_process`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-053　`tests/architecture/test_distribution.py::test_published_image_privacy`
- 変更　QA-054　`tests/architecture/test_quality_gates.py::test_browser_run_inventory`
- 変更　QA-057　`tests/architecture/test_distribution.py::test_lambda_build_coverage_keeps_runtime_and_unit_separate`
- 変更　QA-058　`tests/architecture/test_quality_gates.py::test_assertion_execution`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 8 件、影響候補 74 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-020、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-026、ACCESS-027、ACCESS-033、ACCESS-035、KNOW-001、KNOW-004、KNOW-039、OPS-004、OPS-006、OPS-012、OPS-015、OPS-016、OPS-017、OPS-018、OPS-039、OPS-040、OPS-041、OPS-044、OPS-047、OPS-048、OPS-049、OPS-050、PUB-001、PUB-002、PUB-004、PUB-007、PUB-032、PUB-033、PUB-035、PUB-037、PUB-045、QA-004、QA-011、QA-012、QA-013、QA-014、QA-015、QA-016、QA-017、QA-018、QA-019、QA-021、QA-022、QA-024、QA-025、QA-026、QA-030、QA-031、QA-032、QA-033、QA-037、QA-038、QA-039、QA-040、QA-041、QA-042、QA-043、QA-044、QA-045、QA-046、QA-050、QA-051、QA-053、QA-054、QA-057、QA-058

## 928d3ecd52dc70b4228c738dfe47b5a916ace6da

第一親：03773d30ca0bf7f2bbff43dfbf9c4971b2378ce7
Gitの件名：Merge pull request #223 from tsuji-tomonori/test/88-browser-coverage-union

- 追加　QA-059　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_across_reload`
- 追加　QA-060　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records`
- 追加　QA-061　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_refuses_empty_measurements`
- 追加　QA-062　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_cli_keeps_existing_result`
- 追加　QA-063　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory`
- 変更　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 28 件、影響候補 25 条件、未追跡 3 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、OPS-052、QA-006、QA-009、QA-013、QA-015、QA-017、QA-018、QA-020、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-059、QA-060、QA-061、QA-062、QA-063、UI-003

## 96ff47039d6a54497a92fe0aacb189f6c06bd500

第一親：928d3ecd52dc70b4228c738dfe47b5a916ace6da
Gitの件名：Merge pull request #224 from tsuji-tomonori/test/88-browser-rule-review

- 追加　QA-064　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_rule_review_counts_distinct_stages`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 7 件、影響候補 26 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、QA-006、QA-009、QA-013、QA-015、QA-017、QA-018、QA-020、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-059、QA-060、QA-061、QA-063、QA-064、UI-002、UI-003、UI-055

## 505dd18b3a4f9be0d17522e532a36484ce125d44

第一親：96ff47039d6a54497a92fe0aacb189f6c06bd500
Gitの件名：Merge pull request #225 from tsuji-tomonori/test/88-browser-coverage-evidence

- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 追加　QA-065　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_archive_binds_workflows_to_distribution`
- 追加　QA-066　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_wheels_are_pinned`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 26 件、影響候補 30 条件、未追跡 7 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、OPS-052、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-063、QA-065、QA-066、UI-003、UI-034

## e61a97ad09c1f58101a3835ec7b06266fa510572

第一親：505dd18b3a4f9be0d17522e532a36484ce125d44
Gitの件名：Merge pull request #226 from tsuji-tomonori/test/88-browser-usage-audit

- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-065　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_archive_binds_workflows_to_distribution`
- 追加　QA-067　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_usage_has_independent_fixtures`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 11 件、影響候補 29 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、OPS-051、QA-006、QA-009、QA-013、QA-015、QA-017、QA-018、QA-020、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-059、QA-060、QA-061、QA-063、QA-064、QA-065、QA-067、UI-002、UI-003、UI-055

## acb639cf7aa7c452b57fc92df8662821d0040356

第一親：e61a97ad09c1f58101a3835ec7b06266fa510572
Gitの件名：Merge pull request #227 from tsuji-tomonori/test/evidence-images-and-attachment-requests

- 変更　QA-047　`tests/test_http_contracts.py::test_openapi_boundaries`
- 変更　QA-053　`tests/architecture/test_distribution.py::test_published_image_privacy`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 7 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-014、KNOW-005、QA-004、QA-029、QA-041、QA-047、QA-053

## 5257fc917d32054ee44a5e6bca7f3f35b670cb78

第一親：acb639cf7aa7c452b57fc92df8662821d0040356
Gitの件名：Merge pull request #228 from tsuji-tomonori/fix/108-task-board-return-focus

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 21 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-051、OPS-052、QA-004、QA-009、QA-010、QA-015、QA-018、QA-020、QA-023、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、UI-002、UI-003、UI-034、UI-055

## 3e961f615b8eac14f0666e175ed378a64d247a00

第一親：5257fc917d32054ee44a5e6bca7f3f35b670cb78
Gitの件名：Merge pull request #229 from tsuji-tomonori/fix/108-normalize-task-board-page

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 19 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-051、OPS-052、QA-009、QA-010、QA-015、QA-018、QA-020、QA-023、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、UI-002、UI-003、UI-055

## e15b568bfe430edb79421a0136258d4c3bef45ec

第一親：3e961f615b8eac14f0666e175ed378a64d247a00
Gitの件名：Merge pull request #230 from tsuji-tomonori/fix/108-inquiry-reply-recovery

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 21 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-004、QA-009、QA-010、QA-015、QA-018、QA-020、QA-023、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、UI-002、UI-003、UI-034、UI-036、UI-055

## a94b1b9f9a8c1744b46f61fe3947c0839d0697b6

第一親：e15b568bfe430edb79421a0136258d4c3bef45ec
Gitの件名：Merge pull request #231 from tsuji-tomonori/fix/108-inquiry-result-focus

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 22 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-051、OPS-052、QA-004、QA-009、QA-010、QA-015、QA-018、QA-020、QA-023、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、UI-002、UI-003、UI-034、UI-036、UI-055

## 7356c0eb5ec178dbd457eed0ffe119ea50f915a7

第一親：a94b1b9f9a8c1744b46f61fe3947c0839d0697b6
Gitの件名：Merge pull request #232 from tsuji-tomonori/fix/145-intake-file-errors

- 変更　UI-052　`tests/architecture/test_markdown_intake.py::test_markdown_intake`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 8 件、影響候補 20 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-009、QA-010、QA-015、QA-018、QA-020、QA-023、QA-025、QA-026、QA-031、QA-032、QA-037、QA-051、QA-054、UI-002、UI-003、UI-052、UI-055

## 117564a1f8c885fd2025424ae0d67cf7413418fa

第一親：7356c0eb5ec178dbd457eed0ffe119ea50f915a7
Gitの件名：Merge pull request #233 from tsuji-tomonori/fix/145-notice-dismiss-focus

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 19 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-052、QA-009、QA-010、QA-015、QA-018、QA-020、QA-023、QA-025、QA-026、QA-031、QA-032、QA-037、QA-051、QA-054、UI-002、UI-003、UI-055

## b061326d4e135e054b67319d4b33756ad1d49f2f

第一親：117564a1f8c885fd2025424ae0d67cf7413418fa
Gitの件名：Merge pull request #234 from tsuji-tomonori/fix/108-board-expired-access

- 変更　UI-036　`tests/architecture/test_portal.py::test_task_board`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 8 件、影響候補 22 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-051、OPS-052、QA-004、QA-009、QA-010、QA-015、QA-018、QA-020、QA-023、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、UI-002、UI-003、UI-034、UI-036、UI-055

## 9c4de5224d9cccffd362ab900a95462bb374b93c

第一親：b061326d4e135e054b67319d4b33756ad1d49f2f
Gitの件名：Merge pull request #235 from tsuji-tomonori/test/126-usage-publication-scope

- 変更　OPS-051　`tests/test_governance.py::test_usage_and_audit_export`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 4 件、影響候補 14 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：OPS-051、QA-009、QA-015、QA-018、QA-020、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、UI-002、UI-003、UI-055

## 66a21fc9ed30e3a1168321594b18cc22f29cf49a

第一親：9c4de5224d9cccffd362ab900a95462bb374b93c
Gitの件名：Merge pull request #236 from tsuji-tomonori/test/94-usage-evidence-period

- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 9 件、影響候補 38 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、OPS-045、OPS-051、OPS-053、PUB-031、PUB-035、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、QA-004、QA-029、QA-041、QA-047、QA-048、UI-054

## 4e2df0c82f1a629df24bfc214f1fe807a9803cf2

第一親：66a21fc9ed30e3a1168321594b18cc22f29cf49a
Gitの件名：Merge pull request #237 from tsuji-tomonori/fix/145-search-composition

- 追加　UI-056　`tests/architecture/test_portal.py::test_header_search_uses_committed_text`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 11 件、影響候補 31 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-049、OPS-051、OPS-052、QA-004、QA-006、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056

## aa44dae50c2147330b4825a7f1644017d6534c35

第一親：4e2df0c82f1a629df24bfc214f1fe807a9803cf2
Gitの件名：Merge pull request #238 from tsuji-tomonori/test/94-http-checks-and-screen-links

- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　KNOW-005　`tests/test_http_contracts.py::test_approval_and_review_contract`
- 変更　QA-004　`tests/architecture/test_item_evidence.py::test_item_evidence`
- 変更　QA-011　`tests/architecture/test_http_evidence.py::test_contract_evidence`
- 変更　QA-029　`tests/test_http_contracts.py::test_concurrent_update_contract`
- 変更　QA-047　`tests/test_http_contracts.py::test_openapi_boundaries`
- 追加　QA-068　`tests/architecture/test_http_evidence.py::test_boundary_receipt_requires_same_response`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 25 件、影響候補 19 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-032、KNOW-005、OPS-049、QA-004、QA-006、QA-009、QA-011、QA-013、QA-017、QA-029、QA-030、QA-041、QA-042、QA-045、QA-047、QA-068

## 104e689638d8c87a1bebaeb1c623d9bfe88bc37e

第一親：aa44dae50c2147330b4825a7f1644017d6534c35
Gitの件名：Merge pull request #239 from tsuji-tomonori/test/145-demo-full-viewport-proof

- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 追加　QA-069　`tests/architecture/test_distribution.py::test_demo_distribution_requires_viewport_and_image`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 11 件、影響候補 20 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、QA-006、QA-009、QA-013、QA-015、QA-017、QA-018、QA-020、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-069、UI-034

## fded135588cc7dad4a022f34c81d152e8ed214e3

第一親：104e689638d8c87a1bebaeb1c623d9bfe88bc37e
Gitの件名：Merge pull request #240 from tsuji-tomonori/fix/115-form-error-association

- 追加　UI-057　`tests/architecture/test_portal.py::test_field_validation_accessible_description`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 7 件、影響候補 32 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-049、OPS-051、OPS-052、QA-006、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057

## db5a3f658adc2e984a712c43cb4729a3cabf61db

第一親：fded135588cc7dad4a022f34c81d152e8ed214e3
Gitの件名：Merge pull request #241 from tsuji-tomonori/test/94-conflict-operation-evidence

- 変更　QA-029　`tests/test_http_contracts.py::test_concurrent_update_contract`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 追加　QA-070　`tests/architecture/test_http_evidence.py::test_conflict_receipts_require_each_operation`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 9 件、影響候補 18 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-014、ACCESS-032、KNOW-005、OPS-049、QA-004、QA-006、QA-009、QA-011、QA-013、QA-017、QA-029、QA-030、QA-041、QA-042、QA-045、QA-047、QA-068、QA-070

## 155b8fbf914fecc6a50840c8dc86dc7f85d2c471

第一親：db5a3f658adc2e984a712c43cb4729a3cabf61db
Gitの件名：Merge pull request #242 from tsuji-tomonori/fix/100-guide-followups

- 追加　UI-058　`tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 34 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-030、OPS-049、OPS-052、QA-004、QA-006、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057、UI-058

## 8b4969605b4d875c01899565189add007f70ccbf

第一親：155b8fbf914fecc6a50840c8dc86dc7f85d2c471
Gitの件名：Merge pull request #243 from tsuji-tomonori/fix/88-browser-relative-paths

- 追加　QA-071　`tests/architecture/test_browser_python_trace.py::test_browser_python_sources_keep_distinct_relative_paths`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 15 件、影響候補 27 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、QA-006、QA-009、QA-013、QA-015、QA-017、QA-025、QA-026、QA-030、QA-031、QA-037、QA-042、QA-045、QA-051、QA-055、QA-056、QA-059、QA-060、QA-061、QA-063、QA-064、QA-065、QA-069、QA-071、UI-034、UI-058

## d231abd087f9cd5eefd85edaedef5b08fdf399df

第一親：8b4969605b4d875c01899565189add007f70ccbf
Gitの件名：Merge pull request #244 from tsuji-tomonori/fix/98-conditional-openapi

- 追加　QA-072　`tests/test_http_contracts.py::test_openapi_conditional_inputs`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 86 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、PUB-033、QA-006、QA-009、QA-013、QA-017、QA-030、QA-037、QA-042、QA-045、QA-072、UI-001、UI-052、UI-058

## e89e53cd8aa4b7b3402c56a381e5685269f9f6ed

第一親：d231abd087f9cd5eefd85edaedef5b08fdf399df
Gitの件名：Merge pull request #245 from tsuji-tomonori/fix/115-move-destination

- 追加　UI-059　`tests/architecture/test_portal.py::test_admin_move_destination_follows_action`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 35 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-030、OPS-049、OPS-052、QA-006、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-069、QA-071、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057、UI-058、UI-059

## 588fc639317d544cf41bac9501645f90e20f66d3

第一親：e89e53cd8aa4b7b3402c56a381e5685269f9f6ed
Gitの件名：Merge pull request #246 from tsuji-tomonori/fix/100-transfer-guide

- 追加　UI-060　`tests/architecture/test_portal.py::test_organization_move_guide_matches_preview`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 37 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-030、OPS-049、OPS-052、QA-004、QA-006、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-069、QA-071、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060

## 2428bc9ba126b36c3f46bbd0061fbe6ebe7b1a44

第一親：588fc639317d544cf41bac9501645f90e20f66d3
Gitの件名：Merge pull request #248 from tsuji-tomonori/fix/109-notice-count

- 追加　UI-061　`tests/architecture/test_portal.py::test_notice_feed_is_visible_on_entry`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 7 件、影響候補 39 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-030、OPS-049、OPS-051、OPS-052、QA-004、QA-006、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-069、QA-071、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061

## 3e3c9cb768650f0b7471e6d60bb9d4369b20e40a

第一親：2428bc9ba126b36c3f46bbd0061fbe6ebe7b1a44
Gitの件名：Merge pull request #249 from tsuji-tomonori/fix/103-browser-preflight

- 追加　QA-073　`tests/architecture/test_verification.py::test_deploy_browser_preflight`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 14 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、QA-006、QA-009、QA-010、QA-013、QA-017、QA-023、QA-030、QA-042、QA-045、QA-051、QA-073、UI-058

## 1a0efb6a4aab33db4a4f251b3278c69dbd701546

第一親：3e3c9cb768650f0b7471e6d60bb9d4369b20e40a
Gitの件名：Merge pull request #250 from tsuji-tomonori/fix/123-sub-dependencies

- 追加　OPS-054　`tests/architecture/test_infrastructure.py::test_capacity_substitution_dependencies`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 12 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、OPS-050、OPS-054、QA-006、QA-009、QA-013、QA-017、QA-030、QA-042、QA-045、UI-058

## ae65468a70f1266dc6548a40c1d8b9e5653d81d0

第一親：1a0efb6a4aab33db4a4f251b3278c69dbd701546
Gitの件名：Merge pull request #251 from tsuji-tomonori/test/109-notice-tabs

- 追加　UI-062　`tests/architecture/test_portal.py::test_notice_tabs_share_receipts_only_for_same_reader`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 32 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-030、OPS-049、QA-004、QA-006、QA-009、QA-013、QA-015、QA-017、QA-018、QA-020、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062

## e75ca3405b08b488f8c3da8c8ccddc9aa72b54d7

第一親：ae65468a70f1266dc6548a40c1d8b9e5653d81d0
Gitの件名：Merge pull request #252 from tsuji-tomonori/fix/110-publication-intent

- 追加　PUB-048　`tests/architecture/test_portal.py::test_publication_control_explains_each_effect`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 8 件、影響候補 41 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-030、OPS-049、OPS-052、PUB-048、QA-004、QA-006、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-069、QA-071、QA-073、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062

## a6cc3813e1bad7382c3c2f95783c4fdbce124a1e

第一親：e75ca3405b08b488f8c3da8c8ccddc9aa72b54d7
Gitの件名：Merge pull request #253 from tsuji-tomonori/test/119-failure-batch-resume

- 追加　OPS-055　`tests/test_operations.py::test_failure_batch_resume`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 4 件、影響候補 11 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、OPS-055、QA-006、QA-009、QA-013、QA-017、QA-030、QA-042、QA-045、UI-058

## 5edc325e80f67142fe734c1679bbe0fac145014b

第一親：a6cc3813e1bad7382c3c2f95783c4fdbce124a1e
Gitの件名：Merge pull request #254 from tsuji-tomonori/feat/119-log-inventory

- 追加　OPS-056　`tests/architecture/test_infrastructure.py::test_log_inventory_routes`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 11 件、影響候補 11 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、OPS-056、QA-006、QA-009、QA-013、QA-017、QA-030、QA-042、QA-045、UI-058

## 7fe7897c92bf0a76ab577705efcb3fa0432b47e7

第一親：5edc325e80f67142fe734c1679bbe0fac145014b
Gitの件名：Merge pull request #255 from tsuji-tomonori/fix/115-invitation-validation

- 変更　UI-001　`tests/architecture/test_portal.py::test_required_fields_match_models`
- 追加　UI-063　`tests/architecture/test_portal.py::test_invitation_input_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 11 件、影響候補 47 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-030、OPS-049、OPS-051、OPS-052、PUB-033、PUB-048、QA-004、QA-006、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-030、QA-031、QA-032、QA-037、QA-042、QA-045、QA-051、QA-054、QA-069、QA-071、QA-073、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063

## fea3f87834226fe35001ad31905e6eb817c485a1

第一親：7fe7897c92bf0a76ab577705efcb3fa0432b47e7
Gitの件名：Merge pull request #257 from tsuji-tomonori/fix/103-deployment-receipt

- 追加　OPS-057　`tests/architecture/test_verification.py::test_deployed_output_requires_stack_result`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 15 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、OPS-057、QA-006、QA-009、QA-010、QA-013、QA-017、QA-023、QA-030、QA-042、QA-045、QA-051、QA-073、UI-058

## 4020f526eb7f13139096fa026a563730bd2be877

第一親：fea3f87834226fe35001ad31905e6eb817c485a1
Gitの件名：Merge pull request #258 from tsuji-tomonori/fix/115-intake-missing-attachment

- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`
- 追加　UI-064　`tests/architecture/test_markdown_intake.py::test_intake_missing_attachment_recovery`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 14 件、影響候補 44 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-030、OPS-049、OPS-052、OPS-057、PUB-048、QA-006、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-069、QA-071、QA-073、UI-002、UI-003、UI-034、UI-036、UI-052、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-064

## 5084d39f520bc274b95de5b48b3b796b1b6bfdb8

第一親：4020f526eb7f13139096fa026a563730bd2be877
Gitの件名：Merge pull request #259 from tsuji-tomonori/test/88-browser-coverage-anchor-preflight

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 12 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-020、QA-023、QA-027、QA-032、QA-039、QA-051、QA-054、QA-057、QA-071

## 571ad8b6d5da6c8e0989c321426d345fb0ec7f01

第一親：5084d39f520bc274b95de5b48b3b796b1b6bfdb8
Gitの件名：Merge pull request #260 from tsuji-tomonori/test/88-conditional-assertion-reachability

- 変更　QA-040　`tests/architecture/test_quality_gates.py::test_coverage_inventory`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-040

## c87c478a36d09dc8a7dbf2e9d28099687e878dd9

第一親：571ad8b6d5da6c8e0989c321426d345fb0ec7f01
Gitの件名：Merge pull request #261 from tsuji-tomonori/fix/145-preview-import-attachment

- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`
- 追加　UI-065　`tests/architecture/test_markdown_intake.py::test_intake_preview_attachment_names`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 9 件、影響候補 47 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-030、OPS-049、OPS-052、OPS-057、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-065

## 957d6f68c9a2757be20c44b4afdb177435df292a

第一親：c87c478a36d09dc8a7dbf2e9d28099687e878dd9
Gitの件名：Merge pull request #262 from tsuji-tomonori/test/88-distribution-lineage-proof

- 変更　QA-021　`tests/architecture/test_quality_gates.py::test_archive_lineage`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 2 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-021、QA-051

## 9213b555486e4c511122d6d0cefdd1a59b405dcd

第一親：957d6f68c9a2757be20c44b4afdb177435df292a
Gitの件名：Merge pull request #263 from tsuji-tomonori/feat/88-provenance-subprocess-coverage

- 追加　QA-074　`tests/architecture/test_quality_gates.py::test_provenance_coverage_gate`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 7 件、影響候補 21 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、QA-006、QA-008、QA-009、QA-010、QA-013、QA-017、QA-020、QA-023、QA-027、QA-030、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-074、UI-058

## 840d4a378d62e8af4b1f30273ba7285daaefa8c7

第一親：9213b555486e4c511122d6d0cefdd1a59b405dcd
Gitの件名：Merge pull request #264 from tsuji-tomonori/feat/145-reader-deadline-feedback

- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-052　`tests/architecture/test_distribution.py::test_reader_panel_distribution_provenance`
- 変更　QA-069　`tests/architecture/test_distribution.py::test_demo_distribution_requires_viewport_and_image`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`
- 追加　UI-066　`tests/architecture/test_portal.py::test_reader_deadline_feedback`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 10 件、影響候補 51 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-030、OPS-049、OPS-052、OPS-057、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-051、QA-052、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066

## 7cb7b03931b13985a8bc36da10693af4f5987c69

第一親：840d4a378d62e8af4b1f30273ba7285daaefa8c7
Gitの件名：Merge pull request #265 from tsuji-tomonori/fix/88-archive-provenance-coverage

- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 追加　QA-075　`tests/architecture/test_quality_gates.py::test_provenance_coverage_archive_rechecks_receipt`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 11 件、影響候補 23 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、QA-006、QA-008、QA-009、QA-010、QA-013、QA-017、QA-020、QA-023、QA-027、QA-030、QA-032、QA-036、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-074、QA-075、UI-058

## 7e8ddaa23c9a5884d69762fbb6f71d175a8f432f

第一親：7cb7b03931b13985a8bc36da10693af4f5987c69
Gitの件名：Merge pull request #266 from tsuji-tomonori/feat/145-drawer-deadline-feedback

- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-052　`tests/architecture/test_distribution.py::test_reader_panel_distribution_provenance`
- 変更　QA-069　`tests/architecture/test_distribution.py::test_demo_distribution_requires_viewport_and_image`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`
- 追加　UI-067　`tests/architecture/test_portal.py::test_drawer_deadline_feedback`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 9 件、影響候補 52 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-032、OPS-030、OPS-049、OPS-052、OPS-057、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-052、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067

## b7e6101cf405b9a16dca8c48327a17cdb470d42a

第一親：7e8ddaa23c9a5884d69762fbb6f71d175a8f432f
Gitの件名：Merge pull request #267 from tsuji-tomonori/test/88-independent-review-unit-coverage

- 変更　KNOW-004　`tests/test_publication.py::test_grounded_review`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 追加　QA-076　`tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 11 件、影響候補 14 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、KNOW-004、OPS-049、QA-006、QA-009、QA-012、QA-013、QA-017、QA-025、QA-030、QA-042、QA-045、QA-076、UI-058

## 1b56bb64472c35217efec755ded9aefdd227de0d

第一親：b7e6101cf405b9a16dca8c48327a17cdb470d42a
Gitの件名：Merge pull request #268 from tsuji-tomonori/fix/115-invalid-invite-cancel

- 変更　UI-063　`tests/architecture/test_portal.py::test_invitation_input_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 43 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-030、OPS-051、OPS-052、OPS-057、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067

## e389c060f3365b60dcf1a1865d39171aede804ec

第一親：1b56bb64472c35217efec755ded9aefdd227de0d
Gitの件名：Merge pull request #270 from tsuji-tomonori/fix/94-access-evidence-generation

- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　QA-070　`tests/architecture/test_http_evidence.py::test_conflict_receipts_require_each_operation`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 11 件、影響候補 12 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-014、ACCESS-015、ACCESS-016、KNOW-005、QA-004、QA-009、QA-011、QA-029、QA-041、QA-047、QA-068、QA-070

## e01e14d768a350ed370512e49ef61d01cc13607c

第一親：e389c060f3365b60dcf1a1865d39171aede804ec
Gitの件名：Merge pull request #271 from tsuji-tomonori/fix/116-purpose-navigation-escape

- 変更　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 43 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-030、OPS-052、OPS-057、PUB-048、QA-004、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067

## b6cdccd4aeabfcc946692b5d9ec70cac705e2b45

第一親：e01e14d768a350ed370512e49ef61d01cc13607c
Gitの件名：Merge pull request #272 from tsuji-tomonori/ui/110-publication-scope-547d3c11

- 変更　PUB-048　`tests/architecture/test_portal.py::test_publication_control_explains_each_effect`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 43 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、OPS-030、OPS-052、OPS-057、PUB-048、QA-004、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067

## ca106133aec1763c89b596cf624a0e5557639323

第一親：b6cdccd4aeabfcc946692b5d9ec70cac705e2b45
Gitの件名：Merge pull request #273 from tsuji-tomonori/dots/http94-get-evidence-e01e14d7

- 変更　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-043　`tests/test_governance.py::test_profile_suspension`
- 変更　KNOW-005　`tests/test_http_contracts.py::test_approval_and_review_contract`
- 変更　KNOW-006　`tests/test_api.py::test_portal_journey`
- 変更　OPS-030　`tests/test_governance.py::test_activity_inquiry_access`
- 変更　OPS-045　`tests/test_governance.py::test_inquiry_thread`
- 変更　OPS-051　`tests/test_governance.py::test_usage_and_audit_export`
- 変更　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 変更　PUB-040　`tests/test_governance.py::test_personal_notices`
- 変更　PUB-042　`tests/test_governance.py::test_publication_control`
- 変更　QA-004　`tests/architecture/test_item_evidence.py::test_item_evidence`
- 変更　QA-011　`tests/architecture/test_http_evidence.py::test_contract_evidence`
- 変更　QA-029　`tests/test_http_contracts.py::test_concurrent_update_contract`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　QA-047　`tests/test_http_contracts.py::test_openapi_boundaries`
- 変更　QA-070　`tests/architecture/test_http_evidence.py::test_conflict_receipts_require_each_operation`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 31 件、影響候補 43 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、OPS-045、OPS-051、OPS-053、PUB-031、PUB-035、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、QA-004、QA-009、QA-011、QA-029、QA-041、QA-047、QA-048、QA-068、QA-070、QA-072、UI-054

## 58f7f0359c6ec9aa9a27c0da7e4e46fb3f5622a1

第一親：ca106133aec1763c89b596cf624a0e5557639323
Gitの件名：Merge pull request #274 from tsuji-tomonori/qa/94-check-http-representatives-bd279aea

- 変更　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-042　`tests/test_governance.py::test_access_withdrawal`
- 変更　ACCESS-043　`tests/test_governance.py::test_profile_suspension`
- 変更　KNOW-005　`tests/test_http_contracts.py::test_approval_and_review_contract`
- 変更　KNOW-006　`tests/test_api.py::test_portal_journey`
- 変更　OPS-030　`tests/test_governance.py::test_activity_inquiry_access`
- 変更　OPS-045　`tests/test_governance.py::test_inquiry_thread`
- 変更　OPS-051　`tests/test_governance.py::test_usage_and_audit_export`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 変更　PUB-040　`tests/test_governance.py::test_personal_notices`
- 変更　PUB-042　`tests/test_governance.py::test_publication_control`
- 変更　QA-004　`tests/architecture/test_item_evidence.py::test_item_evidence`
- 変更　QA-011　`tests/architecture/test_http_evidence.py::test_contract_evidence`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　QA-070　`tests/architecture/test_http_evidence.py::test_conflict_receipts_require_each_operation`
- 変更　QA-072　`tests/test_http_contracts.py::test_openapi_conditional_inputs`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 32 件、影響候補 43 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、OPS-045、OPS-051、OPS-053、PUB-031、PUB-035、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、QA-004、QA-009、QA-011、QA-029、QA-041、QA-047、QA-048、QA-068、QA-070、QA-072、UI-054

## 30fcd5c1f8b5eaa588513b91cbce918001635149

第一親：58f7f0359c6ec9aa9a27c0da7e4e46fb3f5622a1
Gitの件名：Merge pull request #276 from tsuji-tomonori/dot/94-http-model-setup

- 変更　ACCESS-002　`tests/test_api.py::test_validation`
- 変更　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 変更　ACCESS-040　`tests/test_model_authorization.py::test_attachment_revocation_window`
- 変更　ACCESS-041　`tests/test_model_authorization.py::test_revocation_during_read`
- 変更　ACCESS-042　`tests/test_governance.py::test_access_withdrawal`
- 変更　KNOW-005　`tests/test_http_contracts.py::test_approval_and_review_contract`
- 変更　KNOW-006　`tests/test_api.py::test_portal_journey`
- 変更　KNOW-035　`tests/test_model_authorization.py::test_search_revocation_projection`
- 変更　KNOW-038　`tests/test_model_authorization.py::test_answer_candidate_boundary`
- 変更　OPS-051　`tests/test_governance.py::test_usage_and_audit_export`
- 変更　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 変更　PUB-040　`tests/test_governance.py::test_personal_notices`
- 変更　PUB-042　`tests/test_governance.py::test_publication_control`
- 変更　PUB-046　`tests/test_governance.py::test_personal_draft_attachments`
- 変更　QA-004　`tests/architecture/test_item_evidence.py::test_item_evidence`
- 変更　QA-011　`tests/architecture/test_http_evidence.py::test_contract_evidence`
- 変更　QA-029　`tests/test_http_contracts.py::test_concurrent_update_contract`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 37 件、影響候補 31 条件、未追跡 5 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-025、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-038、OPS-030、OPS-045、OPS-051、PUB-031、PUB-038、PUB-039、PUB-040、PUB-042、PUB-046、QA-004、QA-009、QA-011、QA-029、QA-041、QA-047、QA-068、QA-070、QA-072

## ab4b49ab53c50d7af94d9f8a62ab4d19d0186f8e

第一親：30fcd5c1f8b5eaa588513b91cbce918001635149
Gitの件名：Merge pull request #277 from tsuji-tomonori/dot/94-http-model-contract-api-storage

- 変更　ACCESS-002　`tests/test_api.py::test_validation`
- 変更　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 変更　ACCESS-040　`tests/test_model_authorization.py::test_attachment_revocation_window`
- 変更　ACCESS-041　`tests/test_model_authorization.py::test_revocation_during_read`
- 変更　ACCESS-042　`tests/test_governance.py::test_access_withdrawal`
- 変更　KNOW-006　`tests/test_api.py::test_portal_journey`
- 変更　KNOW-035　`tests/test_model_authorization.py::test_search_revocation_projection`
- 変更　KNOW-038　`tests/test_model_authorization.py::test_answer_candidate_boundary`
- 変更　OPS-051　`tests/test_governance.py::test_usage_and_audit_export`
- 変更　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 変更　PUB-040　`tests/test_governance.py::test_personal_notices`
- 変更　PUB-041　`tests/test_storage.py::test_document_windows`
- 変更　PUB-042　`tests/test_governance.py::test_publication_control`
- 変更　PUB-046　`tests/test_governance.py::test_personal_draft_attachments`
- 変更　PUB-047　`tests/test_api.py::test_revision_cover_roundtrip`
- 変更　QA-004　`tests/architecture/test_item_evidence.py::test_item_evidence`
- 変更　QA-011　`tests/architecture/test_http_evidence.py::test_contract_evidence`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　QA-047　`tests/test_http_contracts.py::test_openapi_boundaries`
- 変更　QA-048　`tests/test_http_contracts.py::test_openapi_error_shapes`
- 変更　QA-070　`tests/architecture/test_http_evidence.py::test_conflict_receipts_require_each_operation`
- 変更　QA-072　`tests/test_http_contracts.py::test_openapi_conditional_inputs`
- 変更　UI-054　`tests/test_api.py::test_reader_citation_scope_and_revision`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 69 件、影響候補 35 条件、未追跡 3 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-025、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-038、OPS-030、OPS-045、OPS-051、PUB-031、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、QA-004、QA-009、QA-011、QA-029、QA-041、QA-047、QA-048、QA-068、QA-070、QA-072、UI-054

## 5355004d84186253e0555b94a128987ef21dd601

第一親：ab4b49ab53c50d7af94d9f8a62ab4d19d0186f8e
Gitの件名：Merge pull request #275 from tsuji-tomonori/dot/110-current-release-reader

- 追加　PUB-049　`tests/test_governance.py::test_reader_current_publication`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 13 件、影響候補 124 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-038、OPS-030、OPS-045、OPS-049、OPS-050、OPS-051、OPS-052、OPS-057、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、QA-004、QA-006、QA-008、QA-009、QA-010、QA-011、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-039、QA-041、QA-042、QA-045、QA-047、QA-048、QA-051、QA-054、QA-057、QA-068、QA-069、QA-070、QA-071、QA-072、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063

## abc2583f2b47a20ec3cf8a516fd95907e8fa6fad

第一親：5355004d84186253e0555b94a128987ef21dd601
Gitの件名：Merge pull request #278 from tsuji-tomonori/dot/94-complete-http-evidence-trace

- 変更　ACCESS-002　`tests/test_api.py::test_validation`
- 変更　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-028　`tests/test_governance.py::test_admin_role_change`
- 変更　ACCESS-029　`tests/test_governance.py::test_notification_organizations`
- 変更　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 変更　ACCESS-040　`tests/test_model_authorization.py::test_attachment_revocation_window`
- 変更　ACCESS-041　`tests/test_model_authorization.py::test_revocation_during_read`
- 変更　ACCESS-042　`tests/test_governance.py::test_access_withdrawal`
- 変更　ACCESS-043　`tests/test_governance.py::test_profile_suspension`
- 変更　KNOW-005　`tests/test_http_contracts.py::test_approval_and_review_contract`
- 変更　KNOW-006　`tests/test_api.py::test_portal_journey`
- 変更　KNOW-035　`tests/test_model_authorization.py::test_search_revocation_projection`
- 変更　KNOW-036　`tests/test_governance.py::test_answer_handoff_requires_owner`
- 変更　KNOW-038　`tests/test_model_authorization.py::test_answer_candidate_boundary`
- 変更　OPS-030　`tests/test_governance.py::test_activity_inquiry_access`
- 変更　OPS-045　`tests/test_governance.py::test_inquiry_thread`
- 変更　OPS-051　`tests/test_governance.py::test_usage_and_audit_export`
- 変更　OPS-053　`tests/test_governance.py::test_usage_after_membership_move`
- 変更　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 変更　PUB-040　`tests/test_governance.py::test_personal_notices`
- 変更　PUB-041　`tests/test_storage.py::test_document_windows`
- 変更　PUB-042　`tests/test_governance.py::test_publication_control`
- 変更　PUB-046　`tests/test_governance.py::test_personal_draft_attachments`
- 変更　PUB-047　`tests/test_api.py::test_revision_cover_roundtrip`
- 変更　PUB-049　`tests/test_governance.py::test_reader_current_publication`
- 変更　QA-004　`tests/architecture/test_item_evidence.py::test_item_evidence`
- 変更　QA-011　`tests/architecture/test_http_evidence.py::test_contract_evidence`
- 変更　QA-029　`tests/test_http_contracts.py::test_concurrent_update_contract`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　QA-047　`tests/test_http_contracts.py::test_openapi_boundaries`
- 変更　QA-048　`tests/test_http_contracts.py::test_openapi_error_shapes`
- 変更　QA-070　`tests/architecture/test_http_evidence.py::test_conflict_receipts_require_each_operation`
- 変更　QA-072　`tests/test_http_contracts.py::test_openapi_conditional_inputs`
- 変更　UI-054　`tests/test_api.py::test_reader_citation_scope_and_revision`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 83 件、影響候補 73 条件、未追跡 9 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、OPS-045、OPS-051、OPS-053、PUB-031、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、PUB-048、PUB-049、QA-004、QA-008、QA-009、QA-010、QA-011、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-039、QA-041、QA-047、QA-048、QA-051、QA-054、QA-057、QA-068、QA-069、QA-070、QA-072、QA-074、QA-075、UI-002、UI-003、UI-034、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## b2d4a44a36cd2d47f5ee2fdc9c2dc7a33db86f9f

第一親：abc2583f2b47a20ec3cf8a516fd95907e8fa6fad
Gitの件名：Merge pull request #279 from tsuji-tomonori/dot/116-profile-focus-and-access-table

- 変更　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 12 件、影響候補 59 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-051、OPS-052、OPS-057、PUB-038、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-037、QA-039、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067

## a6fc39d854aefb1c593e8223fad69f50328698db

第一親：b2d4a44a36cd2d47f5ee2fdc9c2dc7a33db86f9f
Gitの件名：Merge pull request #280 from tsuji-tomonori/test/110-publication-scope-journey

- 追加　PUB-050　`tests/test_publication_scope_journey.py::test_publication_scopes_and_versions_across_channels`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 14 件、影響候補 14 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、OPS-049、PUB-050、QA-006、QA-009、QA-013、QA-017、QA-018、QA-020、QA-030、QA-032、QA-042、QA-045、UI-058

## 9ea03d6e1a7577b0f37c6f517c8767646a3fa259

第一親：a6fc39d854aefb1c593e8223fad69f50328698db
Gitの件名：Merge pull request #281 from tsuji-tomonori/fix/115-rule-proposal-cancel

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 50 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-052、OPS-057、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## b07ee94f581b75a5c7bab6ddba1e67e8bce28cb1

第一親：9ea03d6e1a7577b0f37c6f517c8767646a3fa259
Gitの件名：Merge pull request #282 from tsuji-tomonori/fix/116-usage-tables-names

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 51 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-051、OPS-052、OPS-057、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 13779ad68291f473b9861019f365cd738d3cf684

第一親：b07ee94f581b75a5c7bab6ddba1e67e8bce28cb1
Gitの件名：Merge pull request #283 from tsuji-tomonori/test/145-published-reader-after-review

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 15 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-034、UI-066、UI-067

## 8fb822520854bd53b9369d5435d73e21e565988e

第一親：13779ad68291f473b9861019f365cd738d3cf684
Gitの件名：Merge pull request #284 from tsuji-tomonori/fix/116-purpose-navigation-current

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 53 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-051、OPS-052、OPS-057、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067

## 736381e731597481334fb6ef483fcf9b39072b22

第一親：8fb822520854bd53b9369d5435d73e21e565988e
Gitの件名：Merge pull request #285 from tsuji-tomonori/fix/116-account-panel-focus-clearance

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 41 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、OPS-051、PUB-039、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-037、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 33849fe4ed4eca83f5a2814049f51ae0d784f947

第一親：736381e731597481334fb6ef483fcf9b39072b22
Gitの件名：Merge pull request #286 from tsuji-tomonori/dot/ui116-readable-answer-pending

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 31 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-037、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## cec4ed39eacea85ebfda728af3b3a7742a7cc57a

第一親：33849fe4ed4eca83f5a2814049f51ae0d784f947
Gitの件名：Merge pull request #287 from tsuji-tomonori/dot/ui115-cancel-unedited-approval-policy

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 50 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-052、OPS-057、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## bb46ae4b5804af7a8aa32eaecb0c3ff78b8dbc61

第一親：cec4ed39eacea85ebfda728af3b3a7742a7cc57a
Gitの件名：Merge pull request #288 from tsuji-tomonori/dot/ui145-intake-duplicate-report

- 変更　UI-064　`tests/architecture/test_markdown_intake.py::test_intake_missing_attachment_recovery`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 57 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-052、OPS-057、PUB-038、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-039、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-064、UI-066、UI-067

## 4c41101277706297165d6616c8cb28d744e40f9f

第一親：bb46ae4b5804af7a8aa32eaecb0c3ff78b8dbc61
Gitの件名：Merge pull request #289 from tsuji-tomonori/dot/ui145-keep-ime-text-on-draft-reload

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 30 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 57b7a47f3c9eaa2ddac22d51aee2dc56fbbe51fb

第一親：4c41101277706297165d6616c8cb28d744e40f9f
Gitの件名：Merge pull request #290 from tsuji-tomonori/dot/ui145-wrap-approval-reviewers

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 31 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-037、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 3b48c943c22a21202eff5b24c9c9dd0399acc1be

第一親：57b7a47f3c9eaa2ddac22d51aee2dc56fbbe51fb
Gitの件名：Merge pull request #291 from tsuji-tomonori/dot/ui116-keyframe-stop-focus-verification

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 30 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## c5e90cec38e82fbdb7e10522f3db3b3f330e42e1

第一親：3b48c943c22a21202eff5b24c9c9dd0399acc1be
Gitの件名：Merge pull request #292 from tsuji-tomonori/dot/ui116-account-evidence-action-spacing

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 42 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、OPS-051、PUB-039、PUB-048、QA-004、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-037、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 89d5b4f143d7e5ebe73320c3560bbb9ad6ef3097

第一親：c5e90cec38e82fbdb7e10522f3db3b3f330e42e1
Gitの件名：Merge pull request #293 from tsuji-tomonori/dot/ui145-restore-last-heading

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 50 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-052、OPS-057、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 155176ab91b513ac0470fe3ed0728a4e0b8a5569

第一親：89d5b4f143d7e5ebe73320c3560bbb9ad6ef3097
Gitの件名：Merge pull request #294 from tsuji-tomonori/dot/ui116-show-requested-detail-period

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 51 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-051、OPS-052、OPS-057、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## b8919d9db27ce8003107a6fb2a0a5f1b9cdc9d48

第一親：155176ab91b513ac0470fe3ed0728a4e0b8a5569
Gitの件名：Merge pull request #295 from tsuji-tomonori/dot/ui116-two-account-role-evidence

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 41 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、OPS-051、PUB-039、PUB-048、QA-004、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## cd14f85da3cd4feb075b4a9776f0b9722d6c4ad0

第一親：b8919d9db27ce8003107a6fb2a0a5f1b9cdc9d48
Gitの件名：Merge pull request #296 from tsuji-tomonori/dot/ui115-group-leader-limit

- 変更　UI-001　`tests/architecture/test_portal.py::test_required_fields_match_models`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 11 件、影響候補 62 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-051、OPS-052、OPS-057、PUB-033、PUB-038、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-037、QA-039、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067

## d9ed2d17bd546dc5c0defded17e7a22b95b874fe

第一親：cd14f85da3cd4feb075b4a9776f0b9722d6c4ad0
Gitの件名：Merge pull request #297 from tsuji-tomonori/dot/ui113-sample-question-retry

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 30 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 8ddbfc25af70f88d89e95c18dec8b47fc7a7cd84

第一親：d9ed2d17bd546dc5c0defded17e7a22b95b874fe
Gitの件名：Merge pull request #298 from tsuji-tomonori/dot/ui116-audit-details-focus

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 4 件、影響候補 58 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-051、OPS-052、OPS-057、PUB-038、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-039、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067

## dbad6149b39510cb2e43662273c165a0f9d5249b

第一親：8ddbfc25af70f88d89e95c18dec8b47fc7a7cd84
Gitの件名：Merge pull request #299 from tsuji-tomonori/dot/ui116-long-group-labels

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 41 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、OPS-051、PUB-039、PUB-048、QA-004、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 6782c09544bda2986b8b1fb18f37cf0b9aa2ace0

第一親：dbad6149b39510cb2e43662273c165a0f9d5249b
Gitの件名：Merge pull request #300 from tsuji-tomonori/dot/ui116-action-kinds

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 30 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 2a765ea442c1657adcdf53f6bf465aa152da5039

第一親：6782c09544bda2986b8b1fb18f37cf0b9aa2ace0
Gitの件名：Merge pull request #301 from tsuji-tomonori/dot/ops119-notification-recursion-regression

- 変更　OPS-056　`tests/architecture/test_infrastructure.py::test_log_inventory_routes`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：OPS-056

## cdc0b516e0972292d8cd9655e2255b25edb1217a

第一親：2a765ea442c1657adcdf53f6bf465aa152da5039
Gitの件名：Merge pull request #303 from tsuji-tomonori/test/116-purpose-nav-contrast-301

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 40 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、OPS-051、PUB-039、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## a0cb692b1fa556d0cb5564db79263f18eb174eb4

第一親：cdc0b516e0972292d8cd9655e2255b25edb1217a
Gitの件名：Merge pull request #304 from tsuji-tomonori/test/119-operation-catalog-completeness

- 変更　OPS-056　`tests/architecture/test_infrastructure.py::test_log_inventory_routes`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 2 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：OPS-056、QA-009

## 5e0ca65d595e5500ed8a46d1d76eabd7d8a5464a

第一親：a0cb692b1fa556d0cb5564db79263f18eb174eb4
Gitの件名：Merge pull request #305 from tsuji-tomonori/test/115-unsaved-edit-return-to-filtered-board

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 30 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 20edabd4442d240d59ba34a2b90055839012cc50

第一親：5e0ca65d595e5500ed8a46d1d76eabd7d8a5464a
Gitの件名：Merge pull request #306 from tsuji-tomonori/test/119-worker-actual-log-conditions

- 変更　OPS-018　`tests/test_operations.py::test_publication_log_chain`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：OPS-018

## 536be5eb0a9836ebb84b8e2e8685b20cfe28af94

第一親：20edabd4442d240d59ba34a2b90055839012cc50
Gitの件名：Merge pull request #307 from tsuji-tomonori/test/108-inquiry-successor

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 31 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## e627ee0cf0bdd583aef37947d9a1d850193c9247

第一親：536be5eb0a9836ebb84b8e2e8685b20cfe28af94
Gitの件名：Merge pull request #308 from tsuji-tomonori/test/145-toc-escape-preserves-reader-state

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 30 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 0e2fc6684ca77913772a796c9bc6fc9c689fed47

第一親：e627ee0cf0bdd583aef37947d9a1d850193c9247
Gitの件名：Merge pull request #309 from tsuji-tomonori/fix/116-organization-delete-danger-style

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 53 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-052、OPS-057、PUB-038、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## b95245471546053e133177660fce50044df5668e

第一親：0e2fc6684ca77913772a796c9bc6fc9c689fed47
Gitの件名：Merge pull request #311 from tsuji-tomonori/fix/310-wait-for-exact-main-verify

- 変更　QA-023　`tests/architecture/test_quality_gates.py::test_policy_provenance`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 5 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：OPS-057、QA-010、QA-023、QA-051、QA-073

## 40d72c4fc123bc6b8cbc87cbf88f03c3fed69901

第一親：b95245471546053e133177660fce50044df5668e
Gitの件名：Merge pull request #312 from tsuji-tomonori/dot/111-suspended-delegation

- 変更　ACCESS-012　`tests/test_governance.py::test_conditional_approval`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-012

## 03180bd6337e357810d36d7cdb1d2e6657da0364

第一親：40d72c4fc123bc6b8cbc87cbf88f03c3fed69901
Gitの件名：Merge pull request #313 from tsuji-tomonori/dot/116-review-focus-spacing

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 30 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## cda0b2a39d68f79c8cf045d2326e2e2829a11d67

第一親：03180bd6337e357810d36d7cdb1d2e6657da0364
Gitの件名：Merge pull request #315 from tsuji-tomonori/dot/111-invitation-resend-identity

- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-025

## 4864aac66d1bb9ce9ef85a7d9a296f5ac02f870d

第一親：cda0b2a39d68f79c8cf045d2326e2e2829a11d67
Gitの件名：Merge pull request #316 from tsuji-tomonori/dot/145-reader-quote-before-final-approval

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 22 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-034

## 91b6118f3d077d56945d95cf550b11e1b7af980b

第一親：4864aac66d1bb9ce9ef85a7d9a296f5ac02f870d
Gitの件名：Merge pull request #317 from tsuji-tomonori/dot/116-suspension-confirmation-danger

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 53 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-052、OPS-057、PUB-038、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 24576b275375af658ca3a5cc1beff459010f748d

第一親：91b6118f3d077d56945d95cf550b11e1b7af980b
Gitの件名：Merge pull request #318 from tsuji-tomonori/dot/116-workrole-narrow-evidence-20261216

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 41 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、OPS-051、PUB-039、PUB-048、QA-004、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## ca2d7654150cebafb3d2b97ee773ead066a88f9c

第一親：24576b275375af658ca3a5cc1beff459010f748d
Gitの件名：Merge pull request #319 from tsuji-tomonori/dot/111-suspension-admin-evidence-20261216

- 変更　ACCESS-043　`tests/test_governance.py::test_profile_suspension`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 40 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、OPS-045、OPS-051、OPS-053、PUB-031、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、PUB-049、QA-004、QA-009、QA-011、QA-029、QA-041、QA-047、QA-048、QA-068、QA-070、QA-072、UI-054

## 2577f3826b9ec51c609d05f2f84223da3362c9dd

第一親：ca2d7654150cebafb3d2b97ee773ead066a88f9c
Gitの件名：Merge pull request #320 from tsuji-tomonori/dot/145-reader-reload-citation-20261216

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 22 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-034

## 11173fb27b86ff6c1f768ebe7ff6e92d747e462e

第一親：2577f3826b9ec51c609d05f2f84223da3362c9dd
Gitの件名：Merge pull request #321 from tsuji-tomonori/dot/109-notice-to-same-task-20261216

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 30 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 949ea533ccf5d957125ce09e57394091bde2c361

第一親：11173fb27b86ff6c1f768ebe7ff6e92d747e462e
Gitの件名：Merge pull request #322 from tsuji-tomonori/dot/109-project-bulletin-acceptance

- 変更　PUB-040　`tests/test_governance.py::test_personal_notices`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：PUB-040

## 0ababe9949796e8571067bf5966ca0f44426d5f0

第一親：949ea533ccf5d957125ce09e57394091bde2c361
Gitの件名：Merge pull request #323 from tsuji-tomonori/dot/111-profile-two-tab-conflict

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 30 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 525749412511ea805f065a7d1993a55206d41a77

第一親：0ababe9949796e8571067bf5966ca0f44426d5f0
Gitの件名：Merge pull request #324 from tsuji-tomonori/dot/109-inquiry-answer-feed

- 変更　OPS-045　`tests/test_governance.py::test_inquiry_thread`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 40 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、OPS-045、OPS-051、OPS-053、PUB-031、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、PUB-049、QA-004、QA-009、QA-011、QA-029、QA-041、QA-047、QA-048、QA-068、QA-070、QA-072、UI-054

## be4f1ce9009e7e5eb6e4c061f46428a8c4c0bf9f

第一親：525749412511ea805f065a7d1993a55206d41a77
Gitの件名：Merge pull request #325 from tsuji-tomonori/dot/88-event-log-unit-coverage

- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 1 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-025

## 05da8ae66c4a91c3278c606d562596e646faac36

第一親：be4f1ce9009e7e5eb6e4c061f46428a8c4c0bf9f
Gitの件名：Merge pull request #327 from tsuji-tomonori/dot/109-publication-notice-feed

- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 40 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、OPS-045、OPS-051、OPS-053、PUB-031、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、PUB-049、QA-004、QA-009、QA-011、QA-029、QA-041、QA-047、QA-048、QA-068、QA-070、QA-072、UI-054

## 4cadfdf0f9c16f11373c1f1d34eb621aac2ec85c

第一親：05da8ae66c4a91c3278c606d562596e646faac36
Gitの件名：Merge pull request #328 from tsuji-tomonori/dot/109-access-notice-feed

- 変更　ACCESS-042　`tests/test_governance.py::test_access_withdrawal`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 40 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、OPS-045、OPS-051、OPS-053、PUB-031、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、PUB-049、QA-004、QA-009、QA-011、QA-029、QA-041、QA-047、QA-048、QA-068、QA-070、QA-072、UI-054

## 5f44f41eab47e655020f0448bf9db81f1df2f123

第一親：4cadfdf0f9c16f11373c1f1d34eb621aac2ec85c
Gitの件名：Merge pull request #329 from tsuji-tomonori/dot/109-review-eligibility-feed

- 変更　ACCESS-042　`tests/test_governance.py::test_access_withdrawal`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　QA-070　`tests/architecture/test_http_evidence.py::test_conflict_receipts_require_each_operation`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 4 件、影響候補 40 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、OPS-045、OPS-051、OPS-053、PUB-031、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、PUB-049、QA-004、QA-009、QA-011、QA-029、QA-041、QA-047、QA-048、QA-068、QA-070、QA-072、UI-054

## f54bf1633d05966e0d0ab91729d79f8e95b7bcb5

第一親：5f44f41eab47e655020f0448bf9db81f1df2f123
Gitの件名：Merge pull request #330 from tsuji-tomonori/dot/116-usage-contrast

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 41 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、OPS-051、PUB-039、PUB-048、QA-004、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## ca16eeb4f69bea2ea335a56d9e33179c581225a0

第一親：f54bf1633d05966e0d0ab91729d79f8e95b7bcb5
Gitの件名：Merge pull request #331 from tsuji-tomonori/dot/111-stop-impact-recheck

- 変更　ACCESS-043　`tests/test_governance.py::test_profile_suspension`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 40 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-002、ACCESS-009、ACCESS-014、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-031、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-006、KNOW-035、KNOW-036、KNOW-038、OPS-030、OPS-045、OPS-051、OPS-053、PUB-031、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-046、PUB-047、PUB-049、QA-004、QA-009、QA-011、QA-029、QA-041、QA-047、QA-048、QA-068、QA-070、QA-072、UI-054

## 5f2c6a15f7ae907a03b94fffa68dfd0ef83cacb5

第一親：ca16eeb4f69bea2ea335a56d9e33179c581225a0
Gitの件名：Merge pull request #332 from tsuji-tomonori/dot/116-background-color-scope

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 30 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## b0a732b7b3125bacc490f1bd5c1f57a220681f71

第一親：5f2c6a15f7ae907a03b94fffa68dfd0ef83cacb5
Gitの件名：Merge pull request #333 from tsuji-tomonori/dot/115-inquiry-answer-once

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 31 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-036、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## 1d70c54eb4dc7a3d086af4ca7cb8640bd44c675a

第一親：b0a732b7b3125bacc490f1bd5c1f57a220681f71
Gitの件名：Merge pull request #334 from tsuji-tomonori/dot/115-inquiry-inline-error

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 59 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-051、OPS-052、OPS-057、PUB-038、PUB-039、PUB-046、PUB-048、QA-004、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-039、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067

## d2df5c1ef32bd87a2a6b025722784aaa979938d9

第一親：1d70c54eb4dc7a3d086af4ca7cb8640bd44c675a
Gitの件名：Merge pull request #335 from tsuji-tomonori/dot/116-admin-confirmation-keyboard-focus

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 54 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-052、OPS-057、PUB-038、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-037、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## cee6fc97ec603281f5b51c2c85aec1a01fdcd1b7

第一親：d2df5c1ef32bd87a2a6b025722784aaa979938d9
Gitの件名：Merge pull request #336 from tsuji-tomonori/dot/115-publication-return-inline-reason

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 57 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-052、OPS-057、PUB-038、PUB-039、PUB-046、PUB-048、QA-004、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-039、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067

## 2fc7705ce5190d21583e0141f9645bb13d953191

第一親：cee6fc97ec603281f5b51c2c85aec1a01fdcd1b7
Gitの件名：Merge pull request #337 from tsuji-tomonori/dot/115-access-rejection-reason

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 30 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063

## f1cb6b6f463d600b4f5d94a27e2d060a4d0cabb3

第一親：2fc7705ce5190d21583e0141f9645bb13d953191
Gitの件名：Merge pull request #338 from tsuji-tomonori/dot/115-bulletin-form

- 追加　UI-068　`tests/architecture/test_portal.py::test_bulletin_inputs_use_the_api_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 10 件、影響候補 72 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-051、OPS-052、OPS-057、PUB-033、PUB-038、PUB-039、PUB-046、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068

## 0bf54bfe7d158856652548b82704c640b55889c6

第一親：f1cb6b6f463d600b4f5d94a27e2d060a4d0cabb3
Gitの件名：Merge pull request #339 from tsuji-tomonori/dot/115-profile-form

- 追加　UI-069　`tests/architecture/test_portal.py::test_profile_inputs_use_the_api_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 68 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-052、OPS-057、PUB-033、PUB-038、PUB-039、PUB-046、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-068、UI-069

## bfe71d6cead962ef0cba410d98a5a927348e93f3

第一親：0bf54bfe7d158856652548b82704c640b55889c6
Gitの件名：Merge pull request #340 from tsuji-tomonori/dot/115-inquiry-answer-contract

- 追加　UI-070　`tests/architecture/test_portal.py::test_inquiry_answer_uses_conditional_api_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 7 件、影響候補 74 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-051、OPS-052、OPS-057、PUB-033、PUB-038、PUB-039、PUB-046、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070

## 76281259ab02c3b43af6b080e812dd87a2190800

第一親：bfe71d6cead962ef0cba410d98a5a927348e93f3
Gitの件名：Merge pull request #341 from tsuji-tomonori/dot/f115-optional-revision-reason

- 追加　UI-071　`tests/architecture/test_portal.py::test_revision_reason_uses_optional_api_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 73 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-052、OPS-057、PUB-033、PUB-038、PUB-039、PUB-046、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071

## 07f524b16e02c0419de04cf06dfd19006bc679ea

第一親：76281259ab02c3b43af6b080e812dd87a2190800
Gitの件名：Merge pull request #342 from tsuji-tomonori/dot/115-metadata-key-validation

- 追加　UI-072　`tests/architecture/test_portal.py::test_metadata_inputs_use_the_api_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 9 件、影響候補 99 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-052、OPS-057、PUB-033、PUB-039、PUB-046、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-068、UI-069、UI-070、UI-071、UI-072

## 944ca5f937c8fee83c916d27601009a0f6c1d364

第一親：07f524b16e02c0419de04cf06dfd19006bc679ea
Gitの件名：Merge pull request #343 from tsuji-tomonori/dot/115-document-project-retry

- 追加　UI-073　`tests/architecture/test_portal.py::test_document_creation_requires_member_project`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 41 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-032、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、OPS-049、PUB-039、PUB-048、QA-006、QA-009、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073

## 06c00ecacb3175150e0352ba0b21bdfdbcd8a45c

第一親：944ca5f937c8fee83c916d27601009a0f6c1d364
Gitの件名：Merge pull request #345 from tsuji-tomonori/dot/115-rule-dirty-cancel

- 追加　UI-074　`tests/architecture/test_portal.py::test_rule_proposal_can_discard_without_submitting`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 51 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-032、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、OPS-049、PUB-039、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-074

## b168f9a24de477b2a3c81256feca130a8f8baacf

第一親：06c00ecacb3175150e0352ba0b21bdfdbcd8a45c
Gitの件名：Merge pull request #346 from tsuji-tomonori/dot/115-rule-observation-limit

- 追加　UI-075　`tests/architecture/test_portal.py::test_rule_checks_follow_list_size_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 7 件、影響候補 75 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-051、OPS-052、OPS-057、PUB-038、PUB-039、PUB-046、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075

## 34f32afe100994784a717d6a9b788c3203a6850c

第一親：b168f9a24de477b2a3c81256feca130a8f8baacf
Gitの件名：Merge pull request #347 from tsuji-tomonori/dot/145-tablet-approval-citation-flow

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 22 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-034

## f64ad595cbf3e2944bb965bded349009eb1d09ce

第一親：34f32afe100994784a717d6a9b788c3203a6850c
Gitの件名：Merge pull request #348 from tsuji-tomonori/dot/145-tablet-ci-evidence

- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 8 件、影響候補 22 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-034

## 03af533db92c8cb87fafe3bcd55ae63f799dab55

第一親：f64ad595cbf3e2944bb965bded349009eb1d09ce
Gitの件名：Merge pull request #349 from tsuji-tomonori/dot/115-metadata-label-retention

- 追加　UI-076　`tests/architecture/test_portal.py::test_metadata_label_keeps_over_limit_value_for_correction`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 4 件、影響候補 62 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-052、OPS-057、PUB-039、PUB-046、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076

## 608923783c3ff7cf8d1f7a0428cf19837a4662d1

第一親：03af533db92c8cb87fafe3bcd55ae63f799dab55
Gitの件名：Merge pull request #351 from tsuji-tomonori/dot/115-approval-policy-length

- 追加　UI-077　`tests/architecture/test_portal.py::test_approval_policy_orders_use_the_route_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 79 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-052、OPS-057、PUB-033、PUB-038、PUB-039、PUB-046、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-075、UI-076、UI-077

## 163a8562928b4158a760f1a0bbf9b9243114545b

第一親：608923783c3ff7cf8d1f7a0428cf19837a4662d1
Gitの件名：Merge pull request #352 from tsuji-tomonori/dot/115-approval-policy-single-write

- 変更　UI-077　`tests/architecture/test_portal.py::test_approval_policy_orders_use_the_route_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 34 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077

## 1b486c27152a5340474e727fc2cf942d2055dbb9

第一親：163a8562928b4158a760f1a0bbf9b9243114545b
Gitの件名：Merge pull request #353 from tsuji-tomonori/dot/145-tablet-editor-ime

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 43 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077

## 571bf91082d7e9ae08c559fdd80398b0415d6a36

第一親：1b486c27152a5340474e727fc2cf942d2055dbb9
Gitの件名：Merge pull request #354 from tsuji-tomonori/dot/115-header-search-retry

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 34 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077

## 7cc8f29fc305996b8b9501713e132a27be3e85e5

第一親：571bf91082d7e9ae08c559fdd80398b0415d6a36
Gitの件名：Merge pull request #355 from tsuji-tomonori/dot/115-invite-assertion-controls

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 35 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-025、ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077

## ab5e02e92fad6fa8bb5ec3151f9ef0ba5ae03f42

第一親：7cc8f29fc305996b8b9501713e132a27be3e85e5
Gitの件名：Merge pull request #356 from tsuji-tomonori/dot/115-document-approval-stage-limit

- 変更　UI-073　`tests/architecture/test_portal.py::test_document_creation_requires_member_project`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 43 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-033、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-037、QA-051、QA-054、QA-069、UI-001、UI-002、UI-003、UI-034、UI-052、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-075、UI-076、UI-077

## b1d851f4a5e1fd1c480421c2158c4cdcf0b14501

第一親：ab5e02e92fad6fa8bb5ec3151f9ef0ba5ae03f42
Gitの件名：Merge pull request #357 from tsuji-tomonori/dot/145-tablet-inline-membership

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 34 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077

## 75a84c4af682f0005395281f11ad0f6e6634e165

第一親：b1d851f4a5e1fd1c480421c2158c4cdcf0b14501
Gitの件名：Merge pull request #359 from tsuji-tomonori/dot/115-document-settings-intake-validation

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 8 件、影響候補 68 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-051、OPS-052、OPS-057、PUB-038、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-039、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077

## 28382704cfd2fe6a7d763f99642e04657be013fd

第一親：75a84c4af682f0005395281f11ad0f6e6634e165
Gitの件名：Merge pull request #360 from tsuji-tomonori/dot/145-pending-approval-old-attachment

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 22 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、UI-034

## 9b99f72578fcd1049af004b267a159d3d03bc71f

第一親：28382704cfd2fe6a7d763f99642e04657be013fd
Gitの件名：Merge pull request #361 from tsuji-tomonori/dot/115-group-members-bound

- 変更　UI-001　`tests/architecture/test_portal.py::test_required_fields_match_models`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 59 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-052、OPS-057、PUB-038、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-069、UI-072、UI-073、UI-076、UI-077

## dece2085d08e5b400b8b4f202e4189881b121bff

第一親：9b99f72578fcd1049af004b267a159d3d03bc71f
Gitの件名：Merge pull request #363 from tsuji-tomonori/dot/145-selection-toolbar-keyboard

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 4 件、影響候補 61 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-052、OPS-057、PUB-038、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-039、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-071、UI-072、UI-073、UI-076、UI-077

## 7d882ac6ec906a38c5cec948af657c4f77582474

第一親：dece2085d08e5b400b8b4f202e4189881b121bff
Gitの件名：Merge pull request #364 from tsuji-tomonori/dot/115-group-dictionary-limits

- 変更　UI-001　`tests/architecture/test_portal.py::test_required_fields_match_models`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 10 件、影響候補 72 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-051、OPS-052、OPS-057、PUB-033、PUB-038、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-037、QA-039、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077

## 10e1bd39ab75c67a885cf2b6baa1b65af54b7323

第一親：7d882ac6ec906a38c5cec948af657c4f77582474
Gitの件名：Merge pull request #366 from tsuji-tomonori/dot/115-group-line-length

- 変更　UI-001　`tests/architecture/test_portal.py::test_required_fields_match_models`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 7 件、影響候補 72 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-051、OPS-052、OPS-057、PUB-033、PUB-038、PUB-039、PUB-046、PUB-048、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-037、QA-039、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077

## 212df98505a92c4131fc823e356ec8962cf464fa

第一親：10e1bd39ab75c67a885cf2b6baa1b65af54b7323
Gitの件名：Merge pull request #368 from tsuji-tomonori/dot/115-group-people-input-checks

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 34 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077

## 91753b3564c293533c0f721ec01d373bd7511104

第一親：212df98505a92c4131fc823e356ec8962cf464fa
Gitの件名：Merge pull request #369 from tsuji-tomonori/dot/145-publication-reason-preserve

- 追加　UI-078　`tests/architecture/test_portal.py::test_review_return_uses_vote_reason_length`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 80 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-052、OPS-057、PUB-033、PUB-038、PUB-039、PUB-046、PUB-048、QA-004、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-075、UI-076、UI-077、UI-078

## bf6bfa0fb2edf4dbf4d26ca6265d92c015ca1701

第一親：91753b3564c293533c0f721ec01d373bd7511104
Gitの件名：Merge pull request #372 from tsuji-tomonori/dot/115-access-return-reason-preserve

- 追加　UI-079　`tests/architecture/test_portal.py::test_access_return_reason_uses_optional_api_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 6 件、影響候補 83 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-051、OPS-052、OPS-057、PUB-033、PUB-038、PUB-039、PUB-046、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077、UI-078、UI-079

## 92a97902743101f76e36311aac1b5e5a5f7ff953

第一親：bf6bfa0fb2edf4dbf4d26ca6265d92c015ca1701
Gitの件名：Merge pull request #373 from tsuji-tomonori/dot/115-public-question-length

- 追加　UI-080　`tests/architecture/test_portal.py::test_public_question_preserves_over_limit_input`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 4 件、影響候補 64 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-052、OPS-057、PUB-039、PUB-046、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-002、UI-003、UI-034、UI-036、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077、UI-080

## 5f9d83b6d6a9ca65b741720cd4e48a2e286f91e5

第一親：92a97902743101f76e36311aac1b5e5a5f7ff953
Gitの件名：Merge pull request #374 from tsuji-tomonori/dot/145-reader-question-length

- 追加　UI-081　`tests/architecture/test_portal.py::test_document_question_preserves_over_limit_input`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 5 件、影響候補 78 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-052、OPS-057、PUB-033、PUB-039、PUB-046、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081

## 4dfaeb37482fcb6322dbad4e787389eb452bc37a

第一親：5f9d83b6d6a9ca65b741720cd4e48a2e286f91e5
Gitの件名：Merge pull request #375 from tsuji-tomonori/dot/115-group-edit-cancel

- 追加　UI-082　`tests/architecture/test_portal.py::test_group_cancel_preserves_saved_settings`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 3 件、影響候補 45 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-032、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、OPS-049、PUB-039、PUB-048、QA-006、QA-009、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077、UI-080、UI-082

## a05c618abab0b6d76cea457024ffff5b74f85634

第一親：4dfaeb37482fcb6322dbad4e787389eb452bc37a
Gitの件名：Merge pull request #378 from tsuji-tomonori/dot/115-personal-draft-body-limit

- 追加　UI-083　`tests/architecture/test_portal.py::test_personal_draft_body_bytes_before_request`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 8 件、影響候補 103 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-052、OPS-057、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081、UI-083

## 24c7be9abd3eadaf5758fadb8d899649563cd2d6

第一親：a05c618abab0b6d76cea457024ffff5b74f85634
Gitの件名：Merge pull request #379 from tsuji-tomonori/dot/fum145-returned-citation

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 36 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-028、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、PUB-039、PUB-048、QA-004、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-051、QA-054、QA-069、UI-002、UI-003、UI-034、UI-055、UI-056、UI-057、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077、UI-080

## 755f3d94e8b9b74d96c29d2c9210d0d02083d9aa

第一親：24c7be9abd3eadaf5758fadb8d899649563cd2d6
Gitの件名：Merge pull request #380 from tsuji-tomonori/resume-wave-20261225-search-and-trace

- 変更　QA-046　`tests/architecture/test_design_docs.py::test_browser_contract`
- 追加　UI-084　`tests/architecture/test_search_inputs.py::test_search_input_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 44 件、影響候補 81 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-028、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-030、OPS-049、OPS-051、OPS-052、OPS-057、PUB-033、PUB-039、PUB-046、PUB-048、QA-004、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-046、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081、UI-083、UI-084

## b0003e591fcc2df880fefeb43447041f6b8e0ba9

第一親：755f3d94e8b9b74d96c29d2c9210d0d02083d9aa
Gitの件名：Merge pull request #381 from tsuji-tomonori/resume-wave-20261225-approval-and-quality

- 変更　ACCESS-001　`tests/test_operations.py::test_browser_session_exchange`
- 変更　ACCESS-002　`tests/test_api.py::test_validation`
- 変更　ACCESS-003　`tests/test_publication.py::test_visibility`
- 変更　ACCESS-004　`tests/test_publication.py::test_policy_changes`
- 変更　ACCESS-005　`tests/test_controls.py::test_claims`
- 変更　ACCESS-006　`tests/test_controls.py::test_group_controls`
- 変更　ACCESS-007　`tests/test_governance.py::test_field_visibility`
- 変更　ACCESS-008　`tests/test_governance.py::test_access_route`
- 変更　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 変更　ACCESS-010　`tests/test_governance.py::test_reassigned_reviewer`
- 変更　ACCESS-011　`tests/test_governance.py::test_inherited_access_policy`
- 変更　ACCESS-012　`tests/test_governance.py::test_conditional_approval`
- 変更　ACCESS-013　`tests/test_governance.py::test_metadata_descendants`
- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-017　`tests/architecture/test_api.py::test_api_routes`
- 変更　ACCESS-018　`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`
- 変更　ACCESS-019　`tests/architecture/test_infrastructure.py::test_portal_origins`
- 変更　ACCESS-020　`tests/architecture/test_infrastructure.py::test_smoke_identities`
- 変更　ACCESS-021　`tests/architecture/test_infrastructure.py::test_smoke_authentication_wait`
- 変更　ACCESS-022　`tests/architecture/test_infrastructure.py::test_smoke_cleanup`
- 変更　ACCESS-023　`tests/test_operations.py::test_tab_session_binding`
- 変更　ACCESS-024　`tests/test_governance.py::test_directory_membership`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-026　`tests/test_governance.py::test_cognito_invitation_retry`
- 変更　ACCESS-027　`tests/test_governance.py::test_move_and_remove_group`
- 変更　ACCESS-028　`tests/test_governance.py::test_admin_role_change`
- 変更　ACCESS-029　`tests/test_governance.py::test_notification_organizations`
- 変更　ACCESS-030　`tests/test_model_authorization.py::test_authorization_decisions`
- 変更　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 変更　ACCESS-032　`tests/test_model_authorization.py::test_model_case_coverage`
- 変更　ACCESS-033　`tests/architecture/test_api.py::test_openapi_permission_inventory`
- 変更　ACCESS-035　`tests/architecture/test_portal.py::test_task_share_routes`
- 変更　ACCESS-040　`tests/test_model_authorization.py::test_attachment_revocation_window`
- 変更　ACCESS-041　`tests/test_model_authorization.py::test_revocation_during_read`
- 変更　ACCESS-042　`tests/test_governance.py::test_access_withdrawal`
- 変更　ACCESS-043　`tests/test_governance.py::test_profile_suspension`
- 追加　ACCESS-044　`tests/test_approval_preview.py::test_approval_preview`
- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-076　`tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset`
- 変更　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`
- 変更　UI-052　`tests/architecture/test_markdown_intake.py::test_markdown_intake`
- 変更　UI-075　`tests/architecture/test_portal.py::test_rule_checks_follow_list_size_contract`
- 追加　UI-085　`tests/architecture/test_review_inputs.py::test_review_fact_conditional_contract`
- 追加　UI-086　`tests/architecture/test_collection_inputs.py::test_collection_input_limits`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 53 件、影響候補 193 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、OPS-054、OPS-055、OPS-056、OPS-057、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、QA-004、QA-006、QA-008、QA-009、QA-010、QA-011、QA-012、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-041、QA-042、QA-045、QA-047、QA-048、QA-051、QA-054、QA-057、QA-068、QA-069、QA-070、QA-071、QA-072、QA-073、QA-074、QA-075、QA-076、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081、UI-082、UI-083、UI-084、UI-085、UI-086

## 3fbf5d137380caff5fc2d8882884c4e0e4166a30

第一親：b0003e591fcc2df880fefeb43447041f6b8e0ba9
Gitの件名：Merge pull request #382 from tsuji-tomonori/resume-wave-20261225-task-input-storage-policy

- 変更　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 変更　ACCESS-032　`tests/test_model_authorization.py::test_model_case_coverage`
- 変更　OPS-006　`tests/test_storage.py::test_migration`
- 変更　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-006　`tests/architecture/test_design_docs.py::test_generated_design`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 変更　UI-082　`tests/architecture/test_portal.py::test_group_cancel_preserves_saved_settings`
- 追加　UI-087　`tests/architecture/test_editor_limits.py::test_direct_editor_input_contract`
- 追加　UI-088　`tests/architecture/test_dashboard_inputs.py::test_dashboard_input_contract`
- 追加　UI-089　`tests/architecture/test_organization_inputs.py::test_organization_input_contract`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 119 件、影響候補 99 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-021、ACCESS-022、ACCESS-025、ACCESS-028、ACCESS-031、ACCESS-032、ACCESS-040、ACCESS-042、ACCESS-043、KNOW-005、KNOW-035、KNOW-036、OPS-006、OPS-030、OPS-049、OPS-051、OPS-052、OPS-057、PUB-033、PUB-035、PUB-038、PUB-039、PUB-046、PUB-048、QA-002、QA-003、QA-004、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-047、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081、UI-082、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089

## bb4825564d3bdf522ebca7932a6c9a81597ea31e

第一親：3fbf5d137380caff5fc2d8882884c4e0e4166a30
Gitの件名：Merge pull request #384 from tsuji-tomonori/resume-wave-20261225-approval-graph-quality

- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 追加　ACCESS-045　`tests/test_approval_graph.py::test_parallel_access_graph`
- 追加　PUB-051　`tests/test_approval_graph.py::test_parallel_publication_graph`
- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-065　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_archive_binds_workflows_to_distribution`
- 変更　QA-066　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_wheels_are_pinned`
- 変更　QA-075　`tests/architecture/test_quality_gates.py::test_provenance_coverage_archive_rechecks_receipt`
- 追加　QA-077　`tests/architecture/test_quality_gates.py::test_tools_cli_coverage_receipt`
- 追加　QA-078　`tests/architecture/test_distribution.py::test_frontend_build_coverage_guard`
- 追加　QA-091　`tests/test_http_contracts.py::test_openapi_parameters`
- 追加　QA-092　`tests/architecture/test_http_evidence.py::test_negative_http_receipts_are_independent`
- 追加　QA-093　`tests/test_http_contracts.py::test_openapi_body_business_constraints`
- 追加　QA-094　`tests/test_http_contracts.py::test_openapi_internal_failure`
- 追加　QA-095　`tests/test_http_contracts.py::test_openapi_private_errors`
- 追加　QA-096　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_parallel_receipts`
- 追加　QA-097　`tests/architecture/test_quality_gates.py::test_browser_download_diagnostics`
- 追加　QA-098　`tests/architecture/test_quality_gates.py::test_browser_fixed_asset_cache`
- 変更　UI-086　`tests/architecture/test_collection_inputs.py::test_collection_input_limits`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 224 件、影響候補 212 条件、未追跡 17 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、OPS-054、OPS-055、OPS-056、OPS-057、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、QA-002、QA-003、QA-004、QA-006、QA-008、QA-009、QA-010、QA-011、QA-012、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-041、QA-042、QA-045、QA-046、QA-047、QA-048、QA-051、QA-054、QA-057、QA-065、QA-066、QA-068、QA-069、QA-070、QA-071、QA-072、QA-073、QA-074、QA-075、QA-076、QA-077、QA-078、QA-091、QA-092、QA-093、QA-094、QA-095、QA-096、QA-097、QA-098、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081、UI-082、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089

## c6e0a98c4d979dc1c23120472ea58c1a9486a7d4

第一親：bb4825564d3bdf522ebca7932a6c9a81597ea31e
Gitの件名：並列承認・表計算のOFF互換と入力・監査・要件追跡を統合する (#385)

- 変更　ACCESS-018　`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`
- 変更　ACCESS-019　`tests/architecture/test_infrastructure.py::test_portal_origins`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-042　`tests/test_governance.py::test_access_withdrawal`
- 追加　ACCESS-046　`tests/test_governance.py::test_suspension_approval_impact`
- 追加　ACCESS-047　`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes`
- 追加　ACCESS-048　`tests/test_approval_graph.py::test_joint_graph_native_off_transition`
- 変更　OPS-001　`tests/architecture/test_infrastructure.py::test_individual_rollback`
- 変更　OPS-002　`tests/test_operations.py::test_api_trace`
- 変更　OPS-003　`tests/test_operations.py::test_error_notification`
- 変更　OPS-004　`tests/test_storage.py::test_store_concurrency`
- 変更　OPS-005　`tests/test_storage.py::test_aws_adapters`
- 変更　OPS-006　`tests/test_storage.py::test_migration`
- 変更　OPS-007　`tests/test_storage.py::test_worker_retries`
- 変更　OPS-008　`tests/test_storage.py::test_document_audit_scale`
- 変更　OPS-009　`tests/test_storage.py::test_document_listing_query_budget`
- 変更　OPS-010　`tests/architecture/test_infrastructure.py::test_releases_and_errors`
- 変更　OPS-011　`tests/architecture/test_infrastructure.py::test_durable_storage`
- 変更　OPS-012　`tests/architecture/test_distribution.py::test_lambda_sources`
- 変更　OPS-013　`tests/architecture/test_distribution.py::test_encoder_assets`
- 変更　OPS-014　`tests/test_storage.py::test_store_records`
- 変更　OPS-015　`tests/architecture/test_distribution.py::test_dsql_layer`
- 変更　OPS-016　`tests/test_storage.py::test_lifecycle_cleanup`
- 変更　OPS-017　`tests/test_storage.py::test_lifecycle_verdict`
- 変更　OPS-018　`tests/test_operations.py::test_publication_log_chain`
- 変更　OPS-019　`tests/architecture/test_design_docs.py::test_log_dictionary_and_writers`
- 変更　OPS-020　`tests/test_operations.py::test_failure_categories`
- 変更　OPS-030　`tests/test_governance.py::test_activity_inquiry_access`
- 変更　OPS-039　`tests/test_operations.py::test_alias_source_history`
- 変更　OPS-040　`tests/architecture/test_infrastructure.py::test_bucket_protection`
- 変更　OPS-041　`tests/test_operations.py::test_production_receipt`
- 変更　OPS-042　`tests/test_storage.py::test_wiki_scale_distribution_and_budget`
- 変更　OPS-044　`tests/architecture/test_infrastructure.py::test_crypto_inventory`
- 変更　OPS-045　`tests/test_governance.py::test_inquiry_thread`
- 変更　OPS-046　`tests/test_operations.py::test_incident_tracking`
- 変更　OPS-047　`tests/test_embeddings.py::test_inference_budget`
- 変更　OPS-048　`tests/test_operations.py::test_monthly_results`
- 変更　OPS-049　`tests/architecture/test_infrastructure.py::test_stack_capacity`
- 変更　OPS-050　`tests/architecture/test_infrastructure.py::test_isolated_recovery`
- 変更　OPS-051　`tests/test_governance.py::test_usage_and_audit_export`
- 変更　OPS-052　`tests/test_operations.py::test_lifecycle_http_receipt`
- 変更　OPS-053　`tests/test_governance.py::test_usage_after_membership_move`
- 変更　OPS-054　`tests/architecture/test_infrastructure.py::test_capacity_substitution_dependencies`
- 変更　OPS-055　`tests/test_operations.py::test_failure_batch_resume`
- 変更　OPS-056　`tests/architecture/test_infrastructure.py::test_log_inventory_routes`
- 変更　OPS-057　`tests/architecture/test_verification.py::test_deployed_output_requires_stack_result`
- 追加　OPS-058　`tests/test_storage.py::test_audit_trace_lookup`
- 追加　OPS-059　`tests/test_governance.py::test_audit_scope_snapshot`
- 追加　OPS-060　`tests/test_operations.py::test_approval_graph_rollout_floor`
- 追加　OPS-187　`tests/test_native_spreadsheet_floor.py::test_joint_native_floor_stages`
- 追加　OPS-188　`tests/test_native_spreadsheet_floor.py::test_joint_native_floor_rejects_unsafe`
- 追加　OPS-189　`tests/test_native_spreadsheet_floor.py::test_joint_native_floor_evidence_identity`
- 変更　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 変更　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　PUB-041　`tests/test_storage.py::test_document_windows`
- 変更　PUB-051　`tests/test_approval_graph.py::test_parallel_publication_graph`
- 追加　PUB-187　`tests/test_native_spreadsheets.py::test_native_spreadsheet_revision_roundtrip`
- 追加　PUB-188　`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references`
- 追加　PUB-189　`tests/test_native_spreadsheets.py::test_native_spreadsheet_atomic_retry`
- 追加　PUB-190　`tests/test_native_spreadsheets.py::test_native_spreadsheet_draft_and_recovery`
- 追加　PUB-194　`tests/test_native_spreadsheets.py::test_native_spreadsheet_production_flag_denied`
- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-006　`tests/architecture/test_design_docs.py::test_generated_design`
- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　QA-046　`tests/architecture/test_design_docs.py::test_browser_contract`
- 変更　QA-050　`tests/architecture/test_infrastructure.py::test_infra_in_process`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-075　`tests/architecture/test_quality_gates.py::test_provenance_coverage_archive_rechecks_receipt`
- 追加　QA-099　`tests/architecture/test_reachability.py::test_packaged_aliases_and_registrations`
- 追加　QA-100　`tests/architecture/test_reachability.py::test_asset_entry_references`
- 追加　QA-101　`tests/architecture/test_reachability.py::test_reachability_same_source_report`
- 追加　QA-102　`tests/architecture/test_history_impact.py::test_implementation_requirement_reverse_history`
- 追加　QA-103　`tests/architecture/test_history_impact.py::test_pr_impact_declaration`
- 追加　QA-113　`tests/architecture/test_dependencies.py::test_cdk_script_import_resolution`
- 変更　UI-063　`tests/architecture/test_portal.py::test_invitation_input_contract`
- 変更　UI-074　`tests/architecture/test_portal.py::test_rule_proposal_can_discard_without_submitting`
- 変更　UI-078　`tests/architecture/test_portal.py::test_review_return_uses_vote_reason_length`
- 変更　UI-084　`tests/architecture/test_search_inputs.py::test_search_input_contract`
- 変更　UI-086　`tests/architecture/test_collection_inputs.py::test_collection_input_limits`
- 変更　UI-089　`tests/architecture/test_organization_inputs.py::test_organization_input_contract`
- 追加　UI-090　`tests/architecture/test_input_inventory.py::test_input_inventory_matches_declarations`
- 追加　UI-091　`tests/architecture/test_review_inputs.py::test_review_error_input_retention`
- 追加　UI-092　`tests/architecture/test_form_retry.py::test_form_retry_preserves_input`
- 追加　UI-093　`tests/architecture/test_review_inputs.py::test_review_authority_loss_removes_proof`
- 追加　UI-187　`tests/test_native_table_editor.py::test_native_table_conversion`
- 追加　UI-188　`tests/test_native_table_editor.py::test_native_table_placement_operations`
- 追加　UI-189　`tests/test_native_table_editor.py::test_native_table_conversion_guards`
- 追加　UI-190　`tests/test_native_table_editor.py::test_native_table_export_preserves_original`
- 追加　UI-191　`tests/test_native_grid.py::test_native_grid_selection_and_values`
- 追加　UI-192　`tests/test_native_grid.py::test_native_grid_axis_and_dimensions`
- 追加　UI-193　`tests/test_native_grid.py::test_native_grid_protects_references_and_format`

変更理由：Gitコミット本文の明記
- `617863099590e6c6a8fec452dfab64f23088ad05` 受入変更理由：直接Wiki検査に加え、画面の根拠となる実HTTP21操作・検査式と停止後の旧セッション拒否を保存する。
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件への影響：機能追加
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 受入変更理由：既存条件を削らず、対象となる機能と実利用・権限境界を独立した受入条件と実測に結び付ける。
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：PUB-051 tests/test_approval_graph.py::test_parallel_publication_graph
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：PUB-041 tests/test_storage.py::test_document_windows
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：PUB-035 tests/test_storage.py::test_committed_outbox
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：PUB-037 tests/test_storage.py::test_publication_interruptions
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：PUB-038 tests/test_governance.py::test_publication_withdrawal
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：PUB-187 tests/test_native_spreadsheets.py::test_native_spreadsheet_revision_roundtrip
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：PUB-188 tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：PUB-189 tests/test_native_spreadsheets.py::test_native_spreadsheet_atomic_retry
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：PUB-190 tests/test_native_spreadsheets.py::test_native_spreadsheet_draft_and_recovery
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：PUB-194 tests/test_native_spreadsheets.py::test_native_spreadsheet_production_flag_denied
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：ACCESS-048 tests/test_approval_graph.py::test_joint_graph_native_off_transition
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：ACCESS-046 tests/test_governance.py::test_suspension_approval_impact
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：ACCESS-047 tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：ACCESS-025 tests/test_governance.py::test_directory_invitation
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：ACCESS-042 tests/test_governance.py::test_access_withdrawal
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-187 tests/test_native_table_editor.py::test_native_table_conversion
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-188 tests/test_native_table_editor.py::test_native_table_placement_operations
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-189 tests/test_native_table_editor.py::test_native_table_conversion_guards
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-190 tests/test_native_table_editor.py::test_native_table_export_preserves_original
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-191 tests/test_native_grid.py::test_native_grid_selection_and_values
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-192 tests/test_native_grid.py::test_native_grid_axis_and_dimensions
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-193 tests/test_native_grid.py::test_native_grid_protects_references_and_format
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-063 tests/architecture/test_portal.py::test_invitation_input_contract
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-074 tests/architecture/test_portal.py::test_rule_proposal_can_discard_without_submitting
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-078 tests/architecture/test_portal.py::test_review_return_uses_vote_reason_length
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-084 tests/architecture/test_search_inputs.py::test_search_input_contract
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-086 tests/architecture/test_collection_inputs.py::test_collection_input_limits
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-089 tests/architecture/test_organization_inputs.py::test_organization_input_contract
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-090 tests/architecture/test_input_inventory.py::test_input_inventory_matches_declarations
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-091 tests/architecture/test_review_inputs.py::test_review_error_input_retention
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-092 tests/architecture/test_form_retry.py::test_form_retry_preserves_input
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：UI-093 tests/architecture/test_review_inputs.py::test_review_authority_loss_removes_proof
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：OPS-060 tests/test_operations.py::test_approval_graph_rollout_floor
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：OPS-058 tests/test_storage.py::test_audit_trace_lookup
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：OPS-059 tests/test_governance.py::test_audit_scope_snapshot
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：OPS-187 tests/test_native_spreadsheet_floor.py::test_joint_native_floor_stages
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：OPS-188 tests/test_native_spreadsheet_floor.py::test_joint_native_floor_rejects_unsafe
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：OPS-189 tests/test_native_spreadsheet_floor.py::test_joint_native_floor_evidence_identity
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：OPS-039 tests/test_operations.py::test_alias_source_history
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：QA-113 tests/architecture/test_dependencies.py::test_cdk_script_import_resolution
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：QA-099 tests/architecture/test_reachability.py::test_packaged_aliases_and_registrations
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：QA-100 tests/architecture/test_reachability.py::test_asset_entry_references
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：QA-101 tests/architecture/test_reachability.py::test_reachability_same_source_report
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：QA-046 tests/architecture/test_design_docs.py::test_browser_contract
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：QA-102 tests/architecture/test_history_impact.py::test_implementation_requirement_reverse_history
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：QA-103 tests/architecture/test_history_impact.py::test_pr_impact_declaration
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：QA-003 tests/architecture/test_dependencies.py::test_dependency_rule_examples
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：QA-006 tests/architecture/test_design_docs.py::test_generated_design
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：QA-010 tests/architecture/test_verification.py::test_evidence_fan_in
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：QA-075 tests/architecture/test_quality_gates.py::test_provenance_coverage_archive_rechecks_receipt
- `bf7b8f50aefdfe00ab1f2055b46564b2fe6399b9` 要件対応：QA-050 tests/architecture/test_infrastructure.py::test_infra_in_process
- `f8c27e5957dff99423c7ccb86a76ad78ed044200` 受入変更理由：旧版読取の監査1行と索引対応版の監査・索引2行を、版の実装に応じて厳密照合する。拒否時無更新、他行・原本不変、誤索引7負例の拒否を維持する。
- `3b023af8b22aa69228f9e1e0fe2c8a4ad92f0520` 受入変更理由：有効254文字のメールを入力契約として同じ回帰で検査し、写真は空メールの実画面の氏名201文字拒否で撮影する。撮影プライバシー条件と全境界・再送の観測を維持する。
- `56f3fffff6cf35a6848fca66206f8e7fc4e75914` 受入変更理由：合成認証の初期設定は共有状態の初回に限定し、実403後と再読込み後に両タブの認証消去・旧操作なしを照合して全4枚の実画像を取得する。撮影の保護や業務境界を維持する。

実装・資材影響：静的影響候補あり
- 静的変更 510 件、影響候補 242 条件、未追跡 23 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、ACCESS-046、ACCESS-047、ACCESS-048、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、OPS-054、OPS-055、OPS-056、OPS-057、OPS-058、OPS-059、OPS-060、OPS-187、OPS-188、OPS-189、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、QA-002、QA-003、QA-004、QA-006、QA-008、QA-009、QA-010、QA-011、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-041、QA-042、QA-045、QA-046、QA-047、QA-048、QA-049、QA-050、QA-051、QA-054、QA-057、QA-068、QA-069、QA-070、QA-071、QA-072、QA-073、QA-074、QA-075、QA-077、QA-078、QA-091、QA-092、QA-093、QA-094、QA-095、QA-096、QA-097、QA-098、QA-099、QA-100、QA-101、QA-102、QA-103、QA-113、UI-001、UI-002、UI-003、UI-034、UI-036、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081、UI-082、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-091、UI-092、UI-093、UI-187、UI-188、UI-189、UI-190、UI-191、UI-192、UI-193

DB移行：移行定義の差分なし

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## a5cd0ff7090779b46dc570945c5f9a809f00bfb6

第一親：c6e0a98c4d979dc1c23120472ea58c1a9486a7d4
Gitの件名：Merge PR #386: UI and guide evidence recovery

- 追加　KNOW-041　`tests/test_embeddings.py::test_versioned_search_indexes`
- 追加　KNOW-042　`tests/architecture/test_distribution.py::test_encoder_journey_evidence_guard`
- 変更　PUB-001　`tests/test_publication.py::test_publication`
- 変更　PUB-002　`tests/test_publication.py::test_revision_conflict`
- 変更　PUB-003　`tests/test_governance.py::test_publication_roles_and_history`
- 変更　PUB-004　`tests/test_controls.py::test_revision_limits`
- 変更　PUB-005　`tests/test_controls.py::test_queue_publication`
- 変更　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 変更　PUB-007　`tests/test_governance.py::test_revoked_publication_approver`
- 変更　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 変更　PUB-032　`tests/test_publication.py::test_legacy_vote_replay`
- 変更　PUB-033　`tests/architecture/test_portal.py::test_editor_preview_contract`
- 変更　PUB-034　`tests/test_publication.py::test_editor_old_revision`
- 変更　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 変更　PUB-036　`tests/test_publication.py::test_rejected_vote_state`
- 変更　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 変更　PUB-040　`tests/test_governance.py::test_personal_notices`
- 変更　PUB-041　`tests/test_storage.py::test_document_windows`
- 変更　PUB-042　`tests/test_governance.py::test_publication_control`
- 変更　PUB-045　`tests/test_publication.py::test_review_comparison`
- 変更　PUB-046　`tests/test_governance.py::test_personal_draft_attachments`
- 変更　PUB-047　`tests/test_api.py::test_revision_cover_roundtrip`
- 変更　PUB-048　`tests/architecture/test_portal.py::test_publication_control_explains_each_effect`
- 変更　PUB-049　`tests/test_governance.py::test_reader_current_publication`
- 変更　PUB-050　`tests/test_publication_scope_journey.py::test_publication_scopes_and_versions_across_channels`
- 変更　PUB-051　`tests/test_approval_graph.py::test_parallel_publication_graph`
- 追加　PUB-052　`tests/test_storage.py::test_catalog_pages`
- 変更　PUB-187　`tests/test_native_spreadsheets.py::test_native_spreadsheet_revision_roundtrip`
- 変更　PUB-188　`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references`
- 変更　PUB-189　`tests/test_native_spreadsheets.py::test_native_spreadsheet_atomic_retry`
- 変更　PUB-190　`tests/test_native_spreadsheets.py::test_native_spreadsheet_draft_and_recovery`
- 変更　PUB-194　`tests/test_native_spreadsheets.py::test_native_spreadsheet_production_flag_denied`
- 変更　QA-004　`tests/architecture/test_item_evidence.py::test_item_evidence`
- 変更　QA-006　`tests/architecture/test_design_docs.py::test_generated_design`
- 変更　QA-009　`tests/architecture/test_verification.py::test_generated_contracts`
- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 変更　QA-023　`tests/architecture/test_quality_gates.py::test_policy_provenance`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-039　`tests/architecture/test_quality_gates.py::test_audit_outcomes`
- 変更　QA-042　`tests/architecture/test_quality_gates.py::test_requirement_catalog`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-052　`tests/architecture/test_distribution.py::test_reader_panel_distribution_provenance`
- 変更　QA-053　`tests/architecture/test_distribution.py::test_published_image_privacy`
- 変更　QA-054　`tests/architecture/test_quality_gates.py::test_browser_run_inventory`
- 変更　QA-057　`tests/architecture/test_distribution.py::test_lambda_build_coverage_keeps_runtime_and_unit_separate`
- 変更　QA-065　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_archive_binds_workflows_to_distribution`
- 変更　QA-069　`tests/architecture/test_distribution.py::test_demo_distribution_requires_viewport_and_image`
- 変更　QA-078　`tests/architecture/test_distribution.py::test_frontend_build_coverage_guard`
- 変更　QA-091　`tests/test_http_contracts.py::test_openapi_parameters`
- 変更　QA-096　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_parallel_receipts`
- 変更　QA-097　`tests/architecture/test_quality_gates.py::test_browser_download_diagnostics`
- 変更　QA-098　`tests/architecture/test_quality_gates.py::test_browser_fixed_asset_cache`
- 追加　QA-104　`tests/architecture/test_frontend_coverage_report.py::test_extended_browser_fixtures_are_isolated`
- 追加　QA-110　`tests/architecture/test_screen_routes99.py::test_screen_route_inventory`
- 追加　QA-111　`tests/architecture/test_screen_routes99.py::test_reader_action_receipt`
- 追加　QA-112　`tests/architecture/test_screen_routes99.py::test_admin_action_receipt`
- 追加　QA-116　`tests/architecture/test_expanded_unit88.py::test_expanded_pure_unit_boundaries`
- 追加　QA-117　`tests/architecture/test_expanded_unit88.py::test_expanded_backend_unit_boundaries`
- 追加　QA-123　`tests/architecture/test_expanded_unit88.py::test_expanded_validator_unit_boundaries`
- 追加　QA-126　`tests/architecture/test_expanded_unit88.py::test_expanded_provenance_unit_boundaries`
- 追加　QA-128　`tests/architecture/test_expanded_unit88.py::test_expanded_orchestration_unit_boundaries`
- 追加　QA-133　`tests/architecture/test_portal.py::test_editor_structure_contract`
- 変更　UI-002　`tests/architecture/test_portal.py::test_guide_steps_have_browser_evidence`
- 変更　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`
- 変更　UI-037　`tests/architecture/test_portal.py::test_space_navigation_preserves_visible_scope`
- 変更　UI-053　`tests/architecture/test_portal.py::test_rich_editor_roundtrip_contract`
- 変更　UI-058　`tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions`
- 変更　UI-060　`tests/architecture/test_portal.py::test_organization_move_guide_matches_preview`
- 変更　UI-066　`tests/architecture/test_portal.py::test_reader_deadline_feedback`
- 変更　UI-067　`tests/architecture/test_portal.py::test_drawer_deadline_feedback`
- 変更　UI-189　`tests/test_native_table_editor.py::test_native_table_conversion_guards`
- 変更　UI-191　`tests/test_native_grid.py::test_native_grid_selection_and_values`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 278 件、影響候補 232 条件、未追跡 23 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、ACCESS-046、ACCESS-047、ACCESS-048、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、KNOW-041、KNOW-042、OPS-007、OPS-009、OPS-018、OPS-030、OPS-042、OPS-045、OPS-047、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、OPS-057、OPS-059、OPS-060、OPS-187、OPS-188、OPS-189、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-052、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、QA-004、QA-006、QA-008、QA-009、QA-010、QA-011、QA-013、QA-014、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-041、QA-042、QA-045、QA-046、QA-047、QA-048、QA-051、QA-052、QA-053、QA-054、QA-055、QA-056、QA-057、QA-059、QA-060、QA-061、QA-063、QA-064、QA-065、QA-067、QA-068、QA-069、QA-070、QA-071、QA-072、QA-073、QA-074、QA-075、QA-077、QA-078、QA-091、QA-092、QA-093、QA-094、QA-095、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-104、QA-110、QA-111、QA-112、QA-116、QA-117、QA-123、QA-126、QA-128、QA-133、UI-002、UI-003、UI-034、UI-035、UI-036、UI-037、UI-052、UI-053、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077、UI-078、UI-080、UI-081、UI-082、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-091、UI-092、UI-093、UI-187、UI-189、UI-190、UI-191

DB移行：移行定義の差分なし

## 310b97d151529d337a81baa6a0b96ad1c3ace685

第一親：a5cd0ff7090779b46dc570945c5f9a809f00bfb6
Gitの件名：Merge pull request #392 from tsuji-tomonori/resume-ci-recovery-20261225-a5cd0ff

- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-039　`tests/architecture/test_quality_gates.py::test_audit_outcomes`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-054　`tests/architecture/test_quality_gates.py::test_browser_run_inventory`
- 変更　QA-078　`tests/architecture/test_distribution.py::test_frontend_build_coverage_guard`
- 変更　QA-097　`tests/architecture/test_quality_gates.py::test_browser_download_diagnostics`
- 変更　QA-098　`tests/architecture/test_quality_gates.py::test_browser_fixed_asset_cache`
- 変更　QA-128　`tests/architecture/test_expanded_unit88.py::test_expanded_orchestration_unit_boundaries`
- 追加　QA-288　`tests/architecture/test_browser_python_trace.py::test_guide_capture_rejoins_same_source`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 59 件、影響候補 92 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-023、ACCESS-024、ACCESS-028、ACCESS-032、ACCESS-035、ACCESS-042、ACCESS-043、KNOW-005、KNOW-042、OPS-030、OPS-045、OPS-049、OPS-052、OPS-053、OPS-060、PUB-001、PUB-036、PUB-039、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-014、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-100、QA-102、QA-103、QA-126、QA-128、QA-288、UI-002、UI-003、UI-034、UI-036、UI-037、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-072、UI-073、UI-076、UI-077、UI-080、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-092、UI-093

## 615da5b52d71df3ac6fbace90f9090eeb7217416

第一親：310b97d151529d337a81baa6a0b96ad1c3ace685
Gitの件名：Merge pull request #394 from tsuji-tomonori/resume-ci-ocr-large-20261225

- 変更　QA-053　`tests/architecture/test_distribution.py::test_published_image_privacy`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 4 件、影響候補 3 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：QA-051、QA-053、QA-288

## 4331d83bf9e1fefe095f2cab558cf48c53b244fe

第一親：615da5b52d71df3ac6fbace90f9090eeb7217416
Gitの件名：Merge pull request #387 from tsuji-tomonori/resume-wave-20261225-formal-http-operations

- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 追加　ACCESS-049　`tests/test_model_authorization.py::test_extended_lifecycle96`
- 追加　ACCESS-050　`tests/test_model_authorization.py::test_lifecycle96_inventory`
- 追加　ACCESS-051　`tests/test_model_authorization.py::test_remaining_lifecycle96`
- 追加　ACCESS-052　`tests/test_model_authorization.py::test_remaining_lifecycle96_inventory`
- 追加　ACCESS-053　`tests/test_governance.py::test_verified_profile_contact`
- 追加　ACCESS-054　`tests/test_governance.py::test_stopped_contact_session`
- 変更　KNOW-036　`tests/test_governance.py::test_answer_handoff_requires_owner`
- 変更　KNOW-042　`tests/architecture/test_distribution.py::test_encoder_journey_evidence_guard`
- 変更　OPS-003　`tests/test_operations.py::test_error_notification`
- 変更　OPS-018　`tests/test_operations.py::test_publication_log_chain`
- 変更　OPS-050　`tests/architecture/test_infrastructure.py::test_isolated_recovery`
- 変更　OPS-055　`tests/test_operations.py::test_failure_batch_resume`
- 変更　OPS-058　`tests/test_storage.py::test_audit_trace_lookup`
- 変更　OPS-059　`tests/test_governance.py::test_audit_scope_snapshot`
- 追加　OPS-061　`tests/test_operations.py::test_incident_batch_summary`
- 追加　OPS-062　`tests/architecture/test_infrastructure.py::test_log_writer_runbook`
- 追加　OPS-063　`tests/test_governance.py::test_activity_trace_summary`
- 追加　OPS-064　`tests/architecture/test_infrastructure.py::test_synthetic_lifecycle_plan`
- 追加　OPS-070　`tests/architecture/test_infrastructure.py::test_resource_ownership_inventory`
- 追加　OPS-071　`tests/architecture/test_infrastructure.py::test_capacity_asset_manifest`
- 追加　OPS-072　`tests/architecture/test_infrastructure.py::test_capacity_quota_boundaries`
- 変更　PUB-052　`tests/test_storage.py::test_catalog_pages`
- 変更　QA-006　`tests/architecture/test_design_docs.py::test_generated_design`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-032　`tests/architecture/test_quality_gates.py::test_quint_shard_plan`
- 変更　QA-033　`tests/architecture/test_quality_gates.py::test_mutation_judgement`
- 変更　QA-039　`tests/architecture/test_quality_gates.py::test_audit_outcomes`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-065　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_archive_binds_workflows_to_distribution`
- 変更　QA-091　`tests/test_http_contracts.py::test_openapi_parameters`
- 変更　QA-092　`tests/architecture/test_http_evidence.py::test_negative_http_receipts_are_independent`
- 変更　QA-098　`tests/architecture/test_quality_gates.py::test_browser_fixed_asset_cache`
- 変更　QA-110　`tests/architecture/test_screen_routes99.py::test_screen_route_inventory`
- 追加　QA-114　`tests/test_storage.py::test_storage_route_journey`
- 追加　QA-115　`tests/test_storage.py::test_storage_route_guard`
- 変更　QA-116　`tests/architecture/test_expanded_unit88.py::test_expanded_pure_unit_boundaries`
- 追加　QA-118　`tests/test_http_contracts.py::test_openapi_all_stopped`
- 追加　QA-119　`tests/test_http_contracts.py::test_openapi_all_failure`
- 追加　QA-120　`tests/test_http_contracts.py::test_openapi_all_body_fields`
- 追加　QA-121　`tests/test_http_contracts.py::test_openapi_positive_and_contact`
- 追加　QA-122　`tests/test_http_contracts.py::test_openapi_missing_target_and_preview`
- 追加　QA-124　`tests/architecture/test_screen_routes99.py::test_access_action_receipt`
- 追加　QA-125　`tests/architecture/test_screen_routes99.py::test_reader_journey_receipt`
- 変更　QA-128　`tests/architecture/test_expanded_unit88.py::test_expanded_orchestration_unit_boundaries`
- 追加　QA-129　`tests/architecture/test_screen_routes99.py::test_writer_journey_receipt`
- 追加　QA-130　`tests/architecture/test_expanded_unit88.py::test_expanded_http_contract_unit_boundaries`
- 追加　QA-131　`tests/architecture/test_screen_routes99.py::test_settings_action_receipt`
- 追加　QA-134　`tests/architecture/test_portal.py::test_document_create_recovery_contract`
- 追加　QA-136　`tests/test_storage.py::test_storage_record_model_replay`
- 追加　QA-138　`tests/test_storage.py::test_paged_candidates_remaining`
- 追加　QA-139　`tests/test_storage.py::test_storage_governance_model_replay`
- 追加　QA-140　`tests/test_http_contracts.py::test_openapi_browser_proof_boundaries`
- 追加　QA-141　`tests/test_storage.py::test_workspace_metrics_pages`
- 追加　QA-142　`tests/architecture/test_http_evidence.py::test_catalog_view_compatibility_contract`
- 追加　QA-143　`tests/test_operations.py::test_incident_source_and_order`
- 追加　QA-145　`tests/architecture/test_distribution.py::test_encoder_journey_archive_guard`
- 追加　QA-146　`tests/architecture/test_infrastructure.py::test_synthetic_redelivery_contract`
- 追加　QA-147　`tests/architecture/test_portal.py::test_recent_product_guide_guard`
- 追加　QA-149　`tests/test_recovery.py::test_recovery_copy_retry`
- 追加　QA-151　`tests/test_capacity.py::test_capacity_layer_and_tag_guard`
- 追加　QA-154　`tests/test_storage.py::test_audit_multidocument_boundary`
- 追加　QA-157　`tests/architecture/test_portal.py::test_structured_quote_projection`
- 追加　QA-159　`tests/architecture/test_history_impact.py::test_typed_and_browser_history_candidates`
- 追加　QA-160　`tests/architecture/test_portal.py::test_reader_external_link_contract`
- 追加　QA-161　`tests/test_governance.py::test_invitation_profile_rejoin_boundary`
- 追加　QA-163　`tests/test_operations.py::test_incident_stream_metadata_boundary`
- 追加　QA-165　`tests/test_storage.py::test_workspace_metrics_sql_boundaries`
- 追加　QA-166　`tests/architecture/test_portal.py::test_writer_external_link_guide_contract`
- 追加　QA-167　`tests/test_storage.py::test_storage_write_call_shapes`
- 追加　QA-169　`tests/test_approval_graph.py::test_parallel_same_generation_requests`
- 追加　QA-170　`tests/architecture/test_portal.py::test_guide_report_image_and_role_entry_contract`
- 追加　QA-178　`tests/architecture/test_quality_gates.py::test_guide_range_probe`
- 追加　QA-182　`tests/test_http_contracts.py::test_http_envelope_contract`
- 追加　QA-185　`tests/test_http_contracts.py::test_sensitive_role_boundaries`
- 変更　UI-001　`tests/architecture/test_portal.py::test_required_fields_match_models`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`
- 変更　UI-058　`tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions`
- 変更　UI-072　`tests/architecture/test_portal.py::test_metadata_inputs_use_the_api_contract`
- 変更　UI-073　`tests/architecture/test_portal.py::test_document_creation_requires_member_project`
- 変更　UI-086　`tests/architecture/test_collection_inputs.py::test_collection_input_limits`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 588 件、影響候補 308 条件、未追跡 24 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、ACCESS-046、ACCESS-047、ACCESS-048、ACCESS-049、ACCESS-050、ACCESS-051、ACCESS-052、ACCESS-053、ACCESS-054、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、KNOW-041、KNOW-042、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、OPS-054、OPS-055、OPS-056、OPS-057、OPS-058、OPS-059、OPS-060、OPS-061、OPS-062、OPS-063、OPS-064、OPS-070、OPS-071、OPS-072、OPS-187、OPS-188、OPS-189、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-052、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、QA-004、QA-006、QA-008、QA-009、QA-010、QA-011、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-033、QA-037、QA-039、QA-041、QA-042、QA-045、QA-046、QA-047、QA-048、QA-050、QA-051、QA-054、QA-057、QA-059、QA-060、QA-061、QA-063、QA-064、QA-065、QA-067、QA-068、QA-069、QA-070、QA-071、QA-072、QA-073、QA-074、QA-075、QA-077、QA-078、QA-091、QA-092、QA-093、QA-094、QA-095、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-104、QA-110、QA-112、QA-114、QA-115、QA-116、QA-117、QA-118、QA-119、QA-120、QA-121、QA-122、QA-123、QA-124、QA-125、QA-126、QA-128、QA-129、QA-130、QA-131、QA-133、QA-134、QA-136、QA-138、QA-139、QA-140、QA-141、QA-142、QA-143、QA-145、QA-146、QA-147、QA-149、QA-151、QA-154、QA-157、QA-159、QA-160、QA-161、QA-163、QA-165、QA-166、QA-167、QA-169、QA-170、QA-178、QA-182、QA-185、QA-288、UI-001、UI-002、UI-003、UI-034、UI-035、UI-036、UI-037、UI-052、UI-053、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-064、UI-065、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081、UI-082、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-091、UI-092、UI-093

DB移行：移行定義の差分なし

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## 4f03576ee38b2cc03cb268bdcb5ec6d1ef325e69

第一親：4331d83bf9e1fefe095f2cab558cf48c53b244fe
Gitの件名：Merge pull request #389 from tsuji-tomonori/resume-wave-20261225-native-spreadsheet

- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-018　`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`
- 変更　ACCESS-019　`tests/architecture/test_infrastructure.py::test_portal_origins`
- 変更　ACCESS-023　`tests/test_operations.py::test_tab_session_binding`
- 変更　ACCESS-048　`tests/test_approval_graph.py::test_joint_graph_native_off_transition`
- 変更　KNOW-040　`tests/test_embeddings.py::test_deadline_evidence`
- 変更　OPS-001　`tests/architecture/test_infrastructure.py::test_individual_rollback`
- 変更　OPS-007　`tests/test_storage.py::test_worker_retries`
- 変更　OPS-010　`tests/architecture/test_infrastructure.py::test_releases_and_errors`
- 変更　OPS-011　`tests/architecture/test_infrastructure.py::test_durable_storage`
- 変更　OPS-016　`tests/test_storage.py::test_lifecycle_cleanup`
- 変更　OPS-039　`tests/test_operations.py::test_alias_source_history`
- 変更　OPS-040　`tests/architecture/test_infrastructure.py::test_bucket_protection`
- 変更　OPS-041　`tests/test_operations.py::test_production_receipt`
- 変更　OPS-044　`tests/architecture/test_infrastructure.py::test_crypto_inventory`
- 変更　OPS-049　`tests/architecture/test_infrastructure.py::test_stack_capacity`
- 変更　OPS-050　`tests/architecture/test_infrastructure.py::test_isolated_recovery`
- 変更　OPS-054　`tests/architecture/test_infrastructure.py::test_capacity_substitution_dependencies`
- 変更　OPS-056　`tests/architecture/test_infrastructure.py::test_log_inventory_routes`
- 変更　OPS-060　`tests/test_operations.py::test_approval_graph_rollout_floor`
- 変更　OPS-062　`tests/architecture/test_infrastructure.py::test_log_writer_runbook`
- 変更　OPS-064　`tests/architecture/test_infrastructure.py::test_synthetic_lifecycle_plan`
- 変更　OPS-070　`tests/architecture/test_infrastructure.py::test_resource_ownership_inventory`
- 変更　OPS-071　`tests/architecture/test_infrastructure.py::test_capacity_asset_manifest`
- 変更　OPS-187　`tests/test_native_spreadsheet_floor.py::test_joint_native_floor_stages`
- 変更　OPS-188　`tests/test_native_spreadsheet_floor.py::test_joint_native_floor_rejects_unsafe`
- 変更　OPS-189　`tests/test_native_spreadsheet_floor.py::test_joint_native_floor_evidence_identity`
- 変更　PUB-001　`tests/test_publication.py::test_publication`
- 変更　PUB-002　`tests/test_publication.py::test_revision_conflict`
- 変更　PUB-003　`tests/test_governance.py::test_publication_roles_and_history`
- 変更　PUB-004　`tests/test_controls.py::test_revision_limits`
- 変更　PUB-005　`tests/test_controls.py::test_queue_publication`
- 変更　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 変更　PUB-007　`tests/test_governance.py::test_revoked_publication_approver`
- 変更　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 変更　PUB-032　`tests/test_publication.py::test_legacy_vote_replay`
- 変更　PUB-033　`tests/architecture/test_portal.py::test_editor_preview_contract`
- 変更　PUB-034　`tests/test_publication.py::test_editor_old_revision`
- 変更　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 変更　PUB-036　`tests/test_publication.py::test_rejected_vote_state`
- 変更　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 変更　PUB-040　`tests/test_governance.py::test_personal_notices`
- 変更　PUB-041　`tests/test_storage.py::test_document_windows`
- 変更　PUB-042　`tests/test_governance.py::test_publication_control`
- 変更　PUB-045　`tests/test_publication.py::test_review_comparison`
- 変更　PUB-046　`tests/test_governance.py::test_personal_draft_attachments`
- 変更　PUB-047　`tests/test_api.py::test_revision_cover_roundtrip`
- 変更　PUB-048　`tests/architecture/test_portal.py::test_publication_control_explains_each_effect`
- 変更　PUB-049　`tests/test_governance.py::test_reader_current_publication`
- 変更　PUB-050　`tests/test_publication_scope_journey.py::test_publication_scopes_and_versions_across_channels`
- 変更　PUB-051　`tests/test_approval_graph.py::test_parallel_publication_graph`
- 変更　PUB-052　`tests/test_storage.py::test_catalog_pages`
- 変更　PUB-187　`tests/test_native_spreadsheets.py::test_native_spreadsheet_revision_roundtrip`
- 変更　PUB-188　`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references`
- 変更　PUB-189　`tests/test_native_spreadsheets.py::test_native_spreadsheet_atomic_retry`
- 変更　PUB-190　`tests/test_native_spreadsheets.py::test_native_spreadsheet_draft_and_recovery`
- 変更　PUB-194　`tests/test_native_spreadsheets.py::test_native_spreadsheet_production_flag_denied`
- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-008　`tests/architecture/test_verification.py::test_required_verification_jobs`
- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 変更　QA-023　`tests/architecture/test_quality_gates.py::test_policy_provenance`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-030　`tests/architecture/test_api.py::test_response_schema_contract`
- 変更　QA-033　`tests/architecture/test_quality_gates.py::test_mutation_judgement`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 変更　QA-039　`tests/architecture/test_quality_gates.py::test_audit_outcomes`
- 変更　QA-040　`tests/architecture/test_quality_gates.py::test_coverage_inventory`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　QA-045　`tests/architecture/test_quality_gates.py::test_requirement_history`
- 変更　QA-046　`tests/architecture/test_design_docs.py::test_browser_contract`
- 変更　QA-049　`tests/architecture/test_dependencies.py::test_packaged_references`
- 変更　QA-050　`tests/architecture/test_infrastructure.py::test_infra_in_process`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-076　`tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset`
- 変更　QA-091　`tests/test_http_contracts.py::test_openapi_parameters`
- 変更　QA-092　`tests/architecture/test_http_evidence.py::test_negative_http_receipts_are_independent`
- 変更　QA-110　`tests/architecture/test_screen_routes99.py::test_screen_route_inventory`
- 変更　QA-112　`tests/architecture/test_screen_routes99.py::test_admin_action_receipt`
- 変更　QA-114　`tests/test_storage.py::test_storage_route_journey`
- 変更　QA-116　`tests/architecture/test_expanded_unit88.py::test_expanded_pure_unit_boundaries`
- 変更　QA-118　`tests/test_http_contracts.py::test_openapi_all_stopped`
- 変更　QA-119　`tests/test_http_contracts.py::test_openapi_all_failure`
- 変更　QA-120　`tests/test_http_contracts.py::test_openapi_all_body_fields`
- 追加　QA-127　`tests/test_http_contracts.py::test_native_workbook_http_boundaries`
- 変更　QA-130　`tests/architecture/test_expanded_unit88.py::test_expanded_http_contract_unit_boundaries`
- 追加　QA-132　`tests/architecture/test_frontend_coverage_report.py::test_native_coverage_requires_distinct_on_measurements`
- 追加　QA-135　`tests/test_native_spreadsheet_floor.py::test_reader_contract_floor_rejects_legacy`
- 追加　QA-137　`tests/test_native_grid.py::test_native_grid_paste_limits`
- 変更　QA-140　`tests/test_http_contracts.py::test_openapi_browser_proof_boundaries`
- 変更　QA-142　`tests/architecture/test_http_evidence.py::test_catalog_view_compatibility_contract`
- 追加　QA-144　`tests/architecture/test_frontend_coverage_report.py::test_native_pyodide_unit_rejects_missing_or_mixed_measurement`
- 変更　QA-146　`tests/architecture/test_infrastructure.py::test_synthetic_redelivery_contract`
- 追加　QA-148　`tests/test_storage.py::test_archived_document_revoked_during_read`
- 追加　QA-150　`tests/architecture/test_quality_gates.py::test_raw_evidence_inputs_match_verified_producers`
- 追加　QA-152　`tests/test_model_authorization.py::test_archive96`
- 追加　QA-155　`tests/test_http_contracts.py::test_archive_http_boundaries`
- 追加　QA-156　`tests/test_http_contracts.py::test_native_citation_response_contract`
- 追加　QA-158　`tests/test_http_contracts.py::test_native_rule_http_boundaries`
- 追加　QA-162　`tests/test_http_contracts.py::test_native_layout_http_boundaries`
- 追加　QA-168　`tests/test_tabular_import_contract.py::test_tabular_import_contract`
- 追加　QA-171　`tests/test_native_spreadsheet_floor.py::test_reader_contract_dependency_closure`
- 追加　QA-172　`tests/test_tabular_export_contract.py::test_tabular_export_contract`
- 追加　QA-173　`tests/test_approval_graph.py::test_joint_off_native_layout_reader`
- 追加　QA-175　`tests/architecture/test_expanded_unit88.py::test_catalog_independent_unit88`
- 追加　QA-176　`tests/test_http_contracts.py::test_personal_draft_retry_http`
- 追加　QA-177　`tests/architecture/test_quality_gates.py::test_registered_branchless_unit`
- 追加　QA-179　`tests/test_native_review.py::test_native_review_independent_boundaries`
- 追加　QA-180　`tests/architecture/test_expanded_unit88.py::test_native_perf_receipt_boundaries`
- 追加　QA-181　`tests/architecture/test_expanded_unit88.py::test_native_evidence_and_input_unit`
- 追加　QA-183　`tests/architecture/test_expanded_unit88.py::test_governance_services_independent_units`
- 追加　QA-184　`tests/test_spreadsheet_data_table.py::test_native_named_table_name_contract`
- 追加　QA-186　`tests/architecture/test_expanded_unit88.py::test_spreadsheet_storage_contract_unit`
- 追加　QA-187　`tests/test_http_contracts.py::test_scope_and_visibility_contract`
- 追加　QA-188　`tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`
- 追加　QA-189　`tests/architecture/test_expanded_unit88.py::test_full_source_scope_inventory`
- 追加　QA-191　`tests/architecture/test_expanded_unit88.py::test_incident_objective_independent_unit`
- 追加　QA-193　`tests/architecture/test_expanded_unit88.py::test_release_monthly_evidence_unit`
- 追加　QA-194　`tests/test_spreadsheet_data_table.py::test_native_named_table_name_pure_contract`
- 追加　QA-195　`tests/architecture/test_expanded_unit88.py::test_assurance_image_recovery_independent_unit`
- 追加　QA-197　`tests/architecture/test_expanded_unit88.py::test_formal_adapter_independent_units`
- 追加　QA-199　`tests/architecture/test_expanded_unit88.py::test_alias_auth_lifecycle_unit`
- 追加　QA-201　`tests/architecture/test_expanded_unit88.py::test_guide_and_download_source_unit`
- 追加　QA-276　`tests/architecture/test_browser_python_trace.py::test_guide_capture_producer_boundary`
- 変更　UI-001　`tests/architecture/test_portal.py::test_required_fields_match_models`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`
- 変更　UI-058　`tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions`
- 変更　UI-090　`tests/architecture/test_input_inventory.py::test_input_inventory_matches_declarations`
- 変更　UI-193　`tests/test_native_grid.py::test_native_grid_protects_references_and_format`
- 追加　UI-195　`tests/test_native_grid.py::test_native_borders_single_edges`
- 追加　UI-196　`tests/test_native_grid.py::test_native_borders_render_and_rollback`
- 追加　UI-197　`tests/test_native_grid.py::test_native_merge_preserves_boundaries_and_values`
- 追加　UI-198　`tests/test_native_grid.py::test_native_format_preserves_typed_values`
- 追加　UI-199　`tests/test_native_grid.py::test_native_batch_tsv_copy_cut_fill_atomic`
- 追加　UI-200　`tests/test_native_grid.py::test_native_batch_search_replace_clear_history`
- 追加　UI-201　`tests/test_spreadsheet_formula.py::test_formula_evaluation_types_errors_resources`
- 追加　UI-202　`tests/test_spreadsheet_formula.py::test_formula_dependencies_and_reference_operations`
- 追加　UI-203　`tests/test_spreadsheet_formula.py::test_formula_resource_and_boundary_limits`
- 追加　UI-204　`tests/test_native_spreadsheets.py::test_native_managed_formula_authoritative_http`
- 追加　UI-205　`tests/architecture/test_browser_python_trace.py::test_browser_formula_uses_exact_shared_source`
- 追加　UI-206　`tests/test_spreadsheet_functions.py::test_function_catalog_complete_normal_boundary_invalid`
- 追加　UI-207　`tests/test_spreadsheet_functions.py::test_function_extended_lookup_comparisons_subtotal_limits`
- 追加　UI-208　`tests/test_spreadsheet_functions.py::test_function_clock_and_cycle_are_fixed_at_revision`
- 追加　UI-209　`tests/test_native_spreadsheets.py::test_native_clock_formula_revision_snapshot_http`
- 追加　UI-210　`tests/test_native_spreadsheets.py::test_native_value_schema_contract`
- 追加　UI-211　`tests/test_spreadsheet_data_table.py::test_named_table_sort_filters_and_subtotal`
- 追加　UI-212　`tests/test_spreadsheet_data_table.py::test_named_table_append_and_atomic_guards`
- 追加　UI-213　`tests/test_spreadsheet_data_table.py::test_reader_named_view_is_temporary_and_typed`
- 追加　UI-214　`tests/test_native_spreadsheets.py::test_native_named_data_table_http`
- 追加　UI-215　`tests/test_spreadsheet_data_table.py::test_named_table_model_rejects_invalid_layout_and_types`
- 追加　UI-216　`tests/test_spreadsheet_pivot.py::test_pivot_typed_hierarchy_totals_and_ratios`
- 追加　UI-217　`tests/test_spreadsheet_pivot.py::test_pivot_visible_scope_updates_and_zero_rows`
- 追加　UI-218　`tests/test_spreadsheet_pivot.py::test_pivot_collision_refusal_and_immutable_cells`
- 追加　UI-219　`tests/test_spreadsheet_pivot.py::test_pivot_validation_resource_and_reference_boundaries`
- 追加　UI-220　`tests/test_spreadsheet_pivot.py::test_pivot_preserves_deleted_source_and_typed_group_distinctions`
- 追加　UI-221　`tests/test_native_spreadsheets.py::test_native_pivot_revision_http`
- 追加　UI-222　`tests/test_spreadsheet_chart.py::test_chart_pivot_filter_updates_exact_series_and_drawn_points`
- 追加　UI-223　`tests/test_spreadsheet_chart.py::test_chart_seven_kinds_and_missing_not_zero`
- 追加　UI-224　`tests/test_spreadsheet_chart.py::test_chart_body_reference_move_duplicate_delete_preserves_table`
- 追加　UI-225　`tests/test_spreadsheet_chart.py::test_chart_settings_and_invalid_resources`
- 追加　UI-226　`tests/test_native_spreadsheets.py::test_native_chart_version_and_placement_http`
- 追加　UI-227　`tests/test_spreadsheet_chart.py::test_chart_sparse_axis_and_invalid_pivot_output`
- 追加　UI-228　`tests/test_native_review.py::test_native_review_cell_formula_style_and_graph_diff`
- 追加　UI-229　`tests/test_native_spreadsheets.py::test_native_publish_blocks_unmanaged_errors_and_draft_kept`
- 追加　UI-230　`tests/test_native_spreadsheets.py::test_native_review_same_amount_approval_rejection_and_archive`
- 追加　UI-231　`tests/test_native_spreadsheets.py::test_native_legacy_publication_read_is_not_recomputed`
- 追加　UI-232　`tests/test_native_review.py::test_native_review_publish_boundary_and_missing_cells`
- 追加　UI-233　`tests/test_native_spreadsheets.py::test_native_derivation_digest_fixed_and_tamper_rejected`
- 追加　UI-234　`tests/test_native_evidence.py::test_native_evidence_exact_display_and_hidden`
- 追加　UI-235　`tests/test_native_evidence.py::test_native_evidence_http_current_revision_scope`
- 追加　UI-236　`tests/test_native_evidence.py::test_native_evidence_handoff_and_index_tamper`
- 追加　UI-237　`tests/test_native_evidence.py::test_native_evidence_named_merge_missing_and_legacy`
- 追加　UI-238　`tests/test_native_rules.py::test_native_validation_boundaries_and_atomicity`
- 追加　UI-239　`tests/test_native_rules.py::test_native_conditional_format_order_and_protection`
- 追加　UI-240　`tests/test_native_rules.py::test_native_rules_http_reject_warn_and_explicit_unlock`
- 追加　UI-241　`tests/test_native_rules.py::test_native_rule_invalid_combinations_and_formula_fail_closed`
- 追加　UI-242　`tests/test_native_rules.py::test_native_rule_scope_comparison_and_transition_boundaries`
- 追加　UI-243　`tests/test_native_rules.py::test_native_rule_workbook_schema_roundtrip`
- 追加　UI-244　`tests/test_native_sheets.py::test_native_sheet_layout_stable_selection`
- 追加　UI-245　`tests/test_native_sheets.py::test_native_sheet_formula_cross_references`
- 追加　UI-246　`tests/test_native_sheets.py::test_native_sheet_formula_cross_cycles_and_old_format`
- 追加　UI-247　`tests/test_native_sheets.py::test_native_sheet_cross_pivot_chart_and_hidden_evidence`
- 追加　UI-248　`tests/test_native_sheets.py::test_native_sheet_http_version_and_refusal`
- 追加　UI-249　`tests/test_native_sheets.py::test_native_sheet_layout_contract_negatives`
- 追加　UI-250　`tests/test_native_sheets.py::test_native_sheet_relative_cut_and_structural_references`
- 追加　UI-251　`tests/test_native_sheets.py::test_native_sheet_calculation_limits_and_unmanaged`
- 追加　UI-252　`tests/test_native_sheets.py::test_native_sheet_cross_pivot_chart`
- 追加　UI-253　`tests/test_spreadsheet_import.py::test_spreadsheet_import_csv_encodings_typed_literals`
- 追加　UI-254　`tests/test_spreadsheet_import.py::test_spreadsheet_import_xlsx_styles_formula_and_loss`
- 追加　UI-255　`tests/test_spreadsheet_import.py::test_spreadsheet_import_security_bounds_and_no_unknown_cache`
- 追加　UI-256　`tests/test_spreadsheet_import.py::test_spreadsheet_import_typed_and_package_boundaries`
- 追加　UI-257　`tests/test_spreadsheet_import.py::test_spreadsheet_import_styles_dates_objects_and_formula_boundaries`
- 追加　UI-258　`tests/test_spreadsheet_import.py::test_spreadsheet_import_fixture_exact`
- 追加　UI-259　`tests/test_spreadsheet_export.py::test_spreadsheet_export_visible_projection_and_formula_scope`
- 追加　UI-260　`tests/test_spreadsheet_export.py::test_spreadsheet_export_excel_roundtrip_csv_injection`
- 追加　UI-261　`tests/test_spreadsheet_export.py::test_spreadsheet_export_pivot_chart_scope_and_image`
- 追加　UI-262　`tests/test_spreadsheet_export.py::test_spreadsheet_export_print_plan_and_errors`
- 追加　UI-263　`tests/test_spreadsheet_export.py::test_spreadsheet_export_styles_values_and_boundaries`
- 追加　UI-264　`tests/test_spreadsheet_export.py::test_spreadsheet_export_chart_scope_boundaries`
- 追加　UI-265　`tests/test_spreadsheet_export.py::test_spreadsheet_export_browser_fixture_exact`
- 追加　UI-266　`tests/test_native_capacity.py::test_native_capacity_shared_contract_and_candidate`
- 追加　UI-267　`tests/test_native_capacity.py::test_native_capacity_backend_schema_and_storage`
- 追加　UI-268　`tests/test_native_capacity.py::test_native_capacity_cells_text_and_formula_boundaries`
- 追加　UI-269　`tests/test_native_capacity.py::test_native_capacity_backend_cells_unicode_limit`
- 追加　UI-270　`tests/test_native_capacity.py::test_native_capacity_pivot_chart_and_import_boundaries`
- 追加　UI-271　`tests/test_native_capacity.py::test_native_capacity_browser_fixture_exact`
- 追加　UI-272　`tests/test_native_capacity.py::test_native_capacity_idempotent_personal_retry`
- 追加　UI-273　`tests/test_native_capacity.py::test_native_capacity_real_reference_pivot_chart_limits`
- 追加　UI-274　`tests/test_native_capacity.py::test_native_capacity_syntax_cache_equivalence`
- 追加　UI-275　`tests/test_native_travel_journey.py::test_native_travel_independent_expectations`
- 追加　UI-276　`tests/test_native_travel_journey.py::test_native_travel_receipt_mutants`
- 追加　UI-277　`tests/test_native_travel_journey.py::test_native_travel_receipt_missing_and_device`
- 追加　UI-278　`tests/test_native_travel_journey.py::test_native_travel_real_grid_and_derived`
- 追加　UI-279　`tests/test_native_travel_journey.py::test_native_travel_actual_defect_observation`
- 追加　UI-280　`tests/test_native_travel_journey.py::test_native_travel_http_version_and_citation`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1421 件、影響候補 425 条件、未追跡 47 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、ACCESS-046、ACCESS-047、ACCESS-048、ACCESS-049、ACCESS-050、ACCESS-051、ACCESS-052、ACCESS-053、ACCESS-054、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、KNOW-041、KNOW-042、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、OPS-054、OPS-055、OPS-056、OPS-057、OPS-058、OPS-059、OPS-060、OPS-061、OPS-062、OPS-063、OPS-064、OPS-070、OPS-071、OPS-072、OPS-187、OPS-188、OPS-189、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-052、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、QA-002、QA-003、QA-004、QA-006、QA-008、QA-009、QA-010、QA-011、QA-012、QA-013、QA-014、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-033、QA-037、QA-039、QA-040、QA-041、QA-042、QA-045、QA-046、QA-047、QA-048、QA-049、QA-050、QA-051、QA-054、QA-055、QA-056、QA-057、QA-059、QA-060、QA-061、QA-063、QA-064、QA-065、QA-068、QA-069、QA-070、QA-071、QA-072、QA-073、QA-074、QA-075、QA-076、QA-077、QA-078、QA-091、QA-092、QA-093、QA-094、QA-095、QA-096、QA-097、QA-098、QA-099、QA-100、QA-101、QA-102、QA-103、QA-110、QA-112、QA-113、QA-114、QA-115、QA-116、QA-118、QA-119、QA-120、QA-121、QA-122、QA-123、QA-126、QA-127、QA-128、QA-130、QA-132、QA-133、QA-135、QA-136、QA-137、QA-139、QA-140、QA-141、QA-142、QA-144、QA-146、QA-147、QA-148、QA-150、QA-152、QA-155、QA-156、QA-157、QA-158、QA-159、QA-160、QA-162、QA-166、QA-168、QA-170、QA-171、QA-172、QA-173、QA-175、QA-176、QA-177、QA-178、QA-179、QA-180、QA-181、QA-182、QA-183、QA-184、QA-185、QA-186、QA-187、QA-188、QA-189、QA-191、QA-193、QA-194、QA-195、QA-197、QA-199、QA-201、QA-276、QA-288、UI-001、UI-002、UI-003、UI-034、UI-036、UI-037、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081、UI-082、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-091、UI-092、UI-093、UI-187、UI-188、UI-189、UI-190、UI-191、UI-192、UI-193、UI-195、UI-196、UI-197、UI-198、UI-199、UI-200、UI-201、UI-202、UI-203、UI-204、UI-205、UI-206、UI-207、UI-208、UI-209、UI-210、UI-211、UI-212、UI-213、UI-214、UI-215、UI-216、UI-217、UI-218、UI-219、UI-220、UI-221、UI-222、UI-223、UI-224、UI-225、UI-226、UI-227、UI-228、UI-229、UI-230、UI-231、UI-232、UI-233、UI-234、UI-235、UI-236、UI-237、UI-238、UI-239、UI-240、UI-241、UI-242、UI-243、UI-244、UI-245、UI-246、UI-247、UI-248、UI-249、UI-250、UI-251、UI-252、UI-253、UI-254、UI-255、UI-256、UI-257、UI-258、UI-259、UI-260、UI-261、UI-262、UI-263、UI-264、UI-265、UI-266、UI-267、UI-268、UI-269、UI-270、UI-271、UI-272、UI-273、UI-274、UI-275、UI-276、UI-277、UI-278、UI-279、UI-280

DB移行：移行定義の差分なし

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## 79cc4b9d8d591675e6b80cabc6fabf83898923ce

第一親：4f03576ee38b2cc03cb268bdcb5ec6d1ef325e69
Gitの件名：Merge pull request #400 from tsuji-tomonori/issue-145-demo-completion

- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-026　`tests/architecture/test_quality_gates.py::test_archive_recovery`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 変更　QA-110　`tests/architecture/test_screen_routes99.py::test_screen_route_inventory`
- 変更　QA-116　`tests/architecture/test_expanded_unit88.py::test_expanded_pure_unit_boundaries`
- 変更　QA-125　`tests/architecture/test_screen_routes99.py::test_reader_journey_receipt`
- 追加　QA-312　`tests/architecture/test_portal.py::test_reader_visibility_request_boundary`
- 追加　QA-342　`tests/architecture/test_portal.py::test_reader_answer_preserves_reading_position`
- 追加　QA-356　`tests/architecture/test_portal.py::test_reader_citation_reauthorization`
- 変更　UI-052　`tests/architecture/test_markdown_intake.py::test_markdown_intake`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 80 件、影響候補 156 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-032、ACCESS-035、ACCESS-040、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-046、ACCESS-050、ACCESS-052、KNOW-004、KNOW-005、KNOW-007、KNOW-035、KNOW-036、KNOW-042、OPS-030、OPS-045、OPS-049、OPS-051、OPS-052、OPS-053、OPS-057、OPS-060、OPS-187、OPS-188、OPS-189、PUB-001、PUB-036、PUB-038、PUB-039、PUB-045、PUB-048、QA-002、QA-003、QA-004、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-047、QA-049、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-110、QA-116、QA-125、QA-126、QA-128、QA-132、QA-133、QA-135、QA-144、QA-146、QA-147、QA-150、QA-157、QA-159、QA-160、QA-166、QA-170、QA-178、QA-191、QA-195、QA-199、QA-288、QA-312、QA-342、QA-356、UI-002、UI-003、UI-034、UI-036、UI-037、UI-052、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077、UI-078、UI-080、UI-081、UI-082、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-091、UI-092、UI-093

## 00556d2ea57d55dde2ad67f52a8321ea79819127

第一親：79cc4b9d8d591675e6b80cabc6fabf83898923ce
Gitの件名：Merge pull request #390 from tsuji-tomonori/resume-wave-20261225-integrated-assurance

- 変更　ACCESS-007　`tests/test_governance.py::test_field_visibility`
- 変更　ACCESS-008　`tests/test_governance.py::test_access_route`
- 変更　ACCESS-010　`tests/test_governance.py::test_reassigned_reviewer`
- 変更　ACCESS-011　`tests/test_governance.py::test_inherited_access_policy`
- 変更　ACCESS-012　`tests/test_governance.py::test_conditional_approval`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-026　`tests/test_governance.py::test_cognito_invitation_retry`
- 変更　ACCESS-030　`tests/test_model_authorization.py::test_authorization_decisions`
- 変更　ACCESS-032　`tests/test_model_authorization.py::test_model_case_coverage`
- 変更　ACCESS-041　`tests/test_model_authorization.py::test_revocation_during_read`
- 変更　ACCESS-051　`tests/test_model_authorization.py::test_remaining_lifecycle96`
- 変更　KNOW-042　`tests/architecture/test_distribution.py::test_encoder_journey_evidence_guard`
- 変更　OPS-007　`tests/test_storage.py::test_worker_retries`
- 変更　OPS-009　`tests/test_storage.py::test_document_listing_query_budget`
- 変更　OPS-042　`tests/test_storage.py::test_wiki_scale_distribution_and_budget`
- 変更　OPS-058　`tests/test_storage.py::test_audit_trace_lookup`
- 変更　OPS-070　`tests/architecture/test_infrastructure.py::test_resource_ownership_inventory`
- 変更　OPS-071　`tests/architecture/test_infrastructure.py::test_capacity_asset_manifest`
- 変更　PUB-003　`tests/test_governance.py::test_publication_roles_and_history`
- 変更　PUB-052　`tests/test_storage.py::test_catalog_pages`
- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-009　`tests/architecture/test_verification.py::test_generated_contracts`
- 変更　QA-011　`tests/architecture/test_http_evidence.py::test_contract_evidence`
- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 変更　QA-024　`tests/architecture/test_design_docs.py::test_public_module_descriptions`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-030　`tests/architecture/test_api.py::test_response_schema_contract`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 変更　QA-036　`tests/architecture/test_quality_gates.py::test_retry_selection`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　QA-045　`tests/architecture/test_quality_gates.py::test_requirement_history`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-052　`tests/architecture/test_distribution.py::test_reader_panel_distribution_provenance`
- 変更　QA-055　`tests/architecture/test_browser_python_trace.py::test_browser_python_trace_rejects_stale_or_incomplete_measurements`
- 変更　QA-056　`tests/architecture/test_browser_python_trace.py::test_browser_python_trace_keeps_source_and_runtime_separate`
- 変更　QA-077　`tests/architecture/test_quality_gates.py::test_tools_cli_coverage_receipt`
- 変更　QA-101　`tests/architecture/test_reachability.py::test_reachability_same_source_report`
- 変更　QA-111　`tests/architecture/test_screen_routes99.py::test_reader_action_receipt`
- 変更　QA-114　`tests/test_storage.py::test_storage_route_journey`
- 変更　QA-116　`tests/architecture/test_expanded_unit88.py::test_expanded_pure_unit_boundaries`
- 変更　QA-117　`tests/architecture/test_expanded_unit88.py::test_expanded_backend_unit_boundaries`
- 変更　QA-123　`tests/architecture/test_expanded_unit88.py::test_expanded_validator_unit_boundaries`
- 変更　QA-126　`tests/architecture/test_expanded_unit88.py::test_expanded_provenance_unit_boundaries`
- 変更　QA-130　`tests/architecture/test_expanded_unit88.py::test_expanded_http_contract_unit_boundaries`
- 変更　QA-131　`tests/architecture/test_screen_routes99.py::test_settings_action_receipt`
- 変更　QA-132　`tests/architecture/test_frontend_coverage_report.py::test_native_coverage_requires_distinct_on_measurements`
- 変更　QA-134　`tests/architecture/test_portal.py::test_document_create_recovery_contract`
- 変更　QA-137　`tests/test_native_grid.py::test_native_grid_paste_limits`
- 変更　QA-138　`tests/test_storage.py::test_paged_candidates_remaining`
- 変更　QA-143　`tests/test_operations.py::test_incident_source_and_order`
- 変更　QA-144　`tests/architecture/test_frontend_coverage_report.py::test_native_pyodide_unit_rejects_missing_or_mixed_measurement`
- 変更　QA-146　`tests/architecture/test_infrastructure.py::test_synthetic_redelivery_contract`
- 変更　QA-151　`tests/test_capacity.py::test_capacity_layer_and_tag_guard`
- 変更　QA-157　`tests/architecture/test_portal.py::test_structured_quote_projection`
- 変更　QA-161　`tests/test_governance.py::test_invitation_profile_rejoin_boundary`
- 変更　QA-163　`tests/test_operations.py::test_incident_stream_metadata_boundary`
- 変更　QA-165　`tests/test_storage.py::test_workspace_metrics_sql_boundaries`
- 変更　QA-170　`tests/architecture/test_portal.py::test_guide_report_image_and_role_entry_contract`
- 変更　QA-175　`tests/architecture/test_expanded_unit88.py::test_catalog_independent_unit88`
- 変更　QA-183　`tests/architecture/test_expanded_unit88.py::test_governance_services_independent_units`
- 変更　QA-186　`tests/architecture/test_expanded_unit88.py::test_spreadsheet_storage_contract_unit`
- 変更　QA-188　`tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`
- 変更　QA-189　`tests/architecture/test_expanded_unit88.py::test_full_source_scope_inventory`
- 追加　QA-192　`tests/test_native_travel_journey.py::test_reader_numeric_default_wrap_is_typed_and_nonmutating`
- 変更　QA-193　`tests/architecture/test_expanded_unit88.py::test_release_monthly_evidence_unit`
- 変更　QA-195　`tests/architecture/test_expanded_unit88.py::test_assurance_image_recovery_independent_unit`
- 追加　QA-196　`tests/architecture/test_portal.py::test_formatted_link196`
- 追加　QA-198　`tests/test_governance.py::test_concurrent_profile_and_administrator_retirement`
- 追加　QA-200　`tests/test_storage.py::test_audit_parallel_commit_boundary`
- 追加　QA-202　`tests/test_storage.py::test_catalog_concurrent_snapshot_probe`
- 追加　QA-203　`tests/architecture/test_screen_routes99.py::test_screen_receipt_unit_exclusions`
- 追加　QA-204　`tests/architecture/test_infrastructure.py::test_incident_delivery_binding`
- 追加　QA-205　`tests/architecture/test_expanded_unit88.py::test_cedar_receipt_independent_units`
- 追加　QA-206　`tests/architecture/test_infrastructure.py::test_synthetic_partial_batch_contract`
- 追加　QA-207　`tests/architecture/test_expanded_unit88.py::test_storage_and_paging_receipt_unit`
- 追加　QA-208　`tests/architecture/test_infrastructure.py::test_capacity_asset_bucket_scope`
- 追加　QA-209　`tests/architecture/test_expanded_unit88.py::test_browser_observer_release_independent_unit`
- 追加　QA-210　`tests/test_approval_graph.py::test_layered_skipped_join_and_changed_applicant`
- 追加　QA-211　`tests/architecture/test_expanded_unit88.py::test_native_distribution_guide_unit`
- 追加　QA-212　`tests/test_storage.py::test_native_storage_replay_boundaries`
- 追加　QA-213　`tests/architecture/test_expanded_unit88.py::test_lifecycle_rollout_types_unit`
- 追加　QA-214　`tests/test_model_authorization.py::test_parallel_cedar96`
- 追加　QA-215　`tests/architecture/test_expanded_unit88.py::test_quint_and_dependency_execution_unit`
- 追加　QA-216　`tests/test_native_spreadsheets.py::test_native_spreadsheet_two_tab_binding_and_recovery`
- 追加　QA-217　`tests/architecture/test_expanded_unit88.py::test_encoder_builder_unit`
- 追加　QA-218　`tests/test_model_authorization.py::test_native_cedar96`
- 追加　QA-219　`tests/architecture/test_expanded_unit88.py::test_cli_build_receipt_orchestration_unit`
- 追加　QA-220　`tests/architecture/test_infrastructure.py::test_recovery_checkpoint_integrity`
- 追加　QA-221　`tests/architecture/test_expanded_unit88.py::test_lambda_builder_receipt_unit`
- 追加　QA-222　`tests/architecture/test_expanded_unit88.py::test_core_capture_independent_unit`
- 追加　QA-223　`tests/architecture/test_expanded_unit88.py::test_capacity_inventory_independent_unit`
- 追加　QA-224　`tests/test_http_contracts.py::test_directory_dependency_boundary`
- 追加　QA-225　`tests/architecture/test_expanded_unit88.py::test_scale_and_log_inventory_independent_unit`
- 追加　QA-226　`tests/architecture/test_history_impact.py::test_history_condition_identity_lifetime`
- 追加　QA-227　`tests/architecture/test_expanded_unit88.py::test_browser_coverage_orchestration_unit`
- 追加　QA-228　`tests/test_native_table_editor.py::test_native_table_export_display_contract`
- 追加　QA-229　`tests/architecture/test_expanded_unit88.py::test_native_coverage_collection_unit`
- 追加　QA-230　`tests/test_embeddings.py::test_encoder_batch_alignment`
- 追加　QA-231　`tests/architecture/test_expanded_unit88.py::test_native_browser_runner_independent_unit`
- 追加　QA-232　`tests/test_native_capacity.py::test_personal_draft_response_consistency`
- 追加　QA-233　`tests/architecture/test_expanded_unit88.py::test_item_evidence_cli_independent_unit`
- 追加　QA-234　`tests/test_governance.py::test_external_directory_identity_boundary`
- 追加　QA-235　`tests/architecture/test_mutation_runner_unit.py::test_mutation_runner_independent_unit`
- 追加　QA-236　`tests/architecture/test_expanded_unit88.py::test_cedar_policy_unit_registration`
- 追加　QA-237　`tests/architecture/test_reachability_unit.py::test_reachability_inventory_independent_unit`
- 追加　QA-238　`tests/test_storage.py::test_audit_index_and_legacy_binding`
- 追加　QA-239　`tests/architecture/test_pyodide_runner_unit.py::test_pyodide_runner_independent_unit`
- 追加　QA-240　`tests/architecture/test_screen_routes99.py::test_browser_matrix_receipt_contract`
- 追加　QA-241　`tests/architecture/test_browser_boot_unit.py::test_frontend_coverage_boot_independent_unit`
- 追加　QA-242　`tests/test_native_table_editor.py::test_native_markdown_emphasis_contract`
- 追加　QA-243　`tests/architecture/test_encoder_tools_guard.py::test_encoder_tools_receipt_guard`
- 追加　QA-244　`tests/test_storage.py::test_storage_sql_full_statement_boundaries`
- 追加　QA-245　`tests/architecture/test_history_invariants_unit.py::test_history_and_impact_independent_unit`
- 追加　QA-246　`tests/architecture/test_screen_routes99.py::test_screen_source_input_controls`
- 追加　QA-247　`tests/architecture/test_guide_associations_unit.py::test_guide_associations_independent_unit`
- 追加　QA-248　`tests/architecture/test_quality_gates.py::test_registered_exception_observation_inventory`
- 追加　QA-249　`tests/architecture/test_compatibility_tools_guard.py::test_compatibility_tools_receipt_guard`
- 追加　QA-250　`tests/test_native_grid.py::test_native_grid189_keyboard_axis_acceptance`
- 追加　QA-251　`tests/architecture/test_http_evidence.py::test_http_trace_independent_scope`
- 追加　QA-252　`tests/test_native_spreadsheets.py::test_native_markdown_emphasis_http_contract`
- 追加　QA-253　`tests/architecture/test_infrastructure.py::test_recovery_cli_independent_record`
- 追加　QA-254　`tests/test_approval_graph.py::test_graph_partial_settings_preview_matches_save`
- 追加　QA-255　`tests/architecture/test_synthetic_tools_guard.py::test_synthetic_tool_coverage_guard`
- 追加　QA-256　`tests/architecture/test_guide_associations_unit.py::test_full_guide_operation_and_result_binding`
- 追加　QA-257　`tests/architecture/test_design_docs.py::test_design_source_independent_boundaries`
- 追加　QA-258　`tests/test_native_table_editor.py::test_editor_pure_render_and_response_contract`
- 追加　QA-259　`tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs`
- 追加　QA-260　`tests/test_native_grid.py::test_native_border190_complete_edge_acceptance`
- 追加　QA-261　`tests/architecture/test_failure_tools_guard.py::test_failure_tool_coverage_guard`
- 追加　QA-262　`tests/test_storage.py::test_grant_revocation_paged_and_message_handoff`
- 追加　QA-264　`tests/architecture/test_expanded_unit88.py::test_registered_coverage_scope_is_required`
- 追加　QA-266　`tests/architecture/test_infrastructure.py::test_synthetic_entry_worker_binding`
- 追加　QA-268　`tests/architecture/test_expanded_unit88.py::test_native_emphasis_required_receipt`
- 追加　QA-270　`tests/test_operations.py::test_incident_conflicting_origin_and_timestamp`
- 追加　QA-272　`tests/architecture/test_pyodide_runner_unit.py::test_native_data_model_package_import_contract`
- 追加　QA-274　`tests/test_tabular_import_contract.py::test_tabular_import_declared_parts_and_preservation`
- 追加　QA-278　`tests/test_spreadsheet_export.py::test_spreadsheet_export_preflight_independent_formats`
- 追加　QA-280　`tests/test_native_grid.py::test_native_merge191_managed_formula`
- 追加　QA-282　`tests/test_capacity.py::test_capacity_construct_reference_and_quota_binding`
- 追加　QA-284　`tests/test_native_spreadsheets.py::test_native_each_approval_checks_fixed_submission`
- 変更　QA-288　`tests/architecture/test_browser_python_trace.py::test_guide_capture_rejoins_same_source`
- 追加　QA-292　`tests/test_spreadsheet_export.py::test_spreadsheet_export_physical_page_partition`
- 追加　QA-294　`tests/test_native_evidence.py::test_native_citation_publication_binding`
- 追加　QA-296　`tests/test_storage.py::test_public_reference_and_indexed_citation_binding`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`
- 変更　UI-052　`tests/architecture/test_markdown_intake.py::test_markdown_intake`
- 変更　UI-055　`tests/architecture/test_portal.py::test_attachment_failure_then_retry_uses_same_revision`
- 変更　UI-058　`tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions`
- 変更　UI-063　`tests/architecture/test_portal.py::test_invitation_input_contract`
- 変更　UI-064　`tests/architecture/test_markdown_intake.py::test_intake_missing_attachment_recovery`
- 変更　UI-065　`tests/architecture/test_markdown_intake.py::test_intake_preview_attachment_names`
- 変更　UI-075　`tests/architecture/test_portal.py::test_rule_checks_follow_list_size_contract`
- 変更　UI-083　`tests/architecture/test_portal.py::test_personal_draft_body_bytes_before_request`
- 変更　UI-084　`tests/architecture/test_search_inputs.py::test_search_input_contract`
- 変更　UI-085　`tests/architecture/test_review_inputs.py::test_review_fact_conditional_contract`
- 変更　UI-086　`tests/architecture/test_collection_inputs.py::test_collection_input_limits`
- 変更　UI-087　`tests/architecture/test_editor_limits.py::test_direct_editor_input_contract`
- 変更　UI-088　`tests/architecture/test_dashboard_inputs.py::test_dashboard_input_contract`
- 変更　UI-090　`tests/architecture/test_input_inventory.py::test_input_inventory_matches_declarations`
- 変更　UI-189　`tests/test_native_table_editor.py::test_native_table_conversion_guards`
- 変更　UI-191　`tests/test_native_grid.py::test_native_grid_selection_and_values`
- 変更　UI-192　`tests/test_native_grid.py::test_native_grid_axis_and_dimensions`
- 変更　UI-193　`tests/test_native_grid.py::test_native_grid_protects_references_and_format`
- 変更　UI-197　`tests/test_native_grid.py::test_native_merge_preserves_boundaries_and_values`
- 変更　UI-199　`tests/test_native_grid.py::test_native_batch_tsv_copy_cut_fill_atomic`
- 変更　UI-200　`tests/test_native_grid.py::test_native_batch_search_replace_clear_history`
- 変更　UI-238　`tests/test_native_rules.py::test_native_validation_boundaries_and_atomicity`
- 変更　UI-239　`tests/test_native_rules.py::test_native_conditional_format_order_and_protection`
- 変更　UI-241　`tests/test_native_rules.py::test_native_rule_invalid_combinations_and_formula_fail_closed`
- 変更　UI-242　`tests/test_native_rules.py::test_native_rule_scope_comparison_and_transition_boundaries`
- 変更　UI-244　`tests/test_native_sheets.py::test_native_sheet_layout_stable_selection`
- 変更　UI-245　`tests/test_native_sheets.py::test_native_sheet_formula_cross_references`
- 変更　UI-247　`tests/test_native_sheets.py::test_native_sheet_cross_pivot_chart_and_hidden_evidence`
- 変更　UI-249　`tests/test_native_sheets.py::test_native_sheet_layout_contract_negatives`
- 変更　UI-250　`tests/test_native_sheets.py::test_native_sheet_relative_cut_and_structural_references`
- 変更　UI-251　`tests/test_native_sheets.py::test_native_sheet_calculation_limits_and_unmanaged`
- 変更　UI-252　`tests/test_native_sheets.py::test_native_sheet_cross_pivot_chart`
- 変更　UI-253　`tests/test_spreadsheet_import.py::test_spreadsheet_import_csv_encodings_typed_literals`
- 変更　UI-254　`tests/test_spreadsheet_import.py::test_spreadsheet_import_xlsx_styles_formula_and_loss`
- 変更　UI-255　`tests/test_spreadsheet_import.py::test_spreadsheet_import_security_bounds_and_no_unknown_cache`
- 変更　UI-256　`tests/test_spreadsheet_import.py::test_spreadsheet_import_typed_and_package_boundaries`
- 変更　UI-259　`tests/test_spreadsheet_export.py::test_spreadsheet_export_visible_projection_and_formula_scope`
- 変更　UI-260　`tests/test_spreadsheet_export.py::test_spreadsheet_export_excel_roundtrip_csv_injection`
- 変更　UI-261　`tests/test_spreadsheet_export.py::test_spreadsheet_export_pivot_chart_scope_and_image`
- 変更　UI-262　`tests/test_spreadsheet_export.py::test_spreadsheet_export_print_plan_and_errors`
- 変更　UI-263　`tests/test_spreadsheet_export.py::test_spreadsheet_export_styles_values_and_boundaries`
- 変更　UI-267　`tests/test_native_capacity.py::test_native_capacity_backend_schema_and_storage`
- 変更　UI-268　`tests/test_native_capacity.py::test_native_capacity_cells_text_and_formula_boundaries`
- 変更　UI-269　`tests/test_native_capacity.py::test_native_capacity_backend_cells_unicode_limit`
- 変更　UI-270　`tests/test_native_capacity.py::test_native_capacity_pivot_chart_and_import_boundaries`
- 変更　UI-273　`tests/test_native_capacity.py::test_native_capacity_real_reference_pivot_chart_limits`
- 変更　UI-274　`tests/test_native_capacity.py::test_native_capacity_syntax_cache_equivalence`
- 変更　UI-278　`tests/test_native_travel_journey.py::test_native_travel_real_grid_and_derived`
- 変更　UI-279　`tests/test_native_travel_journey.py::test_native_travel_actual_defect_observation`
- 変更　UI-280　`tests/test_native_travel_journey.py::test_native_travel_http_version_and_citation`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 623 件、影響候補 505 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、ACCESS-046、ACCESS-047、ACCESS-048、ACCESS-049、ACCESS-050、ACCESS-051、ACCESS-052、ACCESS-053、ACCESS-054、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、KNOW-041、KNOW-042、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、OPS-054、OPS-055、OPS-056、OPS-057、OPS-058、OPS-059、OPS-060、OPS-061、OPS-062、OPS-063、OPS-064、OPS-070、OPS-071、OPS-072、OPS-187、OPS-188、OPS-189、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-052、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、QA-002、QA-003、QA-004、QA-006、QA-008、QA-009、QA-010、QA-011、QA-012、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-022、QA-023、QA-024、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-034、QA-036、QA-037、QA-039、QA-041、QA-042、QA-043、QA-045、QA-046、QA-047、QA-048、QA-049、QA-051、QA-052、QA-054、QA-055、QA-056、QA-057、QA-058、QA-068、QA-069、QA-070、QA-071、QA-072、QA-073、QA-074、QA-075、QA-077、QA-078、QA-091、QA-092、QA-093、QA-094、QA-095、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-110、QA-111、QA-114、QA-115、QA-116、QA-117、QA-118、QA-119、QA-120、QA-121、QA-122、QA-123、QA-126、QA-127、QA-128、QA-130、QA-131、QA-132、QA-133、QA-134、QA-135、QA-136、QA-137、QA-138、QA-139、QA-140、QA-141、QA-142、QA-143、QA-144、QA-146、QA-147、QA-148、QA-149、QA-150、QA-151、QA-152、QA-154、QA-155、QA-156、QA-157、QA-158、QA-159、QA-160、QA-161、QA-162、QA-163、QA-165、QA-166、QA-167、QA-168、QA-170、QA-172、QA-173、QA-175、QA-176、QA-178、QA-179、QA-180、QA-181、QA-182、QA-183、QA-184、QA-185、QA-186、QA-187、QA-188、QA-189、QA-191、QA-192、QA-193、QA-194、QA-195、QA-196、QA-198、QA-199、QA-200、QA-202、QA-203、QA-204、QA-205、QA-206、QA-207、QA-208、QA-209、QA-210、QA-211、QA-212、QA-213、QA-214、QA-215、QA-216、QA-217、QA-218、QA-219、QA-220、QA-221、QA-222、QA-223、QA-224、QA-225、QA-226、QA-227、QA-228、QA-229、QA-230、QA-231、QA-232、QA-233、QA-234、QA-235、QA-236、QA-237、QA-238、QA-239、QA-240、QA-241、QA-242、QA-243、QA-244、QA-245、QA-246、QA-247、QA-248、QA-249、QA-250、QA-251、QA-252、QA-253、QA-254、QA-255、QA-256、QA-257、QA-258、QA-259、QA-260、QA-261、QA-262、QA-264、QA-266、QA-268、QA-270、QA-272、QA-274、QA-278、QA-280、QA-282、QA-284、QA-288、QA-292、QA-294、QA-296、QA-342、QA-356、UI-001、UI-002、UI-003、UI-034、UI-035、UI-036、UI-037、UI-052、UI-053、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-064、UI-065、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081、UI-082、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-091、UI-092、UI-093、UI-187、UI-188、UI-189、UI-190、UI-191、UI-192、UI-193、UI-195、UI-196、UI-197、UI-198、UI-199、UI-200、UI-201、UI-202、UI-203、UI-204、UI-206、UI-207、UI-208、UI-209、UI-210、UI-211、UI-212、UI-213、UI-214、UI-215、UI-216、UI-217、UI-218、UI-219、UI-220、UI-221、UI-222、UI-223、UI-224、UI-225、UI-226、UI-227、UI-228、UI-229、UI-230、UI-231、UI-232、UI-233、UI-234、UI-235、UI-236、UI-237、UI-238、UI-239、UI-240、UI-241、UI-242、UI-243、UI-244、UI-245、UI-246、UI-247、UI-248、UI-249、UI-250、UI-251、UI-252、UI-253、UI-254、UI-255、UI-256、UI-257、UI-259、UI-260、UI-261、UI-262、UI-263、UI-264、UI-265、UI-266、UI-267、UI-268、UI-269、UI-270、UI-271、UI-272、UI-273、UI-274、UI-278、UI-279、UI-280

DB移行：移行定義の差分なし

## 85959cf4f99e21c5d3f8b8502fd712a2ecd4b359

第一親：00556d2ea57d55dde2ad67f52a8321ea79819127
Gitの件名：Merge pull request #395 from tsuji-tomonori/resume-wave-20261225-following-assurance

- 変更　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 変更　ACCESS-032　`tests/test_model_authorization.py::test_model_case_coverage`
- 変更　ACCESS-049　`tests/test_model_authorization.py::test_extended_lifecycle96`
- 変更　OPS-020　`tests/test_operations.py::test_failure_categories`
- 変更　OPS-062　`tests/architecture/test_infrastructure.py::test_log_writer_runbook`
- 変更　OPS-070　`tests/architecture/test_infrastructure.py::test_resource_ownership_inventory`
- 変更　PUB-052　`tests/test_storage.py::test_catalog_pages`
- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 変更　QA-039　`tests/architecture/test_quality_gates.py::test_audit_outcomes`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-054　`tests/architecture/test_quality_gates.py::test_browser_run_inventory`
- 変更　QA-097　`tests/architecture/test_quality_gates.py::test_browser_download_diagnostics`
- 変更　QA-098　`tests/architecture/test_quality_gates.py::test_browser_fixed_asset_cache`
- 変更　QA-102　`tests/architecture/test_history_impact.py::test_implementation_requirement_reverse_history`
- 変更　QA-114　`tests/test_storage.py::test_storage_route_journey`
- 変更　QA-128　`tests/architecture/test_expanded_unit88.py::test_expanded_orchestration_unit_boundaries`
- 変更　QA-130　`tests/architecture/test_expanded_unit88.py::test_expanded_http_contract_unit_boundaries`
- 変更　QA-132　`tests/architecture/test_frontend_coverage_report.py::test_native_coverage_requires_distinct_on_measurements`
- 変更　QA-138　`tests/test_storage.py::test_paged_candidates_remaining`
- 変更　QA-157　`tests/architecture/test_portal.py::test_structured_quote_projection`
- 変更　QA-158　`tests/test_http_contracts.py::test_native_rule_http_boundaries`
- 変更　QA-162　`tests/test_http_contracts.py::test_native_layout_http_boundaries`
- 変更　QA-165　`tests/test_storage.py::test_workspace_metrics_sql_boundaries`
- 変更　QA-176　`tests/test_http_contracts.py::test_personal_draft_retry_http`
- 変更　QA-180　`tests/architecture/test_expanded_unit88.py::test_native_perf_receipt_boundaries`
- 変更　QA-188　`tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`
- 変更　QA-201　`tests/architecture/test_expanded_unit88.py::test_guide_and_download_source_unit`
- 変更　QA-202　`tests/test_storage.py::test_catalog_concurrent_snapshot_probe`
- 変更　QA-204　`tests/architecture/test_infrastructure.py::test_incident_delivery_binding`
- 変更　QA-205　`tests/architecture/test_expanded_unit88.py::test_cedar_receipt_independent_units`
- 変更　QA-207　`tests/architecture/test_expanded_unit88.py::test_storage_and_paging_receipt_unit`
- 変更　QA-209　`tests/architecture/test_expanded_unit88.py::test_browser_observer_release_independent_unit`
- 変更　QA-222　`tests/architecture/test_expanded_unit88.py::test_core_capture_independent_unit`
- 変更　QA-223　`tests/architecture/test_expanded_unit88.py::test_capacity_inventory_independent_unit`
- 変更　QA-225　`tests/architecture/test_expanded_unit88.py::test_scale_and_log_inventory_independent_unit`
- 変更　QA-228　`tests/test_native_table_editor.py::test_native_table_export_display_contract`
- 変更　QA-231　`tests/architecture/test_expanded_unit88.py::test_native_browser_runner_independent_unit`
- 変更　QA-272　`tests/architecture/test_pyodide_runner_unit.py::test_native_data_model_package_import_contract`
- 変更　QA-276　`tests/architecture/test_browser_python_trace.py::test_guide_capture_producer_boundary`
- 変更　QA-288　`tests/architecture/test_browser_python_trace.py::test_guide_capture_rejoins_same_source`
- 追加　QA-298　`tests/architecture/test_input_inventory.py::test_native_optional_tool_required_fields`
- 追加　QA-302　`tests/architecture/test_screen_routes99.py::test_screen_route_complete_index`
- 追加　QA-304　`tests/architecture/test_guide_associations_unit.py::test_split_guide_range_evidence`
- 追加　QA-306　`tests/architecture/test_input_inventory.py::test_native_conditional_action_inputs`
- 追加　QA-308　`tests/test_model_authorization.py::test_approval_and_shelf_current_authority_handoff`
- 追加　QA-310　`tests/architecture/test_history_impact.py::test_pr_dependency_change_and_current_history_scope`
- 追加　QA-314　`tests/test_governance.py::test_profile_read_and_parallel_invitation_boundary`
- 追加　QA-316　`tests/architecture/test_input_inventory.py::test_native_grid_action_and_loss_inputs`
- 追加　QA-318　`tests/architecture/test_screen_routes99.py::test_review_action_receipt`
- 追加　QA-320　`tests/test_http_contracts.py::test_decision_boolean_input_contract`
- 追加　QA-322　`tests/test_http_contracts.py::test_reading_policy_and_fact_boolean_contract`
- 追加　QA-326　`tests/test_native_grid.py::test_native_grid189_accessibility_scroll_acceptance`
- 追加　QA-328　`tests/test_native_spreadsheets.py::test_native_previous_revision_recovery_boundary`
- 追加　QA-330　`tests/architecture/test_input_inventory.py::test_native_axis_sheet_and_discard_action_contract`
- 追加　QA-332　`tests/architecture/test_screen_routes99.py::test_inquiry_action_receipt`
- 追加　QA-334　`tests/architecture/test_screen_routes99.py::test_dashboard_action_receipt`
- 追加　QA-336　`tests/architecture/test_input_inventory.py::test_native_value_filter_and_sort_action_inputs`
- 追加　QA-338　`tests/architecture/test_screen_routes99.py::test_screen_complete_gate`
- 追加　QA-340　`tests/test_native_spreadsheets.py::test_native_incomplete_revision_read_boundary`
- 追加　QA-344　`tests/test_native_capacity.py::test_native_data_model_business_routes`
- 追加　QA-346　`tests/architecture/test_expanded_unit88.py::test_operations96_receipt_facts`
- 追加　QA-348　`tests/test_approval_graph.py::test_layered_unknown_assignee_preserves_pending`
- 追加　QA-350　`tests/test_native_spreadsheets.py::test_native_spreadsheet_markdown_line_break_roundtrip`
- 追加　QA-352　`tests/test_native_spreadsheets.py::test_native_managed_table_explicit_removal`
- 追加　QA-358　`tests/architecture/test_input_inventory.py::test_native_style_chart_print_action_inputs`
- 追加　QA-360　`tests/architecture/test_mutation_runner_unit.py::test_mutation_anchor_preflight`
- 追加　QA-362　`tests/architecture/test_pyodide_runner_unit.py::test_native_cell_calculation_timer_contract`
- 追加　QA-364　`tests/test_governance.py::test_contact_profile_final_snapshot`
- 追加　QA-366　`tests/test_http_contracts.py::test_integer_body_contract`
- 追加　QA-368　`tests/architecture/test_portal.py::test_guide_target_red_pixels`
- 追加　QA-370　`tests/test_storage.py::test_storage_duplicate_call_sites`
- 追加　QA-372　`tests/test_operations.py::test_incident_recorded_identifiers_only`
- 追加　QA-374　`tests/test_storage.py::test_group_menu_read_current_authorization`
- 追加　QA-376　`tests/architecture/test_infrastructure.py::test_synthetic_origin_secret_binding`
- 追加　QA-378　`tests/test_capacity.py::test_capacity_tag_shape`
- 追加　QA-382　`tests/test_spreadsheet_chart.py::test_horizontal_chart_long_category_layout_and_export`
- 追加　QA-384　`tests/architecture/test_portal.py::test_existing_writer_link_edit_contract`
- 追加　QA-388　`tests/architecture/test_design_docs.py::test_paging_receipts_are_required`
- 追加　QA-390　`tests/test_operations.py::test_lambda_untyped_log_source_boundary`
- 追加　QA-392　`tests/test_http_contracts.py::test_openapi_attachment_header_contract`
- 追加　QA-394　`tests/architecture/test_history_impact.py::test_observed_session_and_field_history_boundaries`
- 追加　QA-408　`tests/architecture/test_quality_gates.py::test_browser_dependency_preflight`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`
- 変更　UI-058　`tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions`
- 変更　UI-087　`tests/architecture/test_editor_limits.py::test_direct_editor_input_contract`
- 変更　UI-226　`tests/test_native_spreadsheets.py::test_native_chart_version_and_placement_http`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 465 件、影響候補 510 条件、未追跡 2 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、ACCESS-046、ACCESS-047、ACCESS-048、ACCESS-049、ACCESS-050、ACCESS-051、ACCESS-052、ACCESS-053、ACCESS-054、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、KNOW-041、KNOW-042、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、OPS-054、OPS-055、OPS-056、OPS-057、OPS-058、OPS-059、OPS-060、OPS-061、OPS-062、OPS-063、OPS-064、OPS-070、OPS-071、OPS-072、OPS-187、OPS-188、OPS-189、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-052、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、QA-002、QA-003、QA-004、QA-006、QA-008、QA-009、QA-010、QA-011、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-034、QA-037、QA-039、QA-041、QA-042、QA-045、QA-046、QA-047、QA-048、QA-049、QA-051、QA-054、QA-057、QA-068、QA-069、QA-070、QA-071、QA-072、QA-073、QA-074、QA-075、QA-077、QA-078、QA-091、QA-092、QA-093、QA-094、QA-095、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-110、QA-114、QA-115、QA-116、QA-118、QA-119、QA-120、QA-121、QA-122、QA-126、QA-127、QA-128、QA-130、QA-132、QA-133、QA-135、QA-137、QA-138、QA-140、QA-141、QA-142、QA-143、QA-144、QA-146、QA-147、QA-148、QA-149、QA-150、QA-151、QA-152、QA-154、QA-155、QA-156、QA-157、QA-158、QA-159、QA-160、QA-161、QA-162、QA-163、QA-165、QA-166、QA-167、QA-168、QA-169、QA-170、QA-172、QA-173、QA-176、QA-178、QA-179、QA-180、QA-181、QA-182、QA-184、QA-185、QA-186、QA-187、QA-188、QA-191、QA-194、QA-195、QA-196、QA-198、QA-199、QA-200、QA-201、QA-202、QA-203、QA-204、QA-205、QA-206、QA-207、QA-208、QA-209、QA-210、QA-211、QA-212、QA-213、QA-215、QA-216、QA-218、QA-220、QA-222、QA-223、QA-224、QA-225、QA-226、QA-227、QA-228、QA-229、QA-230、QA-231、QA-232、QA-233、QA-234、QA-235、QA-237、QA-238、QA-239、QA-240、QA-242、QA-243、QA-244、QA-245、QA-246、QA-247、QA-248、QA-249、QA-250、QA-252、QA-253、QA-254、QA-255、QA-256、QA-257、QA-258、QA-259、QA-260、QA-261、QA-262、QA-264、QA-266、QA-268、QA-270、QA-272、QA-274、QA-276、QA-278、QA-280、QA-282、QA-284、QA-288、QA-294、QA-296、QA-298、QA-302、QA-304、QA-306、QA-308、QA-310、QA-314、QA-316、QA-318、QA-320、QA-322、QA-326、QA-328、QA-330、QA-332、QA-334、QA-336、QA-338、QA-340、QA-342、QA-344、QA-346、QA-348、QA-350、QA-352、QA-356、QA-358、QA-360、QA-362、QA-364、QA-366、QA-368、QA-370、QA-372、QA-374、QA-376、QA-378、QA-382、QA-384、QA-388、QA-390、QA-392、QA-394、QA-408、UI-001、UI-002、UI-003、UI-034、UI-036、UI-037、UI-052、UI-053、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-092、UI-093、UI-187、UI-188、UI-190、UI-191、UI-192、UI-193、UI-195、UI-196、UI-197、UI-198、UI-199、UI-200、UI-201、UI-202、UI-203、UI-204、UI-206、UI-207、UI-208、UI-209、UI-210、UI-211、UI-212、UI-213、UI-214、UI-215、UI-216、UI-217、UI-218、UI-219、UI-220、UI-221、UI-222、UI-223、UI-224、UI-225、UI-226、UI-227、UI-228、UI-229、UI-230、UI-231、UI-232、UI-233、UI-234、UI-235、UI-236、UI-237、UI-238、UI-239、UI-240、UI-241、UI-242、UI-243、UI-244、UI-245、UI-246、UI-247、UI-248、UI-249、UI-250、UI-251、UI-252、UI-254、UI-255、UI-256、UI-257、UI-259、UI-260、UI-261、UI-262、UI-263、UI-264、UI-265、UI-267、UI-268、UI-269、UI-270、UI-273、UI-274、UI-278、UI-279、UI-280

DB移行：移行定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装が変更
- 対象定義　参照実装：当時の明示対応
- 当時の明示対応　ACCESS-001　`tests/test_operations.py::test_browser_session_exchange`

## f9499412025758e6ef3f1d4407e13d0e7fe0c4f7

第一親：85959cf4f99e21c5d3f8b8502fd712a2ecd4b359
Gitの件名：Merge pull request #403 from tsuji-tomonori/issue-186-spreadsheet-completion

- 変更　OPS-041　`tests/test_operations.py::test_production_receipt`
- 変更　OPS-060　`tests/test_operations.py::test_approval_graph_rollout_floor`
- 変更　PUB-194　`tests/test_native_spreadsheets.py::test_native_spreadsheet_production_flag_denied`
- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 変更　QA-050　`tests/architecture/test_infrastructure.py::test_infra_in_process`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-127　`tests/test_http_contracts.py::test_native_workbook_http_boundaries`
- 変更　QA-132　`tests/architecture/test_frontend_coverage_report.py::test_native_coverage_requires_distinct_on_measurements`
- 変更　QA-137　`tests/test_native_grid.py::test_native_grid_paste_limits`
- 変更　QA-168　`tests/test_tabular_import_contract.py::test_tabular_import_contract`
- 変更　QA-176　`tests/test_http_contracts.py::test_personal_draft_retry_http`
- 変更　QA-179　`tests/test_native_review.py::test_native_review_independent_boundaries`
- 変更　QA-180　`tests/architecture/test_expanded_unit88.py::test_native_perf_receipt_boundaries`
- 変更　QA-211　`tests/architecture/test_expanded_unit88.py::test_native_distribution_guide_unit`
- 変更　QA-213　`tests/architecture/test_expanded_unit88.py::test_lifecycle_rollout_types_unit`
- 変更　QA-229　`tests/architecture/test_expanded_unit88.py::test_native_coverage_collection_unit`
- 変更　QA-231　`tests/architecture/test_expanded_unit88.py::test_native_browser_runner_independent_unit`
- 変更　QA-239　`tests/architecture/test_pyodide_runner_unit.py::test_pyodide_runner_independent_unit`
- 変更　QA-250　`tests/test_native_grid.py::test_native_grid189_keyboard_axis_acceptance`
- 変更　QA-306　`tests/architecture/test_input_inventory.py::test_native_conditional_action_inputs`
- 変更　QA-344　`tests/test_native_capacity.py::test_native_data_model_business_routes`
- 変更　QA-362　`tests/architecture/test_pyodide_runner_unit.py::test_native_cell_calculation_timer_contract`
- 追加　QA-409　`tests/architecture/test_guide_associations_unit.py::test_managed_removal_guide_unit`
- 追加　QA-411　`tests/test_native_capacity.py::test_native_capacity_incremental_edits`
- 変更　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`
- 変更　UI-203　`tests/test_spreadsheet_formula.py::test_formula_resource_and_boundary_limits`
- 変更　UI-204　`tests/test_native_spreadsheets.py::test_native_managed_formula_authoritative_http`
- 変更　UI-207　`tests/test_spreadsheet_functions.py::test_function_extended_lookup_comparisons_subtotal_limits`
- 変更　UI-210　`tests/test_native_spreadsheets.py::test_native_value_schema_contract`
- 変更　UI-216　`tests/test_spreadsheet_pivot.py::test_pivot_typed_hierarchy_totals_and_ratios`
- 変更　UI-222　`tests/test_spreadsheet_chart.py::test_chart_pivot_filter_updates_exact_series_and_drawn_points`
- 変更　UI-233　`tests/test_native_spreadsheets.py::test_native_derivation_digest_fixed_and_tamper_rejected`
- 変更　UI-241　`tests/test_native_rules.py::test_native_rule_invalid_combinations_and_formula_fail_closed`
- 変更　UI-245　`tests/test_native_sheets.py::test_native_sheet_formula_cross_references`
- 変更　UI-253　`tests/test_spreadsheet_import.py::test_spreadsheet_import_csv_encodings_typed_literals`
- 変更　UI-254　`tests/test_spreadsheet_import.py::test_spreadsheet_import_xlsx_styles_formula_and_loss`
- 変更　UI-255　`tests/test_spreadsheet_import.py::test_spreadsheet_import_security_bounds_and_no_unknown_cache`
- 変更　UI-266　`tests/test_native_capacity.py::test_native_capacity_shared_contract_and_candidate`
- 変更　UI-267　`tests/test_native_capacity.py::test_native_capacity_backend_schema_and_storage`
- 変更　UI-270　`tests/test_native_capacity.py::test_native_capacity_pivot_chart_and_import_boundaries`
- 変更　UI-271　`tests/test_native_capacity.py::test_native_capacity_browser_fixture_exact`
- 変更　UI-272　`tests/test_native_capacity.py::test_native_capacity_idempotent_personal_retry`
- 変更　UI-274　`tests/test_native_capacity.py::test_native_capacity_syntax_cache_equivalence`
- 変更　UI-276　`tests/test_native_travel_journey.py::test_native_travel_receipt_mutants`
- 変更　UI-277　`tests/test_native_travel_journey.py::test_native_travel_receipt_missing_and_device`
- 変更　UI-278　`tests/test_native_travel_journey.py::test_native_travel_real_grid_and_derived`
- 変更　UI-279　`tests/test_native_travel_journey.py::test_native_travel_actual_defect_observation`
- 変更　UI-280　`tests/test_native_travel_journey.py::test_native_travel_http_version_and_citation`
- 追加　UI-281　`tests/test_native_capacity.py::test_native_capacity_page_selection`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 199 件、影響候補 404 条件、未追跡 4 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、ACCESS-046、ACCESS-047、ACCESS-048、ACCESS-049、ACCESS-050、ACCESS-051、ACCESS-052、ACCESS-053、ACCESS-054、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、KNOW-041、KNOW-042、OPS-007、OPS-017、OPS-018、OPS-030、OPS-041、OPS-042、OPS-045、OPS-049、OPS-050、OPS-052、OPS-053、OPS-057、OPS-060、OPS-070、OPS-187、OPS-188、OPS-189、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-052、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、QA-002、QA-003、QA-006、QA-008、QA-009、QA-010、QA-011、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-041、QA-042、QA-045、QA-047、QA-049、QA-050、QA-051、QA-054、QA-057、QA-069、QA-070、QA-071、QA-072、QA-073、QA-074、QA-075、QA-077、QA-078、QA-092、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-114、QA-116、QA-120、QA-126、QA-127、QA-128、QA-130、QA-132、QA-133、QA-135、QA-137、QA-142、QA-144、QA-146、QA-147、QA-150、QA-155、QA-156、QA-157、QA-158、QA-159、QA-160、QA-162、QA-166、QA-168、QA-170、QA-172、QA-173、QA-176、QA-178、QA-179、QA-180、QA-181、QA-182、QA-184、QA-185、QA-186、QA-187、QA-188、QA-191、QA-194、QA-195、QA-196、QA-199、QA-208、QA-211、QA-212、QA-213、QA-216、QA-218、QA-220、QA-222、QA-223、QA-224、QA-225、QA-226、QA-227、QA-229、QA-230、QA-231、QA-232、QA-235、QA-237、QA-239、QA-242、QA-243、QA-245、QA-246、QA-247、QA-248、QA-250、QA-252、QA-253、QA-255、QA-256、QA-257、QA-259、QA-260、QA-261、QA-262、QA-264、QA-268、QA-274、QA-276、QA-278、QA-280、QA-284、QA-288、QA-294、QA-296、QA-298、QA-304、QA-306、QA-326、QA-328、QA-336、QA-340、QA-342、QA-344、QA-350、QA-352、QA-356、QA-358、QA-360、QA-362、QA-368、QA-382、QA-384、QA-392、QA-409、QA-411、UI-001、UI-002、UI-003、UI-034、UI-036、UI-037、UI-052、UI-053、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-092、UI-093、UI-191、UI-192、UI-193、UI-195、UI-196、UI-197、UI-198、UI-199、UI-200、UI-201、UI-202、UI-203、UI-204、UI-206、UI-207、UI-208、UI-209、UI-210、UI-211、UI-212、UI-213、UI-214、UI-215、UI-216、UI-217、UI-218、UI-219、UI-220、UI-221、UI-222、UI-223、UI-224、UI-225、UI-226、UI-227、UI-228、UI-229、UI-230、UI-231、UI-232、UI-233、UI-234、UI-235、UI-236、UI-237、UI-238、UI-239、UI-240、UI-241、UI-242、UI-243、UI-244、UI-245、UI-246、UI-247、UI-248、UI-249、UI-250、UI-251、UI-252、UI-253、UI-254、UI-255、UI-256、UI-257、UI-258、UI-259、UI-260、UI-261、UI-262、UI-263、UI-264、UI-265、UI-266、UI-267、UI-268、UI-269、UI-270、UI-271、UI-272、UI-273、UI-274、UI-276、UI-277、UI-278、UI-279、UI-280、UI-281

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## de76f6ef5b339d5de45ec979603cee791c8fbb67

第一親：f9499412025758e6ef3f1d4407e13d0e7fe0c4f7
Gitの件名：Merge pull request #402 from tsuji-tomonori/resume-wave-20261227-remaining-acceptance

- 変更　PUB-052　`tests/test_storage.py::test_catalog_pages`
- 変更　QA-023　`tests/architecture/test_quality_gates.py::test_policy_provenance`
- 変更　QA-102　`tests/architecture/test_history_impact.py::test_implementation_requirement_reverse_history`
- 変更　QA-103　`tests/architecture/test_history_impact.py::test_pr_impact_declaration`
- 変更　QA-125　`tests/architecture/test_screen_routes99.py::test_reader_journey_receipt`
- 変更　QA-165　`tests/test_storage.py::test_workspace_metrics_sql_boundaries`
- 変更　QA-175　`tests/architecture/test_expanded_unit88.py::test_catalog_independent_unit88`
- 変更　QA-186　`tests/architecture/test_expanded_unit88.py::test_spreadsheet_storage_contract_unit`
- 変更　QA-188　`tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`
- 変更　QA-202　`tests/test_storage.py::test_catalog_concurrent_snapshot_probe`
- 変更　QA-207　`tests/architecture/test_expanded_unit88.py::test_storage_and_paging_receipt_unit`
- 変更　QA-240　`tests/architecture/test_screen_routes99.py::test_browser_matrix_receipt_contract`
- 変更　QA-249　`tests/architecture/test_compatibility_tools_guard.py::test_compatibility_tools_receipt_guard`
- 変更　QA-388　`tests/architecture/test_design_docs.py::test_paging_receipts_are_required`
- 変更　UI-090　`tests/architecture/test_input_inventory.py::test_input_inventory_matches_declarations`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 111 件、影響候補 382 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、ACCESS-046、ACCESS-047、ACCESS-048、ACCESS-049、ACCESS-050、ACCESS-051、ACCESS-052、ACCESS-053、ACCESS-054、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、KNOW-041、KNOW-042、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、OPS-054、OPS-055、OPS-056、OPS-057、OPS-058、OPS-059、OPS-060、OPS-061、OPS-062、OPS-063、OPS-064、OPS-070、OPS-071、OPS-072、OPS-187、OPS-188、OPS-189、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-052、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、QA-004、QA-006、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-037、QA-039、QA-045、QA-046、QA-047、QA-049、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、QA-077、QA-078、QA-091、QA-093、QA-094、QA-095、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-114、QA-115、QA-118、QA-119、QA-120、QA-121、QA-122、QA-125、QA-126、QA-127、QA-128、QA-132、QA-133、QA-135、QA-136、QA-138、QA-139、QA-140、QA-141、QA-144、QA-146、QA-147、QA-148、QA-149、QA-150、QA-152、QA-154、QA-155、QA-156、QA-157、QA-158、QA-159、QA-160、QA-161、QA-162、QA-165、QA-166、QA-167、QA-168、QA-169、QA-170、QA-172、QA-173、QA-175、QA-176、QA-178、QA-182、QA-185、QA-186、QA-187、QA-188、QA-195、QA-196、QA-198、QA-199、QA-200、QA-202、QA-203、QA-207、QA-209、QA-210、QA-211、QA-212、QA-213、QA-214、QA-216、QA-220、QA-222、QA-225、QA-226、QA-227、QA-229、QA-230、QA-231、QA-233、QA-234、QA-237、QA-238、QA-240、QA-243、QA-244、QA-245、QA-246、QA-247、QA-249、QA-250、QA-252、QA-253、QA-254、QA-255、QA-256、QA-259、QA-260、QA-261、QA-262、QA-264、QA-268、QA-274、QA-276、QA-280、QA-284、QA-288、QA-294、QA-296、QA-302、QA-304、QA-306、QA-308、QA-310、QA-314、QA-320、QA-322、QA-326、QA-328、QA-338、QA-340、QA-342、QA-348、QA-352、QA-356、QA-364、QA-366、QA-368、QA-370、QA-374、QA-376、QA-384、QA-388、QA-392、QA-409、UI-001、UI-002、UI-003、UI-034、UI-036、UI-037、UI-052、UI-053、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081、UI-082、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-092、UI-093、UI-204、UI-209、UI-214、UI-221、UI-226、UI-229、UI-230、UI-231、UI-233、UI-235、UI-236、UI-237、UI-240、UI-248、UI-272、UI-280

DB移行：移行定義の差分なし

## a54e711299281affb60a7b81fea4ebce5d4c95aa

第一親：de76f6ef5b339d5de45ec979603cee791c8fbb67
Gitの件名：Merge pull request #405 from tsuji-tomonori/resume-wave-20261228-safe-activation

- 変更　OPS-012　`tests/architecture/test_distribution.py::test_lambda_sources`
- 変更　OPS-016　`tests/test_storage.py::test_lifecycle_cleanup`
- 変更　OPS-060　`tests/test_operations.py::test_approval_graph_rollout_floor`
- 変更　OPS-187　`tests/test_native_spreadsheet_floor.py::test_joint_native_floor_stages`
- 変更　PUB-194　`tests/test_native_spreadsheets.py::test_native_spreadsheet_production_flag_denied`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-050　`tests/architecture/test_infrastructure.py::test_infra_in_process`
- 変更　QA-249　`tests/architecture/test_compatibility_tools_guard.py::test_compatibility_tools_receipt_guard`
- 追加　QA-413　`tests/architecture/test_feature_receipt_contract.py::test_feature_receipt_contract`
- 追加　QA-416　`tests/test_storage.py::test_cleanup_preflight_and_restart`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 64 件、影響候補 173 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、ACCESS-046、ACCESS-047、ACCESS-048、ACCESS-049、ACCESS-050、ACCESS-051、ACCESS-052、ACCESS-053、ACCESS-054、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、KNOW-041、KNOW-042、OPS-012、OPS-016、OPS-049、OPS-057、OPS-060、OPS-070、OPS-187、OPS-188、OPS-189、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-052、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、QA-006、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-030、QA-031、QA-032、QA-042、QA-045、QA-049、QA-050、QA-051、QA-054、QA-069、QA-073、QA-100、QA-101、QA-102、QA-103、QA-114、QA-126、QA-128、QA-135、QA-146、QA-147、QA-150、QA-159、QA-166、QA-170、QA-178、QA-186、QA-188、QA-191、QA-195、QA-208、QA-211、QA-213、QA-222、QA-223、QA-226、QA-235、QA-237、QA-245、QA-247、QA-248、QA-249、QA-256、QA-257、QA-259、QA-276、QA-288、QA-304、QA-360、QA-384、QA-413、QA-416、UI-002、UI-034、UI-058、UI-060

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## 35aa1f709a04da80b28cc4e8b27a719673123958

第一親：a54e711299281affb60a7b81fea4ebce5d4c95aa
Gitの件名：Merge pull request #406 from tsuji-tomonori/issue-186-native-release-proof

- 変更　ACCESS-018　`tests/architecture/test_infrastructure.py::test_http_routes_require_jwt`
- 変更　ACCESS-019　`tests/architecture/test_infrastructure.py::test_portal_origins`
- 変更　OPS-001　`tests/architecture/test_infrastructure.py::test_individual_rollback`
- 変更　OPS-010　`tests/architecture/test_infrastructure.py::test_releases_and_errors`
- 変更　OPS-011　`tests/architecture/test_infrastructure.py::test_durable_storage`
- 変更　OPS-039　`tests/test_operations.py::test_alias_source_history`
- 変更　OPS-040　`tests/architecture/test_infrastructure.py::test_bucket_protection`
- 変更　OPS-044　`tests/architecture/test_infrastructure.py::test_crypto_inventory`
- 変更　OPS-049　`tests/architecture/test_infrastructure.py::test_stack_capacity`
- 変更　OPS-050　`tests/architecture/test_infrastructure.py::test_isolated_recovery`
- 変更　OPS-054　`tests/architecture/test_infrastructure.py::test_capacity_substitution_dependencies`
- 変更　OPS-056　`tests/architecture/test_infrastructure.py::test_log_inventory_routes`
- 変更　OPS-062　`tests/architecture/test_infrastructure.py::test_log_writer_runbook`
- 変更　OPS-064　`tests/architecture/test_infrastructure.py::test_synthetic_lifecycle_plan`
- 変更　OPS-070　`tests/architecture/test_infrastructure.py::test_resource_ownership_inventory`
- 変更　OPS-071　`tests/architecture/test_infrastructure.py::test_capacity_asset_manifest`
- 追加　OPS-190　`tests/test_native_spreadsheet_floor.py::test_native_release_and_continuation`
- 変更　QA-050　`tests/architecture/test_infrastructure.py::test_infra_in_process`
- 変更　QA-114　`tests/test_storage.py::test_storage_route_journey`
- 変更　QA-146　`tests/architecture/test_infrastructure.py::test_synthetic_redelivery_contract`
- 変更　QA-199　`tests/architecture/test_expanded_unit88.py::test_alias_auth_lifecycle_unit`
- 変更　QA-204　`tests/architecture/test_infrastructure.py::test_incident_delivery_binding`
- 変更　QA-206　`tests/architecture/test_infrastructure.py::test_synthetic_partial_batch_contract`
- 変更　QA-208　`tests/architecture/test_infrastructure.py::test_capacity_asset_bucket_scope`
- 変更　QA-213　`tests/architecture/test_expanded_unit88.py::test_lifecycle_rollout_types_unit`
- 変更　QA-220　`tests/architecture/test_infrastructure.py::test_recovery_checkpoint_integrity`
- 変更　QA-253　`tests/architecture/test_infrastructure.py::test_recovery_cli_independent_record`
- 変更　QA-266　`tests/architecture/test_infrastructure.py::test_synthetic_entry_worker_binding`
- 変更　QA-376　`tests/architecture/test_infrastructure.py::test_synthetic_origin_secret_binding`
- 変更　QA-416　`tests/test_storage.py::test_cleanup_preflight_and_restart`
- 変更　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 30 件、影響候補 181 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-018、ACCESS-019、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-028、ACCESS-032、ACCESS-035、ACCESS-042、ACCESS-043、ACCESS-050、ACCESS-052、KNOW-005、KNOW-042、OPS-001、OPS-010、OPS-011、OPS-016、OPS-030、OPS-039、OPS-040、OPS-044、OPS-045、OPS-049、OPS-050、OPS-052、OPS-053、OPS-054、OPS-056、OPS-057、OPS-060、OPS-062、OPS-064、OPS-070、OPS-071、OPS-187、OPS-188、OPS-189、OPS-190、PUB-001、PUB-036、PUB-039、PUB-048、PUB-194、QA-004、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-049、QA-050、QA-051、QA-054、QA-057、QA-069、QA-071、QA-073、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-114、QA-115、QA-126、QA-128、QA-132、QA-135、QA-144、QA-146、QA-147、QA-150、QA-157、QA-159、QA-160、QA-166、QA-170、QA-178、QA-191、QA-195、QA-196、QA-199、QA-204、QA-206、QA-207、QA-208、QA-209、QA-211、QA-213、QA-220、QA-222、QA-223、QA-226、QA-227、QA-229、QA-231、QA-233、QA-235、QA-237、QA-245、QA-246、QA-247、QA-248、QA-250、QA-253、QA-256、QA-257、QA-259、QA-260、QA-264、QA-266、QA-268、QA-276、QA-280、QA-288、QA-302、QA-304、QA-306、QA-326、QA-338、QA-356、QA-360、QA-368、QA-376、QA-384、QA-409、QA-416、UI-002、UI-003、UI-034、UI-036、UI-037、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077、UI-080、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-092、UI-093

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## 823c7de933cb8f31db721daf7339f424f58f0b1f

第一親：35aa1f709a04da80b28cc4e8b27a719673123958
Gitの件名：Merge pull request #407 from tsuji-tomonori/resume-wave-20261228-history-impact

- 変更　PUB-052　`tests/test_storage.py::test_catalog_pages`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-102　`tests/architecture/test_history_impact.py::test_implementation_requirement_reverse_history`
- 変更　QA-132　`tests/architecture/test_frontend_coverage_report.py::test_native_coverage_requires_distinct_on_measurements`
- 変更　QA-165　`tests/test_storage.py::test_workspace_metrics_sql_boundaries`
- 変更　QA-175　`tests/architecture/test_expanded_unit88.py::test_catalog_independent_unit88`
- 変更　QA-203　`tests/architecture/test_screen_routes99.py::test_screen_receipt_unit_exclusions`
- 変更　QA-209　`tests/architecture/test_expanded_unit88.py::test_browser_observer_release_independent_unit`
- 変更　QA-302　`tests/architecture/test_screen_routes99.py::test_screen_route_complete_index`
- 変更　QA-306　`tests/architecture/test_input_inventory.py::test_native_conditional_action_inputs`
- 変更　QA-338　`tests/architecture/test_screen_routes99.py::test_screen_complete_gate`
- 変更　UI-255　`tests/test_spreadsheet_import.py::test_spreadsheet_import_security_bounds_and_no_unknown_cache`
- 変更　UI-258　`tests/test_spreadsheet_import.py::test_spreadsheet_import_fixture_exact`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 105 件、影響候補 378 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、ACCESS-046、ACCESS-047、ACCESS-048、ACCESS-049、ACCESS-050、ACCESS-051、ACCESS-052、ACCESS-053、ACCESS-054、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、KNOW-041、KNOW-042、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、OPS-054、OPS-055、OPS-056、OPS-057、OPS-058、OPS-059、OPS-060、OPS-061、OPS-062、OPS-063、OPS-064、OPS-070、OPS-071、OPS-072、OPS-187、OPS-188、OPS-189、OPS-190、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-052、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、QA-004、QA-006、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-039、QA-045、QA-046、QA-047、QA-049、QA-050、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、QA-077、QA-078、QA-091、QA-093、QA-094、QA-095、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-114、QA-115、QA-118、QA-119、QA-120、QA-121、QA-122、QA-126、QA-127、QA-128、QA-132、QA-133、QA-135、QA-136、QA-138、QA-139、QA-140、QA-141、QA-144、QA-146、QA-147、QA-148、QA-149、QA-150、QA-152、QA-154、QA-155、QA-156、QA-157、QA-158、QA-159、QA-160、QA-161、QA-162、QA-165、QA-166、QA-167、QA-168、QA-169、QA-170、QA-172、QA-173、QA-175、QA-176、QA-178、QA-182、QA-185、QA-187、QA-188、QA-195、QA-196、QA-198、QA-199、QA-200、QA-202、QA-203、QA-207、QA-209、QA-210、QA-211、QA-212、QA-213、QA-214、QA-216、QA-220、QA-222、QA-225、QA-226、QA-227、QA-229、QA-230、QA-231、QA-232、QA-233、QA-234、QA-237、QA-238、QA-239、QA-240、QA-243、QA-244、QA-245、QA-246、QA-247、QA-249、QA-250、QA-252、QA-253、QA-254、QA-255、QA-256、QA-259、QA-260、QA-261、QA-262、QA-264、QA-268、QA-274、QA-276、QA-280、QA-284、QA-288、QA-294、QA-296、QA-302、QA-304、QA-306、QA-308、QA-314、QA-320、QA-322、QA-326、QA-328、QA-338、QA-340、QA-342、QA-348、QA-352、QA-356、QA-364、QA-366、QA-368、QA-370、QA-374、QA-376、QA-384、QA-392、QA-409、QA-413、QA-416、UI-002、UI-003、UI-034、UI-036、UI-037、UI-053、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-071、UI-072、UI-073、UI-075、UI-076、UI-077、UI-078、UI-080、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-091、UI-092、UI-093、UI-204、UI-209、UI-214、UI-221、UI-226、UI-229、UI-230、UI-231、UI-233、UI-235、UI-236、UI-237、UI-240、UI-248、UI-255、UI-258、UI-272、UI-280

DB移行：移行定義の差分なし

## 3ebf553443e054d9ecaad4f0152396fb646d67ed

第一親：823c7de933cb8f31db721daf7339f424f58f0b1f
Gitの件名：Merge pull request #404 from tsuji-tomonori/issue-186-register-spreadsheet-reader

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 32 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-018、ACCESS-019、OPS-001、OPS-010、OPS-011、OPS-040、OPS-041、OPS-044、OPS-049、OPS-050、OPS-054、OPS-056、OPS-060、OPS-062、OPS-064、OPS-070、OPS-071、OPS-187、OPS-190、QA-050、QA-126、QA-146、QA-150、QA-199、QA-204、QA-206、QA-213、QA-220、QA-249、QA-253、QA-266、QA-376

## 8ce8f0b0cc690557e84f923f7a19f0e5d0de961e

第一親：3ebf553443e054d9ecaad4f0152396fb646d67ed
Gitの件名：Merge pull request #409 from tsuji-tomonori/issue-186-enable-native-spreadsheets

受入テスト定義の変更なし

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 31 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-018、ACCESS-019、OPS-001、OPS-010、OPS-011、OPS-040、OPS-041、OPS-044、OPS-049、OPS-050、OPS-054、OPS-056、OPS-060、OPS-062、OPS-064、OPS-070、OPS-071、OPS-187、OPS-190、QA-050、QA-126、QA-146、QA-150、QA-199、QA-204、QA-206、QA-213、QA-220、QA-253、QA-266、QA-376

## 17d0ba1c282581268cf57b45390ffd2e469ea5b4

第一親：8ce8f0b0cc690557e84f923f7a19f0e5d0de961e
Gitの件名：Merge pull request #408 from tsuji-tomonori/resume-wave-20261228-obligations-guide-coverage

- 変更　PUB-052　`tests/test_storage.py::test_catalog_pages`
- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 変更　QA-026　`tests/architecture/test_quality_gates.py::test_archive_recovery`
- 変更　QA-075　`tests/architecture/test_quality_gates.py::test_provenance_coverage_archive_rechecks_receipt`
- 変更　QA-103　`tests/architecture/test_history_impact.py::test_pr_impact_declaration`
- 変更　QA-128　`tests/architecture/test_expanded_unit88.py::test_expanded_orchestration_unit_boundaries`
- 変更　QA-129　`tests/architecture/test_screen_routes99.py::test_writer_journey_receipt`
- 変更　QA-150　`tests/architecture/test_quality_gates.py::test_raw_evidence_inputs_match_verified_producers`
- 変更　QA-175　`tests/architecture/test_expanded_unit88.py::test_catalog_independent_unit88`
- 変更　QA-207　`tests/architecture/test_expanded_unit88.py::test_storage_and_paging_receipt_unit`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 50 件、影響候補 141 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-023、ACCESS-024、ACCESS-028、ACCESS-035、ACCESS-042、ACCESS-043、KNOW-005、KNOW-042、OPS-030、OPS-045、OPS-053、OPS-060、PUB-001、PUB-035、PUB-036、PUB-039、PUB-048、PUB-052、QA-004、QA-006、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-031、QA-032、QA-039、QA-045、QA-046、QA-051、QA-054、QA-057、QA-069、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-100、QA-102、QA-103、QA-114、QA-115、QA-126、QA-128、QA-129、QA-132、QA-136、QA-139、QA-147、QA-148、QA-150、QA-157、QA-159、QA-160、QA-165、QA-166、QA-167、QA-170、QA-175、QA-178、QA-195、QA-196、QA-203、QA-207、QA-209、QA-211、QA-212、QA-213、QA-222、QA-226、QA-229、QA-231、QA-233、QA-240、QA-244、QA-245、QA-246、QA-247、QA-250、QA-254、QA-256、QA-259、QA-264、QA-268、QA-276、QA-288、QA-302、QA-304、QA-306、QA-326、QA-338、QA-348、QA-356、QA-368、QA-370、QA-384、QA-388、QA-409、UI-002、UI-003、UI-034、UI-036、UI-037、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077、UI-080、UI-082、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-092、UI-093

DB移行：移行定義の差分なし

## 01a90e3a99993ae85152e5e38a2556f8d72a2677

第一親：17d0ba1c282581268cf57b45390ffd2e469ea5b4
Gitの件名：Merge pull request #435 from tsuji-tomonori/resume-wave-20261228-portal-native-recovery-coverage

- 変更　OPS-070　`tests/architecture/test_infrastructure.py::test_resource_ownership_inventory`
- 変更　PUB-040　`tests/test_governance.py::test_personal_notices`
- 変更　QA-102　`tests/architecture/test_history_impact.py::test_implementation_requirement_reverse_history`
- 変更　QA-129　`tests/architecture/test_screen_routes99.py::test_writer_journey_receipt`
- 変更　QA-147　`tests/architecture/test_portal.py::test_recent_product_guide_guard`
- 変更　QA-165　`tests/test_storage.py::test_workspace_metrics_sql_boundaries`
- 変更　QA-204　`tests/architecture/test_infrastructure.py::test_incident_delivery_binding`
- 変更　QA-282　`tests/test_capacity.py::test_capacity_construct_reference_and_quota_binding`
- 変更　QA-332　`tests/architecture/test_screen_routes99.py::test_inquiry_action_receipt`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 52 件、影響候補 187 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-028、ACCESS-029、ACCESS-035、ACCESS-040、ACCESS-042、ACCESS-043、ACCESS-046、KNOW-005、KNOW-035、KNOW-036、KNOW-042、OPS-030、OPS-045、OPS-049、OPS-050、OPS-052、OPS-053、OPS-054、OPS-056、OPS-057、OPS-060、OPS-062、OPS-070、OPS-071、OPS-187、OPS-188、OPS-189、OPS-190、PUB-001、PUB-036、PUB-038、PUB-039、PUB-040、PUB-045、PUB-047、PUB-048、PUB-194、QA-004、QA-006、QA-008、QA-009、QA-010、QA-015、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-031、QA-032、QA-039、QA-045、QA-046、QA-047、QA-049、QA-050、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-126、QA-128、QA-129、QA-132、QA-133、QA-135、QA-144、QA-146、QA-147、QA-150、QA-151、QA-157、QA-159、QA-160、QA-165、QA-166、QA-170、QA-178、QA-195、QA-196、QA-199、QA-203、QA-204、QA-208、QA-209、QA-211、QA-213、QA-220、QA-222、QA-223、QA-225、QA-226、QA-227、QA-229、QA-231、QA-233、QA-237、QA-240、QA-245、QA-246、QA-247、QA-250、QA-253、QA-256、QA-257、QA-259、QA-260、QA-264、QA-268、QA-276、QA-280、QA-282、QA-288、QA-302、QA-304、QA-306、QA-326、QA-332、QA-338、QA-342、QA-356、QA-368、QA-378、QA-384、QA-409、UI-002、UI-003、UI-034、UI-036、UI-037、UI-053、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-071、UI-072、UI-073、UI-075、UI-076、UI-077、UI-078、UI-080、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-091、UI-092、UI-093

## 70556471176815a8eb31bfe2856ba40a70b7327d

第一親：01a90e3a99993ae85152e5e38a2556f8d72a2677
Gitの件名：Merge pull request #436 from tsuji-tomonori/resume-wave-20261228-manual-authority-notice-014

- 変更　ACCESS-042　`tests/test_governance.py::test_access_withdrawal`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　QA-110　`tests/architecture/test_screen_routes99.py::test_screen_route_inventory`
- 変更　QA-131　`tests/architecture/test_screen_routes99.py::test_settings_action_receipt`
- 変更　QA-157　`tests/architecture/test_portal.py::test_structured_quote_projection`
- 変更　QA-183　`tests/architecture/test_expanded_unit88.py::test_governance_services_independent_units`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 53 件、影響候補 129 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-023、ACCESS-024、ACCESS-028、ACCESS-035、ACCESS-042、ACCESS-043、KNOW-005、OPS-030、OPS-045、OPS-053、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-052、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、QA-009、QA-015、QA-018、QA-020、QA-021、QA-025、QA-026、QA-031、QA-032、QA-046、QA-051、QA-054、QA-069、QA-100、QA-103、QA-110、QA-126、QA-128、QA-131、QA-132、QA-147、QA-150、QA-157、QA-160、QA-166、QA-170、QA-178、QA-183、QA-188、QA-195、QA-196、QA-203、QA-209、QA-211、QA-213、QA-222、QA-229、QA-231、QA-240、QA-246、QA-247、QA-250、QA-256、QA-259、QA-262、QA-276、QA-288、QA-302、QA-304、QA-326、QA-338、QA-356、QA-368、QA-384、QA-409、UI-002、UI-003、UI-034、UI-036、UI-037、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077、UI-080、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-092、UI-093

## f7ef51207f9874c97b9c88849076b59323effc77

第一親：70556471176815a8eb31bfe2856ba40a70b7327d
Gitの件名：Merge pull request #437 from tsuji-tomonori/issue-428-browser-shards

- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-026　`tests/architecture/test_quality_gates.py::test_archive_recovery`
- 変更　QA-062　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_cli_keeps_existing_result`
- 変更　QA-063　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory`
- 変更　QA-132　`tests/architecture/test_frontend_coverage_report.py::test_native_coverage_requires_distinct_on_measurements`
- 変更　QA-222　`tests/architecture/test_expanded_unit88.py::test_core_capture_independent_unit`
- 変更　QA-288　`tests/architecture/test_browser_python_trace.py::test_guide_capture_rejoins_same_source`
- 追加　QA-428　`tests/architecture/test_portal_shards.py::test_portal_shards`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 44 件、影響候補 132 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-023、ACCESS-024、ACCESS-028、ACCESS-032、ACCESS-035、ACCESS-042、ACCESS-043、ACCESS-050、ACCESS-052、KNOW-005、KNOW-042、OPS-030、OPS-045、OPS-049、OPS-053、OPS-060、PUB-001、PUB-036、PUB-039、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-062、QA-063、QA-065、QA-069、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-100、QA-102、QA-103、QA-110、QA-126、QA-128、QA-132、QA-144、QA-147、QA-150、QA-157、QA-159、QA-160、QA-166、QA-170、QA-178、QA-191、QA-195、QA-196、QA-208、QA-209、QA-211、QA-213、QA-222、QA-223、QA-226、QA-227、QA-229、QA-231、QA-235、QA-245、QA-246、QA-247、QA-248、QA-256、QA-257、QA-259、QA-264、QA-268、QA-276、QA-288、QA-304、QA-356、QA-360、QA-384、QA-428、UI-002、UI-003、UI-034、UI-036、UI-037、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077、UI-080、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-092、UI-093

## 107adf38051bfa97a72c04e7e74e844fbee4f452

第一親：f7ef51207f9874c97b9c88849076b59323effc77
Gitの件名：Merge pull request #439 from tsuji-tomonori/issue-411-unit-stack

- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-114　`tests/test_storage.py::test_storage_route_journey`
- 変更　QA-259　`tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs`
- 追加　QA-511　`tests/architecture/test_obligations.py::test_obligation_graph`
- 追加　QA-512　`tests/architecture/test_obligations.py::test_obligation_runtime`
- 追加　QA-513　`tests/architecture/test_obligations.py::test_obligation_scope`
- 追加　QA-514　`tests/architecture/test_decision_space.py::test_decision_space`
- 追加　QA-515　`tests/architecture/test_decision_space.py::test_decision_examples`
- 追加　QA-516　`tests/test_business_decisions.py::test_business_decisions`
- 追加　QA-517　`tests/architecture/test_operation_contract.py::test_record_fields`
- 追加　QA-518　`tests/architecture/test_operation_contract.py::test_operation_contract`
- 追加　QA-519　`tests/architecture/test_operation_contract.py::test_operation_report`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 152 件、影響候補 107 条件、未追跡 10 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、ACCESS-050、ACCESS-052、KNOW-042、OPS-049、OPS-060、PUB-035、PUB-038、QA-004、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-069、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-102、QA-103、QA-110、QA-114、QA-115、QA-126、QA-128、QA-132、QA-136、QA-139、QA-147、QA-148、QA-150、QA-159、QA-166、QA-167、QA-170、QA-175、QA-178、QA-191、QA-195、QA-207、QA-208、QA-209、QA-211、QA-212、QA-213、QA-214、QA-218、QA-222、QA-223、QA-224、QA-226、QA-232、QA-233、QA-235、QA-244、QA-245、QA-247、QA-248、QA-254、QA-256、QA-257、QA-259、QA-264、QA-268、QA-276、QA-288、QA-304、QA-348、QA-360、QA-370、QA-384、QA-428、QA-511、QA-512、QA-513、QA-514、QA-515、QA-516、QA-517、QA-518、QA-519、UI-002、UI-034、UI-058、UI-060

## b7e0f1bce1d0f88c5fd0ae8bc3dc520abe5186c8

第一親：107adf38051bfa97a72c04e7e74e844fbee4f452
Gitの件名：Merge pull request #440 from tsuji-tomonori/issue-416-cdk

- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-221　`tests/architecture/test_expanded_unit88.py::test_lambda_builder_receipt_unit`
- 変更　QA-259　`tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs`
- 変更　QA-511　`tests/architecture/test_obligations.py::test_obligation_graph`
- 追加　QA-520　`tests/test_sql_defects.py::test_sql_primary_key`
- 追加　QA-521　`tests/test_sql_defects.py::test_sql_payload_not_null`
- 追加　QA-522　`tests/test_sql_defects.py::test_sql_stale_version`
- 追加　QA-523　`tests/test_sql_defects.py::test_sql_next_version`
- 追加　QA-524　`tests/test_sql_defects.py::test_sql_record_kind`
- 追加　QA-525　`tests/test_sql_defects.py::test_sql_audience`
- 追加　QA-526　`tests/test_sql_defects.py::test_sql_rollback`
- 追加　QA-527　`tests/test_sql_defects.py::test_sql_migration_rollback`
- 追加　QA-528　`tests/test_sql_defects.py::test_sql_epoch_default`
- 追加　QA-529　`tests/test_sql_defects.py::test_sql_epoch_preserved`
- 追加　QA-530　`tests/architecture/test_sql_mutations.py::test_sql_mutation_evidence`
- 追加　QA-531　`tests/architecture/test_sql_mutations.py::test_migration_lab`
- 追加　QA-532　`tests/test_spec_paths.py::test_transition_pairs`
- 追加　QA-533　`tests/test_spec_paths.py::test_generated_regressions`
- 追加　QA-534　`tests/architecture/test_spec_coverage.py::test_spec_coverage`
- 追加　QA-535　`tests/architecture/test_spec_coverage.py::test_counterexample_reduction`
- 追加　QA-536　`tests/test_conflict_schedules.py::test_conflict_orders`
- 追加　QA-537　`tests/test_conflict_schedules.py::test_response_loss`
- 追加　QA-538　`tests/test_conflict_schedules.py::test_external_boundary`
- 追加　QA-539　`tests/architecture/test_conflict_schedule.py::test_schedule_integrity`
- 追加　QA-540　`tests/test_migration_resumption.py::test_ddl_resumption`
- 追加　QA-541　`tests/test_migration_resumption.py::test_double_migration`
- 追加　QA-542　`tests/test_migration_resumption.py::test_format_resumption`
- 追加　QA-543　`tests/test_migration_resumption.py::test_app_format_matrix`
- 追加　QA-544　`tests/architecture/test_migration_report.py::test_migration_report`
- 追加　QA-545　`tests/architecture/test_finite_check.py::test_finite_inventory`
- 追加　QA-546　`tests/architecture/test_finite_check.py::test_finite_named_traces`
- 追加　QA-547　`tests/architecture/test_finite_check.py::test_finite_producer`
- 追加　QA-548　`tests/test_finite_replay.py::test_quint_trace_replay`
- 変更　UI-002　`tests/architecture/test_portal.py::test_guide_steps_have_browser_evidence`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 185 件、影響候補 171 条件、未追跡 4 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-023、ACCESS-024、ACCESS-028、ACCESS-032、ACCESS-035、ACCESS-042、ACCESS-043、ACCESS-050、ACCESS-052、KNOW-005、KNOW-042、OPS-030、OPS-045、OPS-049、OPS-051、OPS-053、OPS-060、PUB-001、PUB-036、PUB-039、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-033、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-069、QA-071、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-100、QA-102、QA-103、QA-110、QA-126、QA-128、QA-132、QA-144、QA-147、QA-150、QA-157、QA-159、QA-160、QA-166、QA-170、QA-178、QA-191、QA-195、QA-196、QA-208、QA-209、QA-211、QA-213、QA-221、QA-222、QA-223、QA-226、QA-227、QA-229、QA-231、QA-235、QA-245、QA-246、QA-247、QA-248、QA-250、QA-256、QA-257、QA-259、QA-260、QA-264、QA-268、QA-276、QA-280、QA-288、QA-304、QA-306、QA-326、QA-356、QA-360、QA-368、QA-384、QA-409、QA-428、QA-511、QA-513、QA-520、QA-521、QA-522、QA-523、QA-524、QA-525、QA-526、QA-527、QA-528、QA-529、QA-530、QA-531、QA-532、QA-533、QA-534、QA-535、QA-536、QA-537、QA-538、QA-539、QA-540、QA-541、QA-542、QA-543、QA-544、QA-545、QA-546、QA-547、QA-548、UI-002、UI-003、UI-034、UI-036、UI-037、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077、UI-080、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-092、UI-093

## 1ace8b8519693cab5e291326bf486d67f312435d

第一親：b7e0f1bce1d0f88c5fd0ae8bc3dc520abe5186c8
Gitの件名：Merge pull request #441 from tsuji-tomonori/issue-425-independent-kernel

- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-259　`tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs`
- 追加　QA-549　`tests/architecture/test_lean_proofs.py::test_lean_floor`
- 追加　QA-550　`tests/architecture/test_lean_proofs.py::test_kernel_replay`
- 追加　QA-551　`tests/architecture/test_lean_proofs.py::test_proof_receipt`
- 追加　QA-552　`tests/architecture/test_sql_meaning.py::test_sql_projection`
- 追加　QA-553　`tests/architecture/test_sql_meaning.py::test_sql_model_errors`
- 追加　QA-554　`tests/architecture/test_sql_meaning.py::test_sql_proof_receipt`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 87 件、影響候補 85 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、ACCESS-050、ACCESS-052、KNOW-042、OPS-049、OPS-060、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-069、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-102、QA-103、QA-110、QA-126、QA-128、QA-132、QA-147、QA-150、QA-159、QA-166、QA-170、QA-178、QA-191、QA-195、QA-208、QA-209、QA-211、QA-213、QA-222、QA-223、QA-226、QA-235、QA-245、QA-247、QA-248、QA-256、QA-257、QA-259、QA-264、QA-268、QA-276、QA-288、QA-304、QA-360、QA-384、QA-428、QA-511、QA-513、QA-549、QA-550、QA-551、QA-552、QA-553、QA-554、UI-002、UI-034、UI-058、UI-060

## a9adc5b16eff2f78e887af492a141dac7e17e40d

第一親：1ace8b8519693cab5e291326bf486d67f312435d
Gitの件名：Merge pull request #442 from tsuji-tomonori/issue-415-isolated-video

- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-039　`tests/architecture/test_quality_gates.py::test_audit_outcomes`
- 変更　QA-259　`tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs`
- 変更　QA-428　`tests/architecture/test_portal_shards.py::test_portal_shards`
- 追加　QA-555　`tests/architecture/test_tutorial.py::test_tutorial_privacy`
- 追加　QA-556　`tests/architecture/test_tutorial.py::test_tutorial_manifest`
- 追加　QA-557　`tests/architecture/test_tutorial.py::test_tutorial_decode`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 54 件、影響候補 132 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-023、ACCESS-024、ACCESS-028、ACCESS-032、ACCESS-035、ACCESS-042、ACCESS-043、ACCESS-050、ACCESS-052、KNOW-005、KNOW-042、OPS-030、OPS-045、OPS-049、OPS-053、OPS-060、PUB-001、PUB-036、PUB-039、PUB-048、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-069、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-100、QA-102、QA-103、QA-110、QA-126、QA-128、QA-132、QA-147、QA-150、QA-157、QA-159、QA-160、QA-166、QA-170、QA-178、QA-191、QA-195、QA-196、QA-208、QA-209、QA-211、QA-213、QA-222、QA-223、QA-226、QA-229、QA-231、QA-235、QA-245、QA-246、QA-247、QA-248、QA-256、QA-257、QA-259、QA-264、QA-268、QA-276、QA-288、QA-304、QA-356、QA-360、QA-384、QA-428、QA-511、QA-513、QA-555、QA-556、QA-557、UI-002、UI-003、UI-034、UI-036、UI-037、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077、UI-080、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-092、UI-093

## 42723863bd0e9445c3cc85fc64bfa3f63714477d

第一親：a9adc5b16eff2f78e887af492a141dac7e17e40d
Gitの件名：Merge pull request #443 from tsuji-tomonori/issue-105-approval-on

受入テスト定義の変更なし

変更理由：Gitコミット本文の明記
- `42723863bd0e9445c3cc85fc64bfa3f63714477d` 要件への影響：機能変更
- `42723863bd0e9445c3cc85fc64bfa3f63714477d` 受入変更理由：承認済みの設定変更のみ。既存の受入条件、保存形式、切戻し制約、テストと検証閾値は維持する。

実装・資材影響：静的影響候補あり
- 静的変更 2 件、影響候補 60 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-018、ACCESS-019、KNOW-042、OPS-001、OPS-010、OPS-011、OPS-040、OPS-041、OPS-044、OPS-049、OPS-050、OPS-054、OPS-056、OPS-060、OPS-062、OPS-064、OPS-070、OPS-071、OPS-187、OPS-190、QA-008、QA-009、QA-010、QA-020、QA-023、QA-027、QA-032、QA-039、QA-050、QA-051、QA-054、QA-057、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-103、QA-126、QA-132、QA-146、QA-150、QA-199、QA-204、QA-206、QA-213、QA-220、QA-249、QA-253、QA-259、QA-264、QA-266、QA-268、QA-376、QA-513、QA-543、QA-544、QA-555

## c50bfd653ac477b50b61c669a58daf3d5205d640

第一親：42723863bd0e9445c3cc85fc64bfa3f63714477d
Gitの件名：Merge pull request #444 from tsuji-tomonori/issue-105-native-resume

受入テスト定義の変更なし

変更理由：Gitコミット本文の明記
- `c50bfd653ac477b50b61c669a58daf3d5205d640` 要件への影響：機能変更
- `c50bfd653ac477b50b61c669a58daf3d5205d640` 受入変更理由：承認済みの設定変更のみ。既存の受入条件、保存形式、切戻し制約、テストと検証閾値は維持する。

実装・資材影響：静的影響候補あり
- 静的変更 1 件、影響候補 36 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-018、ACCESS-019、OPS-001、OPS-010、OPS-011、OPS-040、OPS-041、OPS-044、OPS-049、OPS-050、OPS-054、OPS-056、OPS-060、OPS-062、OPS-064、OPS-070、OPS-071、OPS-187、OPS-190、QA-009、QA-050、QA-126、QA-146、QA-150、QA-199、QA-204、QA-206、QA-213、QA-220、QA-253、QA-259、QA-266、QA-376、QA-513、QA-543、QA-544

## 9e316133bc782057fffaf8ccdf15986c57aa7907

第一親：c50bfd653ac477b50b61c669a58daf3d5205d640
Gitの件名：Merge pull request #446 from tsuji-tomonori/issue-430-static

- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-259　`tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs`
- 追加　QA-558　`tests/architecture/test_development.py::test_development_registry`
- 追加　QA-559　`tests/architecture/test_development.py::test_development_scope`
- 追加　QA-560　`tests/architecture/test_development.py::test_development_evidence`
- 追加　QA-561　`tests/architecture/test_python_policy.py::test_delivery_limits`
- 追加　QA-562　`tests/architecture/test_python_policy.py::test_delivery_handlers`
- 追加　QA-563　`tests/architecture/test_python_policy.py::test_delivery_measurements`
- 追加　QA-564　`tests/architecture/test_static_checks.py::test_static_areas`
- 追加　QA-565　`tests/architecture/test_static_checks.py::test_static_diagnostics`
- 追加　QA-566　`tests/architecture/test_static_checks.py::test_static_record`

変更理由：Gitコミット本文の明記
- `9e316133bc782057fffaf8ccdf15986c57aa7907` 要件への影響：機能追加
- `9e316133bc782057fffaf8ccdf15986c57aa7907` 受入変更理由：QA-558〜QA-560 は既存規則、継手の採否、実際の担当工程と対象の欠落を区別する。QA-561〜QA-563 は規模、責務、例外、期限、命名と読取契約を検査する。QA-564〜QA-566 は追加の診断、対照の実検出、生成元と実行原本の同一性を照合する。既存の計測・生成検査は新しい出力と単体計測範囲に対応させる。

実装・資材影響：静的影響候補あり
- 静的変更 101 件、影響候補 185 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-028、ACCESS-029、ACCESS-032、ACCESS-035、ACCESS-040、ACCESS-042、ACCESS-043、ACCESS-046、ACCESS-050、ACCESS-052、KNOW-005、KNOW-035、KNOW-036、KNOW-042、OPS-030、OPS-045、OPS-049、OPS-052、OPS-053、OPS-057、OPS-060、OPS-187、OPS-188、OPS-189、OPS-190、PUB-001、PUB-036、PUB-038、PUB-039、PUB-045、PUB-047、PUB-048、PUB-194、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-047、QA-049、QA-050、QA-051、QA-054、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-110、QA-126、QA-128、QA-132、QA-133、QA-135、QA-144、QA-146、QA-147、QA-150、QA-157、QA-159、QA-160、QA-166、QA-170、QA-178、QA-191、QA-195、QA-196、QA-199、QA-208、QA-209、QA-211、QA-213、QA-222、QA-223、QA-226、QA-227、QA-229、QA-231、QA-235、QA-237、QA-245、QA-246、QA-247、QA-248、QA-250、QA-256、QA-257、QA-259、QA-260、QA-264、QA-268、QA-276、QA-280、QA-288、QA-304、QA-306、QA-326、QA-356、QA-360、QA-368、QA-384、QA-409、QA-428、QA-511、QA-513、QA-555、QA-558、QA-559、QA-560、QA-561、QA-562、QA-563、QA-564、QA-565、QA-566、UI-002、UI-003、UI-034、UI-036、UI-037、UI-053、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-071、UI-072、UI-073、UI-076、UI-077、UI-078、UI-080、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-092、UI-093

## 3fe315745f160bad15aa0f7847c3b8db40c09451

第一親：9e316133bc782057fffaf8ccdf15986c57aa7907
Gitの件名：Merge pull request #447 from tsuji-tomonori/issue-152-boundaries

- 変更　KNOW-038　`tests/test_model_authorization.py::test_answer_candidate_boundary`
- 変更　PUB-194　`tests/test_native_spreadsheets.py::test_native_spreadsheet_production_flag_denied`
- 変更　QA-006　`tests/architecture/test_design_docs.py::test_generated_design`
- 変更　QA-008　`tests/architecture/test_verification.py::test_required_verification_jobs`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-114　`tests/test_storage.py::test_storage_route_journey`
- 変更　QA-119　`tests/test_http_contracts.py::test_openapi_all_failure`
- 変更　QA-121　`tests/test_http_contracts.py::test_openapi_positive_and_contact`
- 変更　QA-132　`tests/architecture/test_frontend_coverage_report.py::test_native_coverage_requires_distinct_on_measurements`
- 変更　QA-188　`tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`
- 変更　QA-198　`tests/test_governance.py::test_concurrent_profile_and_administrator_retirement`
- 変更　QA-224　`tests/test_http_contracts.py::test_directory_dependency_boundary`
- 変更　QA-229　`tests/architecture/test_expanded_unit88.py::test_native_coverage_collection_unit`
- 変更　QA-314　`tests/test_governance.py::test_profile_read_and_parallel_invitation_boundary`
- 変更　QA-536　`tests/test_conflict_schedules.py::test_conflict_orders`
- 追加　QA-567　`tests/architecture/layout/test_boundaries.py::test_layout_http`
- 追加　QA-568　`tests/architecture/layout/test_boundaries.py::test_layout_routes`
- 追加　QA-569　`tests/architecture/layout/test_boundaries.py::test_indexed_citations`
- 変更　UI-058　`tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions`

変更理由：Gitコミット本文の明記
- `3fe315745f160bad15aa0f7847c3b8db40c09451` 要件への影響：機能追加
- `3fe315745f160bad15aa0f7847c3b8db40c09451` 受入変更理由：QA-567～569 は分割前後の実HTTPの差、未登録の受付、別の版や権限外の引用を検出する。既存の検査は移動した受付・認証処理を直接呼び、同じ正常応答と拒否を要求する。QA-132 は計測の集約ごとに固定表・通常版を読み直し、別集約での設定変更や実測値の欠落を検出する。QA-229 で33工程の分担、196局面の網羅と独立収集を照合する。QA-008 はLeanの固定版以外の使用や破損した配布物の展開を拒否する。

実装・資材影響：静的影響候補あり
- 静的変更 279 件、影響候補 364 条件、未追跡 15 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、ACCESS-046、ACCESS-047、ACCESS-048、ACCESS-049、ACCESS-050、ACCESS-051、ACCESS-052、ACCESS-053、ACCESS-054、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、KNOW-041、KNOW-042、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、OPS-054、OPS-055、OPS-056、OPS-057、OPS-058、OPS-059、OPS-060、OPS-061、OPS-062、OPS-063、OPS-064、OPS-070、OPS-071、OPS-072、OPS-187、OPS-188、OPS-189、OPS-190、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-052、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-039、QA-042、QA-045、QA-047、QA-048、QA-051、QA-054、QA-057、QA-069、QA-072、QA-074、QA-075、QA-077、QA-078、QA-091、QA-093、QA-094、QA-095、QA-096、QA-097、QA-098、QA-100、QA-102、QA-103、QA-110、QA-114、QA-118、QA-119、QA-120、QA-121、QA-122、QA-126、QA-127、QA-128、QA-132、QA-136、QA-138、QA-139、QA-141、QA-147、QA-150、QA-154、QA-155、QA-156、QA-157、QA-158、QA-159、QA-160、QA-161、QA-162、QA-165、QA-166、QA-168、QA-169、QA-170、QA-172、QA-173、QA-175、QA-176、QA-178、QA-180、QA-182、QA-183、QA-185、QA-186、QA-187、QA-188、QA-191、QA-195、QA-196、QA-198、QA-200、QA-202、QA-203、QA-207、QA-208、QA-209、QA-210、QA-211、QA-212、QA-213、QA-214、QA-216、QA-218、QA-220、QA-222、QA-223、QA-224、QA-225、QA-226、QA-229、QA-230、QA-231、QA-232、QA-235、QA-240、QA-243、QA-245、QA-246、QA-247、QA-248、QA-249、QA-252、QA-253、QA-254、QA-256、QA-257、QA-259、QA-262、QA-264、QA-268、QA-274、QA-276、QA-284、QA-288、QA-294、QA-296、QA-304、QA-308、QA-314、QA-320、QA-322、QA-328、QA-340、QA-348、QA-350、QA-352、QA-356、QA-360、QA-366、QA-374、QA-384、QA-392、QA-413、QA-428、QA-511、QA-513、QA-516、QA-532、QA-536、QA-537、QA-548、QA-555、QA-558、QA-559、QA-560、QA-562、QA-563、QA-564、QA-567、QA-568、QA-569、UI-002、UI-003、UI-034、UI-036、UI-037、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-072、UI-073、UI-076、UI-077、UI-080、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-092、UI-093、UI-204、UI-209、UI-214、UI-221、UI-226、UI-229、UI-230、UI-231、UI-233、UI-235、UI-236、UI-237、UI-240、UI-248、UI-272、UI-280

## 3d52dee11a6597ff938e646a7113d65bd877a408

第一親：3fe315745f160bad15aa0f7847c3b8db40c09451
Gitの件名：Merge pull request #448 from tsuji-tomonori/issue-152-storage-cdk

- 変更　ACCESS-002　`tests/test_api.py::test_validation`
- 変更　ACCESS-003　`tests/test_publication.py::test_visibility`
- 変更　ACCESS-004　`tests/test_publication.py::test_policy_changes`
- 変更　ACCESS-005　`tests/test_controls.py::test_claims`
- 変更　ACCESS-006　`tests/test_controls.py::test_group_controls`
- 変更　ACCESS-007　`tests/test_governance.py::test_field_visibility`
- 変更　ACCESS-008　`tests/test_governance.py::test_access_route`
- 変更　ACCESS-009　`tests/test_governance.py::test_governance_http`
- 変更　ACCESS-010　`tests/test_governance.py::test_reassigned_reviewer`
- 変更　ACCESS-011　`tests/test_governance.py::test_inherited_access_policy`
- 変更　ACCESS-012　`tests/test_governance.py::test_conditional_approval`
- 変更　ACCESS-013　`tests/test_governance.py::test_metadata_descendants`
- 変更　ACCESS-014　`tests/test_governance.py::test_revoke_document_access`
- 変更　ACCESS-015　`tests/test_http_contracts.py::test_login_required`
- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-020　`tests/architecture/test_infrastructure.py::test_smoke_identities`
- 変更　ACCESS-022　`tests/architecture/test_infrastructure.py::test_smoke_cleanup`
- 変更　ACCESS-023　`tests/test_operations.py::test_tab_session_binding`
- 変更　ACCESS-024　`tests/test_governance.py::test_directory_membership`
- 変更　ACCESS-025　`tests/test_governance.py::test_directory_invitation`
- 変更　ACCESS-026　`tests/test_governance.py::test_cognito_invitation_retry`
- 変更　ACCESS-027　`tests/test_governance.py::test_move_and_remove_group`
- 変更　ACCESS-028　`tests/test_governance.py::test_admin_role_change`
- 変更　ACCESS-029　`tests/test_governance.py::test_notification_organizations`
- 変更　ACCESS-031　`tests/test_model_authorization.py::test_authorization_http_replay`
- 変更　ACCESS-032　`tests/test_model_authorization.py::test_model_case_coverage`
- 変更　ACCESS-033　`tests/architecture/test_api.py::test_openapi_permission_inventory`
- 変更　ACCESS-035　`tests/architecture/test_portal.py::test_task_share_routes`
- 変更　ACCESS-040　`tests/test_model_authorization.py::test_attachment_revocation_window`
- 変更　ACCESS-041　`tests/test_model_authorization.py::test_revocation_during_read`
- 変更　ACCESS-042　`tests/test_governance.py::test_access_withdrawal`
- 変更　ACCESS-043　`tests/test_governance.py::test_profile_suspension`
- 変更　ACCESS-044　`tests/test_approval_preview.py::test_approval_preview`
- 変更　ACCESS-045　`tests/test_approval_graph.py::test_parallel_access_graph`
- 変更　ACCESS-046　`tests/test_governance.py::test_suspension_approval_impact`
- 変更　ACCESS-047　`tests/test_approval_graph.py::test_suspension_graph_and_legacy_routes`
- 変更　ACCESS-048　`tests/test_approval_graph.py::test_joint_graph_native_off_transition`
- 変更　ACCESS-050　`tests/test_model_authorization.py::test_lifecycle96_inventory`
- 変更　ACCESS-052　`tests/test_model_authorization.py::test_remaining_lifecycle96_inventory`
- 変更　ACCESS-053　`tests/test_governance.py::test_verified_profile_contact`
- 変更　ACCESS-054　`tests/test_governance.py::test_stopped_contact_session`
- 変更　KNOW-001　`tests/test_embeddings.py::test_encoder`
- 変更　KNOW-003　`tests/test_publication.py::test_answer`
- 変更　KNOW-004　`tests/test_publication.py::test_grounded_review`
- 変更　KNOW-005　`tests/test_http_contracts.py::test_approval_and_review_contract`
- 変更　KNOW-006　`tests/test_api.py::test_portal_journey`
- 変更　KNOW-035　`tests/test_model_authorization.py::test_search_revocation_projection`
- 変更　KNOW-036　`tests/test_governance.py::test_answer_handoff_requires_owner`
- 変更　KNOW-038　`tests/test_model_authorization.py::test_answer_candidate_boundary`
- 変更　KNOW-039　`tests/test_governance.py::test_dictionary_scope`
- 変更　KNOW-041　`tests/test_embeddings.py::test_versioned_search_indexes`
- 変更　KNOW-042　`tests/architecture/test_distribution.py::test_encoder_journey_evidence_guard`
- 変更　OPS-004　`tests/test_storage.py::test_store_concurrency`
- 変更　OPS-005　`tests/test_storage.py::test_aws_adapters`
- 変更　OPS-006　`tests/test_storage.py::test_migration`
- 変更　OPS-007　`tests/test_storage.py::test_worker_retries`
- 変更　OPS-009　`tests/test_storage.py::test_document_listing_query_budget`
- 変更　OPS-012　`tests/architecture/test_distribution.py::test_lambda_sources`
- 変更　OPS-014　`tests/test_storage.py::test_store_records`
- 変更　OPS-015　`tests/architecture/test_distribution.py::test_dsql_layer`
- 変更　OPS-016　`tests/test_storage.py::test_lifecycle_cleanup`
- 変更　OPS-017　`tests/test_storage.py::test_lifecycle_verdict`
- 変更　OPS-018　`tests/test_operations.py::test_publication_log_chain`
- 変更　OPS-030　`tests/test_governance.py::test_activity_inquiry_access`
- 変更　OPS-039　`tests/test_operations.py::test_alias_source_history`
- 変更　OPS-040　`tests/architecture/test_infrastructure.py::test_bucket_protection`
- 変更　OPS-041　`tests/test_operations.py::test_production_receipt`
- 変更　OPS-042　`tests/test_storage.py::test_wiki_scale_distribution_and_budget`
- 変更　OPS-044　`tests/architecture/test_infrastructure.py::test_crypto_inventory`
- 変更　OPS-045　`tests/test_governance.py::test_inquiry_thread`
- 変更　OPS-047　`tests/test_embeddings.py::test_inference_budget`
- 変更　OPS-048　`tests/test_operations.py::test_monthly_results`
- 変更　OPS-049　`tests/architecture/test_infrastructure.py::test_stack_capacity`
- 変更　OPS-050　`tests/architecture/test_infrastructure.py::test_isolated_recovery`
- 変更　OPS-051　`tests/test_governance.py::test_usage_and_audit_export`
- 変更　OPS-053　`tests/test_governance.py::test_usage_after_membership_move`
- 変更　OPS-056　`tests/architecture/test_infrastructure.py::test_log_inventory_routes`
- 変更　OPS-058　`tests/test_storage.py::test_audit_trace_lookup`
- 変更　OPS-059　`tests/test_governance.py::test_audit_scope_snapshot`
- 変更　OPS-060　`tests/test_operations.py::test_approval_graph_rollout_floor`
- 変更　OPS-062　`tests/architecture/test_infrastructure.py::test_log_writer_runbook`
- 変更　OPS-063　`tests/test_governance.py::test_activity_trace_summary`
- 変更　OPS-064　`tests/architecture/test_infrastructure.py::test_synthetic_lifecycle_plan`
- 変更　OPS-070　`tests/architecture/test_infrastructure.py::test_resource_ownership_inventory`
- 変更　OPS-071　`tests/architecture/test_infrastructure.py::test_capacity_asset_manifest`
- 変更　OPS-072　`tests/architecture/test_infrastructure.py::test_capacity_quota_boundaries`
- 変更　OPS-187　`tests/test_native_spreadsheet_floor.py::test_joint_native_floor_stages`
- 変更　OPS-188　`tests/test_native_spreadsheet_floor.py::test_joint_native_floor_rejects_unsafe`
- 変更　OPS-189　`tests/test_native_spreadsheet_floor.py::test_joint_native_floor_evidence_identity`
- 変更　OPS-190　`tests/test_native_spreadsheet_floor.py::test_native_release_and_continuation`
- 変更　PUB-001　`tests/test_publication.py::test_publication`
- 変更　PUB-002　`tests/test_publication.py::test_revision_conflict`
- 変更　PUB-003　`tests/test_governance.py::test_publication_roles_and_history`
- 変更　PUB-004　`tests/test_controls.py::test_revision_limits`
- 変更　PUB-005　`tests/test_controls.py::test_queue_publication`
- 変更　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 変更　PUB-007　`tests/test_governance.py::test_revoked_publication_approver`
- 変更　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 変更　PUB-032　`tests/test_publication.py::test_legacy_vote_replay`
- 変更　PUB-033　`tests/architecture/test_portal.py::test_editor_preview_contract`
- 変更　PUB-034　`tests/test_publication.py::test_editor_old_revision`
- 変更　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 変更　PUB-036　`tests/test_publication.py::test_rejected_vote_state`
- 変更　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 変更　PUB-040　`tests/test_governance.py::test_personal_notices`
- 変更　PUB-041　`tests/test_storage.py::test_document_windows`
- 変更　PUB-042　`tests/test_governance.py::test_publication_control`
- 変更　PUB-045　`tests/test_publication.py::test_review_comparison`
- 変更　PUB-046　`tests/test_governance.py::test_personal_draft_attachments`
- 変更　PUB-047　`tests/test_api.py::test_revision_cover_roundtrip`
- 変更　PUB-048　`tests/architecture/test_portal.py::test_publication_control_explains_each_effect`
- 変更　PUB-049　`tests/test_governance.py::test_reader_current_publication`
- 変更　PUB-051　`tests/test_approval_graph.py::test_parallel_publication_graph`
- 変更　PUB-052　`tests/test_storage.py::test_catalog_pages`
- 変更　PUB-189　`tests/test_native_spreadsheets.py::test_native_spreadsheet_atomic_retry`
- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-004　`tests/architecture/test_item_evidence.py::test_item_evidence`
- 変更　QA-006　`tests/architecture/test_design_docs.py::test_generated_design`
- 変更　QA-009　`tests/architecture/test_verification.py::test_generated_contracts`
- 変更　QA-011　`tests/architecture/test_http_evidence.py::test_contract_evidence`
- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 変更　QA-013　`tests/architecture/test_verification.py::test_objective_mapping`
- 変更　QA-014　`tests/architecture/test_quality_gates.py::test_gate_results`
- 変更　QA-015　`tests/architecture/test_quality_gates.py::test_evidence_identity`
- 変更　QA-016　`tests/architecture/test_quality_gates.py::test_reproducible_outputs`
- 変更　QA-017　`tests/architecture/test_quality_gates.py::test_requirement_changes`
- 変更　QA-018　`tests/architecture/test_quality_gates.py::test_source_placement`
- 変更　QA-019　`tests/architecture/test_quality_gates.py::test_release_selection`
- 変更　QA-021　`tests/architecture/test_quality_gates.py::test_archive_lineage`
- 変更　QA-024　`tests/architecture/test_design_docs.py::test_public_module_descriptions`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-026　`tests/architecture/test_quality_gates.py::test_archive_recovery`
- 変更　QA-029　`tests/test_http_contracts.py::test_concurrent_update_contract`
- 変更　QA-030　`tests/architecture/test_api.py::test_response_schema_contract`
- 変更　QA-031　`tests/architecture/test_quality_gates.py::test_dependency_artifacts`
- 変更　QA-032　`tests/architecture/test_quality_gates.py::test_quint_shard_plan`
- 変更　QA-033　`tests/architecture/test_quality_gates.py::test_mutation_judgement`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 変更　QA-036　`tests/architecture/test_quality_gates.py::test_retry_selection`
- 変更　QA-037　`tests/architecture/test_distribution.py::test_offline_inventory`
- 変更　QA-038　`tests/architecture/test_quality_gates.py::test_regression_control`
- 変更　QA-039　`tests/architecture/test_quality_gates.py::test_audit_outcomes`
- 変更　QA-040　`tests/architecture/test_quality_gates.py::test_coverage_inventory`
- 変更　QA-041　`tests/architecture/test_http_evidence.py::test_masked_http_trace`
- 変更　QA-042　`tests/architecture/test_quality_gates.py::test_requirement_catalog`
- 変更　QA-043　`tests/architecture/test_quality_gates.py::test_rule_inventory`
- 変更　QA-044　`tests/architecture/test_quality_gates.py::test_replay_order`
- 変更　QA-045　`tests/architecture/test_quality_gates.py::test_requirement_history`
- 変更　QA-046　`tests/architecture/test_design_docs.py::test_browser_contract`
- 変更　QA-047　`tests/test_http_contracts.py::test_openapi_boundaries`
- 変更　QA-048　`tests/test_http_contracts.py::test_openapi_error_shapes`
- 変更　QA-050　`tests/architecture/test_infrastructure.py::test_infra_in_process`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-052　`tests/architecture/test_distribution.py::test_reader_panel_distribution_provenance`
- 変更　QA-053　`tests/architecture/test_distribution.py::test_published_image_privacy`
- 変更　QA-054　`tests/architecture/test_quality_gates.py::test_browser_run_inventory`
- 変更　QA-055　`tests/architecture/test_browser_python_trace.py::test_browser_python_trace_rejects_stale_or_incomplete_measurements`
- 変更　QA-056　`tests/architecture/test_browser_python_trace.py::test_browser_python_trace_keeps_source_and_runtime_separate`
- 変更　QA-057　`tests/architecture/test_distribution.py::test_lambda_build_coverage_keeps_runtime_and_unit_separate`
- 変更　QA-058　`tests/architecture/test_quality_gates.py::test_assertion_execution`
- 変更　QA-060　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_rejects_inconsistent_records`
- 変更　QA-061　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_union_refuses_empty_measurements`
- 変更　QA-062　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_cli_keeps_existing_result`
- 変更　QA-063　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_report_checks_committed_inventory`
- 変更　QA-064　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_rule_review_counts_distinct_stages`
- 変更　QA-065　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_archive_binds_workflows_to_distribution`
- 変更　QA-066　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_wheels_are_pinned`
- 変更　QA-068　`tests/architecture/test_http_evidence.py::test_boundary_receipt_requires_same_response`
- 変更　QA-069　`tests/architecture/test_distribution.py::test_demo_distribution_requires_viewport_and_image`
- 変更　QA-070　`tests/architecture/test_http_evidence.py::test_conflict_receipts_require_each_operation`
- 変更　QA-071　`tests/architecture/test_browser_python_trace.py::test_browser_python_sources_keep_distinct_relative_paths`
- 変更　QA-072　`tests/test_http_contracts.py::test_openapi_conditional_inputs`
- 変更　QA-074　`tests/architecture/test_quality_gates.py::test_provenance_coverage_gate`
- 変更　QA-075　`tests/architecture/test_quality_gates.py::test_provenance_coverage_archive_rechecks_receipt`
- 変更　QA-076　`tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset`
- 変更　QA-077　`tests/architecture/test_quality_gates.py::test_tools_cli_coverage_receipt`
- 変更　QA-078　`tests/architecture/test_distribution.py::test_frontend_build_coverage_guard`
- 変更　QA-091　`tests/test_http_contracts.py::test_openapi_parameters`
- 変更　QA-092　`tests/architecture/test_http_evidence.py::test_negative_http_receipts_are_independent`
- 変更　QA-093　`tests/test_http_contracts.py::test_openapi_body_business_constraints`
- 変更　QA-094　`tests/test_http_contracts.py::test_openapi_internal_failure`
- 変更　QA-095　`tests/test_http_contracts.py::test_openapi_private_errors`
- 変更　QA-096　`tests/architecture/test_frontend_coverage_report.py::test_browser_coverage_parallel_receipts`
- 変更　QA-097　`tests/architecture/test_quality_gates.py::test_browser_download_diagnostics`
- 変更　QA-098　`tests/architecture/test_quality_gates.py::test_browser_fixed_asset_cache`
- 変更　QA-101　`tests/architecture/test_reachability.py::test_reachability_same_source_report`
- 変更　QA-103　`tests/architecture/test_history_impact.py::test_pr_impact_declaration`
- 変更　QA-110　`tests/architecture/test_screen_routes99.py::test_screen_route_inventory`
- 変更　QA-111　`tests/architecture/test_screen_routes99.py::test_reader_action_receipt`
- 変更　QA-112　`tests/architecture/test_screen_routes99.py::test_admin_action_receipt`
- 変更　QA-114　`tests/test_storage.py::test_storage_route_journey`
- 変更　QA-115　`tests/test_storage.py::test_storage_route_guard`
- 変更　QA-116　`tests/architecture/test_expanded_unit88.py::test_expanded_pure_unit_boundaries`
- 変更　QA-117　`tests/architecture/test_expanded_unit88.py::test_expanded_backend_unit_boundaries`
- 変更　QA-118　`tests/test_http_contracts.py::test_openapi_all_stopped`
- 変更　QA-119　`tests/test_http_contracts.py::test_openapi_all_failure`
- 変更　QA-120　`tests/test_http_contracts.py::test_openapi_all_body_fields`
- 変更　QA-121　`tests/test_http_contracts.py::test_openapi_positive_and_contact`
- 変更　QA-122　`tests/test_http_contracts.py::test_openapi_missing_target_and_preview`
- 変更　QA-123　`tests/architecture/test_expanded_unit88.py::test_expanded_validator_unit_boundaries`
- 変更　QA-124　`tests/architecture/test_screen_routes99.py::test_access_action_receipt`
- 変更　QA-125　`tests/architecture/test_screen_routes99.py::test_reader_journey_receipt`
- 変更　QA-126　`tests/architecture/test_expanded_unit88.py::test_expanded_provenance_unit_boundaries`
- 変更　QA-127　`tests/test_http_contracts.py::test_native_workbook_http_boundaries`
- 変更　QA-128　`tests/architecture/test_expanded_unit88.py::test_expanded_orchestration_unit_boundaries`
- 変更　QA-129　`tests/architecture/test_screen_routes99.py::test_writer_journey_receipt`
- 変更　QA-130　`tests/architecture/test_expanded_unit88.py::test_expanded_http_contract_unit_boundaries`
- 変更　QA-131　`tests/architecture/test_screen_routes99.py::test_settings_action_receipt`
- 変更　QA-132　`tests/architecture/test_frontend_coverage_report.py::test_native_coverage_requires_distinct_on_measurements`
- 変更　QA-134　`tests/architecture/test_portal.py::test_document_create_recovery_contract`
- 変更　QA-135　`tests/test_native_spreadsheet_floor.py::test_reader_contract_floor_rejects_legacy`
- 変更　QA-136　`tests/test_storage.py::test_storage_record_model_replay`
- 変更　QA-137　`tests/test_native_grid.py::test_native_grid_paste_limits`
- 変更　QA-138　`tests/test_storage.py::test_paged_candidates_remaining`
- 変更　QA-139　`tests/test_storage.py::test_storage_governance_model_replay`
- 変更　QA-140　`tests/test_http_contracts.py::test_openapi_browser_proof_boundaries`
- 変更　QA-141　`tests/test_storage.py::test_workspace_metrics_pages`
- 変更　QA-142　`tests/architecture/test_http_evidence.py::test_catalog_view_compatibility_contract`
- 変更　QA-143　`tests/test_operations.py::test_incident_source_and_order`
- 変更　QA-144　`tests/architecture/test_frontend_coverage_report.py::test_native_pyodide_unit_rejects_missing_or_mixed_measurement`
- 変更　QA-145　`tests/architecture/test_distribution.py::test_encoder_journey_archive_guard`
- 変更　QA-146　`tests/architecture/test_infrastructure.py::test_synthetic_redelivery_contract`
- 変更　QA-147　`tests/architecture/test_portal.py::test_recent_product_guide_guard`
- 変更　QA-148　`tests/test_storage.py::test_archived_document_revoked_during_read`
- 変更　QA-149　`tests/test_recovery.py::test_recovery_copy_retry`
- 変更　QA-150　`tests/architecture/test_quality_gates.py::test_raw_evidence_inputs_match_verified_producers`
- 変更　QA-151　`tests/test_capacity.py::test_capacity_layer_and_tag_guard`
- 変更　QA-152　`tests/test_model_authorization.py::test_archive96`
- 変更　QA-154　`tests/test_storage.py::test_audit_multidocument_boundary`
- 変更　QA-155　`tests/test_http_contracts.py::test_archive_http_boundaries`
- 変更　QA-156　`tests/test_http_contracts.py::test_native_citation_response_contract`
- 変更　QA-157　`tests/architecture/test_portal.py::test_structured_quote_projection`
- 変更　QA-158　`tests/test_http_contracts.py::test_native_rule_http_boundaries`
- 変更　QA-160　`tests/architecture/test_portal.py::test_reader_external_link_contract`
- 変更　QA-161　`tests/test_governance.py::test_invitation_profile_rejoin_boundary`
- 変更　QA-162　`tests/test_http_contracts.py::test_native_layout_http_boundaries`
- 変更　QA-165　`tests/test_storage.py::test_workspace_metrics_sql_boundaries`
- 変更　QA-166　`tests/architecture/test_portal.py::test_writer_external_link_guide_contract`
- 変更　QA-167　`tests/test_storage.py::test_storage_write_call_shapes`
- 変更　QA-168　`tests/test_tabular_import_contract.py::test_tabular_import_contract`
- 変更　QA-169　`tests/test_approval_graph.py::test_parallel_same_generation_requests`
- 変更　QA-170　`tests/architecture/test_portal.py::test_guide_report_image_and_role_entry_contract`
- 変更　QA-171　`tests/test_native_spreadsheet_floor.py::test_reader_contract_dependency_closure`
- 変更　QA-172　`tests/test_tabular_export_contract.py::test_tabular_export_contract`
- 変更　QA-173　`tests/test_approval_graph.py::test_joint_off_native_layout_reader`
- 変更　QA-175　`tests/architecture/test_expanded_unit88.py::test_catalog_independent_unit88`
- 変更　QA-176　`tests/test_http_contracts.py::test_personal_draft_retry_http`
- 変更　QA-177　`tests/architecture/test_quality_gates.py::test_registered_branchless_unit`
- 変更　QA-178　`tests/architecture/test_quality_gates.py::test_guide_range_probe`
- 変更　QA-179　`tests/test_native_review.py::test_native_review_independent_boundaries`
- 変更　QA-180　`tests/architecture/test_expanded_unit88.py::test_native_perf_receipt_boundaries`
- 変更　QA-181　`tests/architecture/test_expanded_unit88.py::test_native_evidence_and_input_unit`
- 変更　QA-182　`tests/test_http_contracts.py::test_http_envelope_contract`
- 変更　QA-183　`tests/architecture/test_expanded_unit88.py::test_governance_services_independent_units`
- 変更　QA-184　`tests/test_spreadsheet_data_table.py::test_native_named_table_name_contract`
- 変更　QA-185　`tests/test_http_contracts.py::test_sensitive_role_boundaries`
- 変更　QA-186　`tests/architecture/test_expanded_unit88.py::test_spreadsheet_storage_contract_unit`
- 変更　QA-187　`tests/test_http_contracts.py::test_scope_and_visibility_contract`
- 変更　QA-188　`tests/architecture/test_expanded_unit88.py::test_api_wiki_independent_lifecycle`
- 変更　QA-189　`tests/architecture/test_expanded_unit88.py::test_full_source_scope_inventory`
- 変更　QA-191　`tests/architecture/test_expanded_unit88.py::test_incident_objective_independent_unit`
- 変更　QA-193　`tests/architecture/test_expanded_unit88.py::test_release_monthly_evidence_unit`
- 変更　QA-194　`tests/test_spreadsheet_data_table.py::test_native_named_table_name_pure_contract`
- 変更　QA-195　`tests/architecture/test_expanded_unit88.py::test_assurance_image_recovery_independent_unit`
- 変更　QA-196　`tests/architecture/test_portal.py::test_formatted_link196`
- 変更　QA-197　`tests/architecture/test_expanded_unit88.py::test_formal_adapter_independent_units`
- 変更　QA-198　`tests/test_governance.py::test_concurrent_profile_and_administrator_retirement`
- 変更　QA-199　`tests/architecture/test_expanded_unit88.py::test_alias_auth_lifecycle_unit`
- 変更　QA-200　`tests/test_storage.py::test_audit_parallel_commit_boundary`
- 変更　QA-201　`tests/architecture/test_expanded_unit88.py::test_guide_and_download_source_unit`
- 変更　QA-202　`tests/test_storage.py::test_catalog_concurrent_snapshot_probe`
- 変更　QA-203　`tests/architecture/test_screen_routes99.py::test_screen_receipt_unit_exclusions`
- 変更　QA-204　`tests/architecture/test_infrastructure.py::test_incident_delivery_binding`
- 変更　QA-205　`tests/architecture/test_expanded_unit88.py::test_cedar_receipt_independent_units`
- 変更　QA-206　`tests/architecture/test_infrastructure.py::test_synthetic_partial_batch_contract`
- 変更　QA-207　`tests/architecture/test_expanded_unit88.py::test_storage_and_paging_receipt_unit`
- 変更　QA-208　`tests/architecture/test_infrastructure.py::test_capacity_asset_bucket_scope`
- 変更　QA-209　`tests/architecture/test_expanded_unit88.py::test_browser_observer_release_independent_unit`
- 変更　QA-210　`tests/test_approval_graph.py::test_layered_skipped_join_and_changed_applicant`
- 変更　QA-211　`tests/architecture/test_expanded_unit88.py::test_native_distribution_guide_unit`
- 変更　QA-212　`tests/test_storage.py::test_native_storage_replay_boundaries`
- 変更　QA-213　`tests/architecture/test_expanded_unit88.py::test_lifecycle_rollout_types_unit`
- 変更　QA-214　`tests/test_model_authorization.py::test_parallel_cedar96`
- 変更　QA-215　`tests/architecture/test_expanded_unit88.py::test_quint_and_dependency_execution_unit`
- 変更　QA-217　`tests/architecture/test_expanded_unit88.py::test_encoder_builder_unit`
- 変更　QA-218　`tests/test_model_authorization.py::test_native_cedar96`
- 変更　QA-219　`tests/architecture/test_expanded_unit88.py::test_cli_build_receipt_orchestration_unit`
- 変更　QA-220　`tests/architecture/test_infrastructure.py::test_recovery_checkpoint_integrity`
- 変更　QA-221　`tests/architecture/test_expanded_unit88.py::test_lambda_builder_receipt_unit`
- 変更　QA-222　`tests/architecture/test_expanded_unit88.py::test_core_capture_independent_unit`
- 変更　QA-223　`tests/architecture/test_expanded_unit88.py::test_capacity_inventory_independent_unit`
- 変更　QA-224　`tests/test_http_contracts.py::test_directory_dependency_boundary`
- 変更　QA-225　`tests/architecture/test_expanded_unit88.py::test_scale_and_log_inventory_independent_unit`
- 変更　QA-226　`tests/architecture/test_history_impact.py::test_history_condition_identity_lifetime`
- 変更　QA-227　`tests/architecture/test_expanded_unit88.py::test_browser_coverage_orchestration_unit`
- 変更　QA-229　`tests/architecture/test_expanded_unit88.py::test_native_coverage_collection_unit`
- 変更　QA-230　`tests/test_embeddings.py::test_encoder_batch_alignment`
- 変更　QA-231　`tests/architecture/test_expanded_unit88.py::test_native_browser_runner_independent_unit`
- 変更　QA-233　`tests/architecture/test_expanded_unit88.py::test_item_evidence_cli_independent_unit`
- 変更　QA-234　`tests/test_governance.py::test_external_directory_identity_boundary`
- 変更　QA-235　`tests/architecture/test_mutation_runner_unit.py::test_mutation_runner_independent_unit`
- 変更　QA-237　`tests/architecture/test_reachability_unit.py::test_reachability_inventory_independent_unit`
- 変更　QA-238　`tests/test_storage.py::test_audit_index_and_legacy_binding`
- 変更　QA-239　`tests/architecture/test_pyodide_runner_unit.py::test_pyodide_runner_independent_unit`
- 変更　QA-240　`tests/architecture/test_screen_routes99.py::test_browser_matrix_receipt_contract`
- 変更　QA-241　`tests/architecture/test_browser_boot_unit.py::test_frontend_coverage_boot_independent_unit`
- 変更　QA-242　`tests/test_native_table_editor.py::test_native_markdown_emphasis_contract`
- 変更　QA-243　`tests/architecture/test_encoder_tools_guard.py::test_encoder_tools_receipt_guard`
- 変更　QA-244　`tests/test_storage.py::test_storage_sql_full_statement_boundaries`
- 変更　QA-245　`tests/architecture/test_history_invariants_unit.py::test_history_and_impact_independent_unit`
- 変更　QA-246　`tests/architecture/test_screen_routes99.py::test_screen_source_input_controls`
- 変更　QA-247　`tests/architecture/test_guide_associations_unit.py::test_guide_associations_independent_unit`
- 変更　QA-248　`tests/architecture/test_quality_gates.py::test_registered_exception_observation_inventory`
- 変更　QA-249　`tests/architecture/test_compatibility_tools_guard.py::test_compatibility_tools_receipt_guard`
- 変更　QA-251　`tests/architecture/test_http_evidence.py::test_http_trace_independent_scope`
- 変更　QA-253　`tests/architecture/test_infrastructure.py::test_recovery_cli_independent_record`
- 変更　QA-254　`tests/test_approval_graph.py::test_graph_partial_settings_preview_matches_save`
- 変更　QA-255　`tests/architecture/test_synthetic_tools_guard.py::test_synthetic_tool_coverage_guard`
- 変更　QA-256　`tests/architecture/test_guide_associations_unit.py::test_full_guide_operation_and_result_binding`
- 変更　QA-257　`tests/architecture/test_design_docs.py::test_design_source_independent_boundaries`
- 変更　QA-258　`tests/test_native_table_editor.py::test_editor_pure_render_and_response_contract`
- 変更　QA-259　`tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs`
- 変更　QA-261　`tests/architecture/test_failure_tools_guard.py::test_failure_tool_coverage_guard`
- 変更　QA-262　`tests/test_storage.py::test_grant_revocation_paged_and_message_handoff`
- 変更　QA-264　`tests/architecture/test_expanded_unit88.py::test_registered_coverage_scope_is_required`
- 変更　QA-266　`tests/architecture/test_infrastructure.py::test_synthetic_entry_worker_binding`
- 変更　QA-268　`tests/architecture/test_expanded_unit88.py::test_native_emphasis_required_receipt`
- 変更　QA-274　`tests/test_tabular_import_contract.py::test_tabular_import_declared_parts_and_preservation`
- 変更　QA-276　`tests/architecture/test_browser_python_trace.py::test_guide_capture_producer_boundary`
- 変更　QA-278　`tests/test_spreadsheet_export.py::test_spreadsheet_export_preflight_independent_formats`
- 変更　QA-280　`tests/test_native_grid.py::test_native_merge191_managed_formula`
- 変更　QA-282　`tests/test_capacity.py::test_capacity_construct_reference_and_quota_binding`
- 変更　QA-288　`tests/architecture/test_browser_python_trace.py::test_guide_capture_rejoins_same_source`
- 変更　QA-292　`tests/test_spreadsheet_export.py::test_spreadsheet_export_physical_page_partition`
- 変更　QA-296　`tests/test_storage.py::test_public_reference_and_indexed_citation_binding`
- 変更　QA-298　`tests/architecture/test_input_inventory.py::test_native_optional_tool_required_fields`
- 変更　QA-302　`tests/architecture/test_screen_routes99.py::test_screen_route_complete_index`
- 変更　QA-304　`tests/architecture/test_guide_associations_unit.py::test_split_guide_range_evidence`
- 変更　QA-306　`tests/architecture/test_input_inventory.py::test_native_conditional_action_inputs`
- 変更　QA-308　`tests/test_model_authorization.py::test_approval_and_shelf_current_authority_handoff`
- 変更　QA-310　`tests/architecture/test_history_impact.py::test_pr_dependency_change_and_current_history_scope`
- 変更　QA-312　`tests/architecture/test_portal.py::test_reader_visibility_request_boundary`
- 変更　QA-314　`tests/test_governance.py::test_profile_read_and_parallel_invitation_boundary`
- 変更　QA-316　`tests/architecture/test_input_inventory.py::test_native_grid_action_and_loss_inputs`
- 変更　QA-318　`tests/architecture/test_screen_routes99.py::test_review_action_receipt`
- 変更　QA-320　`tests/test_http_contracts.py::test_decision_boolean_input_contract`
- 変更　QA-322　`tests/test_http_contracts.py::test_reading_policy_and_fact_boolean_contract`
- 変更　QA-330　`tests/architecture/test_input_inventory.py::test_native_axis_sheet_and_discard_action_contract`
- 変更　QA-332　`tests/architecture/test_screen_routes99.py::test_inquiry_action_receipt`
- 変更　QA-334　`tests/architecture/test_screen_routes99.py::test_dashboard_action_receipt`
- 変更　QA-336　`tests/architecture/test_input_inventory.py::test_native_value_filter_and_sort_action_inputs`
- 変更　QA-338　`tests/architecture/test_screen_routes99.py::test_screen_complete_gate`
- 変更　QA-340　`tests/test_native_spreadsheets.py::test_native_incomplete_revision_read_boundary`
- 変更　QA-342　`tests/architecture/test_portal.py::test_reader_answer_preserves_reading_position`
- 変更　QA-344　`tests/test_native_capacity.py::test_native_data_model_business_routes`
- 変更　QA-346　`tests/architecture/test_expanded_unit88.py::test_operations96_receipt_facts`
- 変更　QA-348　`tests/test_approval_graph.py::test_layered_unknown_assignee_preserves_pending`
- 変更　QA-352　`tests/test_native_spreadsheets.py::test_native_managed_table_explicit_removal`
- 変更　QA-356　`tests/architecture/test_portal.py::test_reader_citation_reauthorization`
- 変更　QA-358　`tests/architecture/test_input_inventory.py::test_native_style_chart_print_action_inputs`
- 変更　QA-360　`tests/architecture/test_mutation_runner_unit.py::test_mutation_anchor_preflight`
- 変更　QA-364　`tests/test_governance.py::test_contact_profile_final_snapshot`
- 変更　QA-366　`tests/test_http_contracts.py::test_integer_body_contract`
- 変更　QA-370　`tests/test_storage.py::test_storage_duplicate_call_sites`
- 変更　QA-372　`tests/test_operations.py::test_incident_recorded_identifiers_only`
- 変更　QA-374　`tests/test_storage.py::test_group_menu_read_current_authorization`
- 変更　QA-376　`tests/architecture/test_infrastructure.py::test_synthetic_origin_secret_binding`
- 変更　QA-378　`tests/test_capacity.py::test_capacity_tag_shape`
- 変更　QA-384　`tests/architecture/test_portal.py::test_existing_writer_link_edit_contract`
- 変更　QA-388　`tests/architecture/test_design_docs.py::test_paging_receipts_are_required`
- 変更　QA-390　`tests/test_operations.py::test_lambda_untyped_log_source_boundary`
- 変更　QA-392　`tests/test_http_contracts.py::test_openapi_attachment_header_contract`
- 変更　QA-394　`tests/architecture/test_history_impact.py::test_observed_session_and_field_history_boundaries`
- 変更　QA-408　`tests/architecture/test_quality_gates.py::test_browser_dependency_preflight`
- 変更　QA-409　`tests/architecture/test_guide_associations_unit.py::test_managed_removal_guide_unit`
- 変更　QA-411　`tests/test_native_capacity.py::test_native_capacity_incremental_edits`
- 変更　QA-413　`tests/architecture/test_feature_receipt_contract.py::test_feature_receipt_contract`
- 変更　QA-416　`tests/test_storage.py::test_cleanup_preflight_and_restart`
- 変更　QA-428　`tests/architecture/test_portal_shards.py::test_portal_shards`
- 変更　QA-511　`tests/architecture/test_obligations.py::test_obligation_graph`
- 変更　QA-512　`tests/architecture/test_obligations.py::test_obligation_runtime`
- 変更　QA-513　`tests/architecture/test_obligations.py::test_obligation_scope`
- 変更　QA-514　`tests/architecture/test_decision_space.py::test_decision_space`
- 変更　QA-515　`tests/architecture/test_decision_space.py::test_decision_examples`
- 変更　QA-517　`tests/architecture/test_operation_contract.py::test_record_fields`
- 変更　QA-518　`tests/architecture/test_operation_contract.py::test_operation_contract`
- 変更　QA-519　`tests/architecture/test_operation_contract.py::test_operation_report`
- 変更　QA-530　`tests/architecture/test_sql_mutations.py::test_sql_mutation_evidence`
- 変更　QA-531　`tests/architecture/test_sql_mutations.py::test_migration_lab`
- 変更　QA-533　`tests/test_spec_paths.py::test_generated_regressions`
- 変更　QA-534　`tests/architecture/test_spec_coverage.py::test_spec_coverage`
- 変更　QA-536　`tests/test_conflict_schedules.py::test_conflict_orders`
- 変更　QA-537　`tests/test_conflict_schedules.py::test_response_loss`
- 変更　QA-538　`tests/test_conflict_schedules.py::test_external_boundary`
- 変更　QA-539　`tests/architecture/test_conflict_schedule.py::test_schedule_integrity`
- 変更　QA-540　`tests/test_migration_resumption.py::test_ddl_resumption`
- 変更　QA-541　`tests/test_migration_resumption.py::test_double_migration`
- 変更　QA-542　`tests/test_migration_resumption.py::test_format_resumption`
- 変更　QA-544　`tests/architecture/test_migration_report.py::test_migration_report`
- 変更　QA-545　`tests/architecture/test_finite_check.py::test_finite_inventory`
- 変更　QA-546　`tests/architecture/test_finite_check.py::test_finite_named_traces`
- 変更　QA-547　`tests/architecture/test_finite_check.py::test_finite_producer`
- 変更　QA-549　`tests/architecture/test_lean_proofs.py::test_lean_floor`
- 変更　QA-550　`tests/architecture/test_lean_proofs.py::test_kernel_replay`
- 変更　QA-551　`tests/architecture/test_lean_proofs.py::test_proof_receipt`
- 変更　QA-552　`tests/architecture/test_sql_meaning.py::test_sql_projection`
- 変更　QA-553　`tests/architecture/test_sql_meaning.py::test_sql_model_errors`
- 変更　QA-554　`tests/architecture/test_sql_meaning.py::test_sql_proof_receipt`
- 変更　QA-555　`tests/architecture/test_tutorial.py::test_tutorial_privacy`
- 変更　QA-556　`tests/architecture/test_tutorial.py::test_tutorial_manifest`
- 変更　QA-557　`tests/architecture/test_tutorial.py::test_tutorial_decode`
- 変更　QA-558　`tests/architecture/test_development.py::test_development_registry`
- 変更　QA-559　`tests/architecture/test_development.py::test_development_scope`
- 変更　QA-560　`tests/architecture/test_development.py::test_development_evidence`
- 変更　QA-561　`tests/architecture/test_python_policy.py::test_delivery_limits`
- 変更　QA-562　`tests/architecture/test_python_policy.py::test_delivery_handlers`
- 変更　QA-563　`tests/architecture/test_python_policy.py::test_delivery_measurements`
- 変更　QA-564　`tests/architecture/test_static_checks.py::test_static_areas`
- 変更　QA-565　`tests/architecture/test_static_checks.py::test_static_diagnostics`
- 変更　QA-566　`tests/architecture/test_static_checks.py::test_static_record`
- 変更　QA-567　`tests/architecture/layout/test_boundaries.py::test_layout_http`
- 変更　QA-568　`tests/architecture/layout/test_boundaries.py::test_layout_routes`
- 追加　QA-570　`tests/architecture/layout/test_boundaries.py::test_layout_browser`
- 追加　QA-571　`packages/frontend/tests/test_reader_state.py::test_reader_state_scope`
- 追加　QA-596　`packages/database/tests/test_objects.py::test_revision_objects`
- 変更　UI-001　`tests/architecture/test_portal.py::test_required_fields_match_models`
- 変更　UI-003　`tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`
- 変更　UI-034　`tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`
- 変更　UI-036　`tests/architecture/test_portal.py::test_task_board`
- 変更　UI-037　`tests/architecture/test_portal.py::test_space_navigation_preserves_visible_scope`
- 変更　UI-052　`tests/architecture/test_markdown_intake.py::test_markdown_intake`
- 変更　UI-054　`tests/test_api.py::test_reader_citation_scope_and_revision`
- 変更　UI-055　`tests/architecture/test_portal.py::test_attachment_failure_then_retry_uses_same_revision`
- 変更　UI-056　`tests/architecture/test_portal.py::test_header_search_uses_committed_text`
- 変更　UI-057　`tests/architecture/test_portal.py::test_field_validation_accessible_description`
- 変更　UI-058　`tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions`
- 変更　UI-059　`tests/architecture/test_portal.py::test_admin_move_destination_follows_action`
- 変更　UI-061　`tests/architecture/test_portal.py::test_notice_feed_is_visible_on_entry`
- 変更　UI-063　`tests/architecture/test_portal.py::test_invitation_input_contract`
- 変更　UI-069　`tests/architecture/test_portal.py::test_profile_inputs_use_the_api_contract`
- 変更　UI-071　`tests/architecture/test_portal.py::test_revision_reason_uses_optional_api_contract`
- 変更　UI-072　`tests/architecture/test_portal.py::test_metadata_inputs_use_the_api_contract`
- 変更　UI-073　`tests/architecture/test_portal.py::test_document_creation_requires_member_project`
- 変更　UI-074　`tests/architecture/test_portal.py::test_rule_proposal_can_discard_without_submitting`
- 変更　UI-075　`tests/architecture/test_portal.py::test_rule_checks_follow_list_size_contract`
- 変更　UI-076　`tests/architecture/test_portal.py::test_metadata_label_keeps_over_limit_value_for_correction`
- 変更　UI-077　`tests/architecture/test_portal.py::test_approval_policy_orders_use_the_route_contract`
- 変更　UI-078　`tests/architecture/test_portal.py::test_review_return_uses_vote_reason_length`
- 変更　UI-081　`tests/architecture/test_portal.py::test_document_question_preserves_over_limit_input`
- 変更　UI-082　`tests/architecture/test_portal.py::test_group_cancel_preserves_saved_settings`
- 変更　UI-083　`tests/architecture/test_portal.py::test_personal_draft_body_bytes_before_request`
- 変更　UI-084　`tests/architecture/test_search_inputs.py::test_search_input_contract`
- 変更　UI-085　`tests/architecture/test_review_inputs.py::test_review_fact_conditional_contract`
- 変更　UI-086　`tests/architecture/test_collection_inputs.py::test_collection_input_limits`
- 変更　UI-087　`tests/architecture/test_editor_limits.py::test_direct_editor_input_contract`
- 変更　UI-088　`tests/architecture/test_dashboard_inputs.py::test_dashboard_input_contract`
- 変更　UI-090　`tests/architecture/test_input_inventory.py::test_input_inventory_matches_declarations`
- 変更　UI-091　`tests/architecture/test_review_inputs.py::test_review_error_input_retention`
- 変更　UI-092　`tests/architecture/test_form_retry.py::test_form_retry_preserves_input`
- 変更　UI-093　`tests/architecture/test_review_inputs.py::test_review_authority_loss_removes_proof`
- 変更　UI-189　`tests/test_native_table_editor.py::test_native_table_conversion_guards`
- 変更　UI-191　`tests/test_native_grid.py::test_native_grid_selection_and_values`
- 変更　UI-192　`tests/test_native_grid.py::test_native_grid_axis_and_dimensions`
- 変更　UI-193　`tests/test_native_grid.py::test_native_grid_protects_references_and_format`
- 変更　UI-195　`tests/test_native_grid.py::test_native_borders_single_edges`
- 変更　UI-196　`tests/test_native_grid.py::test_native_borders_render_and_rollback`
- 変更　UI-197　`tests/test_native_grid.py::test_native_merge_preserves_boundaries_and_values`
- 変更　UI-198　`tests/test_native_grid.py::test_native_format_preserves_typed_values`
- 変更　UI-199　`tests/test_native_grid.py::test_native_batch_tsv_copy_cut_fill_atomic`
- 変更　UI-200　`tests/test_native_grid.py::test_native_batch_search_replace_clear_history`
- 変更　UI-201　`tests/test_spreadsheet_formula.py::test_formula_evaluation_types_errors_resources`
- 変更　UI-202　`tests/test_spreadsheet_formula.py::test_formula_dependencies_and_reference_operations`
- 変更　UI-203　`tests/test_spreadsheet_formula.py::test_formula_resource_and_boundary_limits`
- 変更　UI-205　`tests/architecture/test_browser_python_trace.py::test_browser_formula_uses_exact_shared_source`
- 変更　UI-207　`tests/test_spreadsheet_functions.py::test_function_extended_lookup_comparisons_subtotal_limits`
- 変更　UI-208　`tests/test_spreadsheet_functions.py::test_function_clock_and_cycle_are_fixed_at_revision`
- 変更　UI-212　`tests/test_spreadsheet_data_table.py::test_named_table_append_and_atomic_guards`
- 変更　UI-213　`tests/test_spreadsheet_data_table.py::test_reader_named_view_is_temporary_and_typed`
- 変更　UI-215　`tests/test_spreadsheet_data_table.py::test_named_table_model_rejects_invalid_layout_and_types`
- 変更　UI-218　`tests/test_spreadsheet_pivot.py::test_pivot_collision_refusal_and_immutable_cells`
- 変更　UI-219　`tests/test_spreadsheet_pivot.py::test_pivot_validation_resource_and_reference_boundaries`
- 変更　UI-224　`tests/test_spreadsheet_chart.py::test_chart_body_reference_move_duplicate_delete_preserves_table`
- 変更　UI-225　`tests/test_spreadsheet_chart.py::test_chart_settings_and_invalid_resources`
- 変更　UI-232　`tests/test_native_review.py::test_native_review_publish_boundary_and_missing_cells`
- 変更　UI-236　`tests/test_native_evidence.py::test_native_evidence_handoff_and_index_tamper`
- 変更　UI-237　`tests/test_native_evidence.py::test_native_evidence_named_merge_missing_and_legacy`
- 変更　UI-238　`tests/test_native_rules.py::test_native_validation_boundaries_and_atomicity`
- 変更　UI-239　`tests/test_native_rules.py::test_native_conditional_format_order_and_protection`
- 変更　UI-241　`tests/test_native_rules.py::test_native_rule_invalid_combinations_and_formula_fail_closed`
- 変更　UI-242　`tests/test_native_rules.py::test_native_rule_scope_comparison_and_transition_boundaries`
- 変更　UI-244　`tests/test_native_sheets.py::test_native_sheet_layout_stable_selection`
- 変更　UI-247　`tests/test_native_sheets.py::test_native_sheet_cross_pivot_chart_and_hidden_evidence`
- 変更　UI-249　`tests/test_native_sheets.py::test_native_sheet_layout_contract_negatives`
- 変更　UI-250　`tests/test_native_sheets.py::test_native_sheet_relative_cut_and_structural_references`
- 変更　UI-251　`tests/test_native_sheets.py::test_native_sheet_calculation_limits_and_unmanaged`
- 変更　UI-252　`tests/test_native_sheets.py::test_native_sheet_cross_pivot_chart`
- 変更　UI-253　`tests/test_spreadsheet_import.py::test_spreadsheet_import_csv_encodings_typed_literals`
- 変更　UI-254　`tests/test_spreadsheet_import.py::test_spreadsheet_import_xlsx_styles_formula_and_loss`
- 変更　UI-255　`tests/test_spreadsheet_import.py::test_spreadsheet_import_security_bounds_and_no_unknown_cache`
- 変更　UI-256　`tests/test_spreadsheet_import.py::test_spreadsheet_import_typed_and_package_boundaries`
- 変更　UI-259　`tests/test_spreadsheet_export.py::test_spreadsheet_export_visible_projection_and_formula_scope`
- 変更　UI-260　`tests/test_spreadsheet_export.py::test_spreadsheet_export_excel_roundtrip_csv_injection`
- 変更　UI-261　`tests/test_spreadsheet_export.py::test_spreadsheet_export_pivot_chart_scope_and_image`
- 変更　UI-262　`tests/test_spreadsheet_export.py::test_spreadsheet_export_print_plan_and_errors`
- 変更　UI-263　`tests/test_spreadsheet_export.py::test_spreadsheet_export_styles_values_and_boundaries`
- 変更　UI-267　`tests/test_native_capacity.py::test_native_capacity_backend_schema_and_storage`
- 変更　UI-268　`tests/test_native_capacity.py::test_native_capacity_cells_text_and_formula_boundaries`
- 変更　UI-269　`tests/test_native_capacity.py::test_native_capacity_backend_cells_unicode_limit`
- 変更　UI-270　`tests/test_native_capacity.py::test_native_capacity_pivot_chart_and_import_boundaries`
- 変更　UI-273　`tests/test_native_capacity.py::test_native_capacity_real_reference_pivot_chart_limits`
- 変更　UI-274　`tests/test_native_capacity.py::test_native_capacity_syntax_cache_equivalence`
- 変更　UI-276　`tests/test_native_travel_journey.py::test_native_travel_receipt_mutants`
- 変更　UI-277　`tests/test_native_travel_journey.py::test_native_travel_receipt_missing_and_device`
- 変更　UI-279　`tests/test_native_travel_journey.py::test_native_travel_actual_defect_observation`

変更理由：Gitコミット本文の明記
- `3d52dee11a6597ff938e646a7113d65bd877a408` 要件への影響：機能追加
- `3d52dee11a6597ff938e646a7113d65bd877a408` 受入変更理由：QA-570・QA-571 で画面配布、実際の起動、権限変更時の表示状態を検査する。QA-567～569 の分割前とのHTTP照合を維持する。QA-596 で原本の上書き拒否と本文読取失敗時の解放を検査する。個別の受入条件は実装・検査の移動先に従って参照を移し、同じ観測点と禁止方向を保つ。

実装・資材影響：静的影響候補あり
- 静的変更 866 件、影響候補 610 条件、未追跡 22 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、ACCESS-046、ACCESS-047、ACCESS-048、ACCESS-049、ACCESS-050、ACCESS-051、ACCESS-052、ACCESS-053、ACCESS-054、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、KNOW-041、KNOW-042、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、OPS-054、OPS-055、OPS-056、OPS-057、OPS-058、OPS-059、OPS-060、OPS-061、OPS-062、OPS-063、OPS-064、OPS-070、OPS-071、OPS-072、OPS-187、OPS-188、OPS-189、OPS-190、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-052、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、QA-002、QA-003、QA-004、QA-006、QA-008、QA-009、QA-010、QA-011、QA-012、QA-013、QA-014、QA-015、QA-016、QA-017、QA-018、QA-019、QA-020、QA-021、QA-023、QA-024、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-033、QA-036、QA-037、QA-038、QA-039、QA-040、QA-041、QA-042、QA-043、QA-044、QA-045、QA-046、QA-047、QA-048、QA-049、QA-050、QA-051、QA-052、QA-053、QA-054、QA-055、QA-056、QA-057、QA-058、QA-060、QA-061、QA-062、QA-063、QA-064、QA-065、QA-066、QA-068、QA-069、QA-070、QA-071、QA-072、QA-073、QA-074、QA-075、QA-076、QA-077、QA-078、QA-091、QA-092、QA-093、QA-094、QA-095、QA-096、QA-097、QA-098、QA-099、QA-100、QA-101、QA-102、QA-103、QA-110、QA-111、QA-112、QA-113、QA-114、QA-115、QA-116、QA-117、QA-118、QA-119、QA-120、QA-121、QA-122、QA-123、QA-124、QA-125、QA-126、QA-127、QA-128、QA-129、QA-130、QA-131、QA-132、QA-133、QA-134、QA-135、QA-136、QA-137、QA-138、QA-139、QA-140、QA-141、QA-142、QA-143、QA-144、QA-145、QA-146、QA-147、QA-148、QA-149、QA-150、QA-151、QA-152、QA-154、QA-155、QA-156、QA-157、QA-158、QA-159、QA-160、QA-161、QA-162、QA-165、QA-166、QA-167、QA-168、QA-169、QA-170、QA-171、QA-172、QA-173、QA-175、QA-176、QA-177、QA-178、QA-179、QA-180、QA-181、QA-182、QA-183、QA-184、QA-185、QA-186、QA-187、QA-188、QA-189、QA-191、QA-193、QA-194、QA-195、QA-196、QA-197、QA-198、QA-199、QA-200、QA-201、QA-202、QA-203、QA-204、QA-205、QA-206、QA-207、QA-208、QA-209、QA-210、QA-211、QA-212、QA-213、QA-214、QA-215、QA-216、QA-217、QA-218、QA-219、QA-220、QA-221、QA-222、QA-223、QA-224、QA-225、QA-226、QA-227、QA-229、QA-230、QA-231、QA-233、QA-234、QA-235、QA-236、QA-237、QA-238、QA-239、QA-240、QA-241、QA-242、QA-243、QA-244、QA-245、QA-246、QA-247、QA-248、QA-249、QA-250、QA-251、QA-252、QA-253、QA-254、QA-255、QA-256、QA-257、QA-258、QA-259、QA-260、QA-261、QA-262、QA-264、QA-266、QA-268、QA-274、QA-276、QA-278、QA-280、QA-282、QA-284、QA-288、QA-292、QA-294、QA-296、QA-298、QA-302、QA-304、QA-306、QA-308、QA-310、QA-312、QA-314、QA-316、QA-318、QA-320、QA-322、QA-326、QA-328、QA-330、QA-332、QA-334、QA-336、QA-338、QA-340、QA-342、QA-344、QA-346、QA-348、QA-352、QA-356、QA-358、QA-360、QA-364、QA-366、QA-368、QA-370、QA-372、QA-374、QA-376、QA-378、QA-384、QA-388、QA-390、QA-392、QA-394、QA-408、QA-409、QA-411、QA-413、QA-416、QA-428、QA-511、QA-512、QA-513、QA-514、QA-515、QA-516、QA-517、QA-518、QA-519、QA-520、QA-521、QA-522、QA-523、QA-524、QA-525、QA-526、QA-527、QA-528、QA-529、QA-530、QA-531、QA-532、QA-533、QA-534、QA-536、QA-537、QA-538、QA-539、QA-540、QA-541、QA-542、QA-544、QA-545、QA-546、QA-547、QA-548、QA-549、QA-550、QA-551、QA-552、QA-553、QA-554、QA-555、QA-556、QA-557、QA-558、QA-559、QA-560、QA-561、QA-562、QA-563、QA-564、QA-565、QA-566、QA-567、QA-568、QA-570、QA-571、QA-596、UI-001、UI-002、UI-003、UI-034、UI-036、UI-037、UI-052、UI-053、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-064、UI-065、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077、UI-078、UI-080、UI-081、UI-082、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-091、UI-092、UI-093、UI-189、UI-191、UI-192、UI-193、UI-195、UI-196、UI-197、UI-198、UI-199、UI-200、UI-201、UI-202、UI-203、UI-204、UI-205、UI-207、UI-208、UI-209、UI-212、UI-213、UI-214、UI-215、UI-218、UI-219、UI-221、UI-224、UI-225、UI-226、UI-229、UI-230、UI-231、UI-232、UI-233、UI-235、UI-236、UI-237、UI-238、UI-239、UI-240、UI-241、UI-242、UI-244、UI-247、UI-248、UI-249、UI-250、UI-251、UI-252、UI-253、UI-254、UI-255、UI-256、UI-259、UI-260、UI-261、UI-262、UI-263、UI-267、UI-268、UI-269、UI-270、UI-272、UI-273、UI-274、UI-276、UI-277、UI-279、UI-280

DB移行：移行定義が変更
- 対象定義　`packages/database/src/store.py::connect`
- 当時の明示対応　OPS-006　`tests/test_storage.py::test_migration`

永続ストレージ配備 `packages/infra/app.py`：既知の永続ストレージ配備定義の差分なし

非掲載経路 `/login/session`：既知の経路・参照実装の差分なし

## a10538da8622ab40faa90bc979f251720980ace4

第一親：3d52dee11a6597ff938e646a7113d65bd877a408
Gitの件名：Merge pull request #449 from tsuji-tomonori/issue-115-live

- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-071　`tests/architecture/test_browser_python_trace.py::test_browser_python_sources_keep_distinct_relative_paths`
- 変更　QA-110　`tests/architecture/test_screen_routes99.py::test_screen_route_inventory`
- 変更　QA-111　`tests/architecture/test_screen_routes99.py::test_reader_action_receipt`
- 変更　QA-209　`tests/architecture/test_expanded_unit88.py::test_browser_observer_release_independent_unit`
- 変更　QA-219　`tests/architecture/test_expanded_unit88.py::test_cli_build_receipt_orchestration_unit`
- 変更　QA-222　`tests/architecture/test_expanded_unit88.py::test_core_capture_independent_unit`
- 変更　QA-231　`tests/architecture/test_expanded_unit88.py::test_native_browser_runner_independent_unit`
- 変更　QA-246　`tests/architecture/test_screen_routes99.py::test_screen_source_input_controls`
- 変更　QA-259　`tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs`
- 変更　QA-288　`tests/architecture/test_browser_python_trace.py::test_guide_capture_rejoins_same_source`
- 変更　QA-334　`tests/architecture/test_screen_routes99.py::test_dashboard_action_receipt`
- 変更　QA-558　`tests/architecture/test_development.py::test_development_registry`
- 変更　QA-560　`tests/architecture/test_development.py::test_development_evidence`
- 変更　QA-570　`tests/architecture/layout/test_boundaries.py::test_layout_browser`
- 追加　QA-572　`tests/architecture/test_ui_controls.py::test_ui_control_contract`
- 追加　QA-573　`tests/architecture/test_ui_controls.py::test_ui_control_styles`
- 追加　QA-574　`packages/frontend/tests/test_controls.py::test_control_attributes`
- 追加　QA-575　`tests/architecture/test_manual_catalog.py::test_manual_catalog`
- 追加　QA-576　`tests/architecture/test_manual_catalog.py::test_manual_public`
- 追加　QA-577　`packages/frontend/tests/test_articles.py::test_article_permissions`
- 追加　QA-578　`tests/architecture/test_guide_pages.py::test_guide_components`
- 追加　QA-579　`tests/architecture/test_guide_pages.py::test_guide_page_sources`
- 追加　QA-580　`tests/architecture/test_guide_pages.py::test_guide_page_release`
- 追加　QA-592　`tests/architecture/test_manual_actions.py::test_operation_guide_source`
- 追加　QA-593　`tests/architecture/test_manual_actions.py::test_operation_guide_intervals`
- 追加　QA-594　`tests/architecture/test_input_observations.py::test_input_observations`
- 追加　QA-595　`tests/architecture/test_input_observations.py::test_input_inventory_reachable`
- 変更　UI-058　`tests/architecture/test_portal.py::test_guide_followups_match_registered_steps_and_conditions`
- 変更　UI-090　`tests/architecture/test_input_inventory.py::test_input_inventory_matches_declarations`

変更理由：Gitコミット本文の明記
- `a10538da8622ab40faa90bc979f251720980ace4` 要件への影響：機能追加
- `a10538da8622ab40faa90bc979f251720980ace4` 受入変更理由：QA-071 で、画面が読む操作案内の登録・参照先・ファイル欠落を検査する。QA-572～574 は画面の操作部品、QA-575～577 は役割別の画面索引と記事、QA-578～580 は閲覧専用の操作例、QA-592・593 は手動の通信起点と案内の対応を検査する。QA-111 は旧版・新版の同名添付を照合し、QA-209 は案内に結び付ける集約用の試験データにも画面、通信、保存確認を含める。QA-110・334 の既存の分母と通信を保持して通知の手動再取得を追加し、承認経路の試行と保存前確認、隔離した表計算での出力前の再認可を区別する。QA-594・595 で入力の根拠とブラウザー実測の対応、測定漏れの拒否を加える。UI-058 は通常画面と隔離画面の分母を区別し、登録件数と各条件の相互参照を検査する。QA-246 では画面部品の呼出し元を操作登録と双方向に照合し、動的な操作の表示条件とイベントの出典を追加した。共通部品、入力追加、配布・再生成に関係する試験も更新した。

実装・資材影響：静的影響候補あり
- 静的変更 197 件、影響候補 227 条件、未追跡 1 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-009、ACCESS-014、ACCESS-015、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-028、ACCESS-029、ACCESS-032、ACCESS-035、ACCESS-040、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-046、ACCESS-050、ACCESS-052、KNOW-004、KNOW-005、KNOW-007、KNOW-035、KNOW-036、KNOW-042、OPS-030、OPS-045、OPS-049、OPS-051、OPS-052、OPS-053、OPS-057、OPS-060、OPS-187、OPS-188、OPS-189、OPS-190、PUB-001、PUB-036、PUB-038、PUB-039、PUB-045、PUB-047、PUB-048、PUB-194、QA-002、QA-003、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-024、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-046、QA-047、QA-049、QA-050、QA-051、QA-054、QA-055、QA-056、QA-057、QA-069、QA-071、QA-072、QA-073、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-110、QA-111、QA-126、QA-128、QA-132、QA-133、QA-135、QA-144、QA-146、QA-147、QA-150、QA-157、QA-159、QA-160、QA-166、QA-170、QA-178、QA-191、QA-195、QA-196、QA-199、QA-203、QA-208、QA-209、QA-211、QA-213、QA-219、QA-222、QA-223、QA-226、QA-227、QA-229、QA-231、QA-235、QA-237、QA-240、QA-245、QA-246、QA-247、QA-248、QA-250、QA-256、QA-257、QA-259、QA-260、QA-264、QA-268、QA-276、QA-280、QA-288、QA-302、QA-304、QA-306、QA-312、QA-326、QA-334、QA-338、QA-342、QA-356、QA-360、QA-368、QA-384、QA-409、QA-428、QA-511、QA-513、QA-555、QA-558、QA-559、QA-560、QA-561、QA-563、QA-564、QA-568、QA-570、QA-572、QA-573、QA-574、QA-575、QA-576、QA-577、QA-578、QA-579、QA-580、QA-592、QA-593、QA-594、QA-595、UI-002、UI-003、UI-034、UI-036、UI-037、UI-053、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077、UI-078、UI-080、UI-081、UI-082、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-091、UI-092、UI-093、UI-205

## 0578d11a548adf33ae6c629b80d61c90cf817860

第一親：a10538da8622ab40faa90bc979f251720980ace4
Gitの件名：Merge pull request #450 from tsuji-tomonori/issue-432-difference

- 変更　QA-010　`tests/architecture/test_verification.py::test_evidence_fan_in`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-074　`tests/architecture/test_quality_gates.py::test_provenance_coverage_gate`
- 変更　QA-103　`tests/architecture/test_history_impact.py::test_pr_impact_declaration`
- 変更　QA-150　`tests/architecture/test_quality_gates.py::test_raw_evidence_inputs_match_verified_producers`
- 追加　QA-581　`tests/architecture/test_difference.py::test_difference_source`
- 追加　QA-582　`tests/architecture/test_difference.py::test_difference_selection`
- 追加　QA-583　`tests/architecture/test_difference.py::test_difference_execution`
- 追加　QA-584　`tests/architecture/test_difference.py::test_edited_review`

変更理由：Gitコミット本文の明記
- `0578d11a548adf33ae6c629b80d61c90cf817860` 要件への影響：機能追加
- `0578d11a548adf33ae6c629b80d61c90cf817860` 受入変更理由：QA-581～584 で、変更・依存・観測からの検査計画、全件収集との一致、実行原本と最新本文の照合を検証する。既存の本文検査は専用ワークフローから同じ検証入口への接続を確認する。

実装・資材影響：静的影響候補あり
- 静的変更 58 件、影響候補 98 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、ACCESS-050、ACCESS-052、KNOW-042、OPS-049、OPS-060、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-051、QA-054、QA-057、QA-069、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-102、QA-103、QA-110、QA-126、QA-128、QA-132、QA-147、QA-150、QA-159、QA-166、QA-170、QA-178、QA-191、QA-195、QA-208、QA-209、QA-211、QA-213、QA-222、QA-223、QA-226、QA-231、QA-235、QA-245、QA-246、QA-247、QA-248、QA-256、QA-257、QA-259、QA-264、QA-268、QA-276、QA-288、QA-304、QA-360、QA-384、QA-428、QA-511、QA-513、QA-555、QA-558、QA-559、QA-560、QA-564、QA-575、QA-576、QA-579、QA-581、QA-582、QA-583、QA-584、QA-592、QA-594、QA-595、UI-002、UI-034、UI-058、UI-060、UI-090

## 7f2e77ff18e0502e87f609827984583d4d6b206a

第一親：0578d11a548adf33ae6c629b80d61c90cf817860
Gitの件名：Merge pull request #452 from tsuji-tomonori/issue-433-handbook

- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-259　`tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs`
- 追加　QA-585　`tests/architecture/test_entrypoints.py::test_developer_procedures`
- 追加　QA-586　`tests/architecture/test_entrypoints.py::test_procedure_targets`
- 追加　QA-587　`tests/architecture/test_entrypoints.py::test_procedure_secrecy`
- 追加　QA-588　`tests/architecture/test_entrypoints.py::test_local_portal_isolation`

変更理由：Gitコミット本文の明記
- `7f2e77ff18e0502e87f609827984583d4d6b206a` 要件への影響：機能追加
- `7f2e77ff18e0502e87f609827984583d4d6b206a` 受入変更理由：QA-585～588 で、タスクと実入口の対応、リンク切れや廃止引数、手書きの認証値、合成環境の分離を検査する。QA-259 で、資料がすべて揃ってから最終的なリンク検査を実行することを照合する。開発用の実行入口を既存の単体検証と配置規則にも登録する。

実装・資材影響：静的影響候補あり
- 静的変更 44 件、影響候補 106 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、ACCESS-050、ACCESS-052、KNOW-042、OPS-049、OPS-060、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-049、QA-051、QA-054、QA-057、QA-069、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-110、QA-126、QA-128、QA-132、QA-147、QA-150、QA-159、QA-166、QA-170、QA-178、QA-191、QA-195、QA-208、QA-209、QA-211、QA-213、QA-222、QA-223、QA-226、QA-231、QA-235、QA-237、QA-245、QA-246、QA-247、QA-248、QA-256、QA-257、QA-259、QA-264、QA-268、QA-276、QA-288、QA-304、QA-360、QA-384、QA-428、QA-511、QA-513、QA-555、QA-558、QA-559、QA-560、QA-564、QA-575、QA-576、QA-579、QA-581、QA-582、QA-583、QA-584、QA-585、QA-586、QA-587、QA-588、QA-592、QA-594、QA-595、UI-002、UI-034、UI-058、UI-060、UI-090

## 648922dfa40421c4fc6a882b9343e04effa0e36d

第一親：7f2e77ff18e0502e87f609827984583d4d6b206a
Gitの件名：Merge pull request #453 from tsuji-tomonori/issue-123-account-margins

- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-223　`tests/architecture/test_expanded_unit88.py::test_capacity_inventory_independent_unit`
- 追加　QA-589　`tests/architecture/test_account_capacity.py::test_capacity_account_source`
- 追加　QA-590　`tests/architecture/test_account_capacity.py::test_capacity_account_observation`
- 追加　QA-591　`tests/architecture/test_account_capacity.py::test_capacity_account_local_record`
- 追加　QA-597　`tests/architecture/test_account_capacity.py::test_capacity_service_estimates`

変更理由：Gitコミット本文の明記
- `648922dfa40421c4fc6a882b9343e04effa0e36d` 要件への影響：機能追加
- `648922dfa40421c4fc6a882b9343e04effa0e36d` 受入変更理由：QA-223・589 で検証用CDKの合成先の欠落、別アカウント・別リージョンの生成物を拒否する。QA-589～591 で合成原本と対象先の照合、未予約枠と既存の予約、追加予約の境界、照会失敗と記録先を検査する。QA-597 は構成分と公開値の差を単位別に照合する。専用の検査器を単体下限の対象とし、型検査のために開発用AWS SDKスタブだけを追加する。

実装・資材影響：静的影響候補あり
- 静的変更 36 件、影響候補 115 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：ACCESS-032、ACCESS-050、ACCESS-052、KNOW-042、OPS-049、OPS-054、OPS-060、OPS-070、OPS-071、QA-006、QA-008、QA-009、QA-010、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-030、QA-031、QA-032、QA-037、QA-039、QA-042、QA-045、QA-049、QA-051、QA-054、QA-057、QA-069、QA-074、QA-075、QA-077、QA-078、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-110、QA-126、QA-128、QA-132、QA-147、QA-150、QA-151、QA-159、QA-166、QA-170、QA-178、QA-191、QA-195、QA-208、QA-209、QA-211、QA-213、QA-222、QA-223、QA-226、QA-231、QA-235、QA-237、QA-245、QA-246、QA-247、QA-248、QA-256、QA-257、QA-259、QA-264、QA-268、QA-276、QA-282、QA-288、QA-304、QA-360、QA-378、QA-384、QA-428、QA-511、QA-513、QA-555、QA-558、QA-559、QA-560、QA-564、QA-575、QA-576、QA-579、QA-581、QA-582、QA-583、QA-584、QA-585、QA-586、QA-587、QA-589、QA-590、QA-591、QA-592、QA-594、QA-595、QA-597、UI-002、UI-034、UI-058、UI-060、UI-090

## 408b919de50df6892a4c5beb08f2f5605d59a9f9

第一親：648922dfa40421c4fc6a882b9343e04effa0e36d
Gitの件名：Merge pull request #484 from tsuji-tomonori/issue-88-observation

- 変更　QA-012　`tests/architecture/test_http_evidence.py::test_package_coverage_gate`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-040　`tests/architecture/test_quality_gates.py::test_coverage_inventory`
- 変更　QA-296　`tests/test_storage.py::test_public_reference_and_indexed_citation_binding`

変更理由：Gitコミット本文の明記
- `408b919de50df6892a4c5beb08f2f5605d59a9f9` 要件への影響：機能変更
- `408b919de50df6892a4c5beb08f2f5605d59a9f9` 受入変更理由：QA-296 は要求IDに金額と同じ数字が含まれるだけで誤判定していた。金額を含むIDを固定し、失効後と偽の索引に対して回答・引用・状態と識別情報を全項目で検査する。単体・全体を別々に集計し、画面と検証ツールを含む全7領域を一つずつ判定する。集約値だけが高い場合、画面の分岐84％、検証器の行89％、片方の測定欠落をそれぞれ拒否する。QA-040 は符号付きの定数、常に真になるタプル、自己比較だけの論理積、空の反復で到達しない検査式を新たに検出する。

実装・資材影響：静的影響候補あり
- 静的変更 19 件、影響候補 53 条件、未追跡 0 件、復元不能 0 ファイル。
- 候補条件：KNOW-042、QA-009、QA-012、QA-015、QA-021、QA-025、QA-026、QA-031、QA-040、QA-051、QA-057、QA-059、QA-060、QA-061、QA-063、QA-064、QA-065、QA-069、QA-074、QA-075、QA-076、QA-077、QA-078、QA-103、QA-126、QA-128、QA-132、QA-144、QA-150、QA-177、QA-189、QA-211、QA-219、QA-221、QA-222、QA-227、QA-243、QA-249、QA-255、QA-259、QA-261、QA-264、QA-288、QA-296、QA-511、QA-513、QA-558、QA-559、QA-560、QA-581、QA-582、QA-584、UI-034

## 405a64c44b16677b8ea1f538502304734b41a47b

第一親：408b919de50df6892a4c5beb08f2f5605d59a9f9
Gitの件名：Merge pull request #486 from tsuji-tomonori/issue-454-office

- 変更　ACCESS-016　`tests/test_http_contracts.py::test_invalid_body`
- 変更　ACCESS-051　`tests/test_model_authorization.py::test_remaining_lifecycle96`
- 変更　OPS-012　`tests/architecture/test_distribution.py::test_lambda_sources`
- 変更　PUB-001　`tests/test_publication.py::test_publication`
- 変更　PUB-002　`tests/test_publication.py::test_revision_conflict`
- 変更　PUB-003　`tests/test_governance.py::test_publication_roles_and_history`
- 変更　PUB-004　`tests/test_controls.py::test_revision_limits`
- 変更　PUB-005　`tests/test_controls.py::test_queue_publication`
- 変更　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 変更　PUB-007　`tests/test_governance.py::test_revoked_publication_approver`
- 変更　PUB-031　`tests/test_model_authorization.py::test_decision_replay`
- 変更　PUB-032　`tests/test_publication.py::test_legacy_vote_replay`
- 変更　PUB-033　`tests/architecture/test_portal.py::test_editor_preview_contract`
- 変更　PUB-034　`tests/test_publication.py::test_editor_old_revision`
- 変更　PUB-035　`tests/test_storage.py::test_committed_outbox`
- 変更　PUB-036　`tests/test_publication.py::test_rejected_vote_state`
- 変更　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 変更　PUB-038　`tests/test_governance.py::test_publication_withdrawal`
- 変更　PUB-039　`tests/test_governance.py::test_personal_shelf`
- 変更　PUB-040　`tests/test_governance.py::test_personal_notices`
- 変更　PUB-041　`tests/test_storage.py::test_document_windows`
- 変更　PUB-042　`tests/test_governance.py::test_publication_control`
- 変更　PUB-045　`tests/test_publication.py::test_review_comparison`
- 変更　PUB-046　`tests/test_governance.py::test_personal_draft_attachments`
- 変更　PUB-047　`tests/test_api.py::test_revision_cover_roundtrip`
- 変更　PUB-048　`tests/architecture/test_portal.py::test_publication_control_explains_each_effect`
- 変更　PUB-049　`tests/test_governance.py::test_reader_current_publication`
- 変更　PUB-050　`tests/test_publication_scope_journey.py::test_publication_scopes_and_versions_across_channels`
- 変更　PUB-051　`tests/test_approval_graph.py::test_parallel_publication_graph`
- 変更　PUB-052　`tests/test_storage.py::test_catalog_pages`
- 変更　PUB-187　`tests/test_native_spreadsheets.py::test_native_spreadsheet_revision_roundtrip`
- 変更　PUB-188　`tests/test_native_spreadsheets.py::test_native_spreadsheet_invalid_references`
- 変更　PUB-189　`tests/test_native_spreadsheets.py::test_native_spreadsheet_atomic_retry`
- 変更　PUB-190　`tests/test_native_spreadsheets.py::test_native_spreadsheet_draft_and_recovery`
- 変更　PUB-194　`tests/test_native_spreadsheets.py::test_native_spreadsheet_production_flag_denied`
- 追加　PUB-455　`tests/test_office_package.py::test_office_455_1_evidence`
- 追加　PUB-456　`tests/test_office_package.py::test_office_455_2_format_detection`
- 追加　PUB-457　`tests/test_office_package.py::test_office_455_3_preserved_extensions`
- 追加　PUB-458　`tests/test_office_package.py::test_office_456_1_limits`
- 追加　PUB-459　`tests/test_office_package.py::test_office_456_2_nonexecution`
- 追加　PUB-460　`tests/test_office_versions.py::test_office_456_3_failed_import`
- 追加　PUB-461　`tests/test_office_versions.py::test_office_download_permissions`
- 追加　PUB-462　`tests/test_office_package.py::test_office_457_2_distribution`
- 追加　PUB-463　`tests/test_office_versions.py::test_office_457_3_publication`
- 追加　PUB-464　`tests/test_office_capacity.py::test_office_458_1_budgets`
- 追加　PUB-465　`tests/test_office_capacity.py::test_office_458_2_performance`
- 追加　PUB-466　`tests/test_office_capacity.py::test_office_458_3_recovery`
- 追加　PUB-467　`tests/test_office_evidence.py::test_office_459_1_business_journeys`
- 追加　PUB-468　`tests/test_office_evidence.py::test_office_459_2_oracle`
- 追加　PUB-469　`tests/test_office_evidence.py::test_office_459_3_scope`
- 追加　PUB-470　`tests/test_office_versions.py::test_office_460_1_concurrent_positions`
- 追加　PUB-471　`tests/test_office_versions.py::test_office_460_2_resend`
- 追加　PUB-472　`tests/test_office_versions.py::test_office_460_3_revoked`
- 追加　PUB-473　`tests/test_office_workbook.py::test_office_461_1_whole_book`
- 追加　PUB-474　`tests/test_office_workbook.py::test_office_461_2_references`
- 追加　PUB-475　`tests/test_office_workbook.py::test_office_461_3_rich_cells`
- 追加　PUB-476　`tests/test_office_formula.py::test_office_462_1_semantics`
- 追加　PUB-477　`tests/test_office_formula.py::test_office_462_2_dates`
- 追加　PUB-478　`tests/test_office_formula.py::test_office_462_3_calculation_lock`
- 追加　PUB-479　`tests/test_office_formula.py::test_office_463_1_function_index`
- 追加　PUB-480　`tests/test_office_formula.py::test_office_463_2_dynamic_arrays`
- 追加　PUB-481　`tests/test_office_formula.py::test_office_463_3_names_and_lambda`
- 追加　PUB-482　`tests/test_office_rules.py::test_office_464_1_number_and_cell_styles`
- 追加　PUB-483　`tests/test_office_rules.py::test_office_464_2_validation_and_conditions`
- 追加　PUB-484　`tests/test_office_rules.py::test_office_464_3_protection`
- 追加　PUB-485　`tests/test_office_tables.py::test_office_465_1_structured_table`
- 追加　PUB-486　`tests/test_office_tables.py::test_office_465_2_filters`
- 追加　PUB-487　`tests/test_office_tables.py::test_office_465_3_clipboard`
- 追加　PUB-488　`tests/test_office_pivot.py::test_office_466_1_pivots`
- 追加　PUB-489　`tests/test_office_pivot.py::test_office_466_2_pivot_filters`
- 追加　PUB-490　`tests/test_office_pivot.py::test_office_466_3_cache`
- 追加　PUB-491　`tests/test_office_charts.py::test_office_467_1_chart_kinds`
- 追加　PUB-492　`tests/test_office_charts.py::test_office_467_2_chart_series`
- 追加　PUB-493　`tests/test_office_charts.py::test_office_467_3_drawing`
- 追加　PUB-494　`tests/test_office_print.py::test_office_468_1_page_setup`
- 追加　PUB-495　`tests/test_office_print.py::test_office_468_2_notes`
- 追加　PUB-496　`tests/test_office_print.py::test_office_468_3_print_pdf`
- 追加　PUB-497　`tests/test_office_data.py::test_office_469_1_dependencies`
- 追加　PUB-498　`tests/test_office_data.py::test_office_469_2_cached_values`
- 追加　PUB-499　`tests/test_office_data.py::test_office_469_3_pipeline`
- 追加　PUB-500　`tests/test_office_analysis.py::test_office_470_1_analysis`
- 追加　PUB-501　`tests/test_office_analysis.py::test_office_470_2_formula_diagnostics`
- 追加　PUB-502　`tests/test_office_analysis.py::test_office_470_3_template`
- 追加　PUB-503　`tests/test_office_document.py::test_office_471_1_document_structure`
- 追加　PUB-504　`tests/test_office_document.py::test_office_471_2_markdown`
- 追加　PUB-505　`tests/test_office_document.py::test_office_471_3_immutable_word_parts`
- 追加　PUB-506　`tests/test_office_typography.py::test_office_472_1_character_style`
- 追加　PUB-507　`tests/test_office_typography.py::test_office_472_2_paragraph_style`
- 追加　PUB-508　`tests/test_office_typography.py::test_office_472_3_inherit_and_override`
- 追加　PUB-509　`tests/test_office_japanese.py::test_office_473_1_japanese_layout`
- 追加　PUB-510　`tests/test_office_japanese.py::test_office_473_2_vertical_ruby`
- 追加　PUB-511　`tests/test_office_japanese.py::test_office_473_3_reconversion`
- 追加　PUB-512　`tests/test_office_sections.py::test_office_474_1_sections`
- 追加　PUB-513　`tests/test_office_sections.py::test_office_474_2_headers`
- 追加　PUB-514　`tests/test_office_sections.py::test_office_474_3_word_print`
- 追加　PUB-515　`tests/test_office_outline.py::test_office_475_1_numbering`
- 追加　PUB-516　`tests/test_office_outline.py::test_office_475_2_contents`
- 追加　PUB-517　`tests/test_office_outline.py::test_office_475_3_field_preview`
- 追加　PUB-518　`tests/test_office_word_table.py::test_office_476_1_grid`
- 追加　PUB-519　`tests/test_office_word_table.py::test_office_476_2_borders`
- 追加　PUB-520　`tests/test_office_word_table.py::test_office_476_3_repeated_headers`
- 追加　PUB-521　`tests/test_office_media.py::test_office_477_1_pictures`
- 追加　PUB-522　`tests/test_office_media.py::test_office_477_2_shapes`
- 追加　PUB-523　`tests/test_office_media.py::test_office_477_3_chart_book`
- 追加　PUB-524　`tests/test_office_review.py::test_office_478_1_comment_threads`
- 追加　PUB-525　`tests/test_office_review.py::test_office_478_2_scope`
- 追加　PUB-526　`tests/test_office_review.py::test_office_478_3_compare`
- 追加　PUB-527　`tests/test_office_sources.py::test_office_479_1_footnotes`
- 追加　PUB-528　`tests/test_office_sources.py::test_office_479_2_bibliography`
- 追加　PUB-529　`tests/test_office_sources.py::test_office_479_3_equations`
- 追加　PUB-530　`tests/test_office_editing.py::test_office_480_1_replace`
- 追加　PUB-531　`tests/test_office_editing.py::test_office_480_2_proofread`
- 追加　PUB-532　`tests/test_office_editing.py::test_office_480_3_paste_accessibility`
- 追加　PUB-533　`tests/test_office_form.py::test_office_481_1_template`
- 追加　PUB-534　`tests/test_office_form.py::test_office_481_2_controls`
- 追加　PUB-535　`tests/test_office_form.py::test_office_481_3_restrictions`
- 追加　PUB-536　`tests/test_office_merge.py::test_office_482_1_recipients`
- 追加　PUB-537　`tests/test_office_merge.py::test_office_482_2_fields`
- 追加　PUB-538　`tests/test_office_merge.py::test_office_482_3_delivery`
- 変更　QA-002　`tests/architecture/test_dependencies.py::test_package_dependencies`
- 変更　QA-003　`tests/architecture/test_dependencies.py::test_dependency_rule_examples`
- 変更　QA-006　`tests/architecture/test_design_docs.py::test_generated_design`
- 変更　QA-025　`tests/architecture/test_quality_gates.py::test_acceptance_verdict`
- 変更　QA-034　`tests/architecture/test_dependencies.py::test_source_safety`
- 変更　QA-051　`tests/architecture/test_distribution.py::test_encoder_unit_guard`
- 変更　QA-057　`tests/architecture/test_distribution.py::test_lambda_build_coverage_keeps_runtime_and_unit_separate`
- 変更　QA-110　`tests/architecture/test_screen_routes99.py::test_screen_route_inventory`
- 変更　QA-114　`tests/test_storage.py::test_storage_route_journey`
- 変更　QA-130　`tests/architecture/test_expanded_unit88.py::test_expanded_http_contract_unit_boundaries`
- 変更　QA-142　`tests/architecture/test_http_evidence.py::test_catalog_view_compatibility_contract`
- 変更　QA-158　`tests/test_http_contracts.py::test_native_rule_http_boundaries`
- 変更　QA-162　`tests/test_http_contracts.py::test_native_layout_http_boundaries`
- 変更　QA-176　`tests/test_http_contracts.py::test_personal_draft_retry_http`
- 変更　QA-182　`tests/test_http_contracts.py::test_http_envelope_contract`
- 変更　QA-221　`tests/architecture/test_expanded_unit88.py::test_lambda_builder_receipt_unit`
- 変更　QA-246　`tests/architecture/test_screen_routes99.py::test_screen_source_input_controls`
- 変更　QA-259　`tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs`
- 変更　QA-555　`tests/architecture/test_tutorial.py::test_tutorial_privacy`
- 変更　QA-567　`tests/architecture/layout/test_boundaries.py::test_layout_http`
- 変更　QA-570　`tests/architecture/layout/test_boundaries.py::test_layout_browser`
- 変更　UI-055　`tests/architecture/test_portal.py::test_attachment_failure_then_retry_uses_same_revision`
- 変更　UI-090　`tests/architecture/test_input_inventory.py::test_input_inventory_matches_declarations`

変更理由：Gitに明記なし（件名のみ）

実装・資材影響：静的影響候補あり
- 静的変更 1803 件、影響候補 500 条件、未追跡 54 件、復元不能 0 ファイル。
- 候補条件：ACCESS-001、ACCESS-002、ACCESS-003、ACCESS-004、ACCESS-005、ACCESS-006、ACCESS-007、ACCESS-008、ACCESS-009、ACCESS-010、ACCESS-011、ACCESS-012、ACCESS-013、ACCESS-014、ACCESS-015、ACCESS-016、ACCESS-017、ACCESS-018、ACCESS-019、ACCESS-020、ACCESS-021、ACCESS-022、ACCESS-023、ACCESS-024、ACCESS-025、ACCESS-026、ACCESS-027、ACCESS-028、ACCESS-029、ACCESS-030、ACCESS-031、ACCESS-032、ACCESS-033、ACCESS-035、ACCESS-040、ACCESS-041、ACCESS-042、ACCESS-043、ACCESS-044、ACCESS-045、ACCESS-046、ACCESS-047、ACCESS-048、ACCESS-049、ACCESS-050、ACCESS-051、ACCESS-052、ACCESS-053、ACCESS-054、KNOW-001、KNOW-002、KNOW-003、KNOW-004、KNOW-005、KNOW-006、KNOW-007、KNOW-035、KNOW-036、KNOW-037、KNOW-038、KNOW-039、KNOW-040、KNOW-041、KNOW-042、OPS-001、OPS-002、OPS-003、OPS-004、OPS-005、OPS-006、OPS-007、OPS-008、OPS-009、OPS-010、OPS-011、OPS-012、OPS-013、OPS-014、OPS-015、OPS-016、OPS-017、OPS-018、OPS-019、OPS-020、OPS-030、OPS-039、OPS-040、OPS-041、OPS-042、OPS-044、OPS-045、OPS-046、OPS-047、OPS-048、OPS-049、OPS-050、OPS-051、OPS-052、OPS-053、OPS-054、OPS-055、OPS-056、OPS-057、OPS-058、OPS-059、OPS-060、OPS-061、OPS-062、OPS-063、OPS-064、OPS-070、OPS-071、OPS-072、OPS-187、OPS-188、OPS-189、OPS-190、PUB-001、PUB-002、PUB-003、PUB-004、PUB-005、PUB-006、PUB-007、PUB-031、PUB-032、PUB-033、PUB-034、PUB-035、PUB-036、PUB-037、PUB-038、PUB-039、PUB-040、PUB-041、PUB-042、PUB-045、PUB-046、PUB-047、PUB-048、PUB-049、PUB-050、PUB-051、PUB-052、PUB-187、PUB-188、PUB-189、PUB-190、PUB-194、PUB-455、PUB-456、PUB-457、PUB-458、PUB-459、PUB-460、PUB-461、PUB-462、PUB-463、PUB-464、PUB-465、PUB-466、PUB-467、PUB-468、PUB-469、PUB-470、PUB-471、PUB-472、PUB-473、PUB-474、PUB-475、PUB-476、PUB-477、PUB-478、PUB-479、PUB-480、PUB-481、PUB-482、PUB-483、PUB-484、PUB-485、PUB-486、PUB-487、PUB-488、PUB-489、PUB-490、PUB-491、PUB-492、PUB-493、PUB-494、PUB-495、PUB-496、PUB-497、PUB-498、PUB-499、PUB-500、PUB-501、PUB-502、PUB-503、PUB-504、PUB-505、PUB-506、PUB-507、PUB-508、PUB-509、PUB-510、PUB-511、PUB-512、PUB-513、PUB-514、PUB-515、PUB-516、PUB-517、PUB-518、PUB-519、PUB-520、PUB-521、PUB-522、PUB-523、PUB-524、PUB-525、PUB-526、PUB-527、PUB-528、PUB-529、PUB-530、PUB-531、PUB-532、PUB-533、PUB-534、PUB-535、PUB-536、PUB-537、PUB-538、QA-002、QA-003、QA-004、QA-006、QA-008、QA-009、QA-010、QA-011、QA-013、QA-015、QA-017、QA-018、QA-020、QA-021、QA-023、QA-025、QA-026、QA-027、QA-029、QA-030、QA-031、QA-032、QA-037、QA-039、QA-041、QA-042、QA-045、QA-046、QA-047、QA-048、QA-049、QA-050、QA-051、QA-054、QA-057、QA-068、QA-069、QA-070、QA-071、QA-072、QA-073、QA-074、QA-075、QA-077、QA-078、QA-091、QA-092、QA-093、QA-094、QA-095、QA-096、QA-097、QA-098、QA-100、QA-101、QA-102、QA-103、QA-110、QA-114、QA-115、QA-118、QA-119、QA-120、QA-121、QA-122、QA-126、QA-127、QA-128、QA-129、QA-130、QA-132、QA-133、QA-135、QA-136、QA-138、QA-139、QA-140、QA-141、QA-142、QA-144、QA-146、QA-147、QA-148、QA-150、QA-155、QA-156、QA-157、QA-158、QA-159、QA-160、QA-161、QA-162、QA-165、QA-166、QA-167、QA-170、QA-175、QA-176、QA-178、QA-179、QA-182、QA-183、QA-185、QA-186、QA-187、QA-188、QA-191、QA-195、QA-196、QA-197、QA-199、QA-202、QA-203、QA-205、QA-207、QA-208、QA-209、QA-211、QA-212、QA-213、QA-215、QA-219、QA-220、QA-221、QA-222、QA-223、QA-224、QA-225、QA-226、QA-227、QA-229、QA-231、QA-233、QA-235、QA-237、QA-240、QA-244、QA-245、QA-246、QA-247、QA-248、QA-250、QA-253、QA-254、QA-255、QA-256、QA-257、QA-259、QA-260、QA-261、QA-262、QA-264、QA-268、QA-276、QA-280、QA-288、QA-302、QA-304、QA-306、QA-308、QA-312、QA-326、QA-338、QA-340、QA-342、QA-348、QA-356、QA-360、QA-368、QA-370、QA-374、QA-384、QA-392、QA-394、QA-409、QA-428、QA-511、QA-512、QA-513、QA-516、QA-517、QA-518、QA-519、QA-532、QA-536、QA-537、QA-545、QA-546、QA-547、QA-548、QA-555、QA-556、QA-557、QA-558、QA-559、QA-560、QA-561、QA-563、QA-564、QA-567、QA-568、QA-570、QA-572、QA-573、QA-575、QA-576、QA-578、QA-579、QA-580、QA-581、QA-582、QA-583、QA-584、QA-585、QA-587、QA-589、QA-592、QA-593、QA-594、QA-595、UI-001、UI-002、UI-003、UI-034、UI-036、UI-037、UI-052、UI-053、UI-054、UI-055、UI-056、UI-057、UI-058、UI-059、UI-060、UI-061、UI-062、UI-063、UI-066、UI-067、UI-068、UI-069、UI-070、UI-071、UI-072、UI-073、UI-074、UI-075、UI-076、UI-077、UI-078、UI-079、UI-080、UI-081、UI-082、UI-083、UI-084、UI-085、UI-086、UI-087、UI-088、UI-089、UI-090、UI-091、UI-092、UI-093、UI-236

公開モデル `tests/formal/publication.qnt`：関連する形式検査先が変更
- 当時の明示対応　PUB-001　`tests/test_publication.py::test_publication`
- 当時の明示対応　PUB-006　`tests/test_publication.py::test_model_publication_replay`
- 当時の明示対応　PUB-037　`tests/test_storage.py::test_publication_interruptions`
- 当時の明示対応　PUB-038　`tests/test_governance.py::test_publication_withdrawal`

