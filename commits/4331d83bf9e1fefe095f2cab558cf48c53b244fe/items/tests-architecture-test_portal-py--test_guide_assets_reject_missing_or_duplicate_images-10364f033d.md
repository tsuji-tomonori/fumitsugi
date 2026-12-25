# 手順ごとのテーマ・操作例の欠落、異種画像の重複、不正な形式を配布前に拒否する。

検査項目 `tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L804 set(manifest(directory)) == FILES → {'100-access-...nal.png', ...} == {'100-access-...nal.png', ...}
L1019 actual.returncode == 1 and "guide CLI synthetic stop" in actual.stderr → (1 == 1 and 'guide CLI synthetic stop' in 'Error: guide CLI synthetic stop\n    at Object.newPage (/tmp/pytest-of-runner/pytest-0/test_guide_assets_reject_missi...tests/e2e/guide_check.cjs:181:33\n    at process.processTicksAndRejections (node:internal/process/task_queues:104:5)\n')
L1020 actual.stdout.splitlines() == ["guide CLI launched", "guide CLI context", "guide CLI closed"] → ['guide CLI l...e CLI closed'] == ['guide CLI l...e CLI closed']
L1021 (smoke / "packages/frontend/dist/guide-images/fixture.png").read_bytes() == valid_png.read_bytes() → b'\x89PNG\r\n...END\xaeB`\x82' == b'\x89PNG\r\n...END\xaeB`\x82'
L1025 original.count(statement) == 1 → 1 == 1
L1028 denied.returncode == 1 and "ReferenceError: chromium is not defined" in denied.stderr → (1 == 1 and 'ReferenceError: chromium is not defined' in 'ReferenceError: chromium is not defined\n    at /tmp/pytest-of-runner/pytest-0/test_guide_assets_reject_missi0/guide-...eUserEntryPoint [as runMain] (node:internal/modules/run_main:154:5)\n    at node:internal/main/run_main_module:33:47\n')
L1029 "guide CLI launched" not in denied.stdout → 'guide CLI launched' not in ''
L1041 len(TABLET_JOURNEY_IMAGES) == 10 → 10 == 10
L1067 tablet_journey_images(tablet) == TABLET_JOURNEY_IMAGES → {'same-docume...aft.png', ...} == {'same-docume...aft.png', ...}
L1082 {str(path.relative_to(tmp_path)) for path in (tmp_path / NATIVE_GUIDES).iterdir()} <= set(listed) → {'build/evidence/native-guides/native-convert-preview-dark-marked.png', 'build/evidence/native-guides/native-convert-p...es/native-draft-conflict-dark-marked.png', 'build/evidence/native-guides/native-draft-conflict-dark-original.png', ...} <= {'build/evidence/browser-coverage.json', 'build/evidence/browser-python-trace.json', 'build/evidence/browser-run.json'...e/browser.jsonl', 'build/evidence/c
L1084 {str(path.relative_to(tmp_path)) for path in captures} <= set(listed) → {'build/evidence/demo-intake/tablet-journey/same-document-tablet-citation-reload.png', 'build/evidence/demo-intake/tab...ent-tablet-owner-writer.png', 'build/evidence/demo-intake/tablet-journey/same-document-tablet-personal-draft.png', ...} <= {'build/evidence/browser-coverage.json', 'build/evidence/browser-python-trace.json', 'build/evidence/browser-run.json'...e/browser.jsonl', 'build/evidence/c
L1098 {str((directory / name).relative_to(tmp_path)) for name in FILES} <= set(listed) → {'build/evidence/screenshots/guide-images/100-access-return-limit-dark-marked.png', 'build/evidence/screenshots/guide-...0-access-revoked-dark-marked.png', 'build/evidence/screenshots/guide-images/100-access-revoked-dark-original.png', ...} <= {'build/evidence/browser-coverage.json', 'build/evidence/browser-python-trace.json', 'build/evidence/browser-run.json'...e/browser.jsonl', 'build/evidence/c
L1099 {str(path.relative_to(tmp_path)) for path in reader_panel.iterdir()} <= set(listed) → {'build/evidence/demo-review/reader-panel/deadline-keeps-question.png', 'build/evidence/demo-review/reader-panel/drawe...build/evidence/demo-review/reader-panel/manifest.json', 'build/evidence/demo-review/reader-panel/no-evidence.png', ...} <= {'build/evidence/browser-coverage.json', 'build/evidence/browser-python-trace.json', 'build/evidence/browser-run.json'...e/browser.jsonl', 'build/evidence/c
L1101 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-before-save-preview.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
L1101 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-desktop.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
L1101 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-missing-attachment.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
L1101 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-mobile.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
L1101 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-tablet.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
```
