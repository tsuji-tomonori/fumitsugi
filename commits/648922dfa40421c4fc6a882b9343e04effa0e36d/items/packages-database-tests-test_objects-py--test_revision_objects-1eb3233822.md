# 本文と添付を版ごとに一度だけ書き、既存の原本を守り読込エラーでも応答を閉じる。

検査項目 `packages/database/tests/test_objects.py::test_revision_objects`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_revision_objects0/one'
L21 local.read("one") == payload → {'sections': ...ta': 'YWJj'}]} == {'sections': ...ta': 'YWJj'}]}
L22 local.read("two") == {"text": "次版"} → {'text': '次版'} == {'text': '次版'}
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: '/tmp/pytest-of-runner/pytest-0/test_revision_objects0/unknown'
L30 create.call_args.args == ("s3",) → ('s3',) == ('s3',)
L32 (config.connect_timeout, config.read_timeout, config.retries) == (2, 4, {"total_max_attempts": 1}) → (2, 4, {'tota...attempts': 1}) == (2, 4, {'tota...attempts': 1})
期待した例外 JSONDecodeError → Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
L41 stream.closed → True
```
