# 一時Git履歴への保存・無変更の再実行・欠落だけの復旧を区別し、別版や破損証跡を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_archive_recovery`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L273 len(recover(artifact, archive, source, [pull])) == 4 → 4 == 4
L290 recover(artifact, archive, source, [pull]) == [] → [] == []
L293 recover(artifact, archive, source, [pull]) == ["evidence.md"] → ['evidence.md'] == ['evidence.md']
L294 subprocess.check_output(["git", "-C", str(archive), "status", "--porcelain"]) == b"" → b'' == b''
期待した例外 ValueError → 既存証跡の内容が異なります。
期待した例外 ValueError → 版・実行元・内容の不一致: verification
期待した例外 ValueError → 統合版とマージ済みPRが一致しません。
```
