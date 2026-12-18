# 閲覧差戻し理由は任意のまま、文字数はAccessVoteの定義に従う。

検査項目 `tests/architecture/test_portal.py::test_access_return_reason_uses_optional_api_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L358 (contract["model"], contract["attribute"]) == ("AccessVote", "reason") → ('AccessVote', 'reason') == ('AccessVote', 'reason')
L359 contract["maximum"] == text["maxLength"] → 200 == 200
L360 contract["required"] == ("reason" in model.get("required", [])) is False → ('reason' in ['expected', 'accept']) is False
L361 AccessVote(expected=1, accept=False).reason is None → None is None
```
