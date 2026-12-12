# 署名できる担当でも自己承認と置き換わった草稿への判断は確定できない。

検査項目 `tests/test_publication.py::test_rejected_vote_state`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L261 code == expected → 403 == 403
L262 wiki.row("doc", newer["id"])["draft"] == newer["draft"] → '6323e6fad757...5388ebe2a569e' == '6323e6fad757...5388ebe2a569e'
L261 code == expected → 409 == 409
L262 wiki.row("doc", newer["id"])["draft"] == newer["draft"] → '6323e6fad757...5388ebe2a569e' == '6323e6fad757...5388ebe2a569e'
```
