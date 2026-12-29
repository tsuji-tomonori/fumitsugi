# 手順ごとのテーマ・操作例の欠落、異種画像の重複、不正な形式を配布前に拒否する。

検査項目 `tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1377 set(manifest(directory)) == FILES → {'100-access-...nal.png', ...} == {'100-access-...nal.png', ...}
L1616 actual.returncode == 1 and "guide CLI synthetic stop" in actual.stderr → (1 == 1 and 'guide CLI synthetic stop' in 'Error: guide CLI synthetic stop\n    at Object.newPage (/tmp/pytest-of-runner/pytest-0/test_guide_assets_reject_missi...tests/e2e/guide_check.cjs:181:33\n    at process.processTicksAndRejections (node:internal/process/task_queues:104:5)\n')
L1617 actual.stdout.splitlines() == ["guide CLI launched", "guide CLI context", "guide CLI closed"] → ['guide CLI l...e CLI closed'] == ['guide CLI l...e CLI closed']
L1618 (smoke / "packages/frontend/dist/guide-images/fixture.png").read_bytes() == valid_png.read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L1622 original.count(statement) == 1 → 1 == 1
L1625 denied.returncode == 1 and "ReferenceError: chromium is not defined" in denied.stderr → (1 == 1 and 'ReferenceError: chromium is not defined' in 'ReferenceError: chromium is not defined\n    at /tmp/pytest-of-runner/pytest-0/test_guide_assets_reject_missi0/guide-...eUserEntryPoint [as runMain] (node:internal/modules/run_main:154:5)\n    at node:internal/main/run_main_module:33:47\n')
L1626 "guide CLI launched" not in denied.stdout → 'guide CLI launched' not in ''
L1638 len(TABLET_JOURNEY_IMAGES) == 10 → 10 == 10
L1664 tablet_journey_images(tablet) == TABLET_JOURNEY_IMAGES → {'same-docume...aft.png', ...} == {'same-docume...aft.png', ...}
期待した例外 ValueError → タブレット通し検証の証跡に欠落・余剰があります。
L1679 print_hashes(print_dir) == accepted_prints → {'emphasis-pr...e56c360', ...} == {'emphasis-pr...e56c360', ...}
期待した例外 ValueError → 隔離印刷のPDFまたは抽出内容が不足・余剰です。
期待した例外 ValueError → 隔離印刷の証跡が通常ファイルではありません。
期待した例外 ValueError → 隔離印刷のPDF形式が不正です。
期待した例外 ValueError → 隔離印刷のPDF形式が不正です。
期待した例外 ValueError → 隔離印刷の非表示範囲が抽出証跡に混入しました。
期待した例外 ValueError → 隔離印刷の複数ページ・見出し・範囲の抽出証跡が不正です。
期待した例外 ValueError → 隔離印刷の複数ページ・見出し・範囲の抽出証跡が不正です。
期待した例外 ValueError → 隔離印刷の複数ページ・見出し・範囲の抽出証跡が不正です。
期待した例外 ValueError → 隔離印刷の非表示範囲が抽出証跡に混入しました。
期待した例外 ValueError → 隔離印刷の非表示範囲が抽出証跡に混入しました。
期待した例外 ValueError → 隔離印刷の部分強調・文字列・数式の抽出証跡が不正です。
期待した例外 ValueError → 隔離印刷の部分強調・文字列・数式の抽出証跡が不正です。
期待した例外 ValueError → 隔離印刷の非表示範囲が抽出証跡に混入しました。
期待した例外 ValueError → 隔離印刷のグラフと集計の抽出証跡が不正です。
期待した例外 ValueError → 隔離印刷のグラフと集計の抽出証跡が不正です。
期待した例外 ValueError → 隔離印刷のグラフと集計の抽出証跡が不正です。
L1726 print_hashes(print_dir) == accepted_prints → {'emphasis-pr...e56c360', ...} == {'emphasis-pr...e56c360', ...}
期待した例外 ValueError → 隔離印刷のPDFまたは抽出内容が不足・余剰です。
期待した例外 ValueError → 隔離印刷のPDFまたは抽出内容が不足・余剰です。
L1742 {str(path.relative_to(tmp_path)) for path in (tmp_path / NATIVE_GUIDES).iterdir()} <= set(listed) → {'build/evidence/native-guides/emphasis-convert-1280-dark-marked.png', 'build/evidence/native-guides/emphasis-convert-...ides/emphasis-convert-320-dark-marked.png', 'build/evidence/native-guides/emphasis-convert-320-dark-original.png', ...} <= {'build/evidence/browser-coverage.json', 'build/evidence/browser-python-trace.json', 'build/evidence/browser-run.json'...e/browser.jsonl', 'build/evidence/c
L1744 {str(path.relative_to(tmp_path)) for path in captures} <= set(listed) → {'build/evidence/demo-intake/tablet-journey/same-document-tablet-citation-reload.png', 'build/evidence/demo-intake/tab...ent-tablet-owner-writer.png', 'build/evidence/demo-intake/tablet-journey/same-document-tablet-personal-draft.png', ...} <= {'build/evidence/browser-coverage.json', 'build/evidence/browser-python-trace.json', 'build/evidence/browser-run.json'...e/browser.jsonl', 'build/evidence/c
期待した例外 ValueError → タブレット通し検証の証跡に欠落・余剰があります。
期待した例外 ValueError → タブレット通し検証の証跡に欠落・余剰があります。
期待した例外 ValueError → タブレット通し検証の証跡に欠落・余剰があります。
期待した例外 ValueError → タブレット通し検証の証跡に欠落・余剰があります。
期待した例外 ValueError → タブレット通し検証の証跡に欠落・余剰があります。
期待した例外 ValueError → タブレット通し検証の証跡に欠落・余剰があります。
期待した例外 ValueError → タブレット通し検証の証跡に欠落・余剰があります。
期待した例外 ValueError → タブレット通し検証の証跡に欠落・余剰があります。
期待した例外 ValueError → タブレット通し検証の証跡に欠落・余剰があります。
期待した例外 ValueError → タブレット通し検証の証跡に欠落・余剰があります。
期待した例外 ValueError → タブレット通し検証の画像が不正または重複です: same-document-tablet-citation-reload.png
期待した例外 ValueError → タブレット通し検証の画像が不正または重複です: same-document-tablet-citation-reload.png
期待した例外 ValueError → タブレット通し検証の画像が不正または重複です: same-document-tablet-final-review.png
L1758 {str((directory / name).relative_to(tmp_path)) for name in FILES} <= set(listed) → {'build/evidence/screenshots/guide-images/100-access-return-limit-dark-marked.png', 'build/evidence/screenshots/guide-...0-access-revoked-dark-marked.png', 'build/evidence/screenshots/guide-images/100-access-revoked-dark-original.png', ...} <= {'build/evidence/browser-coverage.json', 'build/evidence/browser-python-trace.json', 'build/evidence/browser-run.json'...e/browser.jsonl', 'build/evidence/c
L1759 {str(path.relative_to(tmp_path)) for path in reader_panel.iterdir()} <= set(listed) → {'build/evidence/demo-review/reader-panel/deadline-keeps-question.png', 'build/evidence/demo-review/reader-panel/drawe...build/evidence/demo-review/reader-panel/manifest.json', 'build/evidence/demo-review/reader-panel/no-evidence.png', ...} <= {'build/evidence/browser-coverage.json', 'build/evidence/browser-python-trace.json', 'build/evidence/browser-run.json'...e/browser.jsonl', 'build/evidence/c
L1761 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-before-save-preview.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
期待した例外 ValueError → 取り込み画面の証跡が不足しているか、未登録の画像があります。
L1761 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-desktop.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
期待した例外 ValueError → 取り込み画面の証跡が不足しているか、未登録の画像があります。
L1761 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-missing-attachment.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
期待した例外 ValueError → 取り込み画面の証跡が不足しているか、未登録の画像があります。
L1761 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-mobile.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
期待した例外 ValueError → 取り込み画面の証跡が不足しているか、未登録の画像があります。
L1761 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-tablet.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
期待した例外 ValueError → 取り込み画面の証跡が不足しているか、未登録の画像があります。
期待した例外 ValueError → 取り込み画面の証跡が不足しているか、未登録の画像があります。
期待した例外 ValueError → 手順・テーマ・枠の異なる画像が重複しています。
期待した例外 ValueError → PNG形式ではありません: 100-access-return-limit-dark-marked.png
期待した例外 ValueError → 手順の画像が不足しているか、余分な画像があります。
期待した例外 ValueError → 画像の欠落・余剰があります。
```
