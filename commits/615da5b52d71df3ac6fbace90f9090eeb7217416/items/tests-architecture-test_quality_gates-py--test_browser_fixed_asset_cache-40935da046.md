# キャッシュは固定資材の取得だけを省き、再取得・改変拒否・同じ配布・全検査を保つ。

検査項目 `tests/architecture/test_quality_gates.py::test_browser_fixed_asset_cache`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2493 before == {name + ".tgz": value for name, value in data.items()} → {'pyscript.tg...dide fixture'} == {'pyscript.tg...dide fixture'}
L2494 calls == list(urls) → ['https://exa...alid/pyodide'] == ['https://exa...alid/pyodide']
L2496 warm == cache and {p.name: p.read_bytes() for p in warm.iterdir()} == before → (PosixPath('build/vendor') == PosixPath('build/vendor') and {'pyscript.tg...dide fixture'} == {'pyscript.tg...dide fixture'}
L2497 calls == list(urls) → ['https://exa...alid/pyodide'] == ['https://exa...alid/pyodide']
期待した例外 ValueError → 配布物のハッシュが一致しません。pyscript
L2501 calls == list(urls) → ['https://exa...alid/pyodide'] == ['https://exa...alid/pyodide']
L2528 settings["path"] == cache_path → 'build/vendor' == 'build/vendor'
L2529 "restore-keys" not in settings and "hashFiles" in settings["key"] → ('restore-keys' not in {'path': 'build/vendor', 'key': "browser-capture-assets-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('packages/tools/build_frontend.py', 'packages/tools/ci/browser_coverage.py') }}"} and 'hashFiles' in "browser-capture-assets-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('packages/tools/build_frontend.py', 'packages/tools/ci/browser_coverage.py') }}")
L2531 filename in settings["key"] → 'packages/tools/build_frontend.py' in "browser-capture-assets-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('packages/tools/build_frontend.py', 'packages/tools/ci/browser_coverage.py') }}"
L2531 filename in settings["key"] → 'packages/tools/ci/browser_coverage.py' in "browser-capture-assets-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('packages/tools/build_frontend.py', 'packages/tools/ci/browser_coverage.py') }}"
L2535 "if" not in step → 'if' not in {'name': '画面を固定資材からビルド', 'run': 'uv run --locked --all-groups python -m packages.tools.testing.frontend_build_coverage...UNNER_TEMP/frontend-build-coverage"\nnode packages/tools/testing/frontend_browser_coverage.cjs --check-flow-anchors\n'}
L2535 "if" not in step → 'if' not in {'name': 'ブラウザーで公開・引用・閲覧集計を確認', 'env': {'BROWSER_DOWNLOAD_REPORT': 'build/browser-download.json'}, 'run': 'mkdir -p bu...ges.tools.testing.frontend_build_coverage finalize "$RUNNER_TEMP/frontend-build-coverage" >> "$GITHUB_STEP_SUMMARY"\n'}
L2535 "if" not in step → 'if' not in {'name': '画面操作の中間原本を同じ版で封印', 'run': '.venv/bin/python -m packages.tools.ci.core_capture seal .'}
L2528 settings["path"] == cache_path → '${{ runner.t...verage-wheels' == '${{ runner.t...verage-wheels'
L2529 "restore-keys" not in settings and "hashFiles" in settings["key"] → ('restore-keys' not in {'path': '${{ runner.temp }}/pyodide-coverage-wheels', 'key': "browser-core-wheels-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('packages/tools/build_frontend.py', 'packages/tools/ci/browser_coverage.py') }}"} and 'hashFiles' in "browser-core-wheels-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('packages/tools/build_frontend.py', 'packages/tools/ci/browser_coverage.
L2531 filename in settings["key"] → 'packages/tools/build_frontend.py' in "browser-core-wheels-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('packages/tools/build_frontend.py', 'packages/tools/ci/browser_coverage.py') }}"
L2531 filename in settings["key"] → 'packages/tools/ci/browser_coverage.py' in "browser-core-wheels-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('packages/tools/build_frontend.py', 'packages/tools/ci/browser_coverage.py') }}"
L2535 "if" not in step → 'if' not in {'name': '同版画面操作原本を独立照合して復元', 'env': {'CAPTURE_PRODUCER': '${{ toJSON(needs.distribution-capture.outputs) }}'}, 'run': '.venv/bin/python -m packages.tools.ci.core_capture import "$RUNNER_TEMP/distribution-capture"'}
L2535 "if" not in step → 'if' not in {'name': 'LambdaをビルドしCDKを合成', 'env': {'CDK_DEFAULT_REGION': 'ap-northeast-1', 'CDK_DEFAULT_ACCOUNT': '111111111111'}, ...er_unit\nnpx --yes aws-cdk@2.1149.0 synth --quiet --app "uv run --locked --all-groups python packages/infra/app.py"\n'}
L2535 "if" not in step → 'if' not in {'name': '全画面OCRと同一の配布原本を検査', 'env': {'CAPTURE_PRODUCER': '${{ toJSON(needs.distribution-capture.outputs) }}', 'GUIDES...y "$RUNNER_TEMP/distribution-guides"\n.venv/bin/python -m packages.tools.ci.browser_trace >> "$GITHUB_STEP_SUMMARY"\n'}
L2535 "if" not in step → 'if' not in {'name': '独立した合成データで画面の行と分岐を計測', 'env': {'NODE_PATH': '${{ runner.temp }}/fumitsugi-browser/node_modules'}, 'run': '.v...s --workers 2 >> "$GITHUB_STEP_SUMMARY"\n.venv/bin/python -m packages.tools.ci.provenance stamp distribution-core .\n'}
L2537 not any("actions/cache@" in step.get("uses", "") for step in guide_steps) → not False
L2538 any("core_capture guide-input" in step.get("run", "") for step in guide_steps) → True
L2539 any("core_capture seal-guides" in step.get("run", "") for step in guide_steps) → True
L2541 "FUMITSUGI_GUIDE_ISOLATED=1 " in guide_run and "--trace --part guides" in guide_run → ('FUMITSUGI_GUIDE_ISOLATED=1 ' in 'npm install --prefix "$RUNNER_TEMP/fumitsugi-browser" playwright@1.56.1\n.venv/bin/python -m packages.tools.ci.depend...onl "$RUNNER_TEMP/guide-reports/browser.jsonl"\nmv "$RUNNER_TEMP/capture-browser.jsonl" build/evidence/browser.jsonl\n' and '--trace --part guides' in 'npm install --prefix "$RUNNER_TEMP/fumitsugi-browser" playwright@1.56.1\n.venv/bin/python -m 
L2542 'WIKI_DB="$RUNNER_TEMP/guide.sqlite"' in guide_run → 'WIKI_DB="$RUNNER_TEMP/guide.sqlite"' in 'npm install --prefix "$RUNNER_TEMP/fumitsugi-browser" playwright@1.56.1\n.venv/bin/python -m packages.tools.ci.depend...onl "$RUNNER_TEMP/guide-reports/browser.jsonl"\nmv "$RUNNER_TEMP/capture-browser.jsonl" build/evidence/browser.jsonl\n'
L2543 'WIKI_OBJECTS="$RUNNER_TEMP/guide-objects"' in guide_run → 'WIKI_OBJECTS="$RUNNER_TEMP/guide-objects"' in 'npm install --prefix "$RUNNER_TEMP/fumitsugi-browser" playwright@1.56.1\n.venv/bin/python -m packages.tools.ci.depend...onl "$RUNNER_TEMP/guide-reports/browser.jsonl"\nmv "$RUNNER_TEMP/capture-browser.jsonl" build/evidence/browser.jsonl\n'
L2544 all(
        "FUMITSUGI_GUIDE_ISOLATED" not in step.get("run", "")
        for name, job in workflow["jobs"].items()
        if name != "distribution-guides"
        for step in job.get("steps", [])
    ) → True
```
