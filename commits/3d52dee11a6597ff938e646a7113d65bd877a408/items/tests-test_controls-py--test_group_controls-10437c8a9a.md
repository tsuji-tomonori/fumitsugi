# 上位部署のリーダーとプロジェクト所属を照合し設定の競合を止める。

検査項目 `tests/test_controls.py::test_group_controls`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → 設定が更新されています。
期待した例外 Problem → 所属部署と種別は作成時に確定します。
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 親の種別を確認してください。
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → 自分をリーダーに含めてください。
期待した例外 Problem → この操作を行う権限がありません。
L75 all("leaders" not in g for g in wiki.groups()) → True
```
