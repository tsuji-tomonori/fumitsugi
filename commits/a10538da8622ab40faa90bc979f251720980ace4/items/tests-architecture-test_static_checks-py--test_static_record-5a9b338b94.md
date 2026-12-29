# 同一実行・同一依存の診断だけを採用し、総数が同じ別欠陥や旧試行の差替えを拒否する。

検査項目 `tests/architecture/test_static_checks.py::test_static_record`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L241 all(name in output for name in ("mypy", "pyright", "ruff")) → True
期待した例外 ValueError → 静的検査の生成元試行が不正です。
L246 original["files"] == {name: checks.sha(Path(name).read_text()) for name in paths} → {'packages/ag...3cf3826', ...} == {'packages/ag...3cf3826', ...}
L247 original["after"] == original["before"] → {'mypy': {'di...009']], ...}}} == {'mypy': {'di...009']], ...}}}
L250 all(name in article for name in (*paths, "mypy", "Pyright", "Ruff", "ty", "PT018")) → True
期待した例外 ValueError → 静的検査の生成元が未来の試行です。
期待した例外 ValueError → 静的検査の実行・対象版・比較版が異なります。
期待した例外 ValueError → 静的検査の実行・対象版・比較版が異なります。
期待した例外 ValueError → 静的検査の実行・対象版・比較版が異なります。
期待した例外 ValueError → 静的検査の実行・対象版・比較版が異なります。
期待した例外 ValueError → 静的検査の実行・対象版・比較版が異なります。
期待した例外 ValueError → 静的診断が変更されています。
期待した例外 ValueError → 静的検査と対象ファイル・依存・規則が異なります。
期待した例外 ValueError → 静的検査と対象ファイル・依存・規則が異なります。
期待した例外 ValueError → 静的検査と対象ファイル・依存・規則が異なります。
L270 receipt.compare(before, before) is None → None is None
L277 moves == {first: second} → {'packages/fr...s/example.py'} == {'packages/fr...s/example.py'}
L278 not receipt.browser_moves({first}, {first, second}) → not {}
L279 not receipt.browser_moves({first}, {second, other}) → not {}
L280 not receipt.browser_moves({first, second}, {second}) → not {}
L283 receipt.compare(baseline, current, moves) is None → None is None
期待した例外 ValueError → 追加された静的診断です。mypy [('packages/frontend/src/web_app/pages/example.py', 'extra')]
期待した例外 ValueError → 追加された静的診断です。mypy [('packages/frontend/src/web_app/pages/example.py', 'code')]
期待した例外 ValueError → 追加された静的診断です。mypy [('packages/frontend/src/web_app/pages/example.py', 'code')]
期待した例外 ValueError → 追加された静的診断です。mypy [('packages/tools/ci/cognito/index.py', 'old')]
期待した例外 ValueError → 追加された静的診断です。mypy [('packages/model/src/decision.py', 'new')]
期待した例外 ValueError → 追加された静的診断です。mypy [('packages/model/src/decision.py', 'old')]
期待した例外 ValueError → 追加された静的診断です。mypy [('packages/model/src/decision.py', 'old')]
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 検査対象の欠落・重複です。mypy
期待した例外 ValueError → 検出した対照の不一致です。mypy
期待した例外 ValueError → 検出した対照の不一致です。mypy
期待した例外 ValueError → 検査対象の欠落・重複です。mypy
期待した例外 ValueError → 検査器の実行原本が不足しています。
期待した例外 ValueError → 追加された静的診断です。pyright [('packages/tools/ci/cognito/index.py', 'old')]
期待した例外 ValueError → 追加された静的診断です。pyright [('packages/model/src/decision.py', 'new')]
期待した例外 ValueError → 追加された静的診断です。pyright [('packages/model/src/decision.py', 'old')]
期待した例外 ValueError → 追加された静的診断です。pyright [('packages/model/src/decision.py', 'old')]
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 検査対象の欠落・重複です。pyright
期待した例外 ValueError → 検出した対照の不一致です。pyright
期待した例外 ValueError → 検出した対照の不一致です。pyright
期待した例外 ValueError → 検査対象の欠落・重複です。pyright
期待した例外 ValueError → 検査器の実行原本が不足しています。
期待した例外 ValueError → 追加された静的診断です。ruff [('packages/tools/ci/cognito/index.py', 'old')]
期待した例外 ValueError → 追加された静的診断です。ruff [('packages/model/src/decision.py', 'new')]
期待した例外 ValueError → 追加された静的診断です。ruff [('packages/model/src/decision.py', 'old')]
期待した例外 ValueError → 追加された静的診断です。ruff [('packages/model/src/decision.py', 'old')]
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 診断位置または内容が不正です。
期待した例外 ValueError → 検査対象の欠落・重複です。ruff
期待した例外 ValueError → 検出した対照の不一致です。ruff
期待した例外 ValueError → 検出した対照の不一致です。ruff
期待した例外 ValueError → 検査対象の欠落・重複です。ruff
期待した例外 ValueError → 検査器の実行原本が不足しています。
期待した例外 ValueError → 検査ソースがリンクです。packages/agent/src/candidates.py
L334 set(metadata["jobs"]) == {"acceptance", "distribution", "scale"} → {'acceptance'...ion', 'scale'} == {'acceptance'...ion', 'scale'}
L335 metadata["static_analysis"] == jobs["quality"]["outputs"] → {'artifact': ...000000000007'} == {'artifact': ...000000000007'}
期待した例外 ValueError → 静的解析の過去試行を採用できません。
期待した例外 ValueError → 静的解析の生成元が不足しています。
```
