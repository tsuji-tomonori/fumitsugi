# 最終判定は部分実行・別版・未達と、測定対象の欠落や実行明細と集計値の不一致を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_acceptance_verdict[\u6b63\u5e38]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L771 result["実行件数"] == 2 and result["受入条件"] == {"合格": 1, "対象外": 1} → (2 == 2 and {'合格': 1, '対象外': 1} == {'合格': 1, '対象外': 1}
L773 set(overall) == {"backend", "database", "agent", "model", "infra", "frontend", "tools"} → {'agent', 'ba... 'model', ...} == {'agent', 'ba... 'model', ...}
L774 overall["frontend"] == {"line": (990, 1100), "branch": (935, 1100)} → {'line': (990...: (935, 1100)} == {'line': (990...: (935, 1100)}
L775 overall["tools"] == {"line": (13680, 15200), "branch": (12920, 15200)} → {'line': (136...12920, 15200)} == {'line': (136...12920, 15200)}
L776 result["網羅率の通過数と総数"]["unit-coverage.json"]["frontend"] == {
            "line": (990, 1100),
            "branch": (935, 1100),
        } → {'line': (990...: (935, 1100)} == {'line': (990...: (935, 1100)}
L780 result["網羅率の通過数と総数"]["unit-coverage.json"]["tools"] == {
            "line": (13680, 15200),
            "branch": (12920, 15200),
        } → {'line': (136...12920, 15200)} == {'line': (136...12920, 15200)}
L795 cli["実行元"] == source and cli["実行件数"] == 2 and cli["試行"] == 2 → ({'sha': 'aaaa...aaaaaaaaaaaa'} == {'sha': 'aaaa...aaaaaaaaaaaa'}
L796 cli["配備後確認"] == "未実行（統合SHAのDeploy to AWSで判定）" → '\u672a\u5b9f...4\u5b9a\uff09' == '\u672a\u5b9f...4\u5b9a\uff09'
```
