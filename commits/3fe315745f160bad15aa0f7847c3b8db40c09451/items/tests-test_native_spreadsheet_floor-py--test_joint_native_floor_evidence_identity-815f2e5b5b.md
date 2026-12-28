# 成功していないG6、別の実行・試行・SHA、失効または不一致の成果物を採用しない。

検査項目 `tests/test_native_spreadsheet_floor.py::test_joint_native_floor_evidence_identity`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L333 read_proof(run, jobs, meta, archive, **kwargs)["verified"] == previous → {'release_sha..._floor': None} == {'release_sha..._floor': None}
期待した例外 ValueError → 同一SHAの本番配備実行を照合できません。
期待した例外 ValueError → 同一SHAの本番配備実行を照合できません。
期待した例外 ValueError → 同一SHAの本番配備実行を照合できません。
期待した例外 ValueError → 同一SHAの本番配備実行を照合できません。
期待した例外 ValueError → 同じ本番実行・試行のG6成功が必要です。
期待した例外 ValueError → 同じ本番実行・試行のG6成功が必要です。
期待した例外 ValueError → 同じ本番実行・試行のG6成功が必要です。
期待した例外 ValueError → 本番関数版証跡の名前・試行・ダイジェストが一致しません。
期待した例外 ValueError → 本番関数版証跡の名前・試行・ダイジェストが一致しません。
期待した例外 ValueError → 本番関数版証跡の名前・試行・ダイジェストが一致しません。
期待した例外 ValueError → 本番関数版証跡の構成が一致しません。
期待した例外 ValueError → 本番G6の証跡に記録した実行番号・配備SHAが一致しません。
期待した例外 ValueError → 既存の共同互換性床が一致しません。配備を停止します。
期待した例外 ValueError → 有効な機能の共同床を消せません。
期待した例外 ValueError → 未活性のはずの機能が有効です。
```
