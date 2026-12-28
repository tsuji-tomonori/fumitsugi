# 本番の確認に使うChromiumをAWS認証前に起動し、準備失敗時は配備を始めない。

検査項目 `tests/architecture/test_verification.py::test_deploy_browser_preflight`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L310 steps.index(prepare) < steps.index(auth) < steps.index(deploy_app) < steps.index(smoke) → 13 < 17
L311 prepare["if"] == deploy_app["if"] == smoke["if"] == "steps.current.outputs.deploy == 'true'" → "steps.curren...loy == 'true'" == "steps.curren...loy == 'true'"
L312 not prepare.get("continue-on-error") and not deploy["jobs"]["deploy"].get("continue-on-error") → (not None and not None)
L313 prepare["env"]["NODE_PATH"] == smoke["env"]["NODE_PATH"] → '${{ runner.t.../node_modules' == '${{ runner.t.../node_modules'
L314 "await chromium.launch()" in prepare["run"] → 'await chromium.launch()' in 'npm install --prefix "$RUNNER_TEMP/fumitsugi-browser" playwright@1.56.1 jsqr@1.4.0\npython -m packages.tools.ci.depen...ally {\n    await browser.close();\n  }\n})().catch((error) => { console.error(error); process.exitCode = 1; });\nJS\n'
L315 "await page.goto('about:blank')" in prepare["run"] → "await page.goto('about:blank')" in 'npm install --prefix "$RUNNER_TEMP/fumitsugi-browser" playwright@1.56.1 jsqr@1.4.0\npython -m packages.tools.ci.depen...ally {\n    await browser.close();\n  }\n})().catch((error) => { console.error(error); process.exitCode = 1; });\nJS\n'
L316 "process.exitCode = 1" in prepare["run"] → 'process.exitCode = 1' in 'npm install --prefix "$RUNNER_TEMP/fumitsugi-browser" playwright@1.56.1 jsqr@1.4.0\npython -m packages.tools.ci.depen...ally {\n    await browser.close();\n  }\n})().catch((error) => { console.error(error); process.exitCode = 1; });\nJS\n'
L317 "node tests/e2e/deployed.cjs" in smoke["run"] → 'node tests/e2e/deployed.cjs' in 'mkdir -p "$DIAGNOSTICS"\nportal=$(jq -er .Fumitsugi.PortalUrl "$RUNNER_TEMP/outputs.json")\nnode tests/e2e/deployed.c...ups --locked python -m packages.tools.ci.lifecycle "$RUNNER_TEMP/outputs.json" "$RUNNER_TEMP/aliases/lifecycle.json"\n'
L318 "packages.tools.ci.lifecycle" in smoke["run"] → 'packages.tools.ci.lifecycle' in 'mkdir -p "$DIAGNOSTICS"\nportal=$(jq -er .Fumitsugi.PortalUrl "$RUNNER_TEMP/outputs.json")\nnode tests/e2e/deployed.c...ups --locked python -m packages.tools.ci.lifecycle "$RUNNER_TEMP/outputs.json" "$RUNNER_TEMP/aliases/lifecycle.json"\n'
L319 "npm install" not in smoke["run"] → 'npm install' not in 'mkdir -p "$...ycle.json"\n'
```
