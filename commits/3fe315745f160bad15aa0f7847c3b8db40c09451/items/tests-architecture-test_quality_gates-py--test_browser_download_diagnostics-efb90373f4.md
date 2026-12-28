# 成功・限定再試行・OS依存・恒久障害・終了コード不一致・時間切れを診断に保存し、失敗を成功と扱わない。

検査項目 `tests/architecture/test_quality_gates.py::test_browser_download_diagnostics`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L3712 observed["source"] == source and observed["status"] == ("成功" if success else "取得失敗") → ({'repository'...attempt': '2'} == {'repository'...attempt': '2'}
L3713 [row["result"] for row in observed["attempts"]] == expected → ['成功', '一時障害', '成功'] == ['成功', '一時障害', '成功']
L3714 [row["delay_seconds"] for row in observed["attempts"] if row["retry"]] == waits → [1] == [1]
L3715 [row["exit"] for row in observed["attempts"]] == [reply.returncode for reply in replies] → [0, 1, 0] == [0, 1, 0]
L3716 all(row["elapsed_ms"] >= 0 for row in observed["attempts"]) → True
L3717 all("stdout" not in row for row in observed["attempts"]) → True
L3718 [row["timeout_seconds"] for row in observed["attempts"]] == [
            OS_TIMEOUT,
            *([DOWNLOAD_TIMEOUT] * (len(observed["attempts"]) - 1)),
        ] → [180, 120, 120] == [180, 120, 120]
L3722 [call.kwargs["timeout"] for call in run.call_args_list] == [
            row["timeout_seconds"] for row in observed["attempts"]
        ] → [180, 120, 120] == [180, 120, 120]
期待した例外 ValueError → ブラウザー取得の診断記録を上書きできません。
L3728 report.read_bytes() == before → b'{\n  "sourc...re"\n  }\n}\n' == b'{\n  "sourc...re"\n  }\n}\n'
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L3712 observed["source"] == source and observed["status"] == ("成功" if success else "取得失敗") → ({'repository'...attempt': '2'} == {'repository'...attempt': '2'}
L3713 [row["result"] for row in observed["attempts"]] == expected → ['成功', '一時障害', '一時障害', '一時障害'] == ['成功', '一時障害', '一時障害', '一時障害']
L3714 [row["delay_seconds"] for row in observed["attempts"] if row["retry"]] == waits → [1, 2] == [1, 2]
L3715 [row["exit"] for row in observed["attempts"]] == [reply.returncode for reply in replies] → [0, 1, 1, 1] == [0, 1, 1, 1]
L3716 all(row["elapsed_ms"] >= 0 for row in observed["attempts"]) → True
L3717 all("stdout" not in row for row in observed["attempts"]) → True
L3718 [row["timeout_seconds"] for row in observed["attempts"]] == [
            OS_TIMEOUT,
            *([DOWNLOAD_TIMEOUT] * (len(observed["attempts"]) - 1)),
        ] → [180, 120, 120, 120] == [180, 120, 120, 120]
L3722 [call.kwargs["timeout"] for call in run.call_args_list] == [
            row["timeout_seconds"] for row in observed["attempts"]
        ] → [180, 120, 120, 120] == [180, 120, 120, 120]
期待した例外 ValueError → ブラウザー取得の診断記録を上書きできません。
L3728 report.read_bytes() == before → b'{\n  "sourc...meError"\n}\n' == b'{\n  "sourc...meError"\n}\n'
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L3712 observed["source"] == source and observed["status"] == ("成功" if success else "取得失敗") → ({'repository'...attempt': '2'} == {'repository'...attempt': '2'}
L3713 [row["result"] for row in observed["attempts"]] == expected → ['成功', '恒久または未分類'] == ['成功', '恒久または未分類']
L3714 [row["delay_seconds"] for row in observed["attempts"] if row["retry"]] == waits → [] == []
L3715 [row["exit"] for row in observed["attempts"]] == [reply.returncode for reply in replies] → [0, 1] == [0, 1]
L3716 all(row["elapsed_ms"] >= 0 for row in observed["attempts"]) → True
L3717 all("stdout" not in row for row in observed["attempts"]) → True
L3718 [row["timeout_seconds"] for row in observed["attempts"]] == [
            OS_TIMEOUT,
            *([DOWNLOAD_TIMEOUT] * (len(observed["attempts"]) - 1)),
        ] → [180, 120] == [180, 120]
L3722 [call.kwargs["timeout"] for call in run.call_args_list] == [
            row["timeout_seconds"] for row in observed["attempts"]
        ] → [180, 120] == [180, 120]
期待した例外 ValueError → ブラウザー取得の診断記録を上書きできません。
L3728 report.read_bytes() == before → b'{\n  "sourc...meError"\n}\n' == b'{\n  "sourc...meError"\n}\n'
期待した例外 RuntimeError → Chromiumの配布物の取得結果と終了コードが一致しません。
L3712 observed["source"] == source and observed["status"] == ("成功" if success else "取得失敗") → ({'repository'...attempt': '2'} == {'repository'...attempt': '2'}
L3713 [row["result"] for row in observed["attempts"]] == expected → ['成功', '終了コード不一致'] == ['成功', '終了コード不一致']
L3714 [row["delay_seconds"] for row in observed["attempts"] if row["retry"]] == waits → [] == []
L3715 [row["exit"] for row in observed["attempts"]] == [reply.returncode for reply in replies] → [0, 0] == [0, 0]
L3716 all(row["elapsed_ms"] >= 0 for row in observed["attempts"]) → True
L3717 all("stdout" not in row for row in observed["attempts"]) → True
L3718 [row["timeout_seconds"] for row in observed["attempts"]] == [
            OS_TIMEOUT,
            *([DOWNLOAD_TIMEOUT] * (len(observed["attempts"]) - 1)),
        ] → [180, 120] == [180, 120]
L3722 [call.kwargs["timeout"] for call in run.call_args_list] == [
            row["timeout_seconds"] for row in observed["attempts"]
        ] → [180, 120] == [180, 120]
期待した例外 ValueError → ブラウザー取得の診断記録を上書きできません。
L3728 report.read_bytes() == before → b'{\n  "sourc...meError"\n}\n' == b'{\n  "sourc...meError"\n}\n'
期待した例外 RuntimeError → ChromiumのOS依存の準備に失敗しました。
L3712 observed["source"] == source and observed["status"] == ("成功" if success else "取得失敗") → ({'repository'...attempt': '2'} == {'repository'...attempt': '2'}
L3713 [row["result"] for row in observed["attempts"]] == expected → ['OS依存失敗'] == ['OS依存失敗']
L3714 [row["delay_seconds"] for row in observed["attempts"] if row["retry"]] == waits → [] == []
L3715 [row["exit"] for row in observed["attempts"]] == [reply.returncode for reply in replies] → [1] == [1]
L3716 all(row["elapsed_ms"] >= 0 for row in observed["attempts"]) → True
L3717 all("stdout" not in row for row in observed["attempts"]) → True
L3718 [row["timeout_seconds"] for row in observed["attempts"]] == [
            OS_TIMEOUT,
            *([DOWNLOAD_TIMEOUT] * (len(observed["attempts"]) - 1)),
        ] → [180] == [180]
L3722 [call.kwargs["timeout"] for call in run.call_args_list] == [
            row["timeout_seconds"] for row in observed["attempts"]
        ] → [180] == [180]
期待した例外 ValueError → ブラウザー取得の診断記録を上書きできません。
L3728 report.read_bytes() == before → b'{\n  "sourc...meError"\n}\n' == b'{\n  "sourc...meError"\n}\n'
L3729 (OS_TIMEOUT, DOWNLOAD_TIMEOUT) == (180, 120) → (180, 120) == (180, 120)
期待した例外 TimeoutExpired → Command '['/tmp/pytest-of-runner/pytest-0/test_browser_download_diagnost0/node_modules/.bin/playwright', 'install', 'chromium', '--with-deps']' timed out after 180 seconds
L3770 observed["source"] == source and observed["status"] == "取得失敗" → ({'repository'...attempt': '2'} == {'repository'...attempt': '2'}
L3771 (observed["stage"], observed["error"]) == (stage, "TimeoutExpired") → ('OS依存', 'TimeoutExpired') == ('OS依存', 'TimeoutExpired')
L3773 last["result"] == "時間切れ" and last["exit"] is None → ('\u6642\u9593\u5207\u308c' == '\u6642\u9593\u5207\u308c'
L3774 not last["retry"] and last["delay_seconds"] is None and last["elapsed_ms"] >= 0 → (not False and None is None and 0 >= 0)
L3775 last["partial_output"] == safe → {'lines': [], 'omitted': 0} == {'lines': [], 'omitted': 0}
L3776 [call.kwargs["timeout"] for call in run.call_args_list] == limits and waits == expected_waits → ([180] == [180]
L3777 all(value not in report.read_text() for value in (private, "/tmp/private-fixture", "?key=fixture")) → True
L3779 "開始（上限" in printed and "終了（" in printed → ('開始（上限' in 'Chromium install-deps 開始（上限 180秒）\nChromium install-deps 終了（0 ms）\n' and '終了（' in 'Chromium install-deps 開始（上限 180秒）\nChromium install-deps 終了（0 ms）\n')
L3780 all(value not in printed for value in (private, "/tmp/private-fixture", "?key=fixture")) → True
期待した例外 TimeoutExpired → Command '['/tmp/pytest-of-runner/pytest-0/test_browser_download_diagnost0/node_modules/.bin/playwright', 'install', 'chromium', '--with-deps']' timed out after 120 seconds
L3770 observed["source"] == source and observed["status"] == "取得失敗" → ({'repository'...attempt': '2'} == {'repository'...attempt': '2'}
L3771 (observed["stage"], observed["error"]) == (stage, "TimeoutExpired") → ('配布資材', 'TimeoutExpired') == ('配布資材', 'TimeoutExpired')
L3773 last["result"] == "時間切れ" and last["exit"] is None → ('\u6642\u9593\u5207\u308c' == '\u6642\u9593\u5207\u308c'
L3774 not last["retry"] and last["delay_seconds"] is None and last["elapsed_ms"] >= 0 → (not False and None is None and 0 >= 0)
L3775 last["partial_output"] == safe → {'lines': ['D... 'omitted': 3} == {'lines': ['D... 'omitted': 3}
L3776 [call.kwargs["timeout"] for call in run.call_args_list] == limits and waits == expected_waits → ([180, 120] == [180, 120]
L3777 all(value not in report.read_text() for value in (private, "/tmp/private-fixture", "?key=fixture")) → True
L3779 "開始（上限" in printed and "終了（" in printed → ('開始（上限' in 'Chromium install-deps 開始（上限 180秒）\n\nChromium install-deps 終了（0 ms）\nChromium install 開始（上限 120秒）\nDownloading Chromi...om https://cdn.playwright.dev/builds/chromium/1194/chromium-linux.zip\n| ■ | 50% of 1 MiB\nChromium install 終了（0 ms）\n' and '終了（' in 'Chromium install-deps 開始（上限 180秒）\n\nChromium install-deps 終了（0 ms）\nChromium install 開始（上限 120秒）\nDownloading Chromi...om https://cd
L3780 all(value not in printed for value in (private, "/tmp/private-fixture", "?key=fixture")) → True
期待した例外 TimeoutExpired → Command '['/tmp/pytest-of-runner/pytest-0/test_browser_download_diagnost0/node_modules/.bin/playwright', 'install', 'chromium', '--with-deps']' timed out after 120 seconds
L3770 observed["source"] == source and observed["status"] == "取得失敗" → ({'repository'...attempt': '2'} == {'repository'...attempt': '2'}
L3771 (observed["stage"], observed["error"]) == (stage, "TimeoutExpired") → ('配布資材', 'TimeoutExpired') == ('配布資材', 'TimeoutExpired')
L3773 last["result"] == "時間切れ" and last["exit"] is None → ('\u6642\u9593\u5207\u308c' == '\u6642\u9593\u5207\u308c'
L3774 not last["retry"] and last["delay_seconds"] is None and last["elapsed_ms"] >= 0 → (not False and None is None and 0 >= 0)
L3775 last["partial_output"] == safe → {'lines': ['D... 'omitted': 3} == {'lines': ['D... 'omitted': 3}
L3776 [call.kwargs["timeout"] for call in run.call_args_list] == limits and waits == expected_waits → ([180, 120, 120] == [180, 120, 120]
L3777 all(value not in report.read_text() for value in (private, "/tmp/private-fixture", "?key=fixture")) → True
L3779 "開始（上限" in printed and "終了（" in printed → ('開始（上限' in 'Chromium install-deps 開始（上限 180秒）\n\nChromium install-deps 終了（0 ms）\nChromium install 開始（上限 120秒）\nDownloading Chromi...om https://cdn.playwright.dev/builds/chromium/1194/chromium-linux.zip\n| ■ | 50% of 1 MiB\nChromium install 終了（0 ms）\n' and '終了（' in 'Chromium install-deps 開始（上限 180秒）\n\nChromium install-deps 終了（0 ms）\nChromium install 開始（上限 120秒）\nDownloading Chromi...om https://cd
L3780 all(value not in printed for value in (private, "/tmp/private-fixture", "?key=fixture")) → True
L3783 safe_partial_output("\n".join([start, *([progress] * 25)])) == {"lines": [progress] * 20, "omitted": 6} → {'lines': ['|... 'omitted': 6} == {'lines': ['|... 'omitted': 6}
L3791 kwargs["timeout"] == OS_TIMEOUT → 180 == 180
期待した例外 TimeoutExpired → Command '['/tmp/pytest-of-runner/pytest-0/test_browser_download_diagnost0/node_modules/.bin/playwright', 'install-deps', 'chromium']' timed out after 0.2 seconds
L3797 recorded["status"] == "取得失敗" and recorded["error"] == "TimeoutExpired" → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L3798 recorded["attempts"][0]["result"] == "時間切れ" and recorded["attempts"][0]["elapsed_ms"] >= 100 → ('\u6642\u9593\u5207\u308c' == '\u6642\u9593\u5207\u308c'
L3799 private not in report.read_text() and private not in capsys.readouterr().out → ('credential-...mple.invalid' not in '{\n  "sourc...xpired"\n}\n'
L3807 any(step.get("env", {}).get("BROWSER_DOWNLOAD_REPORT") == report for step in steps) → True
L3808 any(step.get("if") == "always()" and step.get("with", {}).get("path") == report for step in steps) → True
L3807 any(step.get("env", {}).get("BROWSER_DOWNLOAD_REPORT") == report for step in steps) → True
L3808 any(step.get("if") == "always()" and step.get("with", {}).get("path") == report for step in steps) → True
L3807 any(step.get("env", {}).get("BROWSER_DOWNLOAD_REPORT") == report for step in steps) → True
L3808 any(step.get("if") == "always()" and step.get("with", {}).get("path") == report for step in steps) → True
```
