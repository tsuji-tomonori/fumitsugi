# キャッシュは固定資材の取得だけを省き、再取得・改変拒否・同じ配布・全検査を保つ。

検査項目 `tests/architecture/test_quality_gates.py::test_browser_fixed_asset_cache`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2386 before == {name + ".tgz": value for name, value in data.items()} → {'pyscript.tg...dide fixture'} == {'pyscript.tg...dide fixture'}
L2387 calls == list(urls) → ['https://exa...alid/pyodide'] == ['https://exa...alid/pyodide']
L2389 warm == cache and {p.name: p.read_bytes() for p in warm.iterdir()} == before → (PosixPath('build/vendor') == PosixPath('build/vendor') and {'pyscript.tg...dide fixture'} == {'pyscript.tg...dide fixture'}
L2390 calls == list(urls) → ['https://exa...alid/pyodide'] == ['https://exa...alid/pyodide']
期待した例外 ValueError → 配布物のハッシュが一致しません。pyscript
L2394 calls == list(urls) → ['https://exa...alid/pyodide'] == ['https://exa...alid/pyodide']
L2400 settings["path"].splitlines() == ["build/vendor", "${{ runner.temp }}/pyodide-coverage-wheels"] → ['build/vendo...erage-wheels'] == ['build/vendo...erage-wheels']
L2401 "restore-keys" not in settings and "hashFiles" in settings["key"] → ('restore-keys' not in {'path': 'build/vendor\n${{ runner.temp }}/pyodide-coverage-wheels\n', 'key': "browser-assets-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('packages/tools/build_frontend.py', 'packages/tools/ci/browser_coverage.py') }}"} and 'hashFiles' in "browser-assets-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('packages/tools/build_frontend.py', 'packages/tools/ci/browser_cov
L2403 filename in settings["key"] → 'packages/tools/build_frontend.py' in "browser-assets-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('packages/tools/build_frontend.py', 'packages/tools/ci/browser_coverage.py') }}"
L2403 filename in settings["key"] → 'packages/tools/ci/browser_coverage.py' in "browser-assets-${{ runner.os }}-${{ runner.arch }}-${{ hashFiles('packages/tools/build_frontend.py', 'packages/tools/ci/browser_coverage.py') }}"
L2411 "if" not in step → 'if' not in {'name': '画面とLambdaをビルドしCDKを合成', 'env': {'CDK_DEFAULT_REGION': 'ap-northeast-1', 'CDK_DEFAULT_ACCOUNT': '111111111111'...er_unit\nnpx --yes aws-cdk@2.1149.0 synth --quiet --app "uv run --locked --all-groups python packages/infra/app.py"\n'}
L2411 "if" not in step → 'if' not in {'name': 'ブラウザーで公開・引用・閲覧集計を確認', 'env': {'BROWSER_DOWNLOAD_REPORT': 'build/browser-download.json'}, 'run': 'mkdir -p bu...ges.tools.testing.frontend_build_coverage finalize "$RUNNER_TEMP/frontend-build-coverage" >> "$GITHUB_STEP_SUMMARY"\n'}
L2411 "if" not in step → 'if' not in {'name': '独立した合成データで画面の行と分岐を計測', 'env': {'NODE_PATH': '${{ runner.temp }}/fumitsugi-browser/node_modules'}, 'run': '.v...-download-wheels --workers 2 >> "$GITHUB_STEP_SUMMARY"\npython -m packages.tools.ci.provenance stamp distribution .\n'}
```
