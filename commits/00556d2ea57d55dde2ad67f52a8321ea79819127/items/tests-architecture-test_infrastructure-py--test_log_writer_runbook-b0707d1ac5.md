# 型・実装出力式・APIとCDKの受け口を照合し、運用台帳から出力箇所・条件・重要度・対応が漏れない。

検査項目 `tests/architecture/test_infrastructure.py::test_log_writer_runbook`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1122 set(sites) == set(WRITERS) and sum(map(len, sites.values())) == 10 → ({('api.py', '....ASYNC'), ...} == {('api.py', '....ASYNC'), ...}
L1123 {key[2] for key in sites} == {op.value for op in Operation} → {'api', 'inde...'publication'} == {'api', 'inde...'publication'}
L1131 all(f"`{path}:{line}`" in report for line in lines) → True
L1132 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1131 all(f"`{path}:{line}`" in report for line in lines) → True
L1132 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1131 all(f"`{path}:{line}`" in report for line in lines) → True
L1132 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1131 all(f"`{path}:{line}`" in report for line in lines) → True
L1132 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1131 all(f"`{path}:{line}`" in report for line in lines) → True
L1132 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1131 all(f"`{path}:{line}`" in report for line in lines) → True
L1132 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1131 all(f"`{path}:{line}`" in report for line in lines) → True
L1132 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1131 all(f"`{path}:{line}`" in report for line in lines) → True
L1132 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1131 all(f"`{path}:{line}`" in report for line in lines) → True
L1132 all(s in report for s in (function, op, status, condition, level, advice)) → True
L1141 env["FAILURE_LOG_GROUP"] == sub["LogGroupName"] → {'Ref': 'Operations993AC38D'} == {'Ref': 'Operations993AC38D'}
期待した例外 ValueError → 配送関数の通知元グループが購読先と一致しません。
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
L1160 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
L1160 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
L1160 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
L1165 writer_sites(fixture) == sites → {('api.py', '...[17, 19], ...} == {('api.py', '...[17, 19], ...}
期待した例外 ValueError → 業務ログの実出力箇所と運用台帳が一致しません。
L1176 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 業務ログの実出力箇所と運用台帳が一致しません。
L1176 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 業務ログの実出力箇所と運用台帳が一致しません。
L1176 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
L1179 (output / "log-inventory.md").read_text(encoding="utf-8") == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
```
