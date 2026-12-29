# 実配布モデルの順位・原本引用・異版の縮退を同一ソースの証跡で検査し、欠落や異なるモデルの未検証を拒む。

検査項目 `tests/architecture/test_distribution.py::test_encoder_journey_evidence_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1997 validate_report(ROOT, probe, source) → True
期待した例外 ValueError → 検索の実モデル・実行元・呼出し証跡が一致しません。
期待した例外 ValueError → 検索の実モデル・実行元・呼出し証跡が一致しません。
期待した例外 ValueError → 検索の実モデル・実行元・呼出し証跡が一致しません。
期待した例外 ValueError → 検索の実モデル・実行元・呼出し証跡が一致しません。
期待した例外 ValueError → 検索の実モデル・実行元・呼出し証跡が一致しません。
期待した例外 ValueError → 検索の実モデル・実行元・呼出し証跡が一致しません。
期待した例外 ValueError → 検索の順位・引用・互換性の受入条件が一致しません。
期待した例外 ValueError → 検索の順位・引用・互換性の受入条件が一致しません。
期待した例外 ValueError → 検索の順位・引用・互換性の受入条件が一致しません。
期待した例外 ValueError → 検索の順位・引用・互換性の受入条件が一致しません。
期待した例外 ValueError → 検索の順位・引用・互換性の受入条件が一致しません。
L2016 all(re.fullmatch(r"[0-9a-f]{64}", digest) for _, _, _, _, digest in build_encoder.ASSETS) → True
L2021 len(scripts) == 1 → 1 == 1
L2023 script.index("build_encoder") < script.index("tests/encoder_tools_runner.py") → 154 < 191
L2025 (
        runner.index("subprocess.run(")
        < runner.index("encoder_journey.main(")
        < runner.index("encoder_unit.main(")
    ) → 5768 < 5820
L2030 "distribution-core" in jobs["distribution"]["needs"] → 'distribution-core' in ['distribution-core', 'native-browser']
L2031 "distribution" in jobs["reports"]["needs"] → 'distribution' in ['acceptance', 'distribution', 'scale', 'architecture', 'replay', 'references', ...]
```
