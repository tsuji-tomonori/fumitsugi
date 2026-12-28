# 検証者は共通の誤りと片側だけの誤りを判別し、実測の転記・副作用確認の削除・常成功への置換を拒否できる。

検査項目 `tests/architecture/test_decision_space.py::test_decision_examples`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L90 valid["pending"] == ["r5"] and valid["writes"]["outbox"] == 1 → (['r5'] == ['r5']
L92 failed["writes"] == {} and failed["pending"] == [] → ({} == {}
L93 examples.difference("publish", point, valid, 200, valid) is None → None is None
L101 row["source"] == label → '\u30e2\u30c7...b\u306e\u307f' == '\u30e2\u30c7...b\u306e\u307f'
L102 row["input"] == point and row["operation"] == "publish" and "PUB-001" in row["claims"] → ({'role': 'app...e': 'current'} == {'role': 'app...e': 'current'}
L103 row["assertion"] and row["expected"] == valid and row["actual"] == actual → ("actual['status'] == expected['status'] == case['status']" and {'status': 20...', '承認'], ...} == {'status': 20...', '承認'], ...}
L101 row["source"] == label → '\u5b9f\u88c5\u306e\u307f' == '\u5b9f\u88c5\u306e\u307f'
L102 row["input"] == point and row["operation"] == "publish" and "PUB-001" in row["claims"] → ({'role': 'app...e': 'current'} == {'role': 'app...e': 'current'}
L103 row["assertion"] and row["expected"] == valid and row["actual"] == actual → ('actual == expected' and {'status': 20...', '承認'], ...} == {'status': 20...', '承認'], ...}
L101 row["source"] == label → '\u4e21\u65b9' == '\u4e21\u65b9'
L102 row["input"] == point and row["operation"] == "publish" and "PUB-001" in row["claims"] → ({'role': 'app...e': 'current'} == {'role': 'app...e': 'current'}
L103 row["assertion"] and row["expected"] == valid and row["actual"] == actual → ('actual == expected' and {'status': 20...', '承認'], ...} == {'status': 20...', '承認'], ...}
L101 row["source"] == label → '\u5b9f\u88c5\u306e\u307f' == '\u5b9f\u88c5\u306e\u307f'
L102 row["input"] == point and row["operation"] == "publish" and "PUB-001" in row["claims"] → ({'role': 'app...e': 'current'} == {'role': 'app...e': 'current'}
L103 row["assertion"] and row["expected"] == valid and row["actual"] == actual → ('actual == expected' and {'status': 20...', '承認'], ...} == {'status': 20...', '承認'], ...}
期待した例外 ValueError → 差し替えた期待値です。publish {'role': 'approver', 'sequence': 0, 'revision': 0, 'route': 'current'}
期待した例外 ValueError → 期待値を実装・モデルから導出できません。
L117 start in test → 'expected = examples.expected(operation, point)' in '"""判定表を参照せずに合成環境を組み立て、永続化まで実行する。"""\n\nimport hashlib\nimport json\nfrom collections import Counter\n\nimport pytest\...end(\n        ("decision_cases", json.dumps([operation, records], ensure_ascii=False, separators=(",", ":")))\n    )\n'
期待した例外 ValueError → 実測値の転記、業務分岐の共有または必須検査式の欠落です。
L117 start in test → 'expected = examples.expected(operation, point)' in '"""判定表を参照せずに合成環境を組み立て、永続化まで実行する。"""\n\nimport hashlib\nimport json\nfrom collections import Counter\n\nimport pytest\...end(\n        ("decision_cases", json.dumps([operation, records], ensure_ascii=False, separators=(",", ":")))\n    )\n'
期待した例外 ValueError → 実測値の転記、業務分岐の共有または必須検査式の欠落です。
L117 start in test → 'assert not mismatch, mismatch' in '"""判定表を参照せずに合成環境を組み立て、永続化まで実行する。"""\n\nimport hashlib\nimport json\nfrom collections import Counter\n\nimport pytest\...end(\n        ("decision_cases", json.dumps([operation, records], ensure_ascii=False, separators=(",", ":")))\n    )\n'
期待した例外 ValueError → 早期終了または条件による観測の迂回です。
L117 start in test → 'assert actual["writes"] == expected["writes"]' in '"""判定表を参照せずに合成環境を組み立て、永続化まで実行する。"""\n\nimport hashlib\nimport json\nfrom collections import Counter\n\nimport pytest\...end(\n        ("decision_cases", json.dumps([operation, records], ensure_ascii=False, separators=(",", ":")))\n    )\n'
期待した例外 ValueError → 実測値の転記、業務分岐の共有または必須検査式の欠落です。
L117 start in test → 'assert actual["pending"] == expected["pending"]' in '"""判定表を参照せずに合成環境を組み立て、永続化まで実行する。"""\n\nimport hashlib\nimport json\nfrom collections import Counter\n\nimport pytest\...end(\n        ("decision_cases", json.dumps([operation, records], ensure_ascii=False, separators=(",", ":")))\n    )\n'
期待した例外 ValueError → 実測値の転記、業務分岐の共有または必須検査式の欠落です。
L117 start in test → 'execute(wiki, operation, point)\n    except' in '"""判定表を参照せずに合成環境を組み立て、永続化まで実行する。"""\n\nimport hashlib\nimport json\nfrom collections import Counter\n\nimport pytest\...end(\n        ("decision_cases", json.dumps([operation, records], ensure_ascii=False, separators=(",", ":")))\n    )\n'
期待した例外 ValueError → 実行経路の置換または常成功の代替です。
L123 model["source"] == graph["source"] and model["attempt"] == 2 → ({'run': '3', ...aaaaaaaaaaaa'} == {'sha': 'aaaa...', 'run': '3'}
L124 sum(v["verified"] for v in model["tables"].values()) == 930 → 930 == 930
L125 "930 件" in (tmp_path / "decision-space.md").read_text() → '930 件' in '# 判定表と独立した業務例\n\n対象版 `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa`\u3000実行 3\u3000試行 2\n\n入力 930 件。未分類・未決・矛盾・到達不能・実測との差分...たは破損（409）\u3000`{"mode": "display", "proof": "unknown"}`\n- 旧申請（409）\u3000`{"mode": "approve", "proof": "legacy"}`\n\n'
L126 model["tables"]["publish"]["case"].endswith("[publish]") → True
期待した例外 ValueError → 判定表と主張・実行ケースの分母が一致しません。
期待した例外 ValueError → 業務例の実測・検査位置が欠落しています。publish
期待した例外 ValueError → 入力と規則の判定が異なります。publish {}
期待した例外 ValueError → 入力と規則の判定が異なります。publish {'role': 'owner', 'sequence': -1, 'revision': -1, 'route': 'current'}
期待した例外 ValueError → 業務例とモデル・実装の差分です。{'operation': 'publish', 'claims': ['PUB-001', 'PUB-002', 'PUB-007'], 'input': {'role': 'owner', 'sequence': -1, 'revision': -1, 'route': 'current'}, 'expected': {'status': 409, 'resul
```
