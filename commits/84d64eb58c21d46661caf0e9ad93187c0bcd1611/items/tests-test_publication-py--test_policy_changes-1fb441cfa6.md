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
L169 wiki.groups() → [{'id': '1b18b32f9060428db730482c4fe7a7d5', 'generation': 1, 'kind': 'プロジェクト', 'name': 'プロジェクト', ...}, {'id': '62d90dd8a2c04a44b92d6304f971c3d2', 'kind': '部署', 'name': '部署', 'is_member': False, ...}]
期待した例外 Problem → 対象が見つかりません。
```
