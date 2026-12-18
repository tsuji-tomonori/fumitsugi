# 差戻し理由の上限はVoteから読み、承認では理由の入力を要求しない。

検査項目 `tests/architecture/test_portal.py::test_review_return_uses_vote_reason_length`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L315 (contract["model"], contract["attribute"]) == ("Vote", "reason") → ('Vote', 'reason') == ('Vote', 'reason')
L316 contract["maximum"] == text["maxLength"] → 200 == 200
L317 contract["accept"] is False and contract["required"] is True → (False is False and True is True)
L318 Vote(revision="draft", accept=True).reason is None → None is None
```
