# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 設定が更新されています。
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'db272566c2104e6fbf86acfb44817caf' in {'283dc54548e14905a63a93172b2e835f', 'db272566c2104e6fbf86acfb44817caf'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '678f3f9e7f874b339113a2d34464fa73' not in {'283dc54548e14905a63a93172b2e835f', 'db272566c2104e6fbf86acfb44817caf'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'db272566c2104e6fbf86acfb44817caf' not in {'0447ac45b81147e8a50216909ff84738', '283dc54548e14905a63a93172b2e835f'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '678f3f9e7f874b339113a2d34464fa73' in {'0447ac45b81147e8a50216909ff84738', '283dc54548e14905a63a93172b2e835f', '678f3f9e7f874b339113a2d34464fa73', 'db272566c2104e6fbf86acfb44817caf'}
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 登録済みの項目を選択してください。
```
