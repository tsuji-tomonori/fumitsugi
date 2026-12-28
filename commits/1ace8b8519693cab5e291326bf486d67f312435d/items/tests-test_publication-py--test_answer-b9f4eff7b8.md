# 本文と質問が対応するときだけ版と節を付けて引用する。

検査項目 `tests/test_publication.py::test_answer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L198 extract("復旧手順", rank("復旧手順", sections))["citations"] == sections → [{'document':... '復旧手順', ...}] == [{'document':... '復旧手順', ...}]
L199 extract("復旧手順", [{**sections[0], "text": "交通費を申請。"}])["citations"] == [] → [] == []
L200 not rank("食堂", sections) → not []
L201 not rank("？", sections) → not []
```
