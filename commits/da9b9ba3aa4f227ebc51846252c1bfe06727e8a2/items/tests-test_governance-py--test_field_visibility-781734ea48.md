# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '22d65e193eef4e3c9ac98f84f59cad27' in {'22d65e193eef4e3c9ac98f84f59cad27', 'd53572ee5e3443358a6c23ff6eb2f7cc'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '32d57374f5bd43248829eadf1e3deaca' not in {'22d65e193eef4e3c9ac98f84f59cad27', 'd53572ee5e3443358a6c23ff6eb2f7cc'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '22d65e193eef4e3c9ac98f84f59cad27' not in {'4a2f26f9cf5c46bdbe4765177606c7ff', 'd53572ee5e3443358a6c23ff6eb2f7cc'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '32d57374f5bd43248829eadf1e3deaca' in {'22d65e193eef4e3c9ac98f84f59cad27', '32d57374f5bd43248829eadf1e3deaca', '4a2f26f9cf5c46bdbe4765177606c7ff', 'd53572ee5e3443358a6c23ff6eb2f7cc'}
```
