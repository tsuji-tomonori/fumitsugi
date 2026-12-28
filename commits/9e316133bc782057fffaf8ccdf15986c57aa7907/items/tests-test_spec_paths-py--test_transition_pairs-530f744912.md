# 検証者は到達できるすべての連続二遷移を最短の初期化列で再生し、各段階の確定行と照合できる。

検査項目 `tests/test_spec_paths.py::test_transition_pairs`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L77 actual == expected → ['draft', 're...d', 'pending'] == ['draft', 're...d', 'pending']
L77 actual == expected → ['draft', 'released', 'draft'] == ['draft', 'released', 'draft']
L77 actual == expected → ['draft', 're...', 'released'] == ['draft', 're...', 'released']
L77 actual == expected → ['draft', 're...g', 'granted'] == ['draft', 're...g', 'granted']
L77 actual == expected → ['draft', 're...', 'returned'] == ['draft', 're...', 'returned']
L77 actual == expected → ['draft', 're...d', 'granted'] == ['draft', 're...d', 'granted']
L77 actual == expected → ['draft', 're...d', 'revoked'] == ['draft', 're...d', 'revoked']
L77 actual == expected → ['draft', 're...d', 'pending'] == ['draft', 're...d', 'pending']
L77 actual == expected → ['draft', 're...d', 'pending'] == ['draft', 're...d', 'pending']
L77 actual == expected → ['draft', 're...pending', ...] == ['draft', 're...pending', ...]
L77 actual == expected → ['draft', 're...pending', ...] == ['draft', 're...pending', ...]
L77 actual == expected → ['draft', 're...g', 'granted'] == ['draft', 're...g', 'granted']
L77 actual == expected → ['draft', 're...', 'returned'] == ['draft', 're...', 'returned']
L77 actual == expected → ['draft', 're...d', 'granted'] == ['draft', 're...d', 'granted']
L77 actual == expected → ['draft', 're...d', 'revoked'] == ['draft', 're...d', 'revoked']
L78 len(records) == len(spec.paths()) → 15 == 15
```
