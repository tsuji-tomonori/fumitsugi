# 変異を検出したと判定するのは同一ケースで指定した業務上の検査式が失敗した場合に限る。

検査項目 `tests/architecture/test_quality_gates.py::test_mutation_judgement`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1112 (tmp_path / path).read_bytes() == path.read_bytes() → b'"""\xe5\x90...turn result\n' == b'"""\xe5\x90...turn result\n'
L1112 (tmp_path / path).read_bytes() == path.read_bytes() → b'"""\xe6\x9c...eturn CASES\n' == b'"""\xe6\x9c...eturn CASES\n'
L1112 (tmp_path / path).read_bytes() == path.read_bytes() → b'"""\xe5\x85...", 404),\n}\n' == b'"""\xe5\x85...", 404),\n}\n'
L1112 (tmp_path / path).read_bytes() == path.read_bytes() → b'"""\xe5\xae...le),\n    }\n' == b'"""\xe5\xae...le),\n    }\n'
L1114 (tmp_path / capacity).read_bytes() == capacity.read_bytes() → b'"""\xe5\x90...n    main()\n' == b'"""\xe5\x90...n    main()\n'
期待した例外 ValueError → 期待した検査式の失敗ではない
期待した例外 ValueError → 受入テストの不一致または未完了
期待した例外 ValueError → 期待した検査式の失敗ではない
期待した例外 ValueError → 変更前の検査に失敗
期待した例外 ValueError → 期待した検査式の失敗ではない
期待した例外 ValueError → 期待した検査式の失敗ではない
期待した例外 ValueError → 受入テストの不一致または未完了
期待した例外 ValueError → 受入テストの不一致または未完了
期待した例外 ValueError → 実行件数
L1135 failure.get("message").startswith("AssertionError: 別の失敗") → True
```
