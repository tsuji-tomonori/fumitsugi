# 署名できる担当でも自己承認と置き換わった草稿への判断は確定できない。

検査項目 `tests/test_publication.py::test_rejected_vote_state`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L312 code == expected → 403 == 403
L313 wiki.row("doc", newer["id"])["draft"] == newer["draft"] → 'e3ba8c0d63c9...ed2e5bb1a49f3' == 'e3ba8c0d63c9...ed2e5bb1a49f3'
L312 code == expected → 409 == 409
L313 wiki.row("doc", newer["id"])["draft"] == newer["draft"] → 'e3ba8c0d63c9...ed2e5bb1a49f3' == 'e3ba8c0d63c9...ed2e5bb1a49f3'
```
