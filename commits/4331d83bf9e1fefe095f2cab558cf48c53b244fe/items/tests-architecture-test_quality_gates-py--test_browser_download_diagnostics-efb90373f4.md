# 成功・限定再試行・OS依存・恒久障害・終了コード不一致を診断に保存し、失敗を成功と扱わない。

検査項目 `tests/architecture/test_quality_gates.py::test_browser_download_diagnostics`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2780 observed["source"] == source and observed["status"] == ("成功" if success else "取得失敗") → ({'repository'...attempt': '2'} == {'repository'...attempt': '2'}
L2781 [row["result"] for row in observed["attempts"]] == expected → ['成功', '一時障害', '成功'] == ['成功', '一時障害', '成功']
L2782 [row["delay_seconds"] for row in observed["attempts"] if row["retry"]] == waits → [1] == [1]
L2783 [row["exit"] for row in observed["attempts"]] == [reply.returncode for reply in replies] → [0, 1, 0] == [0, 1, 0]
L2784 all(row["elapsed_ms"] >= 0 for row in observed["attempts"]) → True
L2785 all("stdout" not in row for row in observed["attempts"]) → True
期待した例外 ValueError → ブラウザー取得の診断記録を上書きできません。
L2789 report.read_bytes() == before → b'{\n  "sourc...  }\n  ]\n}\n' == b'{\n  "sourc...  }\n  ]\n}\n'
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L2780 observed["source"] == source and observed["status"] == ("成功" if success else "取得失敗") → ({'repository'...attempt': '2'} == {'repository'...attempt': '2'}
L2781 [row["result"] for row in observed["attempts"]] == expected → ['成功', '一時障害', '一時障害', '一時障害'] == ['成功', '一時障害', '一時障害', '一時障害']
L2782 [row["delay_seconds"] for row in observed["attempts"] if row["retry"]] == waits → [1, 2] == [1, 2]
L2783 [row["exit"] for row in observed["attempts"]] == [reply.returncode for reply in replies] → [0, 1, 1, 1] == [0, 1, 1, 1]
L2784 all(row["elapsed_ms"] >= 0 for row in observed["attempts"]) → True
L2785 all("stdout" not in row for row in observed["attempts"]) → True
期待した例外 ValueError → ブラウザー取得の診断記録を上書きできません。
L2789 report.read_bytes() == before → b'{\n  "sourc...meError"\n}\n' == b'{\n  "sourc...meError"\n}\n'
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L2780 observed["source"] == source and observed["status"] == ("成功" if success else "取得失敗") → ({'repository'...attempt': '2'} == {'repository'...attempt': '2'}
L2781 [row["result"] for row in observed["attempts"]] == expected → ['成功', '恒久または未分類'] == ['成功', '恒久または未分類']
L2782 [row["delay_seconds"] for row in observed["attempts"] if row["retry"]] == waits → [] == []
L2783 [row["exit"] for row in observed["attempts"]] == [reply.returncode for reply in replies] → [0, 1] == [0, 1]
L2784 all(row["elapsed_ms"] >= 0 for row in observed["attempts"]) → True
L2785 all("stdout" not in row for row in observed["attempts"]) → True
期待した例外 ValueError → ブラウザー取得の診断記録を上書きできません。
L2789 report.read_bytes() == before → b'{\n  "sourc...meError"\n}\n' == b'{\n  "sourc...meError"\n}\n'
期待した例外 RuntimeError → Chromiumの配布物の取得結果と終了コードが一致しません。
L2780 observed["source"] == source and observed["status"] == ("成功" if success else "取得失敗") → ({'repository'...attempt': '2'} == {'repository'...attempt': '2'}
L2781 [row["result"] for row in observed["attempts"]] == expected → ['成功', '終了コード不一致'] == ['成功', '終了コード不一致']
L2782 [row["delay_seconds"] for row in observed["attempts"] if row["retry"]] == waits → [] == []
L2783 [row["exit"] for row in observed["attempts"]] == [reply.returncode for reply in replies] → [0, 0] == [0, 0]
L2784 all(row["elapsed_ms"] >= 0 for row in observed["attempts"]) → True
L2785 all("stdout" not in row for row in observed["attempts"]) → True
期待した例外 ValueError → ブラウザー取得の診断記録を上書きできません。
L2789 report.read_bytes() == before → b'{\n  "sourc...meError"\n}\n' == b'{\n  "sourc...meError"\n}\n'
期待した例外 RuntimeError → ChromiumのOS依存の準備に失敗しました。
L2780 observed["source"] == source and observed["status"] == ("成功" if success else "取得失敗") → ({'repository'...attempt': '2'} == {'repository'...attempt': '2'}
L2781 [row["result"] for row in observed["attempts"]] == expected → ['OS依存失敗'] == ['OS依存失敗']
L2782 [row["delay_seconds"] for row in observed["attempts"] if row["retry"]] == waits → [] == []
L2783 [row["exit"] for row in observed["attempts"]] == [reply.returncode for reply in replies] → [1] == [1]
L2784 all(row["elapsed_ms"] >= 0 for row in observed["attempts"]) → True
L2785 all("stdout" not in row for row in observed["attempts"]) → True
期待した例外 ValueError → ブラウザー取得の診断記録を上書きできません。
L2789 report.read_bytes() == before → b'{\n  "sourc...meError"\n}\n' == b'{\n  "sourc...meError"\n}\n'
L2797 any(step.get("env", {}).get("BROWSER_DOWNLOAD_REPORT") == report for step in steps) → True
L2798 any(step.get("if") == "always()" and step.get("with", {}).get("path") == report for step in steps) → True
L2797 any(step.get("env", {}).get("BROWSER_DOWNLOAD_REPORT") == report for step in steps) → True
L2798 any(step.get("if") == "always()" and step.get("with", {}).get("path") == report for step in steps) → True
L2797 any(step.get("env", {}).get("BROWSER_DOWNLOAD_REPORT") == report for step in steps) → True
L2798 any(step.get("if") == "always()" and step.get("with", {}).get("path") == report for step in steps) → True
```
