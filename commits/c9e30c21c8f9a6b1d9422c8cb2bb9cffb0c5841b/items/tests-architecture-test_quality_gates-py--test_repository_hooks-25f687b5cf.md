# 通常・浅い取得で部分ステージを検査し、mainの削除と履歴消失を送信前に拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_repository_hooks`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L577 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'false' == b'false'
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (1 == 0) == False
L562 (result.returncode == 0) == ok → (0 == 0) == True
L594 git(repo, "rev-parse", "HEAD").decode() == initial → '568a96b9c6c7...6f453b607b1f3' == '568a96b9c6c7...6f453b607b1f3'
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (1 == 0) == False
L562 (result.returncode == 0) == ok → (0 == 0) == True
L594 git(repo, "rev-parse", "HEAD").decode() == initial → '568a96b9c6c7...6f453b607b1f3' == '568a96b9c6c7...6f453b607b1f3'
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (1 == 0) == False
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L600 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'full' == b'full'
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L604 current == git(repo, "rev-parse", "HEAD") → b'd5249914d3b...f5d37331ca4f1' == b'd5249914d3b...f5d37331ca4f1'
L562 (result.returncode == 0) == ok → (1 == 0) == False
L562 (result.returncode == 0) == ok → (1 == 0) == False
L562 (result.returncode == 0) == ok → (0 == 0) == True
L616 git(bare, "rev-parse", "main") == current → b'd5249914d3b...f5d37331ca4f1' == b'd5249914d3b...f5d37331ca4f1'
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L577 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'true' == b'true'
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (1 == 0) == False
L562 (result.returncode == 0) == ok → (0 == 0) == True
L594 git(repo, "rev-parse", "HEAD").decode() == initial → 'd5249914d3bc...f5d37331ca4f1' == 'd5249914d3bc...f5d37331ca4f1'
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (1 == 0) == False
L562 (result.returncode == 0) == ok → (0 == 0) == True
L594 git(repo, "rev-parse", "HEAD").decode() == initial → 'd5249914d3bc...f5d37331ca4f1' == 'd5249914d3bc...f5d37331ca4f1'
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (1 == 0) == False
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L600 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'shallow' == b'shallow'
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L562 (result.returncode == 0) == ok → (0 == 0) == True
L604 current == git(repo, "rev-parse", "HEAD") → b'a1c9662e148...e92153750e3c5' == b'a1c9662e148...e92153750e3c5'
L562 (result.returncode == 0) == ok → (0 == 0) == True
L613 refusal.returncode != 0 and "履歴が不足".encode() in refusal.stderr → (1 != 0 and b'\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3' in b'main \xe3\x81\xae\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3\xe3\x81\x97\xe3\x81\xa6\xe3\x81\x84\xe...c\xe3\x83\x88\xe3\x82\x92 fetch \xe3\x81\x97\xe3\x81\xa6\xe3\x81\x8f\xe3\x81\xa0\xe3\x81\x95\xe3\x81\x84\xe3\x80\x82\n')
L562 (result.returncode == 0) == ok → (1 == 0) == False
L562 (result.returncode == 0) == ok → (1 == 0) == False
L562 (result.returncode == 0) == ok → (0 == 0) == True
L616 git(bare, "rev-parse", "main") == current → b'a1c9662e148...e92153750e3c5' == b'a1c9662e148...e92153750e3c5'
```
