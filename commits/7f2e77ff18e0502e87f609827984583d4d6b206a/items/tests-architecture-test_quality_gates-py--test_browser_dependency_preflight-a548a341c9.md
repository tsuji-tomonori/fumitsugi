# 固定版の全OS依存を独立照合し、未導入の署名済み導入と実Chromium起動を必須にする。未知・欠落は成功にしない。

検査項目 `tests/architecture/test_quality_gates.py::test_browser_dependency_preflight`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
L4359 platform_name == "ubuntu24.04-x64" and len(packages) == len(set(packages)) == 33 → ('ubuntu24.04-x64' == 'ubuntu24.04-x64'
L4360 tool.platform_packages(debian, "x86_64")[1] == [p for p in packages if p != "xfonts-cyrillic"] → ['libasound2t...ups2t64', ...] == ['libasound2t...ups2t64', ...]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
L4390 tool.missing_dependency_packages(ready_result, packages) == [] → [] == []
L4391 tool.missing_dependency_packages(completed("\n".join(present[:-1]), 1, absent + miss), packages) == [
        packages[-1]
    ] → ['fonts-freefont-ttf'] == ['fonts-freefont-ttf']
L4395 tool.missing_dependency_packages(
            completed(full.replace("ii ", status, 1), 1, absent), packages
        ) == [packages[0]] → ['libasound2t64'] == ['libasound2t64']
L4395 tool.missing_dependency_packages(
            completed(full.replace("ii ", status, 1), 1, absent), packages
        ) == [packages[0]] → ['libasound2t64'] == ['libasound2t64']
L4395 tool.missing_dependency_packages(
            completed(full.replace("ii ", status, 1), 1, absent), packages
        ) == [packages[0]] → ['libasound2t64'] == ['libasound2t64']
L4395 tool.missing_dependency_packages(
            completed(full.replace("ii ", status, 1), 1, absent), packages
        ) == [packages[0]] → ['libasound2t64'] == ['libasound2t64']
L4395 tool.missing_dependency_packages(
            completed(full.replace("ii ", status, 1), 1, absent), packages
        ) == [packages[0]] → ['libasound2t64'] == ['libasound2t64']
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-exit]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-columns]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-duplicate]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-duplicate]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-name]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-architecture]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-architecture]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-architecture]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-status]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-version]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-version]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-stderr]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-stderr]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-stderr]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-stderr]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-inventory]
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。 [query-inventory]
L4451 f"{packages[0]}:i386\ti386\tii " in unqualified.stdout → 'libasound2t64:i386\ti386\tii ' in 'fonts-freefont-ttf\tall\tii \t1.0\nlibasound2t64:amd64\tamd64\tii \t1.0\nlibasound2t64:i386\ti386\tii \t1.0\nlibatk-bridge2.0-0t64:i386\ti386\tii \t1.0\nlibatk1.0-0t64:amd64\tamd64\thi \t1.0\nlibatspi2.0-0t64:amd64\tamd64\tun \t\n'
L4453 observed.returncode == 1 and "i386" not in observed.stdout → (1 == 1 and 'i386' not in 'fonts-freef...d64\tun \t\n'
L4454 tool.missing_dependency_packages(observed, packages) == sorted(
        set(packages) - {packages[0], packages[-1]}
    ) → ['fonts-ipafo...-zenhei', ...] == ['fonts-ipafo...-zenhei', ...]
L4459 tool.dependency_preflight(str(exe), run, release=ubuntu, machine="x86_64") == {
        "platform": "ubuntu24.04-x64",
        "required": 33,
        "missing": [],
    } → {'platform': ...'missing': []} == {'platform': ...'missing': []}
L4464 run.call_args_list[0].args[0] == ["dpkg", "--print-architecture"] → ['dpkg', '--p...architecture'] == ['dpkg', '--p...architecture']
L4465 run.call_args_list[1].args[0] == [str(exe), "install-deps", "chromium", "--dry-run"] → ['/tmp/pytest..., '--dry-run'] == ['/tmp/pytest..., '--dry-run']
L4467 run.call_args_list[2].args[0][-len(selectors) :] == selectors → ['libasound2t...t64:all', ...] == ['libasound2t...t64:all', ...]
L4468 all(call.kwargs["timeout"] == tool.PROBE_TIMEOUT for call in run.call_args_list) → True
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
L4473 run.call_count == 1 → 1 == 1
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
L4473 run.call_count == 1 → 1 == 1
期待した例外 ValueError → ChromiumのOS依存の事前確認が一致しません。
L4473 run.call_count == 1 → 1 == 1
L4476 tool.chromium_ready(str(exe), launch_run) == {
        "version": "141.0.7390.37",
        "revision": "1194",
        "default_and_channel": True,
    } → {'version': '...hannel': True} == {'version': '...hannel': True}
L4482 "chromium.launch(options)" in script and "browser.close()" in script and "channel:'chromium'" in script → ('chromium.launch(options)' in "\nconst {chromium} = require(process.argv[1]);\nconst expected = process.argv[2], revision = process.argv[3];\n(async...or('browser did not close');\n  }\n  console.log('chromium-smoke-ok');\n})().catch(() => { process.exitCode = 1; });\n" and 'browser.close()' in "\nconst {chromium} = require(process.argv[1]);\nconst expected = process.argv[2], revision = process.a
L4483 "文継の起動確認" in script and "browser.version()" in script and "page.route" in script → ('文継の起動確認' in "\nconst {chromium} = require(process.argv[1]);\nconst expected = process.argv[2], revision = process.argv[3];\n(async...or('browser did not close');\n  }\n  console.log('chromium-smoke-ok');\n})().catch(() => { process.exitCode = 1; });\n" and 'browser.version()' in "\nconst {chromium} = require(process.argv[1]);\nconst expected = process.argv[2], revision = process.argv[3];\n(async
期待した例外 RuntimeError → 固定Chromiumを実際に起動できませんでした。
期待した例外 RuntimeError → 固定Chromiumを実際に起動できませんでした。
期待した例外 RuntimeError → 固定Chromiumを実際に起動できませんでした。
L4500 [call.args[0][1] for call in runner.call_args_list] == expected_stages → ['install'] == ['install']
L4501 checker.call_count == len(checks) and launch.call_count == 1 → (1 == 1 and 1 == 1)
L4503 observed["status"] == "成功" and observed["stage"] == "起動確認" → ('\u6210\u529f' == '\u6210\u529f'
L4504 observed["dependency_checks"] == list(checks) and observed["browser_launch"] == {
            "version": "fixture"
        } → ([{'platform':...missing': []}] == [{'platform':...missing': []}]
L4500 [call.args[0][1] for call in runner.call_args_list] == expected_stages → ['install-deps', 'install'] == ['install-deps', 'install']
L4501 checker.call_count == len(checks) and launch.call_count == 1 → (2 == 2 and 1 == 1)
L4503 observed["status"] == "成功" and observed["stage"] == "起動確認" → ('\u6210\u529f' == '\u6210\u529f'
L4504 observed["dependency_checks"] == list(checks) and observed["browser_launch"] == {
            "version": "fixture"
        } → ([{'platform':...missing': []}] == [{'platform':...missing': []}]
期待した例外 RuntimeError → ChromiumのOS依存の再確認に失敗しました。
L4515 [call.args[0][1] for call in runner.call_args_list] == ["install-deps"] → ['install-deps'] == ['install-deps']
期待した例外 RuntimeError → ChromiumのOS依存の再確認に失敗しました。
L4515 [call.args[0][1] for call in runner.call_args_list] == ["install-deps"] → ['install-deps'] == ['install-deps']
期待した例外 RuntimeError → ChromiumのOS依存の再確認に失敗しました。
L4515 [call.args[0][1] for call in runner.call_args_list] == ["install-deps"] → ['install-deps'] == ['install-deps']
期待した例外 ValueError → unknown
期待した例外 RuntimeError → launch
L4534 (
        observed["status"] == "取得失敗" and observed["stage"] == "起動確認" and "browser_launch" not in observed
    ) → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
```
