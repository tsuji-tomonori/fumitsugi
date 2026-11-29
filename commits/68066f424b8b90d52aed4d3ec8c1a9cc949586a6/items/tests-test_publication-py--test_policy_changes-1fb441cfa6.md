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
L169 wiki.groups() → [{'id': '64b571e5469647c38eafc1128ace4f63', 'generation': 1, 'kind': 'プロジェクト', 'name': 'プロジェクト', ...}, {'id': '69662e2bea5b46389b5a2c756b5f54bd', 'kind': '部署', 'name': '部署'}]
期待した例外 Problem → 対象が見つかりません。
```
