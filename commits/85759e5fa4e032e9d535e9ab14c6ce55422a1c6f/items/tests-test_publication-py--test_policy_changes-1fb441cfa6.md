# 上位方針の追加後は旧経路の承認を止め、現在の設定で再提出する。

検査項目 `tests/test_publication.py::test_policy_changes`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
期待した例外 Problem → 承認経路が変わりました。新版を提出してください。
L168 wiki.listing(True)[0]["pending"] → True
L169 wiki.groups() → [{'id': '0b3da5afb89241838618eaebef81a2f0', 'generation': 1, 'kind': 'プロジェクト', 'name': 'プロジェクト', ...}, {'id': '32b034e0929b4f8ebca4390e378374e3', 'kind': '部署', 'name': '部署'}]
期待した例外 Problem → 対象が見つかりません。
```
