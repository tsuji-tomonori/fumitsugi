# 手順ごとのテーマ・操作例の欠落、異種画像の重複、不正な形式を配布前に拒否する。

検査項目 `tests/architecture/test_portal.py::test_guide_assets_reject_missing_or_duplicate_images`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L70 set(manifest(directory)) == FILES → {'access-pend...nal.png', ...} == {'access-pend...nal.png', ...}
L72 {str((directory / name).relative_to(tmp_path)) for name in FILES} <= set(listed) → {'build/evidence/screenshots/guide-images/access-pending-dark-marked.png', 'build/evidence/screenshots/guide-images/ac...uide-images/access-vote-dark-marked.png', 'build/evidence/screenshots/guide-images/access-vote-dark-original.png', ...} <= {'build/evidence/recovery.json', 'build/evidence/screenshots/access-approved.png', 'build/evidence/screenshots/access-...nshots/access-pending.png', 'build/
```
