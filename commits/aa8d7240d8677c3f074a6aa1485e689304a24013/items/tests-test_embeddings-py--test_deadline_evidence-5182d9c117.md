# 期限の質問には関連する見出しで一つに定まる原文を示し、候補が複数なら断定しない。

検査項目 `tests/test_embeddings.py::test_deadline_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L81 extract(q, rank(q, [source])) == {"answer": source["text"], "citations": [source], "status": "引用"} → {'answer': '帰...status': '引用'} == {'answer': '帰...status': '引用'}
L82 extract(q, [source | {"text": "精算の期限は個別に確認してください。"}])["answer"] != source["text"] → '閲覧できる公開文書から回答の根拠を確認できませんでした。' != '帰着後5営業日以内'
L83 extract(q, [source | {"text": "仮締めは3営業日以内。確定は5営業日以内。"}])["citations"] == [] → [] == []
L84 extract(q, [source | {"title": "福利厚生", "heading": "会場案内"}])["citations"] == [] → [] == []
```
