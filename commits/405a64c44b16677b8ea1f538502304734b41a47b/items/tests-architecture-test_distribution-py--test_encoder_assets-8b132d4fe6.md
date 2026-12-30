# エンコーダーは固定したリビジョンのモデルと語彙を配布し、重みのハッシュを照合できる。

検査項目 `tests/architecture/test_distribution.py::test_encoder_assets`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L119 len({target for _, _, _, target, _ in assets}) == len(assets) → 2 == 2
L120 {"model.onnx", "tokenizer.json"} <= {target for _, _, _, target, _ in assets} → {'model.onnx', 'tokenizer.json'} <= {'model.onnx', 'tokenizer.json'}
L122 re.fullmatch(r"[0-9a-f]{7,40}", revision) → <re.Match object; span=(0, 7), match='1b41a27'>
L124 re.fullmatch(r"[0-9a-f]{64}", digest or "") → <re.Match object; span=(0, 64), match='bd07545fa4eb8e7765939536944da1138a7e61441d81633ad>
L122 re.fullmatch(r"[0-9a-f]{7,40}", revision) → <re.Match object; span=(0, 7), match='08c17d3'>
```
