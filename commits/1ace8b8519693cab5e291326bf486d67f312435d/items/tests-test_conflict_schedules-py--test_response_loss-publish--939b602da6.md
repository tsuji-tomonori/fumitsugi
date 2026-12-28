# 決定者は承認確定後に応答が届かなくても同じ内容の再送で監査・通知・世代を増やさない。

検査項目 `tests/test_conflict_schedules.py::test_response_loss[publish]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L46 record["events"][-1] == ["resend", "reject-409"] → ['resend', 'reject-409'] == ['resend', 'reject-409']
L47 record["events"][3:5] == [["original", "commit"], ["original", "lost"]] → [['original',...nal', 'lost']] == [['original',...nal', 'lost']]
L48 not record["duplicate"] → not False
L49 model.validate("lost-" + kind, False, record) == model.outcome("lost-" + kind, False) → {'events': [[...]], ...}, ...} == {'events': [[... 1, ...}, ...}
```
