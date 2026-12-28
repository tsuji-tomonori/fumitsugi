# 二段階の公開承認で先行管理者を剥奪した場合は、最後の承認と公開を拒否する。

検査項目 `tests/test_governance.py::test_revoked_publication_approver`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L803 wiki.prior_voter("admin", draft, "other") → True
期待した例外 Problem → 承認者が変更されました。再提出してください。
L807 wiki.row("doc", draft["id"])["published"] is None → None is None
L808 wiki.row("rev", draft["draft"])["votes"] == ["other"] → ['other'] == ['other']
```
