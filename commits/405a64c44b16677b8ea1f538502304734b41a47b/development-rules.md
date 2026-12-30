# 開発規則

対象版 405a64c44b16677b8ea1f538502304734b41a47b　実行 52724018785　試行 1
[完了条件と検査・工程・適用ファイルからの逆引き](development-done.md)
[配布Pythonの責務・規模と個別上限](development-python.md)

## 操作部品の適用範囲

閲覧・実行・危険な変更はネイティブボタンで表示する。権限ごとのリンクを実際のメニューと照合し、Escapeで閉じた後は元のボタンにフォーカスを戻す。
一覧は折り返し、部品間の余白、重ね順と警告色は共通の変数を使う。特別な入力規則を持つ編集部品と利用者指定色は文書の表示と編集の範囲に限定する。

| 配布元 | 行 | 操作区分 | 処理 |
|---|---:|---|---|
| actions/reader_ai.py | 218 | view | select_citation |
| actions/reader_ai.py | 242 | execute | ask_reader |
| app.py | 180 | view | link |
| app.py | 200 | view | link |
| app.py | 227 | execute | update_ticket |
| app.py | 239 | view | link |
| app.py | 243 | view | show_inquiries |
| app.py | 245 | view | link |
| app.py | 247 | view | link |
| app.py | 257 | view | contact_operations |
| app.py | 263 | view | show_event |
| app.py | 267 | view | show_inquiries |
| app.py | 410 | view | audit_search |
| app.py | 411 | execute | audit_download |
| app.py | 451 | view | audit_search |
| app.py | 458 | view | audit_search |
| app.py | 470 | execute | edit_button |
| app.py | 477 | view | summarize |
| app.py | 552 | view | stats |
| app.py | 554 | view | stats |
| app.py | 583 | view | link |
| app.py | 626 | view | open_messages |
| app.py | 635 | view | link |
| app.py | 637 | view | link |
| app.py | 639 | execute | read_notice |
| app.py | 649 | execute | publish_message |
| app.py | 650 | view | visit |
| app.py | 664 | view | preview_message |
| app.py | 670 | view | link |
| app.py | 671 | conditional | shelf_change |
| app.py | 672 | execute | copy_link |
| app.py | 687 | view | link |
| app.py | 694 | view | filter_documents |
| app.py | 701 | view | link |
| app.py | 704 | view | link |
| app.py | 709 | view | select_citation |
| app.py | 711 | view | link |
| app.py | 717 | view | link |
| app.py | 719 | view | link |
| app.py | 722 | view | link |
| app.py | 727 | execute | apply_access |
| app.py | 729 | view | link |
| app.py | 732 | conditional | shelf_change |
| app.py | 759 | execute | authenticate |
| app.py | 773 | view | link |
| app.py | 775 | view | link |
| app.py | 779 | view | link |
| app.py | 808 | execute | example_question |
| app.py | 809 | execute | ask |
| app.py | 816 | view | select_citation |
| app.py | 818 | view | link |
| app.py | 828 | view | contact_operations |
| components/approval_ui.py | 155 | view | DOM |
| components/approval_ui.py | 334 | view | view_button |
| components/approval_ui.py | 348 | danger | remove_button |
| components/approval_ui.py | 361 | danger | remove_button |
| components/approval_ui.py | 362 | execute | edit_button |
| components/approval_ui.py | 373 | view | view_button |
| components/office_controls.py | 21 | execute | edit_button |
| components/office_controls.py | 25 | view | view_button |
| components/office_controls.py | 41 | execute | edit_button |
| components/office_controls.py | 43 | execute | edit_button |
| components/office_controls.py | 44 | view | view_button |
| components/office_controls.py | 68 | view | view_button |
| components/office_controls.py | 70 | execute | edit_button |
| components/office_controls.py | 122 | execute | edit_button |
| components/office_controls.py | 129 | view | view_button |
| components/office_controls.py | 130 | execute | edit_button |
| components/office_controls.py | 137 | execute | edit_button |
| components/office_controls.py | 144 | execute | edit_button |
| components/office_controls.py | 145 | danger | remove_button |
| components/office_controls.py | 163 | execute | edit_button |
| components/office_controls.py | 164 | execute | edit_button |
| components/office_controls.py | 173 | view | view_button |
| components/office_mail.py | 35 | view | view_button |
| components/office_mail.py | 45 | execute | edit_button |
| components/office_reader.py | 112 | view | view_button |
| components/office_reader.py | 113 | view | view_button |
| components/office_view.py | 99 | view | DOM |
| components/shell.py | 219 | view | link |
| components/shell.py | 227 | execute | signout |
| components/shell.py | 231 | view | view_button |
| components/shell.py | 258 | view | link |
| components/shell.py | 265 | view | link |
| components/shell.py | 270 | view | link |
| components/shell.py | 279 | view | link |
| components/shell.py | 281 | view | link |
| components/shell.py | 285 | view | link |
| components/shell.py | 288 | view | link |
| components/shell.py | 300 | view | view_button |
| components/ui.py | 339 | view | DOM |
| components/ui.py | 407 | view | link |
| components/ui.py | 566 | execute | edit_button |
| components/ui.py | 1062 | view | link |
| pages/governance_ui.py | 117 | view | link |
| pages/governance_ui.py | 118 | execute | copy_link |
| pages/governance_ui.py | 125 | danger | revoke |
| pages/governance_ui.py | 133 | danger | withdraw_access |
| pages/governance_ui.py | 146 | execute | vote_access |
| pages/governance_ui.py | 147 | execute | vote_access |
| pages/governance_ui.py | 152 | execute | apply_access |
| pages/governance_ui.py | 202 | execute | save_field |
| pages/governance_ui.py | 206 | view | choose_field |
| pages/governance_ui.py | 210 | view | choose_field |
| pages/governance_ui.py | 216 | execute | save_policy |
| pages/intake_ui.py | 123 | danger | DOM |
| pages/intake_ui.py | 218 | execute | apply |
| pages/manual.py | 67 | view | link |
| pages/manual.py | 78 | view | link |
| pages/manual.py | 100 | view | link |
| pages/manual.py | 130 | view | view_button |
| pages/manual.py | 132 | view | link |
| pages/manual.py | 156 | view | link |
| pages/manual.py | 176 | view | link |
| pages/manual.py | 186 | view | link |
| pages/office_ui.py | 68 | execute | edit_button |
| pages/office_ui.py | 728 | execute | edit_button |
| pages/reader.py | 197 | view | view_button |
| pages/reader.py | 208 | view | view_button |
| pages/reader.py | 230 | view | view_button |
| pages/reader.py | 238 | view | view_button |
| pages/reader.py | 261 | view | view_button |
| pages/reader.py | 274 | view | view_button |
| pages/review_ui.py | 151 | execute | refresh_candidates |
| pages/review_ui.py | 187 | execute | evaluate |
| pages/review_ui.py | 198 | execute | propose |
| pages/review_ui.py | 202 | execute | replay |
| pages/review_ui.py | 210 | execute | prepare |
| pages/review_ui.py | 212 | execute | approve |
| pages/workspace.py | 577 | view | view_button |
| pages/workspace.py | 591 | view | view_button |
| pages/workspace.py | 592 | execute | confirm_submission |
| pages/workspace.py | 723 | execute | download |
| pages/workspace.py | 869 | execute | edit_button |
| pages/workspace.py | 888 | execute | download |
| pages/workspace.py | 1010 | view | view_button |
| pages/workspace.py | 1053 | execute | copy_link |
| pages/workspace.py | 1069 | danger | withdraw_submission |
| pages/workspace.py | 1085 | execute | vote |
| pages/workspace.py | 1086 | execute | vote |
| pages/workspace.py | 1090 | view | show_versions |
| pages/workspace.py | 1103 | view | show_archived_version |
| pages/workspace.py | 1115 | conditional | change_publication |
| pages/workspace.py | 1124 | view | load_personal |
| pages/workspace.py | 1163 | execute | edit_button |
| pages/workspace.py | 1188 | execute | keep_personal |
| pages/workspace.py | 1195 | execute | settings |
| pages/workspace.py | 1206 | execute | create_doc |
| pages/workspace.py | 1223 | view | link |
| pages/workspace.py | 1227 | view | link |
| pages/workspace.py | 1390 | conditional | commit_admin_change |
| pages/workspace.py | 1391 | view | navigate |
| pages/workspace.py | 1402 | view | preview_admin_change |
| pages/workspace.py | 1459 | view | load_profile |
| pages/workspace.py | 1461 | view | load_profile_contact |
| pages/workspace.py | 1471 | execute | save_profile |
| pages/workspace.py | 1475 | view | choose_group |
| pages/workspace.py | 1485 | execute | invite_person |
| pages/workspace.py | 1493 | view | show_roster |
| pages/workspace.py | 1498 | view | show_roster |
| pages/workspace.py | 1500 | view | show_roster |
| pages/workspace.py | 1503 | view | choose_group |
| pages/workspace.py | 1564 | execute | save_group |

- 編集専用の操作　native_chart_ui.py　8か所
- 編集専用の操作　native_data_ui.py　6か所
- 編集専用の操作　native_export_ui.py　2か所
- 編集専用の操作　native_grid_ui.py　53か所
- 編集専用の操作　native_import_ui.py　4か所
- 編集専用の操作　native_pivot_ui.py　4か所
- 編集専用の操作　native_rule_ui.py　6か所
- 編集専用の操作　native_table_ui.py　16か所
- 編集専用の操作　rich_editor.py　6か所

出典は一般原則や計測方法の参考資料。固有の数値と適用範囲の根拠は規則ごとに示す。

## DEV-001

**公開操作と受入変更の理由を対応させる**

- 対象　packages/backend/src/api.py、packages/tools/ci/registry.py
- 危険　操作の改廃を過去の試験だけで承認する。公開APIを起点に変更理由と新しい条件を要求する。
- 境界　内部補助関数は公開操作数に含めない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　条件と変更理由を宣言した差分　負例　宣言なしの検査式変更
- 必須工程　references / 固定ID・公開操作・受入変更理由と検査選定を照合（packages.tools.ci.gates）
- 合格　[QA-017](development-done.md#qa-017) [QA-103](development-done.md#qa-103)
- 継手の比較元　TS-057、TS-064、TS-068

## DEV-002

**配布する処理で文字列実行と試験専用依存を禁止する**

- 対象　packages/*/src/**/*.py、packages/infra/*.py
- 危険　動的実行とモックで認可を迂回する。構文と呼出先を検査して本番との経路差を捕捉する。
- 境界　合成する試験関数は配布されない。
- 採用根拠　[NIST SSDF PW.5・PW.7](https://csrc.nist.gov/pubs/sp/800/218/final)　数値による判定は設けない
- 正例　固定の関数を呼び出す　負例　動的な実行とモック参照
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[QA-034](development-done.md#qa-034)
- 継手の比較元　TS-033、TS-141、TS-145

## DEV-003

**成功した配備元の試行だけを採用する**

- 対象　.github/workflows/*.yml、packages/tools/ci/*release*.py
- 危険　過去の成功が最新の失敗を隠す。対象PR・版・試行・成果物を照合してから切り替える。
- 境界　未配備のPRには本番確認済みの表示を付けない。
- 採用根拠　[NIST SSDF PW.5・PW.7](https://csrc.nist.gov/pubs/sp/800/218/final)　数値による判定は設けない
- 正例　同版の最新成功　負例　古い試行と別のPR
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[QA-036](development-done.md#qa-036) [QA-019](development-done.md#qa-019) [OPS-041](development-done.md#ops-041)
- 継手の比較元　TS-135

## DEV-004

**指定の検査式が検出した変異だけを合格にする**

- 対象　packages/tools/testing/mutation.py、tests/**/*.py、packages/*/tests/**/*.py、conftest.py
- 危険　起動失敗を欠陥検出と誤認する。正常実行と対象JUnitの失敗箇所を突き合わせる。
- 境界　等価または判定不能の変異を検出に数えない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　指定したテストの該当失敗　負例　別のテストで発生した失敗
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（packages.tools.testing.mutation）
- 合格　[QA-033](development-done.md#qa-033) [QA-530](development-done.md#qa-530) [QA-235](development-done.md#qa-235) [QA-360](development-done.md#qa-360)
- 継手の比較元　TS-081

## DEV-005

**Gitで機密値と共有履歴を保護する**

- 対象　.githooks/*、.github/workflows/check.yml
- 危険　機密値や履歴の破壊が共有先に伝播する。ローカルのフックとCIの再検査を併用する。
- 境界　試験内のダミーは許可した配置と形式に限る。
- 採用根拠　[NIST SSDF PW.5・PW.7](https://csrc.nist.gov/pubs/sp/800/218/final)　数値による判定は設けない
- 正例　安全な差分と通常の送信　負例　禁止した秘密値と強制送信
- 必須工程　quality / Gitフックのテキストと機密情報を検査（secrets --scan）
- 合格　[QA-035](development-done.md#qa-035)
- 継手の比較元　TS-147

## DEV-006

**検査したオフライン資材だけで配布する**

- 対象　packages/tools/build*.py、packages/frontend/public/*
- 危険　本番コードと検査した資材が一致しない。入力の指紋と空の展開先の在庫を比較する。
- 境界　実行時に作成するDBは配布物に含めない。
- 採用根拠　[NIST SSDF PW.5・PW.7](https://csrc.nist.gov/pubs/sp/800/218/final)　数値による判定は設けない
- 正例　固定資材だけの再構築　負例　不足した依存と追加ファイル
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[QA-037](development-done.md#qa-037) [QA-057](development-done.md#qa-057) [QA-078](development-done.md#qa-078)
- 継手の比較元　TS-110

## DEV-007

**パッケージごとに単体と全体の行・分岐を別々に判定する**

- 対象　packages/*/**/*.py、pyproject.toml
- 危険　集約値が未計測ファイルや一領域の不足を隠す。単体と全体で7領域の下限を独立に判定し、ブラウザー実測とCPythonを混ぜない。
- 境界　別実行環境は専用計測とその除外理由を照合する。
- 採用根拠　[coverage.py の分岐計測](https://coverage.readthedocs.io/en/latest/branch.html)　行90％・分岐85％は既存の品質契約を維持するための値。計測方法の資料は当該数値の有効性を直接裏付けない。
- 正例　独立した各領域が下限に一致　負例　一領域の未達と未収録
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（packages.tools.testing.coverage_gate --unit）
- 合格　[QA-040](development-done.md#qa-040) [QA-012](development-done.md#qa-012) [QA-025](development-done.md#qa-025) [QA-076](development-done.md#qa-076) [QA-189](development-done.md#qa-189) [QA-241](development-done.md#qa-241) [QA-116](development-done.md#qa-116) [QA-117](development-done.md#qa-117) [QA-123](development-done.md#qa-123) [QA-126](development-done.md#qa-126) [QA-128](development-done.md#qa-128) [QA-130](development-done.md#qa-130) [QA-175](development-done.md#qa-175) [QA-181](development-done.md#qa-181) [QA-183](development-done.md#qa-183) [QA-180](development-done.md#qa-180) [QA-186](development-done.md#qa-186) [QA-188](development-done.md#qa-188) [QA-191](development-done.md#qa-191) [QA-193](development-done.md#qa-193) [QA-195](development-done.md#qa-195) [QA-197](development-done.md#qa-197) [QA-199](development-done.md#qa-199) [QA-201](development-done.md#qa-201) [QA-205](development-done.md#qa-205) [QA-207](development-done.md#qa-207) [QA-209](development-done.md#qa-209) [QA-211](development-done.md#qa-211) [QA-213](development-done.md#qa-213) [QA-215](development-done.md#qa-215) [QA-217](development-done.md#qa-217) [QA-219](development-done.md#qa-219) [QA-223](development-done.md#qa-223) [QA-225](development-done.md#qa-225) [QA-227](development-done.md#qa-227) [QA-229](development-done.md#qa-229) [QA-231](development-done.md#qa-231) [QA-233](development-done.md#qa-233) [QA-222](development-done.md#qa-222) [QA-236](development-done.md#qa-236) [QA-264](development-done.md#qa-264) [QA-268](development-done.md#qa-268) [QA-346](development-done.md#qa-346) [QA-064](development-done.md#qa-064) [QA-061](development-done.md#qa-061) [QA-062](development-done.md#qa-062) [QA-063](development-done.md#qa-063) [QA-065](development-done.md#qa-065) [QA-067](development-done.md#qa-067) [QA-066](development-done.md#qa-066) [QA-104](development-done.md#qa-104) [QA-132](development-done.md#qa-132) [QA-144](development-done.md#qa-144) [QA-239](development-done.md#qa-239) [QA-272](development-done.md#qa-272) [QA-362](development-done.md#qa-362)
- 継手の比較元　TS-157、TS-158、TS-161

## DEV-008

**欠陥の負例と既存の正常操作を対で再生する**

- 対象　tests/**/*.py、packages/*/tests/**/*.py、conftest.py、packages/tools/testing/*.py
- 危険　誤った入力を一律拒否する実装が通る。同一の業務条件で既存の成功を残す。
- 境界　個別の外部配送は再生する合成操作に含めない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　正常データで処理が継続する　負例　意図した障害経路を通らない
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[QA-038](development-done.md#qa-038)

## DEV-009

**監査不能を依存監査の合格から除く**

- 対象　uv.lock、pyproject.toml、packages/tools/ci/dependencies.py
- 危険　一覧の取得失敗により脆弱性を見逃す。監査実行の成否と取得した内容を別に検査する。
- 境界　比較元からの復元は依存を固定した状態で行う。
- 採用根拠　[NIST SSDF PW.5・PW.7](https://csrc.nist.gov/pubs/sp/800/218/final)　数値による判定は設けない
- 正例　取得した対象への監査完了　負例　監査サービスの停止
- 必須工程　quality / 固定依存を監査して比較元の依存を復元（packages.tools.ci.dependencies）
- 合格　[QA-039](development-done.md#qa-039) [QA-031](development-done.md#qa-031)

## DEV-010

**証跡に認証値と本文を掲載しない**

- 対象　packages/tools/ci/sanitize_evidence.py、packages/tools/ci/screen_privacy.py、tests/e2e/*.cjs
- 危険　画像や通信記録から本文・連絡先が漏れる。許可する表示を限定して掲載前に画像も文字認識する。
- 境界　業務上の合成例は実在する連絡先を含めない。
- 採用根拠　[NIST SSDF PW.5・PW.7](https://csrc.nist.gov/pubs/sp/800/218/final)　数値による判定は設けない
- 正例　検査済みの合成記録　負例　認証値を含む通信と画像
- 必須工程　distribution-core / 全画面OCRと同一の配布原本を検査（packages.tools.ci.core_capture verify）
- 合格　[QA-041](development-done.md#qa-041) [QA-053](development-done.md#qa-053) [QA-005](development-done.md#qa-005)
- 継手の比較元　TS-143

## DEV-011

**抑止と開発規則に検査と理由を持たせる**

- 対象　packages/tools/ci/assurance.py、rules/**/*.toml、packages/tools/ci/development.py
- 危険　検査の形骸化や抑止の残存を見落とす。規則IDから実行された受入検査をたどる。
- 境界　採否検討中の候補は合格数に入れない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　条件と検査結果を両方取得　負例　理由のない抑止と欠測
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[QA-043](development-done.md#qa-043) [QA-558](development-done.md#qa-558) [QA-559](development-done.md#qa-559) [QA-560](development-done.md#qa-560)
- 継手の比較元　TS-025、TS-140、TS-166、TS-168

## DEV-012

**純粋な編集処理から画面や取り込みへの逆依存を禁止する**

- 対象　packages/frontend/src/web_app/**/*.py
- 危険　リンクの解釈が呼出経路ごとに変わる。共通の解析と画面の責務を一方向にする。
- 境界　ブラウザーの描画は純粋処理の外側に残す。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　共通のリンク解析を参照　負例　描画や取り込みを純粋処理へ導入
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[QA-003](development-done.md#qa-003)

## DEV-013

**配布単位の依存を許可した方向に限る**

- 対象　packages/*/src/**/*.py、packages/infra/*.py、packages/tools/**/*.py
- 危険　画面やDB層が認可境界を越える。実際のモジュールと依存辺を独立して比較する。
- 境界　テストは検査する複数の配布単位を参照できる。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　下位の公開処理を参照　負例　画面からDBまたはDBからHTTP層を参照
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[QA-001](development-done.md#qa-001) [QA-002](development-done.md#qa-002) [QA-003](development-done.md#qa-003) [QA-113](development-done.md#qa-113) [QA-568](development-done.md#qa-568) [QA-570](development-done.md#qa-570)
- 継手の比較元　TS-001、TS-002、TS-011、TS-017

## DEV-014

**新たな循環参照と他モジュールの非公開参照を禁止する**

- 対象　packages/*/src/**/*.py、packages/tools/ci/reachability.py
- 危険　起動時に循環し配布すると動かなくなる。別名と登録処理を解決し基準版との差分を比較する。
- 境界　従来の指摘は差分と分けて全件を表示する。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　入口からたどれる公開名　負例　相互再帰だけで孤立した処理と非公開名の取込み
- 必須工程　references / 固定ID・公開操作・受入変更理由と検査選定を照合（packages.tools.ci.gates）
- 合格　[QA-099](development-done.md#qa-099) [QA-101](development-done.md#qa-101) [QA-049](development-done.md#qa-049)
- 継手の比較元　TS-013、TS-016、TS-026、TS-027、TS-030、TS-032

## DEV-015

**実行入口から非Python資材と動的登録をたどれるようにする**

- 対象　packages/**/*、tests/**/*、deploy/**/*、demo/*、.github/workflows/*.yml
- 危険　削除した機能の設定や外部資材が残る。配布・試験・ワークフローから参照経路を探索する。
- 境界　ライセンス等の直接入口は固定した用途を確認する。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　動的登録とエイリアスを解決　負例　未参照資材と削除した参照先
- 必須工程　references / 固定ID・公開操作・受入変更理由と検査選定を照合（packages.tools.ci.gates）
- 合格　[QA-100](development-done.md#qa-100) [QA-101](development-done.md#qa-101) [QA-099](development-done.md#qa-099) [QA-237](development-done.md#qa-237)
- 継手の比較元　TS-139

## DEV-016

**全追跡ファイルと受入試験を責務ごとに配置する**

- 対象　packages/**/*、tests/**/*、.github/workflows/*.yml、.githooks/*、.agents/**/*、.github/*、*、deploy/*、demo/*、rules/**/*.toml
- 危険　新しいパッケージやテストが計測対象から漏れる。追跡ファイルと配布責務・テスト収集を照合する。
- 境界　エンコーダーは専用の依存とビルドを維持する。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　登録済みパスと担当領域　負例　未知のパッケージと誤ったテスト配置
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[QA-018](development-done.md#qa-018) [QA-051](development-done.md#qa-051) [QA-189](development-done.md#qa-189)
- 継手の比較元　TS-134

## DEV-017

**Pythonの書式と対象バージョンを統一する**

- 対象　packages/**/*.py、tests/**/*.py、packages/*/tests/**/*.py、conftest.py、pyproject.toml
- 危険　再現不能な構文や機械的な差分が混入する。固定版のRuffで書式と構文を再検査する。
- 境界　同梱した第三者資材とビルド出力は書き換えない。
- 採用根拠　[PEP 8](https://peps.python.org/pep-0008/)　行幅115は既存の画面定義や日本語条件を読みやすくするための設定。PEP 8の指定値ではなく直接の実証はない。
- 正例　整形済みのロック版　負例　構文違反または整形差分
- 必須工程　quality / 書式と型を検査（ruff check .）
- 合格　[QA-008](development-done.md#qa-008) [QA-558](development-done.md#qa-558)
- 継手の比較元　TS-022、TS-029

## DEV-018

**型検査は正常なSDK利用と型の誤りを区別する**

- 対象　packages/model/src/decision.py、packages/tools/testing/type_detection.py
- 危険　検査器の設定ミスで誤った呼出しが通過する。厳密な型と固定したスタブの対照例を使う。
- 境界　動的な画面APIは専用の検査範囲で確認する。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　正しい引数の呼出し　負例　異なる引数型と戻り値
- 必須工程　quality / 書式と型を検査（packages.tools.testing.type_detection）
- 合格　[QA-028](development-done.md#qa-028) [QA-008](development-done.md#qa-008)

## DEV-019

**公開の途中失敗で索引と通知を含む変更を取り消す**

- 対象　packages/backend/src/wiki.py、packages/database/src/store.py、tests/formal/publication.qnt、packages/database/src/objects.py
- 危険　旧版と通知の間で公開状態が分裂する。各境界で中断して一度だけ再試行できることを確認する。
- 境界　外部送信自体のロールバックは保証しない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　再試行で一度だけ確定　負例　途中commitと失敗後の行の残存
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[PUB-037](development-done.md#pub-037) [QA-526](development-done.md#qa-526) [QA-537](development-done.md#qa-537) [QA-596](development-done.md#qa-596)
- 継手の比較元　TS-047

## DEV-020

**SQL文を固定し必要列と値のバインドを明示する**

- 対象　packages/database/src/*.py
- 危険　入力がSQL構造や返却列に紛れ込む。実際に発行する文、引数、列と種別を構文と実行結果から照合する。
- 境界　未対応の方言を証明済みの集合へ含めない。
- 採用根拠　[OWASP パラメーター化](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)　数値による判定は設けない
- 正例　キー、版、所属を指定した照会　負例　版条件の削除とバインドの入替え
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[QA-034](development-done.md#qa-034) [QA-244](development-done.md#qa-244) [QA-518](development-done.md#qa-518) [QA-522](development-done.md#qa-522) [QA-553](development-done.md#qa-553)
- 継手の比較元　TS-053、TS-142

## DEV-021

**文書の公開と権限判定を一覧取得の途中でも維持する**

- 対象　packages/database/src/store.py、packages/backend/src/catalog.py
- 危険　ページの途中で公開が停止しても前の権限で返す。実HTTPの候補窓と行数、権限変更後の結果を追う。
- 境界　旧クライアントの互換読取りを別の経路とする。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　許可したページの連続取得　負例　失効、重複と全件照会
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[PUB-041](development-done.md#pub-041) [QA-138](development-done.md#qa-138) [QA-142](development-done.md#qa-142) [OPS-009](development-done.md#ops-009)

## DEV-022

**大量の監査履歴を要求IDと実索引で取得する**

- 対象　packages/database/src/store.py、packages/tools/testing/wiki_scale.py
- 危険　要求IDごとの照会が履歴全件を走査する。実測の行と実行計画を同じ版で検査する。
- 境界　合成SQLiteの時間は実DSQLの応答保証には使わない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　対象の監査索引で絞り込む　負例　不要な範囲の走査と旧測定
- 必須工程　scale / 文書・版・閲覧権・監査件数から検索と深いページを実測（wiki_scale）
- 合格　[OPS-058](development-done.md#ops-058) [OPS-008](development-done.md#ops-008) [OPS-042](development-done.md#ops-042) [QA-238](development-done.md#qa-238)
- 継手の比較元　TS-049、TS-050、TS-148

## DEV-023

**初期化と移行で既存行を保ち再開可能にする**

- 対象　packages/database/src/*.py、packages/backend/src/worker.py、packages/tools/testing/migration*.py
- 危険　中断後に補填済みの値や取消済み権限が失われる。再適用、二重起動と新旧アプリの読取結果を比較する。
- 境界　有償の復旧時間は承認した実演習で別途測定する。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　各停止点からの安全な再開　負例　早すぎる版更新と既存値の上書き
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[OPS-006](development-done.md#ops-006) [QA-540](development-done.md#qa-540) [QA-541](development-done.md#qa-541) [QA-542](development-done.md#qa-542) [QA-543](development-done.md#qa-543) [QA-544](development-done.md#qa-544) [QA-531](development-done.md#qa-531)
- 継手の比較元　TS-052

## DEV-024

**公開ルートと型付き入出力をOpenAPIに一致させる**

- 対象　packages/backend/src/api.py、packages/backend/src/apis/*.py、packages/backend/src/authentication.py、packages/backend/src/schemas.py、packages/backend/src/responses/*.py
- 危険　文書化した欄が実際の要求や返却値に存在しない。登録されたルートとHTTPで観測した項目を対応させる。
- 境界　バイナリー応答はJSONと区別する。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　登録した正常要求と返却列　負例　未宣言の項目と異なるエラー形式
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[QA-030](development-done.md#qa-030) [QA-047](development-done.md#qa-047) [QA-048](development-done.md#qa-048) [QA-120](development-done.md#qa-120) [ACCESS-033](development-done.md#access-033) [ACCESS-017](development-done.md#access-017) [QA-567](development-done.md#qa-567) [QA-568](development-done.md#qa-568)
- 継手の比較元　TS-044、TS-046

## DEV-025

**経路の試行で保存内容を変更しない**

- 対象　packages/backend/src/**/*.py、packages/frontend/src/web_app/components/approval_ui.py
- 危険　試行だけで申請中の担当や順序が変わる。副作用を調べ、保存後に採用される判定とも照合する。
- 境界　実環境で無効な機能は試行を根拠に有効化しない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　提案経路と保存経路の一致　負例　試行の副作用と部分設定の取違え
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[ACCESS-044](development-done.md#access-044) [QA-254](development-done.md#qa-254)
- 継手の比較元　TS-051

## DEV-026

**保護操作で主体と対象版を再確認する**

- 対象　packages/backend/src/**/*.py、packages/database/src/store.py
- 危険　取消や所属変更後に旧版の権限が使われる。権限方針と実HTTP経路、保存結果を比較する。
- 境界　外部認証サービス自体の正しさは仮定する。
- 採用根拠　[NIST SSDF PW.5・PW.7](https://csrc.nist.gov/pubs/sp/800/218/final)　数値による判定は設けない
- 正例　同じ申請への正しい担当者の操作　負例　取消後の取得と別版への投票
- 必須工程　replay / モデルと実装で同じ操作列を再生し、早期公開の変異を検出（test_authorization_http_replay）
- 合格　[ACCESS-030](development-done.md#access-030) [ACCESS-031](development-done.md#access-031) [ACCESS-041](development-done.md#access-041) [QA-536](development-done.md#qa-536) [QA-567](development-done.md#qa-567) [QA-569](development-done.md#qa-569)
- 継手の比較元　TS-144

## DEV-027

**要件IDと業務名を実際の宣言から生成する**

- 対象　packages/tools/ci/registry.py、packages/backend/src/**/*.py、packages/tools/ci/objectives.py
- 危険　別に転記した項目名が実装からずれる。宣言と受入条件の原本から和名・目的を組み立てる。
- 境界　業務名のないライブラリ内部を利用者の要件に含めない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　登録と一致する公開語彙　負例　重複ID、未知の条件、孤立した語彙
- 必須工程　quality / 受入条件をコードから集計（packages.tools.ci.requirements）
- 合格　[QA-042](development-done.md#qa-042) [QA-013](development-done.md#qa-013) [QA-009](development-done.md#qa-009)
- 継手の比較元　TS-055、TS-056、TS-061

## DEV-028

**機能差分とPR本文を履歴から逆引きできるようにする**

- 対象　packages/tools/ci/history*.py、.github/pull_request_template.md
- 危険　現行条件だけでは変更時の判断理由が分からない。比較元と本文、実装、受入変更を対応させる。
- 境界　提供機能を変えない変更には影響なしの理由を求める。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　変更した条件と検査を明記　負例　別条件の指定と旧本文の再利用
- 必須工程　reports / PR影響候補の全量・比較版・実行・試行・本文を再照合して証跡に追加（impact-readback）
- 合格　[QA-045](development-done.md#qa-045) [QA-102](development-done.md#qa-102) [QA-103](development-done.md#qa-103) [QA-226](development-done.md#qa-226) [QA-159](development-done.md#qa-159) [QA-310](development-done.md#qa-310) [QA-394](development-done.md#qa-394) [QA-245](development-done.md#qa-245)
- 継手の比較元　TS-069、TS-150

## DEV-029

**証跡の索引と内容を空の出力先から再生成する**

- 対象　packages/tools/ci/design_check.py、packages/tools/verify.py、README.md、Taskfile.yml、.github/workflows/*.yml、packages/tools/ci/entrypoints.py、packages/tools/ci/developer_guide.py、packages/tools/testing/local_portal.py
- 危険　手直しした資料が実装と食い違う。公開版とクリーンな再生成の差分をバイト単位で確認する。
- 境界　入力となる実測ログは再生成せず先に原本を照合する。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　同じ入力から同じ資料を生成　負例　未宣言の原本と残存ファイル
- 必須工程　reports / 設計資料・項目別証跡を生成し、本文と実行結果を照合（packages.tools.ci.provenance stamp verification）
- 合格　[QA-006](development-done.md#qa-006) [QA-016](development-done.md#qa-016) [QA-150](development-done.md#qa-150) [QA-259](development-done.md#qa-259) [QA-024](development-done.md#qa-024) [QA-257](development-done.md#qa-257) [QA-388](development-done.md#qa-388) [QA-585](development-done.md#qa-585) [QA-586](development-done.md#qa-586) [QA-587](development-done.md#qa-587) [QA-588](development-done.md#qa-588)
- 継手の比較元　TS-062、TS-063、TS-066、TS-071

## DEV-030

**手順と役割を実画面と受入条件に対応させる**

- 対象　packages/frontend/src/web_app/runtime/guide.py、tests/e2e/*.json、packages/tools/ci/*guide*.py、packages/tools/ci/guide_pages.py、tests/e2e/guide_pages.cjs、tests/e2e/guide_scene.cjs、packages/frontend/src/web_app/pages/manual.py、packages/frontend/src/web_app/runtime/articles.py、tests/e2e/flows/articles421.cjs、packages/tools/ci/manual_catalog.py
- 危険　利用者が別の条件や権限の操作を参考にする。ガイド手順、原画、通信と結果を同じ条件で照合する。
- 境界　内部品質検査は利用者の操作がない理由を必須にする。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　役割、手順、原画と操作の一致　負例　別の手順参照と原画の欠測
- 必須工程　distribution-capture / ブラウザーで公開・引用・閲覧集計を確認（packages.tools.ci.browser_runs）
- 合格　[QA-147](development-done.md#qa-147) [QA-170](development-done.md#qa-170) [QA-256](development-done.md#qa-256) [UI-034](development-done.md#ui-034) [UI-058](development-done.md#ui-058) [QA-247](development-done.md#qa-247) [QA-304](development-done.md#qa-304) [QA-409](development-done.md#qa-409) [QA-578](development-done.md#qa-578) [QA-579](development-done.md#qa-579) [QA-580](development-done.md#qa-580) [QA-575](development-done.md#qa-575) [QA-576](development-done.md#qa-576) [QA-577](development-done.md#qa-577) [UI-003](development-done.md#ui-003)
- 継手の比較元　TS-059、TS-067

## DEV-031

**形式モデルの変更に対応する実装観測を要求する**

- 対象　tests/formal/*.qnt、tests/formal/*.lean、packages/tools/ci/formal_scope.py
- 危険　仕様だけを変えると実際の判定との対応が切れる。モデルの対象条件と観測の変更を照合する。
- 境界　業務状態を持たない見た目の変更は実画面で確認する。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　モデルと観測を同じ変更で更新　負例　観測のないモデル変更
- 必須工程　references / 固定ID・公開操作・受入変更理由と検査選定を照合（packages.tools.ci.gates）
- 合格　[QA-007](development-done.md#qa-007) [QA-044](development-done.md#qa-044) [QA-136](development-done.md#qa-136) [QA-139](development-done.md#qa-139)
- 継手の比較元　TS-072、TS-075、TS-083、TS-084、TS-087

## DEV-032

**検証義務を実際の入口と各検査式から逆引き可能にする**

- 対象　packages/tools/ci/obligation*.py、tests/obligations.json
- 危険　登録だけでは経路の抜けや主張の弱体化に気付かない。収集した試験、呼出し、保存種別と実行行を対応させる。
- 境界　操作を持たない内部検査は対応しない軸の理由を示す。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　登録と観測の双方向の一致　負例　登録対象の削除と同じ行での別呼出し
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[QA-511](development-done.md#qa-511) [QA-512](development-done.md#qa-512) [QA-513](development-done.md#qa-513) [QA-519](development-done.md#qa-519) [QA-517](development-done.md#qa-517)
- 継手の比較元　TS-076、TS-078、TS-082、TS-088、TS-090

## DEV-033

**有限モデルの探索範囲と生成した列の順序を維持する**

- 対象　tests/formal/*.qnt、packages/tools/ci/finite*.py
- 危険　途中までの探索や順序が入れ替わった列を採用する。モデルを独立列挙し、到達する反例と実装の全段階を検査する。
- 境界　深さ制限を超えた状態と無限列には適用しない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　深さは各遷移に必要な操作数と有限化の制約に応じた試験境界。未制限の保証や直接の研究上の推奨値はない。
- 正例　固定seedの全手順と実装状態が一致　負例　探索途中、別モデルと操作順の入替え
- 必須工程　replay / 有限モデルをTLCで探索し固定seedのITFを実装で再生（packages.tools.ci.finite_check）
- 合格　[QA-545](development-done.md#qa-545) [QA-546](development-done.md#qa-546) [QA-547](development-done.md#qa-547) [QA-548](development-done.md#qa-548)
- 継手の比較元　TS-073、TS-074、TS-079、TS-080、TS-086

## DEV-034

**独立して固定した命題と証明の依存を再検査する**

- 対象　tests/formal/proofs/*.lean、packages/tools/ci/lean_proofs.py
- 危険　証明する側が命題を弱めてしまう。比較元の型と許可した公理を独立カーネルで確認する。
- 境界　外部送信の原子性と認証サービスの正当性を仮定の外に置く。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　固定命題の証明と許可・拒否の証人　負例　型の差替え、新規公理と未実行
- 必須工程　replay / 比較元の業務命題をLeanと独立カーネルで再検査（packages.tools.ci.lean_proofs）
- 合格　[QA-549](development-done.md#qa-549) [QA-550](development-done.md#qa-550) [QA-551](development-done.md#qa-551)

## DEV-035

**保存モデルの主張と発行SQLの意味を両方のDBで照合する**

- 対象　packages/tools/testing/sql*.py、packages/tools/ci/sql_proofs.py、tests/formal/proofs/SqlSpec.lean
- 危険　変換器とアプリが同じ誤りを共有する。独立例、モデルと実DBの更新行を比較する。
- 境界　未変換の文と実DSQLは保証範囲から分ける。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　SQLiteとPostgreSQLの同じ例　負例　変換器だけが版の比較を落とす
- 必須工程　replay / 比較元の業務命題をLeanと独立カーネルで再検査（packages.tools.ci.sql_proofs）
- 合格　[QA-552](development-done.md#qa-552) [QA-553](development-done.md#qa-553) [QA-554](development-done.md#qa-554)

## DEV-036

**仕様の判定条件と到達できる遷移対を別々に測る**

- 対象　packages/tools/ci/*decision*.py、packages/tools/ci/spec_coverage.py、packages/tools/testing/decision*.py
- 危険　コードの網羅率だけでは業務境界が抜ける。独立した決定表と例、生成した最小再生列を突き合わせる。
- 境界　明示した有限入力の外へ保証を広げない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　同入力で同じ回帰を生成　負例　境界一致や最後の検査式を削除
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[QA-514](development-done.md#qa-514) [QA-515](development-done.md#qa-515) [QA-516](development-done.md#qa-516) [QA-532](development-done.md#qa-532) [QA-533](development-done.md#qa-533) [QA-534](development-done.md#qa-534) [QA-535](development-done.md#qa-535)

## DEV-037

**操作の確定順と再送限界を独立接続で検査する**

- 対象　tests/test_conflict*.py、packages/tools/ci/conflict_schedule.py
- 危険　古い許可結果で失効後の返却や二重確定が起きる。読取、書込、確定、応答を別の同期点で観測する。
- 境界　送信後の応答消失を未送信と同一視しない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　順序を固定した両方向の実行　負例　同期点の欠測と送信済みの再実行
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[QA-536](development-done.md#qa-536) [QA-537](development-done.md#qa-537) [QA-538](development-done.md#qa-538) [QA-539](development-done.md#qa-539)
- 継手の比較元　TS-091、TS-170

## DEV-038

**画面の到達先と実際に送った通信を一致させる**

- 対象　tests/e2e/portal.cjs、packages/frontend/src/web_app/**/*.py、packages/tools/testing/*99*.py、packages/tools/testing/manual_actions.py
- 危険　未許可の画面と余分な書込みを見逃す。自動取得と手動操作の区間を分けて照合する。
- 境界　非画面の処理は用途を別に示す。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　登録した操作から実際のAPIへ到達　負例　別ルートと操作外の書込み
- 必須工程　distribution-capture / ブラウザーで公開・引用・閲覧集計を確認（packages.tools.ci.browser_runs）
- 合格　[QA-110](development-done.md#qa-110) [QA-111](development-done.md#qa-111) [QA-112](development-done.md#qa-112) [QA-302](development-done.md#qa-302) [QA-046](development-done.md#qa-046) [QA-592](development-done.md#qa-592) [QA-593](development-done.md#qa-593) [QA-125](development-done.md#qa-125) [QA-124](development-done.md#qa-124) [QA-129](development-done.md#qa-129) [QA-131](development-done.md#qa-131) [QA-203](development-done.md#qa-203) [QA-240](development-done.md#qa-240) [QA-318](development-done.md#qa-318) [QA-332](development-done.md#qa-332) [QA-334](development-done.md#qa-334) [QA-338](development-done.md#qa-338)

## DEV-039

**画面の必須入力と説明を実際の制御に結び付ける**

- 対象　packages/frontend/src/web_app/**/*.py、tests/e2e/portal.cjs、packages/tools/ci/input_observations.py、tests/architecture/input_inventory.json
- 危険　入力エラーをキーボードや読み上げで特定できない。必須条件と説明の参照先を画面で確認する。
- 境界　セル固有入力はグリッドの操作契約で検査する。
- 採用根拠　[WCAG 2.2 名前・役割・値](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)　数値による判定は設けない
- 正例　正しい説明が関係する入力に付く　負例　参照先の不一致と再描画による入力消失
- 必須工程　distribution-capture / ブラウザーで公開・引用・閲覧集計を確認（packages.tools.ci.browser_runs）
- 合格　[UI-057](development-done.md#ui-057) [QA-246](development-done.md#qa-246) [QA-134](development-done.md#qa-134) [UI-086](development-done.md#ui-086) [UI-088](development-done.md#ui-088) [UI-090](development-done.md#ui-090) [QA-298](development-done.md#qa-298) [QA-306](development-done.md#qa-306) [QA-316](development-done.md#qa-316) [QA-330](development-done.md#qa-330) [QA-336](development-done.md#qa-336) [QA-358](development-done.md#qa-358) [QA-594](development-done.md#qa-594) [QA-595](development-done.md#qa-595) [UI-089](development-done.md#ui-089) [UI-085](development-done.md#ui-085) [UI-091](development-done.md#ui-091) [UI-093](development-done.md#ui-093) [UI-084](development-done.md#ui-084)
- 継手の比較元　TS-106

## DEV-040

**閲覧結果とダウンロードを同じ公開版に拘束する**

- 対象　packages/frontend/src/web_app/**/reader*.py、packages/frontend/src/web_app/actions/attachment_download.py
- 危険　表示した文書と取得した内容が別の版になる。再試行時も文書と公開版を照合する。
- 境界　権限取消前に既に返した内容の回収を含めない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　同版の再取得　負例　失効した添付と無関係な引用
- 必須工程　distribution-capture / ブラウザーで公開・引用・閲覧集計を確認（packages.tools.ci.browser_runs）
- 合格　[UI-054](development-done.md#ui-054) [UI-055](development-done.md#ui-055) [ACCESS-040](development-done.md#access-040) [QA-571](development-done.md#qa-571)

## DEV-041

**操作動画の入力を隔離した合成画面に限定する**

- 対象　demo/operation.cjs、demo/safe_clone.cjs、tests/e2e/video_server.py、packages/tools/ci/video*.py
- 危険　私的な入力や別の申請版が映る。操作端末と無通信複製を分離し原本・字幕・監査を検査する。
- 境界　公開プレーヤーと実環境の録画を含めない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　25fps・各30秒は6場面の試作条件。最低35dBは字幕を含む復号比較の回帰境界であり、知覚品質を保証する研究値ではない。
- 正例　同じ文書の承認と差戻しを復号　負例　外部URL、別セッション、字幕ずれ
- 必須工程　tutorial / 独立した配布原本を再取得し動画と目録を照合（--readback）
- 合格　[QA-555](development-done.md#qa-555) [QA-556](development-done.md#qa-556) [QA-557](development-done.md#qa-557)

## DEV-042

**合成した資源と管理主体・タグ・容量の由来を記録する**

- 対象　packages/infra/*.py、packages/tools/ci/capacity*.py、packages/tools/ci/account_capacity.py
- 危険　自動生成された資源の目的や割当余力を見誤る。構成の参照を追いサービス上限と取得できた割当を分ける。
- 境界　タグ非対応と取得不能を余裕ありにしない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　元の構成から同じ資源と上限を引く　負例　不明な依存先と上限超過
- 必須工程　distribution-core / LambdaをビルドしCDKを合成（packages.tools.ci.capacity）
- 合格　[OPS-070](development-done.md#ops-070) [OPS-071](development-done.md#ops-071) [OPS-072](development-done.md#ops-072) [QA-151](development-done.md#qa-151) [QA-282](development-done.md#qa-282) [QA-589](development-done.md#qa-589) [QA-590](development-done.md#qa-590) [QA-591](development-done.md#qa-591) [QA-597](development-done.md#qa-597) [QA-050](development-done.md#qa-050) [OPS-001](development-done.md#ops-001) [ACCESS-019](development-done.md#access-019) [ACCESS-018](development-done.md#access-018) [OPS-011](development-done.md#ops-011) [OPS-010](development-done.md#ops-010) [ACCESS-020](development-done.md#access-020) [ACCESS-021](development-done.md#access-021) [ACCESS-022](development-done.md#access-022) [OPS-040](development-done.md#ops-040) [OPS-044](development-done.md#ops-044) [OPS-049](development-done.md#ops-049) [OPS-054](development-done.md#ops-054) [OPS-050](development-done.md#ops-050) [QA-220](development-done.md#qa-220) [OPS-064](development-done.md#ops-064) [QA-146](development-done.md#qa-146) [QA-206](development-done.md#qa-206) [QA-208](development-done.md#qa-208) [QA-253](development-done.md#qa-253) [QA-266](development-done.md#qa-266) [QA-376](development-done.md#qa-376)
- 継手の比較元　TS-113

## DEV-043

**配布する関数を空の展開先から再構築する**

- 対象　packages/tools/build_lambda.py、packages/tools/testing/lambda_build_coverage.py、packages/model/encoder/*
- 危険　開発環境だけで補った依存が本番で不足する。アーカイブの内容と配布単位の指紋を検査する。
- 境界　ローカルの計測用ライブラリは配布対象外。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　同じ入力で一致するレイヤー　負例　証明書やモジュールの欠落と再生成差分
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[OPS-012](development-done.md#ops-012) [QA-221](development-done.md#qa-221) [QA-057](development-done.md#qa-057) [QA-243](development-done.md#qa-243)

## DEV-044

**エンコーダーの資材と重みを固定して配布する**

- 対象　packages/model/encoder/**/*、packages/agent/src/embeddings.py
- 危険　異なるモデルで作った検索結果を混同する。重みと生成処理の指紋を照合して起動する。
- 境界　外部の生成ワーカーや商品別APIを持たない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　固定したモデルの合成入力　負例　モデル資材の差替えと候補数の不整合
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[OPS-013](development-done.md#ops-013) [KNOW-001](development-done.md#know-001) [QA-230](development-done.md#qa-230)
- 継手の比較元　TS-118、TS-119、TS-125

## DEV-045

**回答と引用を閲覧可能な根拠に限定する**

- 対象　packages/agent/src/*.py、packages/backend/src/**/*.py
- 危険　別の文書や権限外の引用が回答に混ざる。候補決定と返却の双方で権限と版を確認する。
- 境界　任意の関数を実行するエージェントを提供しない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　公開中の根拠と同じ引用　負例　失効した候補と別の出力先
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[KNOW-003](development-done.md#know-003) [KNOW-035](development-done.md#know-035) [KNOW-036](development-done.md#know-036) [QA-296](development-done.md#qa-296)

## DEV-046

**規程の三値判定をLeanとPythonで対応させる**

- 対象　tests/formal/Decision.lean、packages/model/src/decision.py、packages/tools/testing/compare_lean.py
- 危険　根拠不足の判定を合格として扱う。全ての例を同じ条件で判定し直す。
- 境界　業務文書そのものの妥当性は人が判断する。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　一致する適合・不適合・根拠不足　負例　矛盾する判断と空の根拠
- 必須工程　lean / Leanの規程判定を証明しPythonと照合（packages.tools.testing.compare_lean）
- 合格　[KNOW-004](development-done.md#know-004) [KNOW-007](development-done.md#know-007)

## DEV-047

**ログの出力箇所を型・経路・関数から追跡可能にする**

- 対象　packages/backend/src/event_log.py、packages/tools/log_inventory.py、packages/infra/*.py
- 危険　障害の発生箇所と調査先が分からない。実際の出力項目と合成した関数を引き合わせる。
- 境界　収集者が閲覧できない本文や署名は掲載しない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　同一の要求と関数に対応した項目　負例　未登録の出力箇所と機微な値
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[OPS-019](development-done.md#ops-019) [OPS-056](development-done.md#ops-056) [OPS-062](development-done.md#ops-062) [OPS-002](development-done.md#ops-002)
- 継手の比較元　TS-130、TS-131

## DEV-048

**障害通知で同じ実行だけを集約し再送位置を保持する**

- 対象　packages/backend/src/operations.py、packages/tools/ci/*incident*.py
- 危険　別実行のログ混入や繰返し通知が起きる。障害の出所、配送の境界、再開点を照合する。
- 境界　外部配送の受領と送信記録を単一の原子操作にしない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　同じ実行の続きから再開　負例　時刻の逆転と異なる実行の混入
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[OPS-055](development-done.md#ops-055) [OPS-061](development-done.md#ops-061) [QA-204](development-done.md#qa-204) [QA-270](development-done.md#qa-270)

## DEV-049

**実際に到達した検査式だけを条件別に記録する**

- 対象　packages/tools/testing/condition_results.py、packages/tools/testing/obligation_runtime.py、tests/**/*.py、packages/*/tests/**/*.py、conftest.py
- 危険　真の定数や未実行の検査式で合格になる。収集した項目、意味のある検査、例外の観測結果を突き合わせる。
- 境界　補助関数の失敗を別条件の成功に流用しない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　観測した値または指定した例外の照合　負例　自己比較、未到達と試験のスキップ
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（packages.tools.testing.condition_results）
- 合格　[QA-022](development-done.md#qa-022) [QA-058](development-done.md#qa-058) [QA-248](development-done.md#qa-248) [QA-512](development-done.md#qa-512) [QA-004](development-done.md#qa-004)
- 継手の比較元　TS-160、TS-163

## DEV-050

**同じ先端の全ブラウザー区間を重複なく集約する**

- 対象　packages/tools/ci/portal_shards.py、packages/tools/ci/browser_runs.py、tests/e2e/*.cjs
- 危険　欠測した区間や別の原画で撮影済みになる。独立した分母、役割、実行元と画像・通信を照合する。
- 境界　表計算は専用の隔離原本を別に検査する。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　同時2工程は同じCIでの実測と失敗状況から選ぶ。全環境で最速になることを示す研究上の値ではない。
- 正例　全区間と原画の同版集計　負例　空の分割と重複したシナリオ
- 必須工程　distribution-capture / ブラウザーで公開・引用・閲覧集計を確認（packages.tools.ci.browser_runs）
- 合格　[QA-428](development-done.md#qa-428) [QA-054](development-done.md#qa-054) [QA-059](development-done.md#qa-059) [QA-060](development-done.md#qa-060) [QA-096](development-done.md#qa-096) [QA-055](development-done.md#qa-055) [QA-056](development-done.md#qa-056) [QA-071](development-done.md#qa-071) [UI-205](development-done.md#ui-205) [QA-288](development-done.md#qa-288) [QA-276](development-done.md#qa-276)
- 継手の比較元　TS-162

## DEV-051

**変更の有無にかかわらず必須の検査結果を全て照合する**

- 対象　.github/workflows/*.yml、packages/tools/ci/gates.py、packages/tools/ci/acceptance_verdict.py、packages/tools/ci/difference.py、packages/tools/ci/architecture_matrix.py、packages/tools/ci/review_check.py
- 危険　未実行の検査を合格と誤って扱う。同一先端で必須の集約と配備前判定を通す。
- 境界　部分再試行でも別SHAの結果は流用しない。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　全ての必須工程の成功　負例　未実行、失敗、別版の測定値
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[QA-008](development-done.md#qa-008) [QA-010](development-done.md#qa-010) [QA-014](development-done.md#qa-014) [QA-020](development-done.md#qa-020) [QA-025](development-done.md#qa-025) [QA-015](development-done.md#qa-015) [QA-581](development-done.md#qa-581) [QA-582](development-done.md#qa-582) [QA-583](development-done.md#qa-583) [QA-584](development-done.md#qa-584)
- 継手の比較元　TS-156、TS-169

## DEV-052

**入力と出力を全HTTP操作の受入結果に結び付ける**

- 対象　packages/tools/testing/http_contracts.py、packages/backend/src/api.py、tests/test_http_contracts.py
- 危険　例示した通信と実際の応答や検査が異なる。登録したHTTP操作を実際の要求と判定箇所に対応させる。
- 境界　非同期の待ち行列は別の処理経路で観測する。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　実通信の列と応答の検査が一致　負例　余分な要求と検査式の欠落
- 必須工程　acceptance / 受入テストと分岐カバレッジを検査（--junitxml=build/evidence/tests.xml）
- 合格　[QA-011](development-done.md#qa-011) [QA-251](development-done.md#qa-251) [QA-092](development-done.md#qa-092) [QA-068](development-done.md#qa-068) [QA-070](development-done.md#qa-070)
- 継手の比較元　TS-149

## DEV-053

**各画面の単体検査に実装由来の入出力を使う**

- 対象　tests/architecture/test_portal.py、packages/frontend/src/web_app/**/*.py
- 危険　部品を置き換えた際に編集中の値を失う。境界値・再試行と表示内容を実部品から確認する。
- 境界　実サーバーへの通信はブラウザー検査で確認する。
- 採用根拠　[WCAG 2.2 名前・役割・値](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)　数値による判定は設けない
- 正例　編集中の長い入力を保持する　負例　入力訂正中の値の消失と保存先の取り違え
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[UI-087](development-done.md#ui-087) [UI-092](development-done.md#ui-092) [UI-001](development-done.md#ui-001) [UI-068](development-done.md#ui-068) [UI-069](development-done.md#ui-069) [UI-077](development-done.md#ui-077) [UI-076](development-done.md#ui-076) [UI-072](development-done.md#ui-072) [UI-080](development-done.md#ui-080) [UI-081](development-done.md#ui-081) [UI-082](development-done.md#ui-082) [UI-083](development-done.md#ui-083) [UI-075](development-done.md#ui-075) [UI-074](development-done.md#ui-074) [UI-073](development-done.md#ui-073) [UI-070](development-done.md#ui-070) [UI-079](development-done.md#ui-079) [UI-078](development-done.md#ui-078) [UI-071](development-done.md#ui-071) [UI-063](development-done.md#ui-063) [UI-066](development-done.md#ui-066) [UI-067](development-done.md#ui-067) [QA-312](development-done.md#qa-312) [QA-342](development-done.md#qa-342) [QA-356](development-done.md#qa-356) [UI-059](development-done.md#ui-059) [UI-002](development-done.md#ui-002) [UI-060](development-done.md#ui-060) [UI-056](development-done.md#ui-056) [ACCESS-035](development-done.md#access-035) [UI-037](development-done.md#ui-037) [PUB-033](development-done.md#pub-033) [UI-035](development-done.md#ui-035) [UI-036](development-done.md#ui-036) [UI-053](development-done.md#ui-053) [UI-061](development-done.md#ui-061) [UI-062](development-done.md#ui-062) [PUB-048](development-done.md#pub-048) [QA-133](development-done.md#qa-133) [QA-157](development-done.md#qa-157) [QA-160](development-done.md#qa-160) [QA-196](development-done.md#qa-196) [QA-166](development-done.md#qa-166) [QA-384](development-done.md#qa-384) [QA-368](development-done.md#qa-368)

## DEV-054

**検証と配布の全原本を同じ実行と対象版に拘束する**

- 対象　packages/tools/ci/*.py、tests/architecture/test_distribution.py
- 危険　別の版の計測を混ぜて未検証の修正を配布する。経路別の生成元を対象版、試行、担当検査で突き合わせる。
- 境界　独立した旧版読取試験の比較元は別識別子として明記する。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　同じ入力からの再生成　負例　古い版と欠落した区間
- 必須工程　reports / 設計資料・項目別証跡を生成し、本文と実行結果を照合（packages.tools.ci.provenance stamp verification）
- 合格　[QA-021](development-done.md#qa-021) [QA-026](development-done.md#qa-026) [QA-249](development-done.md#qa-249) [OPS-015](development-done.md#ops-015) [QA-052](development-done.md#qa-052) [QA-069](development-done.md#qa-069) [KNOW-042](development-done.md#know-042) [QA-145](development-done.md#qa-145) [QA-261](development-done.md#qa-261) [QA-413](development-done.md#qa-413) [QA-023](development-done.md#qa-023) [QA-027](development-done.md#qa-027) [QA-032](development-done.md#qa-032) [QA-178](development-done.md#qa-178) [QA-074](development-done.md#qa-074) [QA-075](development-done.md#qa-075) [QA-077](development-done.md#qa-077) [QA-177](development-done.md#qa-177) [QA-097](development-done.md#qa-097) [QA-098](development-done.md#qa-098) [QA-408](development-done.md#qa-408) [QA-255](development-done.md#qa-255) [QA-073](development-done.md#qa-073) [OPS-057](development-done.md#ops-057)

## DEV-055

**マークダウン取込みで添付と元の名前を照合する**

- 対象　packages/frontend/src/web_app/**/*.py、tests/architecture/test_markdown_intake.py
- 危険　添付欠落のまま文書を保存する。本文とファイル名を入力時とプレビュー時に比較する。
- 境界　公開済み文書の再表示は閲覧権限を改めて確認する。
- 採用根拠　文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。　数値による判定は設けない
- 正例　欠落を補い再試行する　負例　ファイルがないまま取込みを確定する
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[UI-052](development-done.md#ui-052) [UI-064](development-done.md#ui-064) [UI-065](development-done.md#ui-065)

## DEV-056

**配布するモジュールと関数の規模と分岐を上限内に保つ**

- 対象　packages/*/src/**/*.py、packages/model/encoder/handler.py、packages/infra/*.py、packages/tools/ci/cognito/*.py
- 危険　複数の責務が混ざり変更に伴う検査が漏れる。構文木で責務分割を検討する範囲を抽出して個別に確認する。
- 境界　既存の超過は構文実測表に示す関数とモジュールに限定する。
- 採用根拠　[NIST SSDF PW.5・PW.7](https://csrc.nist.gov/pubs/sp/800/218/final)　継手の850最終行と65分岐を同じ構文単位で比較できるよう採る。関数320行は画面遷移関数315行を含め、構成とグリッドの既存大関数だけを個別確認するための運用値。いずれも外部標準や研究が最適値を裏付けた数ではない。
- 正例　末尾行・分岐数・関数長が上限と一致　負例　1超過と登録上限の無断変更
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[QA-561](development-done.md#qa-561) [QA-563](development-done.md#qa-563) [QA-001](development-done.md#qa-001) [QA-002](development-done.md#qa-002) [QA-003](development-done.md#qa-003) [QA-034](development-done.md#qa-034) [QA-049](development-done.md#qa-049) [QA-100](development-done.md#qa-100)
- 継手の比較元　TS-037、TS-038

## DEV-057

**関数とクラスを区別できる英語名を使い、テストの目的を日本語で記述する**

- 対象　packages/*/src/**/*.py、packages/model/encoder/handler.py、packages/infra/*.py、packages/tools/ci/cognito/*.py、tests/**/*.py、packages/*/tests/**/*.py、conftest.py
- 危険　処理の入口や検査の目的を特定しにくい。実装の関数は小文字と下線、クラスは大文字始まりとし、受入試験は冒頭で目的を宣言する。
- 境界　引数に直接渡す無名関数と生成した配布資材は別名を強制しない。
- 採用根拠　[PEP 8](https://peps.python.org/pep-0008/)　数値による判定は設けない
- 正例　名前付き関数と説明・理由をともなう試験　負例　名前付きlambda・説明欠落・理由のない除外
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[QA-562](development-done.md#qa-562) [QA-563](development-done.md#qa-563) [QA-559](development-done.md#qa-559)
- 継手の比較元　TS-036、TS-041、TS-152、TS-154

## DEV-058

**例外を握りつぶさず具体的な処理を実装する**

- 対象　packages/*/src/**/*.py、packages/model/encoder/handler.py、packages/infra/*.py、packages/tools/ci/cognito/*.py
- 危険　処理の失敗を結果なしと誤認する。例外節を検査し、広い捕捉に続く空結果と未実装例外を拒否する。
- 境界　既に診断を集約する旧版固定の数式処理だけを構文実測表に示す。
- 採用根拠　[PEP 8](https://peps.python.org/pep-0008/)　数値による判定は設けない
- 正例　限定した回復と記録した障害　負例　空の捕捉と障害を記録しない空結果
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[QA-562](development-done.md#qa-562) [QA-563](development-done.md#qa-563)
- 継手の比較元　TS-031、TS-035、TS-039

## DEV-059

**HTTP処理から直接の同期ファイル操作を排除し、外部通信には有限の期限を置く**

- 対象　packages/*/src/**/*.py、packages/model/encoder/handler.py、packages/infra/*.py、packages/tools/ci/cognito/*.py
- 危険　外部サービスの停止で受付処理が終了しない。ルート関数の直接呼出しとPythonの外部HTTP接続・単発要求の引数を構文から調べる。
- 境界　保存先アダプター、SDKの再試行設定、ブラウザー固有の通信は各担当の実装検査で確認する。
- 採用根拠　[NIST SSDF PW.5・PW.7](https://csrc.nist.gov/pubs/sp/800/218/final)　0秒や無限大は待ち時間の上限として使えない。具体的な秒数を一律には指定しない。
- 正例　有限の正の秒数と保存先アダプターへの委譲　負例　タイムアウト欠落と受付中のファイル走査
- 必須工程　architecture-tests / 差分計画の担当ファイルと実行結果を照合（pytest -q tests/architecture）
- 合格　[QA-562](development-done.md#qa-562) [QA-563](development-done.md#qa-563)
- 継手の比較元　TS-003、TS-019

## DEV-060

**配布と開発ツールの型を検査し、Anyや強制変換による回避を防ぐ**

- 対象　packages/**/*.py、packages/tools/ci/static*.py、uv.lock、pyproject.toml
- 危険　各実行環境でのみ使うPythonの入力や戻り値の誤りを見逃す。全領域に基本検査を適用し、規程と公開応答では型の欠落も検査する。
- 境界　既存診断だけを固定版の同じ行内容・規則・診断文と照合する。動的なブラウザーAPIは実環境でも別途試す。
- 採用根拠　[NIST SSDF PW.5・PW.7](https://csrc.nist.gov/pubs/sp/800/218/final)　既存診断を一律に免除すると同数の別の誤りに気づけないため、追加は0件とする。
- 正例　SDKを含む正しい入力と9領域の記録　負例　引数・返却値・省略値・SDK引数の誤りと型の抑止
- 必須工程　quality / 配布・開発コードの型と追加規則を検査（packages.tools.ci.static_receipt）
- 合格　[QA-564](development-done.md#qa-564) [QA-565](development-done.md#qa-565) [QA-566](development-done.md#qa-566)
- 継手の比較元　TS-028

## DEV-061

**配布・検査の変更でバグにつながる構文や廃止対象APIを増やさない**

- 対象　packages/**/*.py、tests/**/*.py、packages/*/tests/**/*.py、conftest.py、pyproject.toml
- 危険　共有する初期値や動的評価で意図しない結果を招く。Ruffのバグ・危険な構文・新API・検査用規則を実行する。
- 境界　既存の検査式と実測の対応を保つためPT018は保留する。対象外のセキュリティ規則は独立の検査と個別レビューに委ねる。
- 採用根拠　[PEP 8](https://peps.python.org/pep-0008/)　同じ固定入力からの新規診断を0件とする。誤検出と各規則の見逃しを対照で区別する。
- 正例　欠陥のない関数と登録された検査ファイル　負例　初期値の共有・文字列評価・旧API・誤った検査式
- 必須工程　quality / 配布・開発コードの型と追加規則を検査（packages.tools.ci.static_receipt）
- 合格　[QA-564](development-done.md#qa-564) [QA-565](development-done.md#qa-565) [QA-566](development-done.md#qa-566)
- 継手の比較元　TS-040

## DEV-062

**表示名と操作意図を共有し、キーボードで開閉できる部品を使う**

- 対象　packages/frontend/src/web_app/**/*.py、packages/frontend/public/ui.css、packages/tools/ci/ui_controls.py、tests/e2e/flows/controls431.cjs
- 危険　閲覧と破壊操作を取り違えたり許可外の機能を案内する。表示名と目的を検査し実効権限、Escapeでの復帰、一覧と明暗の強調表示を実画面で照合する。
- 境界　編集とグリッドの専用操作は呼出式を明示し文書中の利用者指定色は区別する。
- 採用根拠　[WCAG 2.2 名前・役割・値](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)　数値による判定は設けない
- 正例　閲覧、実行と危険な変更の分類　負例　空の名前、未登録部品、色・余白・重ね順の直接指定
- 必須工程　distribution-capture / ブラウザーで公開・引用・閲覧集計を確認（packages.tools.ci.browser_runs）
- 合格　[QA-572](development-done.md#qa-572) [QA-573](development-done.md#qa-573) [QA-574](development-done.md#qa-574) [UI-003](development-done.md#ui-003)
- 継手の比較元　TS-020、TS-092、TS-094、TS-095、TS-100、TS-101、TS-102、TS-103、TS-105、TS-109、TS-159

## 継手の固定版との比較

採用済 108 件、適用候補 32 件、非対象 30 件、未判定 0 件

採用済みの行は文継で検査する範囲へリンクする。候補と対象外は検査の実績に含めない。

- TS-001 [DB層からポータルのHTTP実装へ依存しない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/DB%E5%B1%A4%E3%81%8B%E3%82%89%E3%83%9D%E3%83%BC%E3%82%BF%E3%83%AB%E3%81%AEHTTP%E5%AE%9F%E8%A3%85%E3%81%B8%E4%BE%9D%E5%AD%98%E3%81%97%E3%81%AA%E3%81%84.md)　採用済 [DEV-013](development-rules.md#dev-013)　実際のモジュールと依存辺を独立して比較する
- TS-002 [FastAPIの業務ルートをAPI層に置き下位層から参照しない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/FastAPI%E3%81%AE%E6%A5%AD%E5%8B%99%E3%83%AB%E3%83%BC%E3%83%88%E3%82%92API%E5%B1%A4%E3%81%AB%E7%BD%AE%E3%81%8D%E4%B8%8B%E4%BD%8D%E5%B1%A4%E3%81%8B%E3%82%89%E5%8F%82%E7%85%A7%E3%81%97%E3%81%AA%E3%81%84.md)　採用済 [DEV-013](development-rules.md#dev-013)　実際のモジュールと依存辺を独立して比較する
- TS-003 [HTTPハンドラー内で同期ファイル読み書きをしない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/HTTP%E3%83%8F%E3%83%B3%E3%83%89%E3%83%A9%E3%83%BC%E5%86%85%E3%81%A7%E5%90%8C%E6%9C%9F%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E8%AA%AD%E3%81%BF%E6%9B%B8%E3%81%8D%E3%82%92%E3%81%97%E3%81%AA%E3%81%84.md)　採用済 [DEV-059](development-rules.md#dev-059)　ルート関数の直接呼出しとPythonの外部HTTP接続・単発要求の引数を構文から調べる
- TS-004 [HTTPルートは設定モジュールを通して設定を取得する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/HTTP%E3%83%AB%E3%83%BC%E3%83%88%E3%81%AF%E8%A8%AD%E5%AE%9A%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB%E3%82%92%E9%80%9A%E3%81%97%E3%81%A6%E8%A8%AD%E5%AE%9A%E3%82%92%E5%8F%96%E5%BE%97%E3%81%99%E3%82%8B.md)　適用候補 #429　関数ごとの入出力・命名と例外の検査範囲を区別して導入する
- TS-005 [URLによる画面の振り分けを共通レイアウトに置かない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/URL%E3%81%AB%E3%82%88%E3%82%8B%E7%94%BB%E9%9D%A2%E3%81%AE%E6%8C%AF%E3%82%8A%E5%88%86%E3%81%91%E3%82%92%E5%85%B1%E9%80%9A%E3%83%AC%E3%82%A4%E3%82%A2%E3%82%A6%E3%83%88%E3%81%AB%E7%BD%AE%E3%81%8B%E3%81%AA%E3%81%84.md)　適用候補 #152　文継の配布責務・実行入口と移行前後の読取互換を確認する
- TS-006 [チャットジョブIDは受付・応答・照会・保存キーで同じ専用型を使う](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/%E3%83%81%E3%83%A3%E3%83%83%E3%83%88%E3%82%B8%E3%83%A7%E3%83%96ID%E3%81%AF%E5%8F%97%E4%BB%98%E3%83%BB%E5%BF%9C%E7%AD%94%E3%83%BB%E7%85%A7%E4%BC%9A%E3%83%BB%E4%BF%9D%E5%AD%98%E3%82%AD%E3%83%BC%E3%81%A7%E5%90%8C%E3%81%98%E5%B0%82%E7%94%A8%E5%9E%8B%E3%82%92%E4%BD%BF%E3%81%86.md)　非対象 　継手のチャットジョブ受付と専用識別子を使わない。文継は文書の根拠を照会する。
- TS-007 [ポータルのルートは共通のAWS接続関数を使う](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/%E3%83%9D%E3%83%BC%E3%82%BF%E3%83%AB%E3%81%AE%E3%83%AB%E3%83%BC%E3%83%88%E3%81%AF%E5%85%B1%E9%80%9A%E3%81%AEAWS%E6%8E%A5%E7%B6%9A%E9%96%A2%E6%95%B0%E3%82%92%E4%BD%BF%E3%81%86.md)　適用候補 #152　文継の配布責務・実行入口と移行前後の読取互換を確認する
- TS-008 [ポータルの業務状態はドメイン層で変更する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/%E3%83%9D%E3%83%BC%E3%82%BF%E3%83%AB%E3%81%AE%E6%A5%AD%E5%8B%99%E7%8A%B6%E6%85%8B%E3%81%AF%E3%83%89%E3%83%A1%E3%82%A4%E3%83%B3%E5%B1%A4%E3%81%A7%E5%A4%89%E6%9B%B4%E3%81%99%E3%82%8B.md)　適用候補 #429　関数ごとの入出力・命名と例外の検査範囲を区別して導入する
- TS-009 [共通ログのwheelを外部依存のない独立した配布物にする](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/%E5%85%B1%E9%80%9A%E3%83%AD%E3%82%B0%E3%81%AEwheel%E3%82%92%E5%A4%96%E9%83%A8%E4%BE%9D%E5%AD%98%E3%81%AE%E3%81%AA%E3%81%84%E7%8B%AC%E7%AB%8B%E3%81%97%E3%81%9F%E9%85%8D%E5%B8%83%E7%89%A9%E3%81%AB%E3%81%99%E3%82%8B.md)　非対象 　継手の独立配布や生成ワーカー・生成モデルの呼出しは行わない。文継は独立した埋込み処理を検査する。
- TS-010 [検索エージェントを独立配布しジョブ保存はバックエンドに置く](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/%E6%A4%9C%E7%B4%A2%E3%82%A8%E3%83%BC%E3%82%B8%E3%82%A7%E3%83%B3%E3%83%88%E3%82%92%E7%8B%AC%E7%AB%8B%E9%85%8D%E5%B8%83%E3%81%97%E3%82%B8%E3%83%A7%E3%83%96%E4%BF%9D%E5%AD%98%E3%81%AF%E3%83%90%E3%83%83%E3%82%AF%E3%82%A8%E3%83%B3%E3%83%89%E3%81%AB%E7%BD%AE%E3%81%8F.md)　非対象 　継手の独立配布や生成ワーカー・生成モデルの呼出しは行わない。文継は独立した埋込み処理を検査する。
- TS-011 [画面からDBドライバー・ORM・永続化層への直接依存を禁止する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/%E7%94%BB%E9%9D%A2%E3%81%8B%E3%82%89DB%E3%83%89%E3%83%A9%E3%82%A4%E3%83%90%E3%83%BC%E3%83%BBORM%E3%83%BB%E6%B0%B8%E7%B6%9A%E5%8C%96%E5%B1%A4%E3%81%B8%E3%81%AE%E7%9B%B4%E6%8E%A5%E4%BE%9D%E5%AD%98%E3%82%92%E7%A6%81%E6%AD%A2%E3%81%99%E3%82%8B.md)　採用済 [DEV-013](development-rules.md#dev-013)　実際のモジュールと依存辺を独立して比較する
- TS-012 [画面ごとのAPI取得は機能側で行い共通ナビゲーションに置かない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/%E7%94%BB%E9%9D%A2%E3%81%94%E3%81%A8%E3%81%AEAPI%E5%8F%96%E5%BE%97%E3%81%AF%E6%A9%9F%E8%83%BD%E5%81%B4%E3%81%A7%E8%A1%8C%E3%81%84%E5%85%B1%E9%80%9A%E3%83%8A%E3%83%93%E3%82%B2%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AB%E7%BD%AE%E3%81%8B%E3%81%AA%E3%81%84.md)　適用候補 #152　文継の配布責務・実行入口と移行前後の読取互換を確認する
- TS-013 [画面とポータルAPIの機能間で循環参照を禁止する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/%E7%94%BB%E9%9D%A2%E3%81%A8%E3%83%9D%E3%83%BC%E3%82%BF%E3%83%ABAPI%E3%81%AE%E6%A9%9F%E8%83%BD%E9%96%93%E3%81%A7%E5%BE%AA%E7%92%B0%E5%8F%82%E7%85%A7%E3%82%92%E7%A6%81%E6%AD%A2%E3%81%99%E3%82%8B.md)　採用済 [DEV-014](development-rules.md#dev-014)　別名と登録処理を解決し基準版との差分を比較する
- TS-014 [画面の定義と部品の描画・通信の責務を分ける](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/%E7%94%BB%E9%9D%A2%E3%81%AE%E5%AE%9A%E7%BE%A9%E3%81%A8%E9%83%A8%E5%93%81%E3%81%AE%E6%8F%8F%E7%94%BB%E3%83%BB%E9%80%9A%E4%BF%A1%E3%81%AE%E8%B2%AC%E5%8B%99%E3%82%92%E5%88%86%E3%81%91%E3%82%8B.md)　適用候補 #152　文継の配布責務・実行入口と移行前後の読取互換を確認する
- TS-015 [通信と永続化は担当するアダプター層に置く](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/%E9%80%9A%E4%BF%A1%E3%81%A8%E6%B0%B8%E7%B6%9A%E5%8C%96%E3%81%AF%E6%8B%85%E5%BD%93%E3%81%99%E3%82%8B%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC%E5%B1%A4%E3%81%AB%E7%BD%AE%E3%81%8F.md)　適用候補 #429　関数ごとの入出力・命名と例外の検査範囲を区別して導入する
- TS-016 [配布コードから他モジュールの非公開名を直接インポートしない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/%E9%85%8D%E5%B8%83%E3%82%B3%E3%83%BC%E3%83%89%E3%81%8B%E3%82%89%E4%BB%96%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB%E3%81%AE%E9%9D%9E%E5%85%AC%E9%96%8B%E5%90%8D%E3%82%92%E7%9B%B4%E6%8E%A5%E3%82%A4%E3%83%B3%E3%83%9D%E3%83%BC%E3%83%88%E3%81%97%E3%81%AA%E3%81%84.md)　採用済 [DEV-014](development-rules.md#dev-014)　別名と登録処理を解決し基準版との差分を比較する
- TS-017 [配布単位を越える依存は許可された組み合わせに限る](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/architecture/%E9%85%8D%E5%B8%83%E5%8D%98%E4%BD%8D%E3%82%92%E8%B6%8A%E3%81%88%E3%82%8B%E4%BE%9D%E5%AD%98%E3%81%AF%E8%A8%B1%E5%8F%AF%E3%81%95%E3%82%8C%E3%81%9F%E7%B5%84%E3%81%BF%E5%90%88%E3%82%8F%E3%81%9B%E3%81%AB%E9%99%90%E3%82%8B.md)　採用済 [DEV-013](development-rules.md#dev-013)　実際のモジュールと依存辺を独立して比較する
- TS-018 [Pythonの冒頭に日本語でモジュールの役割を一度だけ書く](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/Python%E3%81%AE%E5%86%92%E9%A0%AD%E3%81%AB%E6%97%A5%E6%9C%AC%E8%AA%9E%E3%81%A7%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB%E3%81%AE%E5%BD%B9%E5%89%B2%E3%82%92%E4%B8%80%E5%BA%A6%E3%81%A0%E3%81%91%E6%9B%B8%E3%81%8F.md)　適用候補 #429　関数ごとの入出力・命名と例外の検査範囲を区別して導入する
- TS-019 [Pythonの外部HTTP接続と単発要求に有限のタイムアウトを指定する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/Python%E3%81%AE%E5%A4%96%E9%83%A8HTTP%E6%8E%A5%E7%B6%9A%E3%81%A8%E5%8D%98%E7%99%BA%E8%A6%81%E6%B1%82%E3%81%AB%E6%9C%89%E9%99%90%E3%81%AE%E3%82%BF%E3%82%A4%E3%83%A0%E3%82%A2%E3%82%A6%E3%83%88%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%99%E3%82%8B.md)　採用済 [DEV-059](development-rules.md#dev-059)　ルート関数の直接呼出しとPythonの外部HTTP接続・単発要求の引数を構文から調べる
- TS-020 [コードとスタイルシートを構文に沿って解析する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E3%82%B3%E3%83%BC%E3%83%89%E3%81%A8%E3%82%B9%E3%82%BF%E3%82%A4%E3%83%AB%E3%82%B7%E3%83%BC%E3%83%88%E3%82%92%E6%A7%8B%E6%96%87%E3%81%AB%E6%B2%BF%E3%81%A3%E3%81%A6%E8%A7%A3%E6%9E%90%E3%81%99%E3%82%8B.md)　採用済 [DEV-062](development-rules.md#dev-062)　表示名と目的を検査し実効権限、Escapeでの復帰、一覧と明暗の強調表示を実画面で照合する
- TS-021 [スタイルとマークアップの先頭に形式に合う日本語コメントを書く](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E3%82%B9%E3%82%BF%E3%82%A4%E3%83%AB%E3%81%A8%E3%83%9E%E3%83%BC%E3%82%AF%E3%82%A2%E3%83%83%E3%83%97%E3%81%AE%E5%85%88%E9%A0%AD%E3%81%AB%E5%BD%A2%E5%BC%8F%E3%81%AB%E5%90%88%E3%81%86%E6%97%A5%E6%9C%AC%E8%AA%9E%E3%82%B3%E3%83%A1%E3%83%B3%E3%83%88%E3%82%92%E6%9B%B8%E3%81%8F.md)　非対象 　ソース冒頭や専用コメントの形式を強制しない。業務名は宣言元と生成結果から検査する。
- TS-022 [ソースの書式をプロジェクトのフォーマッターにそろえる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E3%82%BD%E3%83%BC%E3%82%B9%E3%81%AE%E6%9B%B8%E5%BC%8F%E3%82%92%E3%83%97%E3%83%AD%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E3%81%AE%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%83%E3%82%BF%E3%83%BC%E3%81%AB%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B.md)　採用済 [DEV-017](development-rules.md#dev-017)　固定版のRuffで書式と構文を再検査する
- TS-023 [チャットワーカーの起動失敗を保存し受付側へ例外を返す](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E3%83%81%E3%83%A3%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AB%E3%83%BC%E3%81%AE%E8%B5%B7%E5%8B%95%E5%A4%B1%E6%95%97%E3%82%92%E4%BF%9D%E5%AD%98%E3%81%97%E5%8F%97%E4%BB%98%E5%81%B4%E3%81%B8%E4%BE%8B%E5%A4%96%E3%82%92%E8%BF%94%E3%81%99.md)　非対象 　継手のチャットジョブ受付と専用識別子を使わない。文継は文書の根拠を照会する。
- TS-024 [フロントエンドのファイルや公開処理の責務を日本語で示す](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E3%83%95%E3%83%AD%E3%83%B3%E3%83%88%E3%82%A8%E3%83%B3%E3%83%89%E3%81%AE%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%82%84%E5%85%AC%E9%96%8B%E5%87%A6%E7%90%86%E3%81%AE%E8%B2%AC%E5%8B%99%E3%82%92%E6%97%A5%E6%9C%AC%E8%AA%9E%E3%81%A7%E7%A4%BA%E3%81%99.md)　適用候補 #152　文継の配布責務・実行入口と移行前後の読取互換を確認する
- TS-025 [個別のlint抑止にはルール番号と理由を明記する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E5%80%8B%E5%88%A5%E3%81%AElint%E6%8A%91%E6%AD%A2%E3%81%AB%E3%81%AF%E3%83%AB%E3%83%BC%E3%83%AB%E7%95%AA%E5%8F%B7%E3%81%A8%E7%90%86%E7%94%B1%E3%82%92%E6%98%8E%E8%A8%98%E3%81%99%E3%82%8B.md)　採用済 [DEV-011](development-rules.md#dev-011)　規則IDから実行された受入検査をたどる
- TS-026 [別名参照を定義元に結び付け孤立したモジュール間の循環を要レビューとする](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E5%88%A5%E5%90%8D%E5%8F%82%E7%85%A7%E3%82%92%E5%AE%9A%E7%BE%A9%E5%85%83%E3%81%AB%E7%B5%90%E3%81%B3%E4%BB%98%E3%81%91%E5%AD%A4%E7%AB%8B%E3%81%97%E3%81%9F%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB%E9%96%93%E3%81%AE%E5%BE%AA%E7%92%B0%E3%82%92%E8%A6%81%E3%83%AC%E3%83%93%E3%83%A5%E3%83%BC%E3%81%A8%E3%81%99%E3%82%8B.md)　採用済 [DEV-014](development-rules.md#dev-014)　別名と登録処理を解決し基準版との差分を比較する
- TS-027 [動的な参照やテストだけで使われる関数を未使用のエラーにしない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E5%8B%95%E7%9A%84%E3%81%AA%E5%8F%82%E7%85%A7%E3%82%84%E3%83%86%E3%82%B9%E3%83%88%E3%81%A0%E3%81%91%E3%81%A7%E4%BD%BF%E3%82%8F%E3%82%8C%E3%82%8B%E9%96%A2%E6%95%B0%E3%82%92%E6%9C%AA%E4%BD%BF%E7%94%A8%E3%81%AE%E3%82%A8%E3%83%A9%E3%83%BC%E3%81%AB%E3%81%97%E3%81%AA%E3%81%84.md)　採用済 [DEV-014](development-rules.md#dev-014)　別名と登録処理を解決し基準版との差分を比較する
- TS-028 [厳格型検査のDBモデルではAnyと強制キャストを使わない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E5%8E%B3%E6%A0%BC%E5%9E%8B%E6%A4%9C%E6%9F%BB%E3%81%AEDB%E3%83%A2%E3%83%87%E3%83%AB%E3%81%A7%E3%81%AFAny%E3%81%A8%E5%BC%B7%E5%88%B6%E3%82%AD%E3%83%A3%E3%82%B9%E3%83%88%E3%82%92%E4%BD%BF%E3%82%8F%E3%81%AA%E3%81%84.md)　採用済 [DEV-060](development-rules.md#dev-060)　全領域に基本検査を適用し、規程と公開応答では型の欠落も検査する
- TS-029 [実装をプロジェクトのリンター設定に適合させる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E5%AE%9F%E8%A3%85%E3%82%92%E3%83%97%E3%83%AD%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E3%81%AE%E3%83%AA%E3%83%B3%E3%82%BF%E3%83%BC%E8%A8%AD%E5%AE%9A%E3%81%AB%E9%81%A9%E5%90%88%E3%81%95%E3%81%9B%E3%82%8B.md)　採用済 [DEV-017](development-rules.md#dev-017)　固定版のRuffで書式と構文を再検査する
- TS-030 [差分で新しく孤立した関数だけを報告し既存警告の行移動は報告しない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E5%B7%AE%E5%88%86%E3%81%A7%E6%96%B0%E3%81%97%E3%81%8F%E5%AD%A4%E7%AB%8B%E3%81%97%E3%81%9F%E9%96%A2%E6%95%B0%E3%81%A0%E3%81%91%E3%82%92%E5%A0%B1%E5%91%8A%E3%81%97%E6%97%A2%E5%AD%98%E8%AD%A6%E5%91%8A%E3%81%AE%E8%A1%8C%E7%A7%BB%E5%8B%95%E3%81%AF%E5%A0%B1%E5%91%8A%E3%81%97%E3%81%AA%E3%81%84.md)　採用済 [DEV-014](development-rules.md#dev-014)　別名と登録処理を解決し基準版との差分を比較する
- TS-031 [広く捕捉した例外を原因の記録なしに空の結果へ変えない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E5%BA%83%E3%81%8F%E6%8D%95%E6%8D%89%E3%81%97%E3%81%9F%E4%BE%8B%E5%A4%96%E3%82%92%E5%8E%9F%E5%9B%A0%E3%81%AE%E8%A8%98%E9%8C%B2%E3%81%AA%E3%81%97%E3%81%AB%E7%A9%BA%E3%81%AE%E7%B5%90%E6%9E%9C%E3%81%B8%E5%A4%89%E3%81%88%E3%81%AA%E3%81%84.md)　採用済 [DEV-058](development-rules.md#dev-058)　例外節を検査し、広い捕捉に続く空結果と未実装例外を拒否する
- TS-032 [有効な入口から呼ばれないローカル関数の相互再帰を残さない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E6%9C%89%E5%8A%B9%E3%81%AA%E5%85%A5%E5%8F%A3%E3%81%8B%E3%82%89%E5%91%BC%E3%81%B0%E3%82%8C%E3%81%AA%E3%81%84%E3%83%AD%E3%83%BC%E3%82%AB%E3%83%AB%E9%96%A2%E6%95%B0%E3%81%AE%E7%9B%B8%E4%BA%92%E5%86%8D%E5%B8%B0%E3%82%92%E6%AE%8B%E3%81%95%E3%81%AA%E3%81%84.md)　採用済 [DEV-014](development-rules.md#dev-014)　別名と登録処理を解決し基準版との差分を比較する
- TS-033 [本番配布モジュールからテスト用モックライブラリを参照しない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E6%9C%AC%E7%95%AA%E9%85%8D%E5%B8%83%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB%E3%81%8B%E3%82%89%E3%83%86%E3%82%B9%E3%83%88%E7%94%A8%E3%83%A2%E3%83%83%E3%82%AF%E3%83%A9%E3%82%A4%E3%83%96%E3%83%A9%E3%83%AA%E3%82%92%E5%8F%82%E7%85%A7%E3%81%97%E3%81%AA%E3%81%84.md)　採用済 [DEV-002](development-rules.md#dev-002)　構文と呼出先を検査して本番との経路差を捕捉する
- TS-034 [決済作成には同じ操作の再送で使う冪等キーを渡す](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E6%B1%BA%E6%B8%88%E4%BD%9C%E6%88%90%E3%81%AB%E3%81%AF%E5%90%8C%E3%81%98%E6%93%8D%E4%BD%9C%E3%81%AE%E5%86%8D%E9%80%81%E3%81%A7%E4%BD%BF%E3%81%86%E5%86%AA%E7%AD%89%E3%82%AD%E3%83%BC%E3%82%92%E6%B8%A1%E3%81%99.md)　非対象 　商品・課金・外部カタログを提供しない。関連事業が加われば再評価する。
- TS-035 [配布Pythonに空の例外処理を残さない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E9%85%8D%E5%B8%83Python%E3%81%AB%E7%A9%BA%E3%81%AE%E4%BE%8B%E5%A4%96%E5%87%A6%E7%90%86%E3%82%92%E6%AE%8B%E3%81%95%E3%81%AA%E3%81%84.md)　採用済 [DEV-058](development-rules.md#dev-058)　例外節を検査し、広い捕捉に続く空結果と未実装例外を拒否する
- TS-036 [配布Pythonの名前付き処理は関数宣言で定義する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E9%85%8D%E5%B8%83Python%E3%81%AE%E5%90%8D%E5%89%8D%E4%BB%98%E3%81%8D%E5%87%A6%E7%90%86%E3%81%AF%E9%96%A2%E6%95%B0%E5%AE%A3%E8%A8%80%E3%81%A7%E5%AE%9A%E7%BE%A9%E3%81%99%E3%82%8B.md)　採用済 [DEV-057](development-rules.md#dev-057)　実装の関数は小文字と下線、クラスは大文字始まりとし、受入試験は冒頭で目的を宣言する
- TS-037 [配布するPythonモジュールのコードを850行以内に収める](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E9%85%8D%E5%B8%83%E3%81%99%E3%82%8BPython%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB%E3%81%AE%E3%82%B3%E3%83%BC%E3%83%89%E3%82%92850%E8%A1%8C%E4%BB%A5%E5%86%85%E3%81%AB%E5%8F%8E%E3%82%81%E3%82%8B.md)　採用済 [DEV-056](development-rules.md#dev-056)　構文木で責務分割を検討する範囲を抽出して個別に確認する
- TS-038 [配布するPython関数の分岐は65以下に収める](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E9%85%8D%E5%B8%83%E3%81%99%E3%82%8BPython%E9%96%A2%E6%95%B0%E3%81%AE%E5%88%86%E5%B2%90%E3%81%AF65%E4%BB%A5%E4%B8%8B%E3%81%AB%E5%8F%8E%E3%82%81%E3%82%8B.md)　採用済 [DEV-056](development-rules.md#dev-056)　構文木で責務分割を検討する範囲を抽出して個別に確認する
- TS-039 [配布する具象処理に未実装例外を残さない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E9%85%8D%E5%B8%83%E3%81%99%E3%82%8B%E5%85%B7%E8%B1%A1%E5%87%A6%E7%90%86%E3%81%AB%E6%9C%AA%E5%AE%9F%E8%A3%85%E4%BE%8B%E5%A4%96%E3%82%92%E6%AE%8B%E3%81%95%E3%81%AA%E3%81%84.md)　採用済 [DEV-058](development-rules.md#dev-058)　例外節を検査し、広い捕捉に続く空結果と未実装例外を拒否する
- TS-040 [配布コードでは廃止対象の標準APIを現行のAPIに置き換える](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E9%85%8D%E5%B8%83%E3%82%B3%E3%83%BC%E3%83%89%E3%81%A7%E3%81%AF%E5%BB%83%E6%AD%A2%E5%AF%BE%E8%B1%A1%E3%81%AE%E6%A8%99%E6%BA%96API%E3%82%92%E7%8F%BE%E8%A1%8C%E3%81%AEAPI%E3%81%AB%E7%BD%AE%E3%81%8D%E6%8F%9B%E3%81%88%E3%82%8B.md)　採用済 [DEV-061](development-rules.md#dev-061)　Ruffのバグ・危険な構文・新API・検査用規則を実行する
- TS-041 [関数とクラスの名前を共通英語語彙と命名規則にそろえる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/coding/%E9%96%A2%E6%95%B0%E3%81%A8%E3%82%AF%E3%83%A9%E3%82%B9%E3%81%AE%E5%90%8D%E5%89%8D%E3%82%92%E5%85%B1%E9%80%9A%E8%8B%B1%E8%AA%9E%E8%AA%9E%E5%BD%99%E3%81%A8%E5%91%BD%E5%90%8D%E8%A6%8F%E5%89%87%E3%81%AB%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B.md)　採用済 [DEV-057](development-rules.md#dev-057)　実装の関数は小文字と下線、クラスは大文字始まりとし、受入試験は冒頭で目的を宣言する
- TS-042 [カタログと外部利用者名簿はページ単位で取得する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/database-api/%E3%82%AB%E3%82%BF%E3%83%AD%E3%82%B0%E3%81%A8%E5%A4%96%E9%83%A8%E5%88%A9%E7%94%A8%E8%80%85%E5%90%8D%E7%B0%BF%E3%81%AF%E3%83%9A%E3%83%BC%E3%82%B8%E5%8D%98%E4%BD%8D%E3%81%A7%E5%8F%96%E5%BE%97%E3%81%99%E3%82%8B.md)　非対象 　商品・課金・外部カタログを提供しない。関連事業が加われば再評価する。
- TS-043 [サンプルAPIの商品ごとにルートと入出力モデルと公開OpenAPIを一対一でそろえる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/database-api/%E3%82%B5%E3%83%B3%E3%83%97%E3%83%ABAPI%E3%81%AE%E5%95%86%E5%93%81%E3%81%94%E3%81%A8%E3%81%AB%E3%83%AB%E3%83%BC%E3%83%88%E3%81%A8%E5%85%A5%E5%87%BA%E5%8A%9B%E3%83%A2%E3%83%87%E3%83%AB%E3%81%A8%E5%85%AC%E9%96%8BOpenAPI%E3%82%92%E4%B8%80%E5%AF%BE%E4%B8%80%E3%81%A7%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B.md)　非対象 　商品・課金・外部カタログを提供しない。関連事業が加われば再評価する。
- TS-044 [ポータルのJSONリクエスト本文には型付きOpenAPIスキーマを定義する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/database-api/%E3%83%9D%E3%83%BC%E3%82%BF%E3%83%AB%E3%81%AEJSON%E3%83%AA%E3%82%AF%E3%82%A8%E3%82%B9%E3%83%88%E6%9C%AC%E6%96%87%E3%81%AB%E3%81%AF%E5%9E%8B%E4%BB%98%E3%81%8DOpenAPI%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%9E%E3%82%92%E5%AE%9A%E7%BE%A9%E3%81%99%E3%82%8B.md)　採用済 [DEV-024](development-rules.md#dev-024)　登録されたルートとHTTPで観測した項目を対応させる
- TS-045 [ポータルの一覧取得では行ごとにDBを照会しない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/database-api/%E3%83%9D%E3%83%BC%E3%82%BF%E3%83%AB%E3%81%AE%E4%B8%80%E8%A6%A7%E5%8F%96%E5%BE%97%E3%81%A7%E3%81%AF%E8%A1%8C%E3%81%94%E3%81%A8%E3%81%ABDB%E3%82%92%E7%85%A7%E4%BC%9A%E3%81%97%E3%81%AA%E3%81%84.md)　適用候補 #410　関連する検査はあるが同じ適用範囲と独立した判定条件を確認できていない
- TS-046 [主要な公開操作のOpenAPI識別子と実装ファイルを対応させる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/database-api/%E4%B8%BB%E8%A6%81%E3%81%AA%E5%85%AC%E9%96%8B%E6%93%8D%E4%BD%9C%E3%81%AEOpenAPI%E8%AD%98%E5%88%A5%E5%AD%90%E3%81%A8%E5%AE%9F%E8%A3%85%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%82%92%E5%AF%BE%E5%BF%9C%E3%81%95%E3%81%9B%E3%82%8B.md)　採用済 [DEV-024](development-rules.md#dev-024)　登録されたルートとHTTPで観測した項目を対応させる
- TS-047 [公開途中の失敗では変更を取り消し同じ申請を再試行できるようにする](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/database-api/%E5%85%AC%E9%96%8B%E9%80%94%E4%B8%AD%E3%81%AE%E5%A4%B1%E6%95%97%E3%81%A7%E3%81%AF%E5%A4%89%E6%9B%B4%E3%82%92%E5%8F%96%E3%82%8A%E6%B6%88%E3%81%97%E5%90%8C%E3%81%98%E7%94%B3%E8%AB%8B%E3%82%92%E5%86%8D%E8%A9%A6%E8%A1%8C%E3%81%A7%E3%81%8D%E3%82%8B%E3%82%88%E3%81%86%E3%81%AB%E3%81%99%E3%82%8B.md)　採用済 [DEV-019](development-rules.md#dev-019)　各境界で中断して一度だけ再試行できることを確認する
- TS-048 [各テーブルのモデルを同名ファイルに置き共通のメタデータへ登録する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/database-api/%E5%90%84%E3%83%86%E3%83%BC%E3%83%96%E3%83%AB%E3%81%AE%E3%83%A2%E3%83%87%E3%83%AB%E3%82%92%E5%90%8C%E5%90%8D%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%81%AB%E7%BD%AE%E3%81%8D%E5%85%B1%E9%80%9A%E3%81%AE%E3%83%A1%E3%82%BF%E3%83%87%E3%83%BC%E3%82%BF%E3%81%B8%E7%99%BB%E9%8C%B2%E3%81%99%E3%82%8B.md)　非対象 　文継はキー・種別・版・JSONの物理表を共有し、テーブル別のORMや仕様分割に対応しない。
- TS-049 [大量履歴の絞り込みでは検索条件に効く索引を使い応答時間の上限を守る](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/database-api/%E5%A4%A7%E9%87%8F%E5%B1%A5%E6%AD%B4%E3%81%AE%E7%B5%9E%E3%82%8A%E8%BE%BC%E3%81%BF%E3%81%A7%E3%81%AF%E6%A4%9C%E7%B4%A2%E6%9D%A1%E4%BB%B6%E3%81%AB%E5%8A%B9%E3%81%8F%E7%B4%A2%E5%BC%95%E3%82%92%E4%BD%BF%E3%81%84%E5%BF%9C%E7%AD%94%E6%99%82%E9%96%93%E3%81%AE%E4%B8%8A%E9%99%90%E3%82%92%E5%AE%88%E3%82%8B.md)　採用済 [DEV-022](development-rules.md#dev-022)　実測の行と実行計画を同じ版で検査する
- TS-050 [監査履歴のリクエストID検索に索引を使い全件走査を許さない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/database-api/%E7%9B%A3%E6%9F%BB%E5%B1%A5%E6%AD%B4%E3%81%AE%E3%83%AA%E3%82%AF%E3%82%A8%E3%82%B9%E3%83%88ID%E6%A4%9C%E7%B4%A2%E3%81%AB%E7%B4%A2%E5%BC%95%E3%82%92%E4%BD%BF%E3%81%84%E5%85%A8%E4%BB%B6%E8%B5%B0%E6%9F%BB%E3%82%92%E8%A8%B1%E3%81%95%E3%81%AA%E3%81%84.md)　採用済 [DEV-022](development-rules.md#dev-022)　実測の行と実行計画を同じ版で検査する
- TS-051 [編集・承認の試行ではデータを書き換えず本操作と同じ判定を使う](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/database-api/%E7%B7%A8%E9%9B%86%E3%83%BB%E6%89%BF%E8%AA%8D%E3%81%AE%E8%A9%A6%E8%A1%8C%E3%81%A7%E3%81%AF%E3%83%87%E3%83%BC%E3%82%BF%E3%82%92%E6%9B%B8%E3%81%8D%E6%8F%9B%E3%81%88%E3%81%9A%E6%9C%AC%E6%93%8D%E4%BD%9C%E3%81%A8%E5%90%8C%E3%81%98%E5%88%A4%E5%AE%9A%E3%82%92%E4%BD%BF%E3%81%86.md)　採用済 [DEV-025](development-rules.md#dev-025)　副作用を調べ、保存後に採用される判定とも照合する
- TS-052 [表の形式検査・移行・CRUDが成功してから変更を通す](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/database-api/%E8%A1%A8%E3%81%AE%E5%BD%A2%E5%BC%8F%E6%A4%9C%E6%9F%BB%E3%83%BB%E7%A7%BB%E8%A1%8C%E3%83%BBCRUD%E3%81%8C%E6%88%90%E5%8A%9F%E3%81%97%E3%81%A6%E3%81%8B%E3%82%89%E5%A4%89%E6%9B%B4%E3%82%92%E9%80%9A%E3%81%99.md)　採用済 [DEV-023](development-rules.md#dev-023)　再適用、二重起動と新旧アプリの読取結果を比較する
- TS-053 [配布SQLのSELECT句には必要な列を明記する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/database-api/%E9%85%8D%E5%B8%83SQL%E3%81%AESELECT%E5%8F%A5%E3%81%AB%E3%81%AF%E5%BF%85%E8%A6%81%E3%81%AA%E5%88%97%E3%82%92%E6%98%8E%E8%A8%98%E3%81%99%E3%82%8B.md)　採用済 [DEV-020](development-rules.md#dev-020)　実際に発行する文、引数、列と種別を構文と実行結果から照合する
- TS-054 [関係テーブルの業務キーを保ち重複列を持たせない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/database-api/%E9%96%A2%E4%BF%82%E3%83%86%E3%83%BC%E3%83%96%E3%83%AB%E3%81%AE%E6%A5%AD%E5%8B%99%E3%82%AD%E3%83%BC%E3%82%92%E4%BF%9D%E3%81%A1%E9%87%8D%E8%A4%87%E5%88%97%E3%82%92%E6%8C%81%E3%81%9F%E3%81%9B%E3%81%AA%E3%81%84.md)　非対象 　文継はキー・種別・版・JSONの物理表を共有し、テーブル別のORMや仕様分割に対応しない。
- TS-055 [APIとDBの業務名を旧用語集や別辞書に置かない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/API%E3%81%A8DB%E3%81%AE%E6%A5%AD%E5%8B%99%E5%90%8D%E3%82%92%E6%97%A7%E7%94%A8%E8%AA%9E%E9%9B%86%E3%82%84%E5%88%A5%E8%BE%9E%E6%9B%B8%E3%81%AB%E7%BD%AE%E3%81%8B%E3%81%AA%E3%81%84.md)　採用済 [DEV-027](development-rules.md#dev-027)　宣言と受入条件の原本から和名・目的を組み立てる
- TS-056 [API項目とDBカラムの業務和名を宣言元に記載する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/API%E9%A0%85%E7%9B%AE%E3%81%A8DB%E3%82%AB%E3%83%A9%E3%83%A0%E3%81%AE%E6%A5%AD%E5%8B%99%E5%92%8C%E5%90%8D%E3%82%92%E5%AE%A3%E8%A8%80%E5%85%83%E3%81%AB%E8%A8%98%E8%BC%89%E3%81%99%E3%82%8B.md)　採用済 [DEV-027](development-rules.md#dev-027)　宣言と受入条件の原本から和名・目的を組み立てる
- TS-057 [DB移行や配備設定だけのPRにも要件への影響がない理由を書く](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/DB%E7%A7%BB%E8%A1%8C%E3%82%84%E9%85%8D%E5%82%99%E8%A8%AD%E5%AE%9A%E3%81%A0%E3%81%91%E3%81%AEPR%E3%81%AB%E3%82%82%E8%A6%81%E4%BB%B6%E3%81%B8%E3%81%AE%E5%BD%B1%E9%9F%BF%E3%81%8C%E3%81%AA%E3%81%84%E7%90%86%E7%94%B1%E3%82%92%E6%9B%B8%E3%81%8F.md)　採用済 [DEV-001](development-rules.md#dev-001)　公開APIを起点に変更理由と新しい条件を要求する
- TS-058 [Markdown文書の表題に日本語で目的を書く](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/Markdown%E6%96%87%E6%9B%B8%E3%81%AE%E8%A1%A8%E9%A1%8C%E3%81%AB%E6%97%A5%E6%9C%AC%E8%AA%9E%E3%81%A7%E7%9B%AE%E7%9A%84%E3%82%92%E6%9B%B8%E3%81%8F.md)　非対象 　リポジトリの指示やPRテンプレートの見出しはそれぞれの形式を優先する。
- TS-059 [ガイドで引用する画面名は対応する実装または同じ手順の画面に合わせる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/%E3%82%AC%E3%82%A4%E3%83%89%E3%81%A7%E5%BC%95%E7%94%A8%E3%81%99%E3%82%8B%E7%94%BB%E9%9D%A2%E5%90%8D%E3%81%AF%E5%AF%BE%E5%BF%9C%E3%81%99%E3%82%8B%E5%AE%9F%E8%A3%85%E3%81%BE%E3%81%9F%E3%81%AF%E5%90%8C%E3%81%98%E6%89%8B%E9%A0%86%E3%81%AE%E7%94%BB%E9%9D%A2%E3%81%AB%E5%90%88%E3%82%8F%E3%81%9B%E3%82%8B.md)　採用済 [DEV-030](development-rules.md#dev-030)　ガイド手順、原画、通信と結果を同じ条件で照合する
- TS-060 [スキーマ項目の日本語名をその宣言に付いた専用コメントから取る](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%9E%E9%A0%85%E7%9B%AE%E3%81%AE%E6%97%A5%E6%9C%AC%E8%AA%9E%E5%90%8D%E3%82%92%E3%81%9D%E3%81%AE%E5%AE%A3%E8%A8%80%E3%81%AB%E4%BB%98%E3%81%84%E3%81%9F%E5%B0%82%E7%94%A8%E3%82%B3%E3%83%A1%E3%83%B3%E3%83%88%E3%81%8B%E3%82%89%E5%8F%96%E3%82%8B.md)　非対象 　ソース冒頭や専用コメントの形式を強制しない。業務名は宣言元と生成結果から検査する。
- TS-061 [全要件のIDと本文を索引と同じ形式と語彙にそろえる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/%E5%85%A8%E8%A6%81%E4%BB%B6%E3%81%AEID%E3%81%A8%E6%9C%AC%E6%96%87%E3%82%92%E7%B4%A2%E5%BC%95%E3%81%A8%E5%90%8C%E3%81%98%E5%BD%A2%E5%BC%8F%E3%81%A8%E8%AA%9E%E5%BD%99%E3%81%AB%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B.md)　採用済 [DEV-027](development-rules.md#dev-027)　宣言と受入条件の原本から和名・目的を組み立てる
- TS-062 [公開文書に生成元を持たせ索引からたどれるようにする](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/%E5%85%AC%E9%96%8B%E6%96%87%E6%9B%B8%E3%81%AB%E7%94%9F%E6%88%90%E5%85%83%E3%82%92%E6%8C%81%E3%81%9F%E3%81%9B%E7%B4%A2%E5%BC%95%E3%81%8B%E3%82%89%E3%81%9F%E3%81%A9%E3%82%8C%E3%82%8B%E3%82%88%E3%81%86%E3%81%AB%E3%81%99%E3%82%8B.md)　採用済 [DEV-029](development-rules.md#dev-029)　公開版とクリーンな再生成の差分をバイト単位で確認する
- TS-063 [執筆手順の参照先と実行コマンドを有効に保ち要件のひな形を読み込めるようにする](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/%E5%9F%B7%E7%AD%86%E6%89%8B%E9%A0%86%E3%81%AE%E5%8F%82%E7%85%A7%E5%85%88%E3%81%A8%E5%AE%9F%E8%A1%8C%E3%82%B3%E3%83%9E%E3%83%B3%E3%83%89%E3%82%92%E6%9C%89%E5%8A%B9%E3%81%AB%E4%BF%9D%E3%81%A1%E8%A6%81%E4%BB%B6%E3%81%AE%E3%81%B2%E3%81%AA%E5%BD%A2%E3%82%92%E8%AA%AD%E3%81%BF%E8%BE%BC%E3%82%81%E3%82%8B%E3%82%88%E3%81%86%E3%81%AB%E3%81%99%E3%82%8B.md)　採用済 [DEV-029](development-rules.md#dev-029)　公開版とクリーンな再生成の差分をバイト単位で確認する
- TS-064 [実装だけを変更するPRに要件への影響がない理由を書く](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/%E5%AE%9F%E8%A3%85%E3%81%A0%E3%81%91%E3%82%92%E5%A4%89%E6%9B%B4%E3%81%99%E3%82%8BPR%E3%81%AB%E8%A6%81%E4%BB%B6%E3%81%B8%E3%81%AE%E5%BD%B1%E9%9F%BF%E3%81%8C%E3%81%AA%E3%81%84%E7%90%86%E7%94%B1%E3%82%92%E6%9B%B8%E3%81%8F.md)　採用済 [DEV-001](development-rules.md#dev-001)　公開APIを起点に変更理由と新しい条件を要求する
- TS-065 [審査理由と保存結果を場面ごとに書き画面表示と検索の時刻基準を区別する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/%E5%AF%A9%E6%9F%BB%E7%90%86%E7%94%B1%E3%81%A8%E4%BF%9D%E5%AD%98%E7%B5%90%E6%9E%9C%E3%82%92%E5%A0%B4%E9%9D%A2%E3%81%94%E3%81%A8%E3%81%AB%E6%9B%B8%E3%81%8D%E7%94%BB%E9%9D%A2%E8%A1%A8%E7%A4%BA%E3%81%A8%E6%A4%9C%E7%B4%A2%E3%81%AE%E6%99%82%E5%88%BB%E5%9F%BA%E6%BA%96%E3%82%92%E5%8C%BA%E5%88%A5%E3%81%99%E3%82%8B.md)　適用候補 #410　関連する検査はあるが同じ適用範囲と独立した判定条件を確認できていない
- TS-066 [掲載する設計書のファイル名と内容をクリーンな再生成結果と一致させる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/%E6%8E%B2%E8%BC%89%E3%81%99%E3%82%8B%E8%A8%AD%E8%A8%88%E6%9B%B8%E3%81%AE%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E5%90%8D%E3%81%A8%E5%86%85%E5%AE%B9%E3%82%92%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%81%AA%E5%86%8D%E7%94%9F%E6%88%90%E7%B5%90%E6%9E%9C%E3%81%A8%E4%B8%80%E8%87%B4%E3%81%95%E3%81%9B%E3%82%8B.md)　採用済 [DEV-029](development-rules.md#dev-029)　公開版とクリーンな再生成の差分をバイト単位で確認する
- TS-067 [操作ガイドの全手順を実画面の業務テストに対応付ける](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/%E6%93%8D%E4%BD%9C%E3%82%AC%E3%82%A4%E3%83%89%E3%81%AE%E5%85%A8%E6%89%8B%E9%A0%86%E3%82%92%E5%AE%9F%E7%94%BB%E9%9D%A2%E3%81%AE%E6%A5%AD%E5%8B%99%E3%83%86%E3%82%B9%E3%83%88%E3%81%AB%E5%AF%BE%E5%BF%9C%E4%BB%98%E3%81%91%E3%82%8B.md)　採用済 [DEV-030](development-rules.md#dev-030)　ガイド手順、原画、通信と結果を同じ条件で照合する
- TS-068 [機能を追加するPRには新しい要件を登録する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/%E6%A9%9F%E8%83%BD%E3%82%92%E8%BF%BD%E5%8A%A0%E3%81%99%E3%82%8BPR%E3%81%AB%E3%81%AF%E6%96%B0%E3%81%97%E3%81%84%E8%A6%81%E4%BB%B6%E3%82%92%E7%99%BB%E9%8C%B2%E3%81%99%E3%82%8B.md)　採用済 [DEV-001](development-rules.md#dev-001)　公開APIを起点に変更理由と新しい条件を要求する
- TS-069 [要件を変更したPRに日付と今回の変更理由を追記する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/%E8%A6%81%E4%BB%B6%E3%82%92%E5%A4%89%E6%9B%B4%E3%81%97%E3%81%9FPR%E3%81%AB%E6%97%A5%E4%BB%98%E3%81%A8%E4%BB%8A%E5%9B%9E%E3%81%AE%E5%A4%89%E6%9B%B4%E7%90%86%E7%94%B1%E3%82%92%E8%BF%BD%E8%A8%98%E3%81%99%E3%82%8B.md)　採用済 [DEV-028](development-rules.md#dev-028)　比較元と本文、実装、受入変更を対応させる
- TS-070 [設計解析はPythonの構文木を使い外部辞書や正規表現に依存しない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/%E8%A8%AD%E8%A8%88%E8%A7%A3%E6%9E%90%E3%81%AFPython%E3%81%AE%E6%A7%8B%E6%96%87%E6%9C%A8%E3%82%92%E4%BD%BF%E3%81%84%E5%A4%96%E9%83%A8%E8%BE%9E%E6%9B%B8%E3%82%84%E6%AD%A3%E8%A6%8F%E8%A1%A8%E7%8F%BE%E3%81%AB%E4%BE%9D%E5%AD%98%E3%81%97%E3%81%AA%E3%81%84.md)　適用候補 #410　関連する検査はあるが同じ適用範囲と独立した判定条件を確認できていない
- TS-071 [起動手順と配備設定の掲載版を現在の入力から生成する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/documentation/%E8%B5%B7%E5%8B%95%E6%89%8B%E9%A0%86%E3%81%A8%E9%85%8D%E5%82%99%E8%A8%AD%E5%AE%9A%E3%81%AE%E6%8E%B2%E8%BC%89%E7%89%88%E3%82%92%E7%8F%BE%E5%9C%A8%E3%81%AE%E5%85%A5%E5%8A%9B%E3%81%8B%E3%82%89%E7%94%9F%E6%88%90%E3%81%99%E3%82%8B.md)　採用済 [DEV-029](development-rules.md#dev-029)　公開版とクリーンな再生成の差分をバイト単位で確認する
- TS-072 [Verifyで形式仕様と実装を照合し対象コミットの証跡を保存する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/Verify%E3%81%A7%E5%BD%A2%E5%BC%8F%E4%BB%95%E6%A7%98%E3%81%A8%E5%AE%9F%E8%A3%85%E3%82%92%E7%85%A7%E5%90%88%E3%81%97%E5%AF%BE%E8%B1%A1%E3%82%B3%E3%83%9F%E3%83%83%E3%83%88%E3%81%AE%E8%A8%BC%E8%B7%A1%E3%82%92%E4%BF%9D%E5%AD%98%E3%81%99%E3%82%8B.md)　採用済 [DEV-031](development-rules.md#dev-031)　モデルの対象条件と観測の変更を照合する
- TS-073 [再生した操作列では各状態遷移で変わる項目を観測する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%86%8D%E7%94%9F%E3%81%97%E3%81%9F%E6%93%8D%E4%BD%9C%E5%88%97%E3%81%A7%E3%81%AF%E5%90%84%E7%8A%B6%E6%85%8B%E9%81%B7%E7%A7%BB%E3%81%A7%E5%A4%89%E3%82%8F%E3%82%8B%E9%A0%85%E7%9B%AE%E3%82%92%E8%A6%B3%E6%B8%AC%E3%81%99%E3%82%8B.md)　採用済 [DEV-033](development-rules.md#dev-033)　モデルを独立列挙し、到達する反例と実装の全段階を検査する
- TS-074 [再生証跡に操作直後に観測した結果を残す](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%86%8D%E7%94%9F%E8%A8%BC%E8%B7%A1%E3%81%AB%E6%93%8D%E4%BD%9C%E7%9B%B4%E5%BE%8C%E3%81%AB%E8%A6%B3%E6%B8%AC%E3%81%97%E3%81%9F%E7%B5%90%E6%9E%9C%E3%82%92%E6%AE%8B%E3%81%99.md)　採用済 [DEV-033](development-rules.md#dev-033)　モデルを独立列挙し、到達する反例と実装の全段階を検査する
- TS-075 [削除した方針の変更を対応する形式ケースに反映する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%89%8A%E9%99%A4%E3%81%97%E3%81%9F%E6%96%B9%E9%87%9D%E3%81%AE%E5%A4%89%E6%9B%B4%E3%82%92%E5%AF%BE%E5%BF%9C%E3%81%99%E3%82%8B%E5%BD%A2%E5%BC%8F%E3%82%B1%E3%83%BC%E3%82%B9%E3%81%AB%E5%8F%8D%E6%98%A0%E3%81%99%E3%82%8B.md)　採用済 [DEV-031](development-rules.md#dev-031)　モデルの対象条件と観測の変更を照合する
- TS-076 [各保証を層間の検証義務と確認範囲に結び付ける](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%90%84%E4%BF%9D%E8%A8%BC%E3%82%92%E5%B1%A4%E9%96%93%E3%81%AE%E6%A4%9C%E8%A8%BC%E7%BE%A9%E5%8B%99%E3%81%A8%E7%A2%BA%E8%AA%8D%E7%AF%84%E5%9B%B2%E3%81%AB%E7%B5%90%E3%81%B3%E4%BB%98%E3%81%91%E3%82%8B.md)　採用済 [DEV-032](development-rules.md#dev-032)　収集した試験、呼出し、保存種別と実行行を対応させる
- TS-077 [各物理表に同名のQuint仕様を一つずつ置く](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%90%84%E7%89%A9%E7%90%86%E8%A1%A8%E3%81%AB%E5%90%8C%E5%90%8D%E3%81%AEQuint%E4%BB%95%E6%A7%98%E3%82%92%E4%B8%80%E3%81%A4%E3%81%9A%E3%81%A4%E7%BD%AE%E3%81%8F.md)　非対象 　文継はキー・種別・版・JSONの物理表を共有し、テーブル別のORMや仕様分割に対応しない。
- TS-078 [実装再生で実行したアサーションを証跡に残す](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%AE%9F%E8%A3%85%E5%86%8D%E7%94%9F%E3%81%A7%E5%AE%9F%E8%A1%8C%E3%81%97%E3%81%9F%E3%82%A2%E3%82%B5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%82%92%E8%A8%BC%E8%B7%A1%E3%81%AB%E6%AE%8B%E3%81%99.md)　採用済 [DEV-032](development-rules.md#dev-032)　収集した試験、呼出し、保存種別と実行行を対応させる
- TS-079 [実装再生を定義された操作列の最後まで完走させる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%AE%9F%E8%A3%85%E5%86%8D%E7%94%9F%E3%82%92%E5%AE%9A%E7%BE%A9%E3%81%95%E3%82%8C%E3%81%9F%E6%93%8D%E4%BD%9C%E5%88%97%E3%81%AE%E6%9C%80%E5%BE%8C%E3%81%BE%E3%81%A7%E5%AE%8C%E8%B5%B0%E3%81%95%E3%81%9B%E3%82%8B.md)　採用済 [DEV-033](development-rules.md#dev-033)　モデルを独立列挙し、到達する反例と実装の全段階を検査する
- TS-080 [対象の有限モデルごとに証明ログを残す](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%AF%BE%E8%B1%A1%E3%81%AE%E6%9C%89%E9%99%90%E3%83%A2%E3%83%87%E3%83%AB%E3%81%94%E3%81%A8%E3%81%AB%E8%A8%BC%E6%98%8E%E3%83%AD%E3%82%B0%E3%82%92%E6%AE%8B%E3%81%99.md)　採用済 [DEV-033](development-rules.md#dev-033)　モデルを独立列挙し、到達する反例と実装の全段階を検査する
- TS-081 [層間検証の欠陥を対象テスト付きの必須変異として登録する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%B1%A4%E9%96%93%E6%A4%9C%E8%A8%BC%E3%81%AE%E6%AC%A0%E9%99%A5%E3%82%92%E5%AF%BE%E8%B1%A1%E3%83%86%E3%82%B9%E3%83%88%E4%BB%98%E3%81%8D%E3%81%AE%E5%BF%85%E9%A0%88%E5%A4%89%E7%95%B0%E3%81%A8%E3%81%97%E3%81%A6%E7%99%BB%E9%8C%B2%E3%81%99%E3%82%8B.md)　採用済 [DEV-004](development-rules.md#dev-004)　正常実行と対象JUnitの失敗箇所を突き合わせる
- TS-082 [差分選択外でも実装再生で到達した検査式を要件別ページに載せる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%B7%AE%E5%88%86%E9%81%B8%E6%8A%9E%E5%A4%96%E3%81%A7%E3%82%82%E5%AE%9F%E8%A3%85%E5%86%8D%E7%94%9F%E3%81%A7%E5%88%B0%E9%81%94%E3%81%97%E3%81%9F%E6%A4%9C%E6%9F%BB%E5%BC%8F%E3%82%92%E8%A6%81%E4%BB%B6%E5%88%A5%E3%83%9A%E3%83%BC%E3%82%B8%E3%81%AB%E8%BC%89%E3%81%9B%E3%82%8B.md)　採用済 [DEV-032](development-rules.md#dev-032)　収集した試験、呼出し、保存種別と実行行を対応させる
- TS-083 [形式ケースに登録した実装再生先を証跡から欠かさない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%BD%A2%E5%BC%8F%E3%82%B1%E3%83%BC%E3%82%B9%E3%81%AB%E7%99%BB%E9%8C%B2%E3%81%97%E3%81%9F%E5%AE%9F%E8%A3%85%E5%86%8D%E7%94%9F%E5%85%88%E3%82%92%E8%A8%BC%E8%B7%A1%E3%81%8B%E3%82%89%E6%AC%A0%E3%81%8B%E3%81%95%E3%81%AA%E3%81%84.md)　採用済 [DEV-031](development-rules.md#dev-031)　モデルの対象条件と観測の変更を照合する
- TS-084 [形式ケースをPython正本から同じ順序と内容で生成する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%BD%A2%E5%BC%8F%E3%82%B1%E3%83%BC%E3%82%B9%E3%82%92Python%E6%AD%A3%E6%9C%AC%E3%81%8B%E3%82%89%E5%90%8C%E3%81%98%E9%A0%86%E5%BA%8F%E3%81%A8%E5%86%85%E5%AE%B9%E3%81%A7%E7%94%9F%E6%88%90%E3%81%99%E3%82%8B.md)　採用済 [DEV-031](development-rules.md#dev-031)　モデルの対象条件と観測の変更を照合する
- TS-085 [形式モデルの変更理由は参照元の要件履歴に記録する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%BD%A2%E5%BC%8F%E3%83%A2%E3%83%87%E3%83%AB%E3%81%AE%E5%A4%89%E6%9B%B4%E7%90%86%E7%94%B1%E3%81%AF%E5%8F%82%E7%85%A7%E5%85%83%E3%81%AE%E8%A6%81%E4%BB%B6%E5%B1%A5%E6%AD%B4%E3%81%AB%E8%A8%98%E9%8C%B2%E3%81%99%E3%82%8B.md)　適用候補 #410　関連する検査はあるが同じ適用範囲と独立した判定条件を確認できていない
- TS-086 [形式再生の証跡を検証対象と同じ実装コミットで作る](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E5%BD%A2%E5%BC%8F%E5%86%8D%E7%94%9F%E3%81%AE%E8%A8%BC%E8%B7%A1%E3%82%92%E6%A4%9C%E8%A8%BC%E5%AF%BE%E8%B1%A1%E3%81%A8%E5%90%8C%E3%81%98%E5%AE%9F%E8%A3%85%E3%82%B3%E3%83%9F%E3%83%83%E3%83%88%E3%81%A7%E4%BD%9C%E3%82%8B.md)　採用済 [DEV-033](development-rules.md#dev-033)　モデルを独立列挙し、到達する反例と実装の全段階を検査する
- TS-087 [業務ルールの変更は対応するQuintの領域とケースに反映する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E6%A5%AD%E5%8B%99%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E5%A4%89%E6%9B%B4%E3%81%AF%E5%AF%BE%E5%BF%9C%E3%81%99%E3%82%8BQuint%E3%81%AE%E9%A0%98%E5%9F%9F%E3%81%A8%E3%82%B1%E3%83%BC%E3%82%B9%E3%81%AB%E5%8F%8D%E6%98%A0%E3%81%99%E3%82%8B.md)　採用済 [DEV-031](development-rules.md#dev-031)　モデルの対象条件と観測の変更を照合する
- TS-088 [物理表・SQL更新・登録操作ごとに層間検証の根拠を対応付ける](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E7%89%A9%E7%90%86%E8%A1%A8%E3%83%BBSQL%E6%9B%B4%E6%96%B0%E3%83%BB%E7%99%BB%E9%8C%B2%E6%93%8D%E4%BD%9C%E3%81%94%E3%81%A8%E3%81%AB%E5%B1%A4%E9%96%93%E6%A4%9C%E8%A8%BC%E3%81%AE%E6%A0%B9%E6%8B%A0%E3%82%92%E5%AF%BE%E5%BF%9C%E4%BB%98%E3%81%91%E3%82%8B.md)　採用済 [DEV-032](development-rules.md#dev-032)　収集した試験、呼出し、保存種別と実行行を対応させる
- TS-089 [表示だけの方針には理由と実装テストを付ける](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E8%A1%A8%E7%A4%BA%E3%81%A0%E3%81%91%E3%81%AE%E6%96%B9%E9%87%9D%E3%81%AB%E3%81%AF%E7%90%86%E7%94%B1%E3%81%A8%E5%AE%9F%E8%A3%85%E3%83%86%E3%82%B9%E3%83%88%E3%82%92%E4%BB%98%E3%81%91%E3%82%8B.md)　適用候補 #410　関連する検査はあるが同じ適用範囲と独立した判定条件を確認できていない
- TS-090 [要件の観測先を実在する受入テストや形式ケースに対応付ける](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E8%A6%81%E4%BB%B6%E3%81%AE%E8%A6%B3%E6%B8%AC%E5%85%88%E3%82%92%E5%AE%9F%E5%9C%A8%E3%81%99%E3%82%8B%E5%8F%97%E5%85%A5%E3%83%86%E3%82%B9%E3%83%88%E3%82%84%E5%BD%A2%E5%BC%8F%E3%82%B1%E3%83%BC%E3%82%B9%E3%81%AB%E5%AF%BE%E5%BF%9C%E4%BB%98%E3%81%91%E3%82%8B.md)　採用済 [DEV-032](development-rules.md#dev-032)　収集した試験、呼出し、保存種別と実行行を対応させる
- TS-091 [障害の操作列は実装テストに対応させ反例の確認までを必須CIで実行する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/formal-verification/%E9%9A%9C%E5%AE%B3%E3%81%AE%E6%93%8D%E4%BD%9C%E5%88%97%E3%81%AF%E5%AE%9F%E8%A3%85%E3%83%86%E3%82%B9%E3%83%88%E3%81%AB%E5%AF%BE%E5%BF%9C%E3%81%95%E3%81%9B%E5%8F%8D%E4%BE%8B%E3%81%AE%E7%A2%BA%E8%AA%8D%E3%81%BE%E3%81%A7%E3%82%92%E5%BF%85%E9%A0%88CI%E3%81%A7%E5%AE%9F%E8%A1%8C%E3%81%99%E3%82%8B.md)　採用済 [DEV-037](development-rules.md#dev-037)　読取、書込、確定、応答を別の同期点で観測する
- TS-092 [ダッシュボードは読込失敗と取得結果が空の場合を区別して表示する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89%E3%81%AF%E8%AA%AD%E8%BE%BC%E5%A4%B1%E6%95%97%E3%81%A8%E5%8F%96%E5%BE%97%E7%B5%90%E6%9E%9C%E3%81%8C%E7%A9%BA%E3%81%AE%E5%A0%B4%E5%90%88%E3%82%92%E5%8C%BA%E5%88%A5%E3%81%97%E3%81%A6%E8%A1%A8%E7%A4%BA%E3%81%99%E3%82%8B.md)　採用済 [DEV-062](development-rules.md#dev-062)　表示名と目的を検査し実効権限、Escapeでの復帰、一覧と明暗の強調表示を実画面で照合する
- TS-093 [チャット回答が待機期限に達したら待機を終えて再試行を案内する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E3%83%81%E3%83%A3%E3%83%83%E3%83%88%E5%9B%9E%E7%AD%94%E3%81%8C%E5%BE%85%E6%A9%9F%E6%9C%9F%E9%99%90%E3%81%AB%E9%81%94%E3%81%97%E3%81%9F%E3%82%89%E5%BE%85%E6%A9%9F%E3%82%92%E7%B5%82%E3%81%88%E3%81%A6%E5%86%8D%E8%A9%A6%E8%A1%8C%E3%82%92%E6%A1%88%E5%86%85%E3%81%99%E3%82%8B.md)　非対象 　継手のチャットジョブ受付と専用識別子を使わない。文継は文書の根拠を照会する。
- TS-094 [ポータルの重なり順には共通トークンを使う](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E3%83%9D%E3%83%BC%E3%82%BF%E3%83%AB%E3%81%AE%E9%87%8D%E3%81%AA%E3%82%8A%E9%A0%86%E3%81%AB%E3%81%AF%E5%85%B1%E9%80%9A%E3%83%88%E3%83%BC%E3%82%AF%E3%83%B3%E3%82%92%E4%BD%BF%E3%81%86.md)　採用済 [DEV-062](development-rules.md#dev-062)　表示名と目的を検査し実効権限、Escapeでの復帰、一覧と明暗の強調表示を実画面で照合する
- TS-095 [全タスクカードは表示位置を覚える共通の詳細操作を使う](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E5%85%A8%E3%82%BF%E3%82%B9%E3%82%AF%E3%82%AB%E3%83%BC%E3%83%89%E3%81%AF%E8%A1%A8%E7%A4%BA%E4%BD%8D%E7%BD%AE%E3%82%92%E8%A6%9A%E3%81%88%E3%82%8B%E5%85%B1%E9%80%9A%E3%81%AE%E8%A9%B3%E7%B4%B0%E6%93%8D%E4%BD%9C%E3%82%92%E4%BD%BF%E3%81%86.md)　採用済 [DEV-062](development-rules.md#dev-062)　表示名と目的を検査し実効権限、Escapeでの復帰、一覧と明暗の強調表示を実画面で照合する
- TS-096 [公開スクリプトが生成するPromiseを未処理のまま破棄しない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E5%85%AC%E9%96%8B%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%97%E3%83%88%E3%81%8C%E7%94%9F%E6%88%90%E3%81%99%E3%82%8BPromise%E3%82%92%E6%9C%AA%E5%87%A6%E7%90%86%E3%81%AE%E3%81%BE%E3%81%BE%E7%A0%B4%E6%A3%84%E3%81%97%E3%81%AA%E3%81%84.md)　非対象 　文継の画面はPythonで実装し、公開用の独自JSモジュールやTailwindを配布しない。
- TS-097 [公開スクリプトのPromise一括実行を16件以下にする](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E5%85%AC%E9%96%8B%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%97%E3%83%88%E3%81%AEPromise%E4%B8%80%E6%8B%AC%E5%AE%9F%E8%A1%8C%E3%82%9216%E4%BB%B6%E4%BB%A5%E4%B8%8B%E3%81%AB%E3%81%99%E3%82%8B.md)　非対象 　文継の画面はPythonで実装し、公開用の独自JSモジュールやTailwindを配布しない。
- TS-098 [公開スクリプトは名前付きエクスポートを使う](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E5%85%AC%E9%96%8B%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%97%E3%83%88%E3%81%AF%E5%90%8D%E5%89%8D%E4%BB%98%E3%81%8D%E3%82%A8%E3%82%AF%E3%82%B9%E3%83%9D%E3%83%BC%E3%83%88%E3%82%92%E4%BD%BF%E3%81%86.md)　非対象 　文継の画面はPythonで実装し、公開用の独自JSモジュールやTailwindを配布しない。
- TS-099 [公開ブラウザースクリプトでts-ignoreを使わない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E5%85%AC%E9%96%8B%E3%83%96%E3%83%A9%E3%82%A6%E3%82%B6%E3%83%BC%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%97%E3%83%88%E3%81%A7ts-ignore%E3%82%92%E4%BD%BF%E3%82%8F%E3%81%AA%E3%81%84.md)　非対象 　文継の画面はPythonで実装し、公開用の独自JSモジュールやTailwindを配布しない。
- TS-100 [共通の一覧表とスクロール表の上下に8px以上の余白を設ける](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E5%85%B1%E9%80%9A%E3%81%AE%E4%B8%80%E8%A6%A7%E8%A1%A8%E3%81%A8%E3%82%B9%E3%82%AF%E3%83%AD%E3%83%BC%E3%83%AB%E8%A1%A8%E3%81%AE%E4%B8%8A%E4%B8%8B%E3%81%AB8px%E4%BB%A5%E4%B8%8A%E3%81%AE%E4%BD%99%E7%99%BD%E3%82%92%E8%A8%AD%E3%81%91%E3%82%8B.md)　採用済 [DEV-062](development-rules.md#dev-062)　表示名と目的を検査し実効権限、Escapeでの復帰、一覧と明暗の強調表示を実画面で照合する
- TS-101 [共通操作ボタンには表示名またはアクセシブル名を付ける](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E5%85%B1%E9%80%9A%E6%93%8D%E4%BD%9C%E3%83%9C%E3%82%BF%E3%83%B3%E3%81%AB%E3%81%AF%E8%A1%A8%E7%A4%BA%E5%90%8D%E3%81%BE%E3%81%9F%E3%81%AF%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B7%E3%83%96%E3%83%AB%E5%90%8D%E3%82%92%E4%BB%98%E3%81%91%E3%82%8B.md)　採用済 [DEV-062](development-rules.md#dev-062)　表示名と目的を検査し実効権限、Escapeでの復帰、一覧と明暗の強調表示を実画面で照合する
- TS-102 [再実行される関数の文書・ウィンドウリスナーに解除条件を付ける](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E5%86%8D%E5%AE%9F%E8%A1%8C%E3%81%95%E3%82%8C%E3%82%8B%E9%96%A2%E6%95%B0%E3%81%AE%E6%96%87%E6%9B%B8%E3%83%BB%E3%82%A6%E3%82%A3%E3%83%B3%E3%83%89%E3%82%A6%E3%83%AA%E3%82%B9%E3%83%8A%E3%83%BC%E3%81%AB%E8%A7%A3%E9%99%A4%E6%9D%A1%E4%BB%B6%E3%82%92%E4%BB%98%E3%81%91%E3%82%8B.md)　採用済 [DEV-062](development-rules.md#dev-062)　表示名と目的を検査し実効権限、Escapeでの復帰、一覧と明暗の強調表示を実画面で照合する
- TS-103 [同じSVGパスは画面へ重複埋め込みせず共有する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E5%90%8C%E3%81%98SVG%E3%83%91%E3%82%B9%E3%81%AF%E7%94%BB%E9%9D%A2%E3%81%B8%E9%87%8D%E8%A4%87%E5%9F%8B%E3%82%81%E8%BE%BC%E3%81%BF%E3%81%9B%E3%81%9A%E5%85%B1%E6%9C%89%E3%81%99%E3%82%8B.md)　採用済 [DEV-062](development-rules.md#dev-062)　表示名と目的を検査し実効権限、Escapeでの復帰、一覧と明暗の強調表示を実画面で照合する
- TS-104 [商品を保存する画面はAPIの必須項目を入力または既定値で満たす](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E5%95%86%E5%93%81%E3%82%92%E4%BF%9D%E5%AD%98%E3%81%99%E3%82%8B%E7%94%BB%E9%9D%A2%E3%81%AFAPI%E3%81%AE%E5%BF%85%E9%A0%88%E9%A0%85%E7%9B%AE%E3%82%92%E5%85%A5%E5%8A%9B%E3%81%BE%E3%81%9F%E3%81%AF%E6%97%A2%E5%AE%9A%E5%80%A4%E3%81%A7%E6%BA%80%E3%81%9F%E3%81%99.md)　非対象 　商品・課金・外部カタログを提供しない。関連事業が加われば再評価する。
- TS-105 [画面のボタンは操作の意図を指定した共通部品を使う](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E7%94%BB%E9%9D%A2%E3%81%AE%E3%83%9C%E3%82%BF%E3%83%B3%E3%81%AF%E6%93%8D%E4%BD%9C%E3%81%AE%E6%84%8F%E5%9B%B3%E3%82%92%E6%8C%87%E5%AE%9A%E3%81%97%E3%81%9F%E5%85%B1%E9%80%9A%E9%83%A8%E5%93%81%E3%82%92%E4%BD%BF%E3%81%86.md)　採用済 [DEV-062](development-rules.md#dev-062)　表示名と目的を検査し実効権限、Escapeでの復帰、一覧と明暗の強調表示を実画面で照合する
- TS-106 [画面の入力・必須表示・形式ケースを相互に一致させる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E7%94%BB%E9%9D%A2%E3%81%AE%E5%85%A5%E5%8A%9B%E3%83%BB%E5%BF%85%E9%A0%88%E8%A1%A8%E7%A4%BA%E3%83%BB%E5%BD%A2%E5%BC%8F%E3%82%B1%E3%83%BC%E3%82%B9%E3%82%92%E7%9B%B8%E4%BA%92%E3%81%AB%E4%B8%80%E8%87%B4%E3%81%95%E3%81%9B%E3%82%8B.md)　採用済 [DEV-039](development-rules.md#dev-039)　必須条件と説明の参照先を画面で確認する
- TS-107 [画面は機能ごとに定義し画面同士を直接参照しない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E7%94%BB%E9%9D%A2%E3%81%AF%E6%A9%9F%E8%83%BD%E3%81%94%E3%81%A8%E3%81%AB%E5%AE%9A%E7%BE%A9%E3%81%97%E7%94%BB%E9%9D%A2%E5%90%8C%E5%A3%AB%E3%82%92%E7%9B%B4%E6%8E%A5%E5%8F%82%E7%85%A7%E3%81%97%E3%81%AA%E3%81%84.md)　適用候補 #152　文継の配布責務・実行入口と移行前後の読取互換を確認する
- TS-108 [画面コードのTailwindクラスに任意値を埋め込まない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E7%94%BB%E9%9D%A2%E3%82%B3%E3%83%BC%E3%83%89%E3%81%AETailwind%E3%82%AF%E3%83%A9%E3%82%B9%E3%81%AB%E4%BB%BB%E6%84%8F%E5%80%A4%E3%82%92%E5%9F%8B%E3%82%81%E8%BE%BC%E3%81%BE%E3%81%AA%E3%81%84.md)　非対象 　文継の画面はPythonで実装し、公開用の独自JSモジュールやTailwindを配布しない。
- TS-109 [画面固有CSSの配色・余白・文字サイズには共通トークンを使う](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E7%94%BB%E9%9D%A2%E5%9B%BA%E6%9C%89CSS%E3%81%AE%E9%85%8D%E8%89%B2%E3%83%BB%E4%BD%99%E7%99%BD%E3%83%BB%E6%96%87%E5%AD%97%E3%82%B5%E3%82%A4%E3%82%BA%E3%81%AB%E3%81%AF%E5%85%B1%E9%80%9A%E3%83%88%E3%83%BC%E3%82%AF%E3%83%B3%E3%82%92%E4%BD%BF%E3%81%86.md)　採用済 [DEV-062](development-rules.md#dev-062)　表示名と目的を検査し実効権限、Escapeでの復帰、一覧と明暗の強調表示を実画面で照合する
- TS-110 [起動画面が参照する静的資材と配布元ファイルを一致させる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/frontend/%E8%B5%B7%E5%8B%95%E7%94%BB%E9%9D%A2%E3%81%8C%E5%8F%82%E7%85%A7%E3%81%99%E3%82%8B%E9%9D%99%E7%9A%84%E8%B3%87%E6%9D%90%E3%81%A8%E9%85%8D%E5%B8%83%E5%85%83%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%82%92%E4%B8%80%E8%87%B4%E3%81%95%E3%81%9B%E3%82%8B.md)　採用済 [DEV-006](development-rules.md#dev-006)　入力の指紋と空の展開先の在庫を比較する
- TS-111 [AWSエミュレーターは合成済みテンプレートを使いモデル定義の変更はCDKでも検証する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/infrastructure/AWS%E3%82%A8%E3%83%9F%E3%83%A5%E3%83%AC%E3%83%BC%E3%82%BF%E3%83%BC%E3%81%AF%E5%90%88%E6%88%90%E6%B8%88%E3%81%BF%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88%E3%82%92%E4%BD%BF%E3%81%84%E3%83%A2%E3%83%87%E3%83%AB%E5%AE%9A%E7%BE%A9%E3%81%AE%E5%A4%89%E6%9B%B4%E3%81%AFCDK%E3%81%A7%E3%82%82%E6%A4%9C%E8%A8%BC%E3%81%99%E3%82%8B.md)　適用候補 #123　実際の合成対象・障害通知のステートマシンと切戻し試験の対応を確認する
- TS-112 [Access関数のハンドラーを認証パッケージのwheelに含める](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/infrastructure/Access%E9%96%A2%E6%95%B0%E3%81%AE%E3%83%8F%E3%83%B3%E3%83%89%E3%83%A9%E3%83%BC%E3%82%92%E8%AA%8D%E8%A8%BC%E3%83%91%E3%83%83%E3%82%B1%E3%83%BC%E3%82%B8%E3%81%AEwheel%E3%81%AB%E5%90%AB%E3%82%81%E3%82%8B.md)　非対象 　継手の独立配布や生成ワーカー・生成モデルの呼出しは行わない。文継は独立した埋込み処理を検査する。
- TS-113 [CDKの回帰テストで全リソースの用途説明を必須にする](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/infrastructure/CDK%E3%81%AE%E5%9B%9E%E5%B8%B0%E3%83%86%E3%82%B9%E3%83%88%E3%81%A7%E5%85%A8%E3%83%AA%E3%82%BD%E3%83%BC%E3%82%B9%E3%81%AE%E7%94%A8%E9%80%94%E8%AA%AC%E6%98%8E%E3%82%92%E5%BF%85%E9%A0%88%E3%81%AB%E3%81%99%E3%82%8B.md)　採用済 [DEV-042](development-rules.md#dev-042)　構成の参照を追いサービス上限と取得できた割当を分ける
- TS-114 [CDKの永続ステートマシンの物理名に版を付ける](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/infrastructure/CDK%E3%81%AE%E6%B0%B8%E7%B6%9A%E3%82%B9%E3%83%86%E3%83%BC%E3%83%88%E3%83%9E%E3%82%B7%E3%83%B3%E3%81%AE%E7%89%A9%E7%90%86%E5%90%8D%E3%81%AB%E7%89%88%E3%82%92%E4%BB%98%E3%81%91%E3%82%8B.md)　適用候補 #123　実際の合成対象・障害通知のステートマシンと切戻し試験の対応を確認する
- TS-115 [CDKコンポーネントから組み立て元のスタックを参照しない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/infrastructure/CDK%E3%82%B3%E3%83%B3%E3%83%9D%E3%83%BC%E3%83%8D%E3%83%B3%E3%83%88%E3%81%8B%E3%82%89%E7%B5%84%E3%81%BF%E7%AB%8B%E3%81%A6%E5%85%83%E3%81%AE%E3%82%B9%E3%82%BF%E3%83%83%E3%82%AF%E3%82%92%E5%8F%82%E7%85%A7%E3%81%97%E3%81%AA%E3%81%84.md)　適用候補 #152　文継の配布責務・実行入口と移行前後の読取互換を確認する
- TS-116 [提供元APIとモデルワーカーのAWS接続に再試行回数を明示する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/infrastructure/%E6%8F%90%E4%BE%9B%E5%85%83API%E3%81%A8%E3%83%A2%E3%83%87%E3%83%AB%E3%83%AF%E3%83%BC%E3%82%AB%E3%83%BC%E3%81%AEAWS%E6%8E%A5%E7%B6%9A%E3%81%AB%E5%86%8D%E8%A9%A6%E8%A1%8C%E5%9B%9E%E6%95%B0%E3%82%92%E6%98%8E%E7%A4%BA%E3%81%99%E3%82%8B.md)　適用候補 #123　実際の合成対象・障害通知のステートマシンと切戻し試験の対応を確認する
- TS-117 [推論SDKはモデルパッケージに集約し他の配布コードから直接参照しない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/models/%E6%8E%A8%E8%AB%96SDK%E3%81%AF%E3%83%A2%E3%83%87%E3%83%AB%E3%83%91%E3%83%83%E3%82%B1%E3%83%BC%E3%82%B8%E3%81%AB%E9%9B%86%E7%B4%84%E3%81%97%E4%BB%96%E3%81%AE%E9%85%8D%E5%B8%83%E3%82%B3%E3%83%BC%E3%83%89%E3%81%8B%E3%82%89%E7%9B%B4%E6%8E%A5%E5%8F%82%E7%85%A7%E3%81%97%E3%81%AA%E3%81%84.md)　適用候補 #152　文継の配布責務・実行入口と移行前後の読取互換を確認する
- TS-118 [推論モデルの役割と版を固定し重みをハッシュで識別する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/models/%E6%8E%A8%E8%AB%96%E3%83%A2%E3%83%87%E3%83%AB%E3%81%AE%E5%BD%B9%E5%89%B2%E3%81%A8%E7%89%88%E3%82%92%E5%9B%BA%E5%AE%9A%E3%81%97%E9%87%8D%E3%81%BF%E3%82%92%E3%83%8F%E3%83%83%E3%82%B7%E3%83%A5%E3%81%A7%E8%AD%98%E5%88%A5%E3%81%99%E3%82%8B.md)　採用済 [DEV-044](development-rules.md#dev-044)　重みと生成処理の指紋を照合して起動する
- TS-119 [推論ワーカーの配布物だけで業務パッケージなしにハンドラーを起動準備できるようにする](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/models/%E6%8E%A8%E8%AB%96%E3%83%AF%E3%83%BC%E3%82%AB%E3%83%BC%E3%81%AE%E9%85%8D%E5%B8%83%E7%89%A9%E3%81%A0%E3%81%91%E3%81%A7%E6%A5%AD%E5%8B%99%E3%83%91%E3%83%83%E3%82%B1%E3%83%BC%E3%82%B8%E3%81%AA%E3%81%97%E3%81%AB%E3%83%8F%E3%83%B3%E3%83%89%E3%83%A9%E3%83%BC%E3%82%92%E8%B5%B7%E5%8B%95%E6%BA%96%E5%82%99%E3%81%A7%E3%81%8D%E3%82%8B%E3%82%88%E3%81%86%E3%81%AB%E3%81%99%E3%82%8B.md)　採用済 [DEV-044](development-rules.md#dev-044)　重みと生成処理の指紋を照合して起動する
- TS-120 [検索エージェントの関数呼び出しで再帰を禁止する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/models/%E6%A4%9C%E7%B4%A2%E3%82%A8%E3%83%BC%E3%82%B8%E3%82%A7%E3%83%B3%E3%83%88%E3%81%AE%E9%96%A2%E6%95%B0%E5%91%BC%E3%81%B3%E5%87%BA%E3%81%97%E3%81%A7%E5%86%8D%E5%B8%B0%E3%82%92%E7%A6%81%E6%AD%A2%E3%81%99%E3%82%8B.md)　非対象 　継手の独立配布や生成ワーカー・生成モデルの呼出しは行わない。文継は独立した埋込み処理を検査する。
- TS-121 [検索エージェントは破壊的な操作候補を実行しない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/models/%E6%A4%9C%E7%B4%A2%E3%82%A8%E3%83%BC%E3%82%B8%E3%82%A7%E3%83%B3%E3%83%88%E3%81%AF%E7%A0%B4%E5%A3%8A%E7%9A%84%E3%81%AA%E6%93%8D%E4%BD%9C%E5%80%99%E8%A3%9C%E3%82%92%E5%AE%9F%E8%A1%8C%E3%81%97%E3%81%AA%E3%81%84.md)　非対象 　継手の独立配布や生成ワーカー・生成モデルの呼出しは行わない。文継は独立した埋込み処理を検査する。
- TS-122 [検索計画と回答生成はJSON Schema付きで生成を要求する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/models/%E6%A4%9C%E7%B4%A2%E8%A8%88%E7%94%BB%E3%81%A8%E5%9B%9E%E7%AD%94%E7%94%9F%E6%88%90%E3%81%AFJSON%20Schema%E4%BB%98%E3%81%8D%E3%81%A7%E7%94%9F%E6%88%90%E3%82%92%E8%A6%81%E6%B1%82%E3%81%99%E3%82%8B.md)　非対象 　継手の独立配布や生成ワーカー・生成モデルの呼出しは行わない。文継は独立した埋込み処理を検査する。
- TS-123 [検索計画と回答生成は質問ごとの出力トークン予算を共有する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/models/%E6%A4%9C%E7%B4%A2%E8%A8%88%E7%94%BB%E3%81%A8%E5%9B%9E%E7%AD%94%E7%94%9F%E6%88%90%E3%81%AF%E8%B3%AA%E5%95%8F%E3%81%94%E3%81%A8%E3%81%AE%E5%87%BA%E5%8A%9B%E3%83%88%E3%83%BC%E3%82%AF%E3%83%B3%E4%BA%88%E7%AE%97%E3%82%92%E5%85%B1%E6%9C%89%E3%81%99%E3%82%8B.md)　非対象 　継手の独立配布や生成ワーカー・生成モデルの呼出しは行わない。文継は独立した埋込み処理を検査する。
- TS-124 [生成ワーカーのシステム指示を役割名と内容のハッシュで識別する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/models/%E7%94%9F%E6%88%90%E3%83%AF%E3%83%BC%E3%82%AB%E3%83%BC%E3%81%AE%E3%82%B7%E3%82%B9%E3%83%86%E3%83%A0%E6%8C%87%E7%A4%BA%E3%82%92%E5%BD%B9%E5%89%B2%E5%90%8D%E3%81%A8%E5%86%85%E5%AE%B9%E3%81%AE%E3%83%8F%E3%83%83%E3%82%B7%E3%83%A5%E3%81%A7%E8%AD%98%E5%88%A5%E3%81%99%E3%82%8B.md)　非対象 　継手の独立配布や生成ワーカー・生成モデルの呼出しは行わない。文継は独立した埋込み処理を検査する。
- TS-125 [配布コードのモデル取得元はモデル台帳から参照する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/models/%E9%85%8D%E5%B8%83%E3%82%B3%E3%83%BC%E3%83%89%E3%81%AE%E3%83%A2%E3%83%87%E3%83%AB%E5%8F%96%E5%BE%97%E5%85%83%E3%81%AF%E3%83%A2%E3%83%87%E3%83%AB%E5%8F%B0%E5%B8%B3%E3%81%8B%E3%82%89%E5%8F%82%E7%85%A7%E3%81%99%E3%82%8B.md)　採用済 [DEV-044](development-rules.md#dev-044)　重みと生成処理の指紋を照合して起動する
- TS-126 [ブラウザー・API・モデルの重要度・操作指示・識別情報を共通化する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/observability/%E3%83%96%E3%83%A9%E3%82%A6%E3%82%B6%E3%83%BC%E3%83%BBAPI%E3%83%BB%E3%83%A2%E3%83%87%E3%83%AB%E3%81%AE%E9%87%8D%E8%A6%81%E5%BA%A6%E3%83%BB%E6%93%8D%E4%BD%9C%E6%8C%87%E7%A4%BA%E3%83%BB%E8%AD%98%E5%88%A5%E6%83%85%E5%A0%B1%E3%82%92%E5%85%B1%E9%80%9A%E5%8C%96%E3%81%99%E3%82%8B.md)　適用候補 #410　関連する検査はあるが同じ適用範囲と独立した判定条件を確認できていない
- TS-127 [モデル呼び出しの所要時間を成否にかかわらずミリ秒で記録する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/observability/%E3%83%A2%E3%83%87%E3%83%AB%E5%91%BC%E3%81%B3%E5%87%BA%E3%81%97%E3%81%AE%E6%89%80%E8%A6%81%E6%99%82%E9%96%93%E3%82%92%E6%88%90%E5%90%A6%E3%81%AB%E3%81%8B%E3%81%8B%E3%82%8F%E3%82%89%E3%81%9A%E3%83%9F%E3%83%AA%E7%A7%92%E3%81%A7%E8%A8%98%E9%8C%B2%E3%81%99%E3%82%8B.md)　適用候補 #410　関連する検査はあるが同じ適用範囲と独立した判定条件を確認できていない
- TS-128 [モデル呼び出しの計算使用量を成功時も失敗時もGB秒で記録する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/observability/%E3%83%A2%E3%83%87%E3%83%AB%E5%91%BC%E3%81%B3%E5%87%BA%E3%81%97%E3%81%AE%E8%A8%88%E7%AE%97%E4%BD%BF%E7%94%A8%E9%87%8F%E3%82%92%E6%88%90%E5%8A%9F%E6%99%82%E3%82%82%E5%A4%B1%E6%95%97%E6%99%82%E3%82%82GB%E7%A7%92%E3%81%A7%E8%A8%98%E9%8C%B2%E3%81%99%E3%82%8B.md)　非対象 　継手の独立配布や生成ワーカー・生成モデルの呼出しは行わない。文継は独立した埋込み処理を検査する。
- TS-129 [モデル呼び出しの障害を元の要求に関連付け質問本文は記録しない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/observability/%E3%83%A2%E3%83%87%E3%83%AB%E5%91%BC%E3%81%B3%E5%87%BA%E3%81%97%E3%81%AE%E9%9A%9C%E5%AE%B3%E3%82%92%E5%85%83%E3%81%AE%E8%A6%81%E6%B1%82%E3%81%AB%E9%96%A2%E9%80%A3%E4%BB%98%E3%81%91%E8%B3%AA%E5%95%8F%E6%9C%AC%E6%96%87%E3%81%AF%E8%A8%98%E9%8C%B2%E3%81%97%E3%81%AA%E3%81%84.md)　適用候補 #410　関連する検査はあるが同じ適用範囲と独立した判定条件を確認できていない
- TS-130 [掲載するログ定義書を型の項目と説明と列挙値に一致させる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/observability/%E6%8E%B2%E8%BC%89%E3%81%99%E3%82%8B%E3%83%AD%E3%82%B0%E5%AE%9A%E7%BE%A9%E6%9B%B8%E3%82%92%E5%9E%8B%E3%81%AE%E9%A0%85%E7%9B%AE%E3%81%A8%E8%AA%AC%E6%98%8E%E3%81%A8%E5%88%97%E6%8C%99%E5%80%A4%E3%81%AB%E4%B8%80%E8%87%B4%E3%81%95%E3%81%9B%E3%82%8B.md)　採用済 [DEV-047](development-rules.md#dev-047)　実際の出力項目と合成した関数を引き合わせる
- TS-131 [運用ログ一覧と生成元の変更ではCDK合成から再生成して掲載版と一致させる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/observability/%E9%81%8B%E7%94%A8%E3%83%AD%E3%82%B0%E4%B8%80%E8%A6%A7%E3%81%A8%E7%94%9F%E6%88%90%E5%85%83%E3%81%AE%E5%A4%89%E6%9B%B4%E3%81%A7%E3%81%AFCDK%E5%90%88%E6%88%90%E3%81%8B%E3%82%89%E5%86%8D%E7%94%9F%E6%88%90%E3%81%97%E3%81%A6%E6%8E%B2%E8%BC%89%E7%89%88%E3%81%A8%E4%B8%80%E8%87%B4%E3%81%95%E3%81%9B%E3%82%8B.md)　採用済 [DEV-047](development-rules.md#dev-047)　実際の出力項目と合成した関数を引き合わせる
- TS-132 [配備するアプリケーションLambdaの入口に共通のログコンテキストを設定する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/observability/%E9%85%8D%E5%82%99%E3%81%99%E3%82%8B%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3Lambda%E3%81%AE%E5%85%A5%E5%8F%A3%E3%81%AB%E5%85%B1%E9%80%9A%E3%81%AE%E3%83%AD%E3%82%B0%E3%82%B3%E3%83%B3%E3%83%86%E3%82%AD%E3%82%B9%E3%83%88%E3%82%92%E8%A8%AD%E5%AE%9A%E3%81%99%E3%82%8B.md)　適用候補 #410　関連する検査はあるが同じ適用範囲と独立した判定条件を確認できていない
- TS-133 [配布するPythonのログ出力は共通のログ経路に限る](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/observability/%E9%85%8D%E5%B8%83%E3%81%99%E3%82%8BPython%E3%81%AE%E3%83%AD%E3%82%B0%E5%87%BA%E5%8A%9B%E3%81%AF%E5%85%B1%E9%80%9A%E3%81%AE%E3%83%AD%E3%82%B0%E7%B5%8C%E8%B7%AF%E3%81%AB%E9%99%90%E3%82%8B.md)　適用候補 #410　関連する検査はあるが同じ適用範囲と独立した判定条件を確認できていない
- TS-134 [Git管理ファイルは用途別の許可された配置と形式に置く](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/repository/Git%E7%AE%A1%E7%90%86%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%81%AF%E7%94%A8%E9%80%94%E5%88%A5%E3%81%AE%E8%A8%B1%E5%8F%AF%E3%81%95%E3%82%8C%E3%81%9F%E9%85%8D%E7%BD%AE%E3%81%A8%E5%BD%A2%E5%BC%8F%E3%81%AB%E7%BD%AE%E3%81%8F.md)　採用済 [DEV-016](development-rules.md#dev-016)　追跡ファイルと配布責務・テスト収集を照合する
- TS-135 [PR本文・定期検証・配備で対象コミットの成功証跡を使う](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/repository/PR%E6%9C%AC%E6%96%87%E3%83%BB%E5%AE%9A%E6%9C%9F%E6%A4%9C%E8%A8%BC%E3%83%BB%E9%85%8D%E5%82%99%E3%81%A7%E5%AF%BE%E8%B1%A1%E3%82%B3%E3%83%9F%E3%83%83%E3%83%88%E3%81%AE%E6%88%90%E5%8A%9F%E8%A8%BC%E8%B7%A1%E3%82%92%E4%BD%BF%E3%81%86.md)　採用済 [DEV-003](development-rules.md#dev-003)　対象PR・版・試行・成果物を照合してから切り替える
- TS-136 [ローカル再利用ワークフロー・アクション・サンプルを実際の処理から使う](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/repository/%E3%83%AD%E3%83%BC%E3%82%AB%E3%83%AB%E5%86%8D%E5%88%A9%E7%94%A8%E3%83%AF%E3%83%BC%E3%82%AF%E3%83%95%E3%83%AD%E3%83%BC%E3%83%BB%E3%82%A2%E3%82%AF%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%BB%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%82%92%E5%AE%9F%E9%9A%9B%E3%81%AE%E5%87%A6%E7%90%86%E3%81%8B%E3%82%89%E4%BD%BF%E3%81%86.md)　適用候補 #410　関連する検査はあるが同じ適用範囲と独立した判定条件を確認できていない
- TS-137 [ワークスペースの既定のパッケージ取得先をPyPIに固定する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/repository/%E3%83%AF%E3%83%BC%E3%82%AF%E3%82%B9%E3%83%9A%E3%83%BC%E3%82%B9%E3%81%AE%E6%97%A2%E5%AE%9A%E3%81%AE%E3%83%91%E3%83%83%E3%82%B1%E3%83%BC%E3%82%B8%E5%8F%96%E5%BE%97%E5%85%88%E3%82%92PyPI%E3%81%AB%E5%9B%BA%E5%AE%9A%E3%81%99%E3%82%8B.md)　適用候補 #410　関連する検査はあるが同じ適用範囲と独立した判定条件を確認できていない
- TS-138 [各パッケージをワークスペースに登録し固有のテストを備える](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/repository/%E5%90%84%E3%83%91%E3%83%83%E3%82%B1%E3%83%BC%E3%82%B8%E3%82%92%E3%83%AF%E3%83%BC%E3%82%AF%E3%82%B9%E3%83%9A%E3%83%BC%E3%82%B9%E3%81%AB%E7%99%BB%E9%8C%B2%E3%81%97%E5%9B%BA%E6%9C%89%E3%81%AE%E3%83%86%E3%82%B9%E3%83%88%E3%82%92%E5%82%99%E3%81%88%E3%82%8B.md)　適用候補 #152　文継の配布責務・実行入口と移行前後の読取互換を確認する
- TS-139 [追跡する非Python資材を実入口から参照できる状態にする](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/repository/%E8%BF%BD%E8%B7%A1%E3%81%99%E3%82%8B%E9%9D%9EPython%E8%B3%87%E6%9D%90%E3%82%92%E5%AE%9F%E5%85%A5%E5%8F%A3%E3%81%8B%E3%82%89%E5%8F%82%E7%85%A7%E3%81%A7%E3%81%8D%E3%82%8B%E7%8A%B6%E6%85%8B%E3%81%AB%E3%81%99%E3%82%8B.md)　採用済 [DEV-015](development-rules.md#dev-015)　配布・試験・ワークフローから参照経路を探索する
- TS-140 [開発ルールを欠番なく有効な検査と掲載ページに対応付ける](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/repository/%E9%96%8B%E7%99%BA%E3%83%AB%E3%83%BC%E3%83%AB%E3%82%92%E6%AC%A0%E7%95%AA%E3%81%AA%E3%81%8F%E6%9C%89%E5%8A%B9%E3%81%AA%E6%A4%9C%E6%9F%BB%E3%81%A8%E6%8E%B2%E8%BC%89%E3%83%9A%E3%83%BC%E3%82%B8%E3%81%AB%E5%AF%BE%E5%BF%9C%E4%BB%98%E3%81%91%E3%82%8B.md)　採用済 [DEV-011](development-rules.md#dev-011)　規則IDから実行された受入検査をたどる
- TS-141 [Pythonとブラウザーで文字列のコード実行を禁止する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/security/Python%E3%81%A8%E3%83%96%E3%83%A9%E3%82%A6%E3%82%B6%E3%83%BC%E3%81%A7%E6%96%87%E5%AD%97%E5%88%97%E3%81%AE%E3%82%B3%E3%83%BC%E3%83%89%E5%AE%9F%E8%A1%8C%E3%82%92%E7%A6%81%E6%AD%A2%E3%81%99%E3%82%8B.md)　採用済 [DEV-002](development-rules.md#dev-002)　構文と呼出先を検査して本番との経路差を捕捉する
- TS-142 [SQLの文は固定し入力値はバインドする](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/security/SQL%E3%81%AE%E6%96%87%E3%81%AF%E5%9B%BA%E5%AE%9A%E3%81%97%E5%85%A5%E5%8A%9B%E5%80%A4%E3%81%AF%E3%83%90%E3%82%A4%E3%83%B3%E3%83%89%E3%81%99%E3%82%8B.md)　採用済 [DEV-020](development-rules.md#dev-020)　実際に発行する文、引数、列と種別を構文と実行結果から照合する
- TS-143 [アプリケーションログに認証情報と機微なパラメーターを出さない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/security/%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AD%E3%82%B0%E3%81%AB%E8%AA%8D%E8%A8%BC%E6%83%85%E5%A0%B1%E3%81%A8%E6%A9%9F%E5%BE%AE%E3%81%AA%E3%83%91%E3%83%A9%E3%83%A1%E3%83%BC%E3%82%BF%E3%83%BC%E3%82%92%E5%87%BA%E3%81%95%E3%81%AA%E3%81%84.md)　採用済 [DEV-010](development-rules.md#dev-010)　許可する表示を限定して掲載前に画像も文字認識する
- TS-144 [保護対象の操作に認可方針を割り当て専用経路でも権限検査を必須にする](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/security/%E4%BF%9D%E8%AD%B7%E5%AF%BE%E8%B1%A1%E3%81%AE%E6%93%8D%E4%BD%9C%E3%81%AB%E8%AA%8D%E5%8F%AF%E6%96%B9%E9%87%9D%E3%82%92%E5%89%B2%E3%82%8A%E5%BD%93%E3%81%A6%E5%B0%82%E7%94%A8%E7%B5%8C%E8%B7%AF%E3%81%A7%E3%82%82%E6%A8%A9%E9%99%90%E6%A4%9C%E6%9F%BB%E3%82%92%E5%BF%85%E9%A0%88%E3%81%AB%E3%81%99%E3%82%8B.md)　採用済 [DEV-026](development-rules.md#dev-026)　権限方針と実HTTP経路、保存結果を比較する
- TS-145 [画面にHTML文字列を直接挿入せず安全なDOM操作を使う](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/security/%E7%94%BB%E9%9D%A2%E3%81%ABHTML%E6%96%87%E5%AD%97%E5%88%97%E3%82%92%E7%9B%B4%E6%8E%A5%E6%8C%BF%E5%85%A5%E3%81%9B%E3%81%9A%E5%AE%89%E5%85%A8%E3%81%AADOM%E6%93%8D%E4%BD%9C%E3%82%92%E4%BD%BF%E3%81%86.md)　採用済 [DEV-002](development-rules.md#dev-002)　構文と呼出先を検査して本番との経路差を捕捉する
- TS-146 [配備用のCedar認可ポリシーを公開OpenAPIから生成する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/security/%E9%85%8D%E5%82%99%E7%94%A8%E3%81%AECedar%E8%AA%8D%E5%8F%AF%E3%83%9D%E3%83%AA%E3%82%B7%E3%83%BC%E3%82%92%E5%85%AC%E9%96%8BOpenAPI%E3%81%8B%E3%82%89%E7%94%9F%E6%88%90%E3%81%99%E3%82%8B.md)　適用候補 #410　関連する検査はあるが同じ適用範囲と独立した判定条件を確認できていない
- TS-147 [配布ソースにGitの秘密検査が禁止する認証情報を含めない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/security/%E9%85%8D%E5%B8%83%E3%82%BD%E3%83%BC%E3%82%B9%E3%81%ABGit%E3%81%AE%E7%A7%98%E5%AF%86%E6%A4%9C%E6%9F%BB%E3%81%8C%E7%A6%81%E6%AD%A2%E3%81%99%E3%82%8B%E8%AA%8D%E8%A8%BC%E6%83%85%E5%A0%B1%E3%82%92%E5%90%AB%E3%82%81%E3%81%AA%E3%81%84.md)　採用済 [DEV-005](development-rules.md#dev-005)　ローカルのフックとCIの再検査を併用する
- TS-148 [DB定義・履歴検索・測定コードの変更時に大量データ試験を必須実行して結果を保存する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/DB%E5%AE%9A%E7%BE%A9%E3%83%BB%E5%B1%A5%E6%AD%B4%E6%A4%9C%E7%B4%A2%E3%83%BB%E6%B8%AC%E5%AE%9A%E3%82%B3%E3%83%BC%E3%83%89%E3%81%AE%E5%A4%89%E6%9B%B4%E6%99%82%E3%81%AB%E5%A4%A7%E9%87%8F%E3%83%87%E3%83%BC%E3%82%BF%E8%A9%A6%E9%A8%93%E3%82%92%E5%BF%85%E9%A0%88%E5%AE%9F%E8%A1%8C%E3%81%97%E3%81%A6%E7%B5%90%E6%9E%9C%E3%82%92%E4%BF%9D%E5%AD%98%E3%81%99%E3%82%8B.md)　採用済 [DEV-022](development-rules.md#dev-022)　実測の行と実行計画を同じ版で検査する
- TS-149 [HTTP契約検査がすべて合格したときだけVerifyを合格にする](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/HTTP%E5%A5%91%E7%B4%84%E6%A4%9C%E6%9F%BB%E3%81%8C%E3%81%99%E3%81%B9%E3%81%A6%E5%90%88%E6%A0%BC%E3%81%97%E3%81%9F%E3%81%A8%E3%81%8D%E3%81%A0%E3%81%91Verify%E3%82%92%E5%90%88%E6%A0%BC%E3%81%AB%E3%81%99%E3%82%8B.md)　採用済 [DEV-052](development-rules.md#dev-052)　登録したHTTP操作を実際の要求と判定箇所に対応させる
- TS-150 [PR本文の変更も要件差分を検査し同じ先端の受入証跡を作る](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/PR%E6%9C%AC%E6%96%87%E3%81%AE%E5%A4%89%E6%9B%B4%E3%82%82%E8%A6%81%E4%BB%B6%E5%B7%AE%E5%88%86%E3%82%92%E6%A4%9C%E6%9F%BB%E3%81%97%E5%90%8C%E3%81%98%E5%85%88%E7%AB%AF%E3%81%AE%E5%8F%97%E5%85%A5%E8%A8%BC%E8%B7%A1%E3%82%92%E4%BD%9C%E3%82%8B.md)　採用済 [DEV-028](development-rules.md#dev-028)　比較元と本文、実装、受入変更を対応させる
- TS-151 [Verifyは差分計画で選んだ検査だけを起動する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/Verify%E3%81%AF%E5%B7%AE%E5%88%86%E8%A8%88%E7%94%BB%E3%81%A7%E9%81%B8%E3%82%93%E3%81%A0%E6%A4%9C%E6%9F%BB%E3%81%A0%E3%81%91%E3%82%92%E8%B5%B7%E5%8B%95%E3%81%99%E3%82%8B.md)　非対象 　異なる版の検査を省かずに全件を測定する。差分は検証の分担にのみ使う。
- TS-152 [pytestのスキップ理由には追跡Issue番号を記載する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/pytest%E3%81%AE%E3%82%B9%E3%82%AD%E3%83%83%E3%83%97%E7%90%86%E7%94%B1%E3%81%AB%E3%81%AF%E8%BF%BD%E8%B7%A1Issue%E7%95%AA%E5%8F%B7%E3%82%92%E8%A8%98%E8%BC%89%E3%81%99%E3%82%8B.md)　採用済 [DEV-057](development-rules.md#dev-057)　実装の関数は小文字と下線、クラスは大文字始まりとし、受入試験は冒頭で目的を宣言する
- TS-153 [キャッシュにかかわらず合成とAWS検証を実行しバックエンドの単体試験を別ジョブで一度だけ実行する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E3%82%AD%E3%83%A3%E3%83%83%E3%82%B7%E3%83%A5%E3%81%AB%E3%81%8B%E3%81%8B%E3%82%8F%E3%82%89%E3%81%9A%E5%90%88%E6%88%90%E3%81%A8AWS%E6%A4%9C%E8%A8%BC%E3%82%92%E5%AE%9F%E8%A1%8C%E3%81%97%E3%83%90%E3%83%83%E3%82%AF%E3%82%A8%E3%83%B3%E3%83%89%E3%81%AE%E5%8D%98%E4%BD%93%E8%A9%A6%E9%A8%93%E3%82%92%E5%88%A5%E3%82%B8%E3%83%A7%E3%83%96%E3%81%A7%E4%B8%80%E5%BA%A6%E3%81%A0%E3%81%91%E5%AE%9F%E8%A1%8C%E3%81%99%E3%82%8B.md)　非対象 　受入と独立単体検査の両方で実行し、バックエンドの試験を一つのジョブだけに制限しない。
- TS-154 [テストケースの先頭に簡潔な日本語の一文を書く](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E3%83%86%E3%82%B9%E3%83%88%E3%82%B1%E3%83%BC%E3%82%B9%E3%81%AE%E5%85%88%E9%A0%AD%E3%81%AB%E7%B0%A1%E6%BD%94%E3%81%AA%E6%97%A5%E6%9C%AC%E8%AA%9E%E3%81%AE%E4%B8%80%E6%96%87%E3%82%92%E6%9B%B8%E3%81%8F.md)　採用済 [DEV-057](development-rules.md#dev-057)　実装の関数は小文字と下線、クラスは大文字始まりとし、受入試験は冒頭で目的を宣言する
- TS-155 [モデルの各配布モジュールに同じパッケージで実行する単体テストを置く](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E3%83%A2%E3%83%87%E3%83%AB%E3%81%AE%E5%90%84%E9%85%8D%E5%B8%83%E3%83%A2%E3%82%B8%E3%83%A5%E3%83%BC%E3%83%AB%E3%81%AB%E5%90%8C%E3%81%98%E3%83%91%E3%83%83%E3%82%B1%E3%83%BC%E3%82%B8%E3%81%A7%E5%AE%9F%E8%A1%8C%E3%81%99%E3%82%8B%E5%8D%98%E4%BD%93%E3%83%86%E3%82%B9%E3%83%88%E3%82%92%E7%BD%AE%E3%81%8F.md)　適用候補 #152　文継の配布責務・実行入口と移行前後の読取互換を確認する
- TS-156 [依存宣言を変更したパッケージと利用側の単体テストを実行する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E4%BE%9D%E5%AD%98%E5%AE%A3%E8%A8%80%E3%82%92%E5%A4%89%E6%9B%B4%E3%81%97%E3%81%9F%E3%83%91%E3%83%83%E3%82%B1%E3%83%BC%E3%82%B8%E3%81%A8%E5%88%A9%E7%94%A8%E5%81%B4%E3%81%AE%E5%8D%98%E4%BD%93%E3%83%86%E3%82%B9%E3%83%88%E3%82%92%E5%AE%9F%E8%A1%8C%E3%81%99%E3%82%8B.md)　採用済 [DEV-051](development-rules.md#dev-051)　同一先端で必須の集約と配備前判定を通す
- TS-157 [全パッケージで分岐を計測しカバレッジの下限を85％以上に保つ](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E5%85%A8%E3%83%91%E3%83%83%E3%82%B1%E3%83%BC%E3%82%B8%E3%81%A7%E5%88%86%E5%B2%90%E3%82%92%E8%A8%88%E6%B8%AC%E3%81%97%E3%82%AB%E3%83%90%E3%83%AC%E3%83%83%E3%82%B8%E3%81%AE%E4%B8%8B%E9%99%90%E3%82%9285%EF%BC%85%E4%BB%A5%E4%B8%8A%E3%81%AB%E4%BF%9D%E3%81%A4.md)　採用済 [DEV-007](development-rules.md#dev-007)　単体と全体で7領域の下限を独立に判定し、ブラウザー実測とCPythonを混ぜない
- TS-158 [全パッケージの単体テストの行網羅率下限を90%以上にする](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E5%85%A8%E3%83%91%E3%83%83%E3%82%B1%E3%83%BC%E3%82%B8%E3%81%AE%E5%8D%98%E4%BD%93%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E8%A1%8C%E7%B6%B2%E7%BE%85%E7%8E%87%E4%B8%8B%E9%99%90%E3%82%9290%25%E4%BB%A5%E4%B8%8A%E3%81%AB%E3%81%99%E3%82%8B.md)　採用済 [DEV-007](development-rules.md#dev-007)　単体と全体で7領域の下限を独立に判定し、ブラウザー実測とCPythonを混ぜない
- TS-159 [全画面の巡回で折りたたみの展開前後に操作と表の余白を実測する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E5%85%A8%E7%94%BB%E9%9D%A2%E3%81%AE%E5%B7%A1%E5%9B%9E%E3%81%A7%E6%8A%98%E3%82%8A%E3%81%9F%E3%81%9F%E3%81%BF%E3%81%AE%E5%B1%95%E9%96%8B%E5%89%8D%E5%BE%8C%E3%81%AB%E6%93%8D%E4%BD%9C%E3%81%A8%E8%A1%A8%E3%81%AE%E4%BD%99%E7%99%BD%E3%82%92%E5%AE%9F%E6%B8%AC%E3%81%99%E3%82%8B.md)　採用済 [DEV-062](development-rules.md#dev-062)　表示名と目的を検査し実効権限、Escapeでの復帰、一覧と明暗の強調表示を実画面で照合する
- TS-160 [単体テストのassertは観測結果を比較する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E5%8D%98%E4%BD%93%E3%83%86%E3%82%B9%E3%83%88%E3%81%AEassert%E3%81%AF%E8%A6%B3%E6%B8%AC%E7%B5%90%E6%9E%9C%E3%82%92%E6%AF%94%E8%BC%83%E3%81%99%E3%82%8B.md)　採用済 [DEV-049](development-rules.md#dev-049)　収集した項目、意味のある検査、例外の観測結果を突き合わせる
- TS-161 [単体テストの計測後に行と分岐のカバレッジをパッケージごとに必須判定する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E5%8D%98%E4%BD%93%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E8%A8%88%E6%B8%AC%E5%BE%8C%E3%81%AB%E8%A1%8C%E3%81%A8%E5%88%86%E5%B2%90%E3%81%AE%E3%82%AB%E3%83%90%E3%83%AC%E3%83%83%E3%82%B8%E3%82%92%E3%83%91%E3%83%83%E3%82%B1%E3%83%BC%E3%82%B8%E3%81%94%E3%81%A8%E3%81%AB%E5%BF%85%E9%A0%88%E5%88%A4%E5%AE%9A%E3%81%99%E3%82%8B.md)　採用済 [DEV-007](development-rules.md#dev-007)　単体と全体で7領域の下限を独立に判定し、ブラウザー実測とCPythonを混ぜない
- TS-162 [同じPR先端のブラウザー試験を全分割集約してから受入を判定する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E5%90%8C%E3%81%98PR%E5%85%88%E7%AB%AF%E3%81%AE%E3%83%96%E3%83%A9%E3%82%A6%E3%82%B6%E3%83%BC%E8%A9%A6%E9%A8%93%E3%82%92%E5%85%A8%E5%88%86%E5%89%B2%E9%9B%86%E7%B4%84%E3%81%97%E3%81%A6%E3%81%8B%E3%82%89%E5%8F%97%E5%85%A5%E3%82%92%E5%88%A4%E5%AE%9A%E3%81%99%E3%82%8B.md)　採用済 [DEV-050](development-rules.md#dev-050)　独立した分母、役割、実行元と画像・通信を照合する
- TS-163 [実行したアサーションのないケースは未完了とし要件別証跡には実行した検査式だけを載せる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E5%AE%9F%E8%A1%8C%E3%81%97%E3%81%9F%E3%82%A2%E3%82%B5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E3%81%AA%E3%81%84%E3%82%B1%E3%83%BC%E3%82%B9%E3%81%AF%E6%9C%AA%E5%AE%8C%E4%BA%86%E3%81%A8%E3%81%97%E8%A6%81%E4%BB%B6%E5%88%A5%E8%A8%BC%E8%B7%A1%E3%81%AB%E3%81%AF%E5%AE%9F%E8%A1%8C%E3%81%97%E3%81%9F%E6%A4%9C%E6%9F%BB%E5%BC%8F%E3%81%A0%E3%81%91%E3%82%92%E8%BC%89%E3%81%9B%E3%82%8B.md)　採用済 [DEV-049](development-rules.md#dev-049)　収集した項目、意味のある検査、例外の観測結果を突き合わせる
- TS-164 [文書・CSS・単体テストの変更で無関係な検査を起動しない](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E6%96%87%E6%9B%B8%E3%83%BBCSS%E3%83%BB%E5%8D%98%E4%BD%93%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E5%A4%89%E6%9B%B4%E3%81%A7%E7%84%A1%E9%96%A2%E4%BF%82%E3%81%AA%E6%A4%9C%E6%9F%BB%E3%82%92%E8%B5%B7%E5%8B%95%E3%81%97%E3%81%AA%E3%81%84.md)　非対象 　異なる版の検査を省かずに全件を測定する。差分は検証の分担にのみ使う。
- TS-165 [登録・編集・所属・プロフィールの画面と包括ルートに実画面の照合ケースを置く](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E7%99%BB%E9%8C%B2%E3%83%BB%E7%B7%A8%E9%9B%86%E3%83%BB%E6%89%80%E5%B1%9E%E3%83%BB%E3%83%97%E3%83%AD%E3%83%95%E3%82%A3%E3%83%BC%E3%83%AB%E3%81%AE%E7%94%BB%E9%9D%A2%E3%81%A8%E5%8C%85%E6%8B%AC%E3%83%AB%E3%83%BC%E3%83%88%E3%81%AB%E5%AE%9F%E7%94%BB%E9%9D%A2%E3%81%AE%E7%85%A7%E5%90%88%E3%82%B1%E3%83%BC%E3%82%B9%E3%82%92%E7%BD%AE%E3%81%8F.md)　適用候補 #99　文継の画面一覧に対する実測到達と新旧差分を確認する
- TS-166 [登録済みの開発検査を成功させ未実行と失敗を証跡で区別する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E7%99%BB%E9%8C%B2%E6%B8%88%E3%81%BF%E3%81%AE%E9%96%8B%E7%99%BA%E6%A4%9C%E6%9F%BB%E3%82%92%E6%88%90%E5%8A%9F%E3%81%95%E3%81%9B%E6%9C%AA%E5%AE%9F%E8%A1%8C%E3%81%A8%E5%A4%B1%E6%95%97%E3%82%92%E8%A8%BC%E8%B7%A1%E3%81%A7%E5%8C%BA%E5%88%A5%E3%81%99%E3%82%8B.md)　採用済 [DEV-011](development-rules.md#dev-011)　規則IDから実行された受入検査をたどる
- TS-167 [登録画面と変更前後を比較する試験の対象を一致させる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E7%99%BB%E9%8C%B2%E7%94%BB%E9%9D%A2%E3%81%A8%E5%A4%89%E6%9B%B4%E5%89%8D%E5%BE%8C%E3%82%92%E6%AF%94%E8%BC%83%E3%81%99%E3%82%8B%E8%A9%A6%E9%A8%93%E3%81%AE%E5%AF%BE%E8%B1%A1%E3%82%92%E4%B8%80%E8%87%B4%E3%81%95%E3%81%9B%E3%82%8B.md)　適用候補 #99　文継の画面一覧に対する実測到達と新旧差分を確認する
- TS-168 [追加するアーキテクチャテストを開発ルールの完了条件に登録する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E8%BF%BD%E5%8A%A0%E3%81%99%E3%82%8B%E3%82%A2%E3%83%BC%E3%82%AD%E3%83%86%E3%82%AF%E3%83%81%E3%83%A3%E3%83%86%E3%82%B9%E3%83%88%E3%82%92%E9%96%8B%E7%99%BA%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AE%E5%AE%8C%E4%BA%86%E6%9D%A1%E4%BB%B6%E3%81%AB%E7%99%BB%E9%8C%B2%E3%81%99%E3%82%8B.md)　採用済 [DEV-011](development-rules.md#dev-011)　規則IDから実行された受入検査をたどる
- TS-169 [配布単位をまたぐ依存先を変更したときは利用側の単体テストも実行する](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E9%85%8D%E5%B8%83%E5%8D%98%E4%BD%8D%E3%82%92%E3%81%BE%E3%81%9F%E3%81%90%E4%BE%9D%E5%AD%98%E5%85%88%E3%82%92%E5%A4%89%E6%9B%B4%E3%81%97%E3%81%9F%E3%81%A8%E3%81%8D%E3%81%AF%E5%88%A9%E7%94%A8%E5%81%B4%E3%81%AE%E5%8D%98%E4%BD%93%E3%83%86%E3%82%B9%E3%83%88%E3%82%82%E5%AE%9F%E8%A1%8C%E3%81%99%E3%82%8B.md)　採用済 [DEV-051](development-rules.md#dev-051)　同一先端で必須の集約と配備前判定を通す
- TS-170 [障害操作列の証跡では成功したケースを重複なくそろえる](https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/docs/dev-rules/testing/%E9%9A%9C%E5%AE%B3%E6%93%8D%E4%BD%9C%E5%88%97%E3%81%AE%E8%A8%BC%E8%B7%A1%E3%81%A7%E3%81%AF%E6%88%90%E5%8A%9F%E3%81%97%E3%81%9F%E3%82%B1%E3%83%BC%E3%82%B9%E3%82%92%E9%87%8D%E8%A4%87%E3%81%AA%E3%81%8F%E3%81%9D%E3%82%8D%E3%81%88%E3%82%8B.md)　採用済 [DEV-037](development-rules.md#dev-037)　読取、書込、確定、応答を別の同期点で観測する
