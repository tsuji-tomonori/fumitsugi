# 手順ごとのテーマ・操作例の欠落、異種画像の重複、不正な形式を配布前に拒否する。

検査項目 `tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L517 set(manifest(directory)) == FILES → {'access-pend...nal.png', ...} == {'access-pend...nal.png', ...}
L535 {str(path.relative_to(tmp_path)) for path in captures} <= set(listed) → {'build/evidence/demo-intake/tablet-journey/same-document-tablet-citation-reload.png', 'build/evidence/demo-intake/tab...nt-tablet-personal-draft.png', 'build/evidence/demo-intake/tablet-journey/same-document-tablet-published-citation.png'} <= {'build/evidence/browser-coverage.json', 'build/evidence/browser-python-trace.json', 'build/evidence/browser-run.json'...ild/evidence/demo-intake/145-import
L549 {str((directory / name).relative_to(tmp_path)) for name in FILES} <= set(listed) → {'build/evidence/screenshots/guide-images/access-pending-dark-marked.png', 'build/evidence/screenshots/guide-images/ac...uide-images/access-vote-dark-marked.png', 'build/evidence/screenshots/guide-images/access-vote-dark-original.png', ...} <= {'build/evidence/browser-coverage.json', 'build/evidence/browser-python-trace.json', 'build/evidence/browser-run.json'...ild/evidence/demo-intake/145-import
L550 {str(path.relative_to(tmp_path)) for path in reader_panel.iterdir()} <= set(listed) → {'build/evidence/demo-review/reader-panel/deadline-keeps-question.png', 'build/evidence/demo-review/reader-panel/drawe...build/evidence/demo-review/reader-panel/manifest.json', 'build/evidence/demo-review/reader-panel/no-evidence.png', ...} <= {'build/evidence/browser-coverage.json', 'build/evidence/browser-python-trace.json', 'build/evidence/browser-run.json'...ild/evidence/demo-intake/145-import
L552 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-before-save-preview.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
L552 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-desktop.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
L552 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-missing-attachment.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
L552 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-mobile.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
L552 str(capture.relative_to(tmp_path)) in listed → 'build/evidence/demo-intake/145-import-tablet.png' in ['build/frontend.json', 'build/verified-site/release.json', 'build/evidence/recovery.json', 'build/evidence/browser.jsonl', 'build/evidence/browser-run.json', 'build/evidence/browser-python-trace.json', ...]
```
