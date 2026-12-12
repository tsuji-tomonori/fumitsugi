# 合成した実テンプレートから固定版・配備元を確かめ、不正な指定では合成を拒否する。

検査項目 `tests/architecture/test_infrastructure.py::test_infra_in_process`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L62 len(default.find_resources("AWS::Lambda::Version")) == 3 → 3 == 3
L68 len(pinned) == 1 and pinned[0]["Properties"]["FunctionVersion"] == "3" → (1 == 1 and '3' == '3'
L74 sources.count(source) == 3 → 3 == 3
期待した例外 ValueError → 関数の配備元SHAが不正です。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
期待した例外 ValueError → 切り戻す関数と公開済みの正の版番号を1組指定してください。
```
