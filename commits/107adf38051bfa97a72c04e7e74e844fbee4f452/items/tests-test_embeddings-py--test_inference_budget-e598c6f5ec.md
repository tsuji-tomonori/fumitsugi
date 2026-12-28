# モデル呼出しを50節・3バッチに制限し、失敗と縮退を区別して送信文字数だけを記録する。

検査項目 `tests/test_embeddings.py::test_inference_budget`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L229 event.inference.characters == 561 * 50 and event.inference.batches == 3 → (28050 == (561 * 50) and 3 == 3)
L230 "内密" not in event.model_dump_json() and event.inference.version == "7" → ('内密' not in '{"inference...status":200}'
L231 calls[0].read_timeout == 7 and calls[0].retries["total_max_attempts"] == 1 → (7 == 7 and 1 == 1)
期待した例外 ValueError → 1回の推論は50節以内です。
L234 emit(Operation.INDEX, 500).inference.outcome == "失敗" → '\u5931\u6557' == '\u5931\u6557'
L236 embeddings.similar("質問", [], {"1": []}) == [] → [] == []
L237 emit(Operation.API, 200).inference.outcome == "縮退" → '\u7e2e\u9000' == '\u7e2e\u9000'
L238 emit(Operation.API, 200).inference is None → None is None
```
