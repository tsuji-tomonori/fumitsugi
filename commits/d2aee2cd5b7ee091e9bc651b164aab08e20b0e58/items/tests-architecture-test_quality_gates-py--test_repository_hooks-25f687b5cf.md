# 通常・浅い取得で部分ステージを検査し、mainの削除と履歴消失を送信前に拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_repository_hooks`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L431 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'false' == b'false'
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (1 == 0) == False
L416 (result.returncode == 0) == ok → (0 == 0) == True
L448 git(repo, "rev-parse", "HEAD").decode() == initial → 'c34b7272cc2b...de718bf36bffc' == 'c34b7272cc2b...de718bf36bffc'
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (1 == 0) == False
L416 (result.returncode == 0) == ok → (0 == 0) == True
L448 git(repo, "rev-parse", "HEAD").decode() == initial → 'c34b7272cc2b...de718bf36bffc' == 'c34b7272cc2b...de718bf36bffc'
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (1 == 0) == False
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L454 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'full' == b'full'
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L458 current == git(repo, "rev-parse", "HEAD") → b'ac5df5d547d...d0872ec432f8e' == b'ac5df5d547d...d0872ec432f8e'
L416 (result.returncode == 0) == ok → (1 == 0) == False
L416 (result.returncode == 0) == ok → (1 == 0) == False
L416 (result.returncode == 0) == ok → (0 == 0) == True
L470 git(bare, "rev-parse", "main") == current → b'ac5df5d547d...d0872ec432f8e' == b'ac5df5d547d...d0872ec432f8e'
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L431 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'true' == b'true'
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (1 == 0) == False
L416 (result.returncode == 0) == ok → (0 == 0) == True
L448 git(repo, "rev-parse", "HEAD").decode() == initial → 'ac5df5d547d9...d0872ec432f8e' == 'ac5df5d547d9...d0872ec432f8e'
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (1 == 0) == False
L416 (result.returncode == 0) == ok → (0 == 0) == True
L448 git(repo, "rev-parse", "HEAD").decode() == initial → 'ac5df5d547d9...d0872ec432f8e' == 'ac5df5d547d9...d0872ec432f8e'
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (1 == 0) == False
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L454 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'shallow' == b'shallow'
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L416 (result.returncode == 0) == ok → (0 == 0) == True
L458 current == git(repo, "rev-parse", "HEAD") → b'87c36a75ccc...194f0fe31a0b4' == b'87c36a75ccc...194f0fe31a0b4'
L416 (result.returncode == 0) == ok → (0 == 0) == True
L467 refusal.returncode != 0 and "履歴が不足".encode() in refusal.stderr → (1 != 0 and b'\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3' in b'main \xe3\x81\xae\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3\xe3\x81\x97\xe3\x81\xa6\xe3\x81\x84\xe...c\xe3\x83\x88\xe3\x82\x92 fetch \xe3\x81\x97\xe3\x81\xa6\xe3\x81\x8f\xe3\x81\xa0\xe3\x81\x95\xe3\x81\x84\xe3\x80\x82\n')
L416 (result.returncode == 0) == ok → (1 == 0) == False
L416 (result.returncode == 0) == ok → (1 == 0) == False
L416 (result.returncode == 0) == ok → (0 == 0) == True
L470 git(bare, "rev-parse", "main") == current → b'87c36a75ccc...194f0fe31a0b4' == b'87c36a75ccc...194f0fe31a0b4'
```
