# 型付き要求から全条件を復元し、重複、複合、空の観測点と理由のない廃止を検出する。

検査項目 `tests/architecture/test_quality_gates.py::test_requirement_catalog`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2930 read_catalog(CATALOG.read_text()) == catalog() → {'PUB': {'goa...作', ...}, ...} == {'PUB': {'goa...作', ...}, ...}
L2932 all(row.actor and row.term and row.prerequisite for row in REGISTRY) → True
L2945 retired["PUB"]["retired"] == {"PUB-001": {"reason": "承認の用語を更新", "alternative": "PUB-999"}} → {'PUB-001': {...': 'PUB-999'}} == {'PUB-001': {...': 'PUB-999'}}
L2946 read_catalog(json.dumps(retired)) == retired → {'PUB': {'goa...を読者に示す', ...}} == {'PUB': {'goa...を読者に示す', ...}}
期待した例外 ValueError → 重複または空の業務目的です。
L2952 updated[first.key][field] == "変更した定義" → '\u5909\u66f4...f\u5b9a\u7fa9' == '\u5909\u66f4...f\u5b9a\u7fa9'
期待した例外 ValueError → PR本文に「受入変更理由：」と変更内容の根拠を記載してください。
L2952 updated[first.key][field] == "変更した定義" → '\u5909\u66f4...f\u5b9a\u7fa9' == '\u5909\u66f4...f\u5b9a\u7fa9'
期待した例外 ValueError → PR本文に「受入変更理由：」と変更内容の根拠を記載してください。
L2952 updated[first.key][field] == "変更した定義" → '\u5909\u66f4...f\u5b9a\u7fa9' == '\u5909\u66f4...f\u5b9a\u7fa9'
期待した例外 ValueError → PR本文に「受入変更理由：」と変更内容の根拠を記載してください。
L2952 updated[first.key][field] == "変更した定義" → '\u5909\u66f4...f\u5b9a\u7fa9' == '\u5909\u66f4...f\u5b9a\u7fa9'
期待した例外 ValueError → PR本文に「受入変更理由：」と変更内容の根拠を記載してください。
期待した例外 ValueError → 条件IDの重複または観測点の不足です。
期待した例外 ValueError → 条件IDの重複または観測点の不足です。
期待した例外 ValueError → 廃止理由と代替条件が必要です。
期待した例外 ValueError → 空・重複・複合の受入条件です。
期待した例外 ValueError → 空・重複・複合の受入条件です。
```
