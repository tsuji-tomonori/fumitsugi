# 本文と質問が対応するときだけ版と節を付けて引用する。

検査項目 `tests/test_publication.py::test_answer`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L156 extract("復旧手順", rank("復旧手順", sections))["citations"] == sections → [{'document':... '復旧手順', ...}] == [{'document':... '復旧手順', ...}]
L157 extract("復旧手順", [{**sections[0], "text": "交通費を申請。"}])["citations"] == [] → [] == []
L158 not rank("食堂", sections) → not []
L159 not rank("？", sections) → not []
```
