# 通常・浅い取得で部分ステージを検査し、mainの削除と履歴消失を送信前に拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_repository_hooks`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1778 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'false' == b'false'
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (1 == 0) == False
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1795 git(repo, "rev-parse", "HEAD").decode() == initial → '07f17da7db88...de9e647df223c' == '07f17da7db88...de9e647df223c'
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (1 == 0) == False
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1795 git(repo, "rev-parse", "HEAD").decode() == initial → '07f17da7db88...de9e647df223c' == '07f17da7db88...de9e647df223c'
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (1 == 0) == False
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1801 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'full' == b'full'
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1805 current == git(repo, "rev-parse", "HEAD") → b'4a5d7355627...212cae902baac' == b'4a5d7355627...212cae902baac'
L1763 (result.returncode == 0) == ok → (1 == 0) == False
L1763 (result.returncode == 0) == ok → (1 == 0) == False
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1817 git(bare, "rev-parse", "main") == current → b'4a5d7355627...212cae902baac' == b'4a5d7355627...212cae902baac'
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1778 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'true' == b'true'
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (1 == 0) == False
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1795 git(repo, "rev-parse", "HEAD").decode() == initial → '4a5d7355627f...212cae902baac' == '4a5d7355627f...212cae902baac'
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (1 == 0) == False
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1795 git(repo, "rev-parse", "HEAD").decode() == initial → '4a5d7355627f...212cae902baac' == '4a5d7355627f...212cae902baac'
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (1 == 0) == False
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1801 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'shallow' == b'shallow'
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1805 current == git(repo, "rev-parse", "HEAD") → b'7de4565f6de...cb83d0a8e427e' == b'7de4565f6de...cb83d0a8e427e'
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1814 refusal.returncode != 0 and "履歴が不足".encode() in refusal.stderr → (1 != 0 and b'\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3' in b'main \xe3\x81\xae\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3\xe3\x81\x97\xe3\x81\xa6\xe3\x81\x84\xe...c\xe3\x83\x88\xe3\x82\x92 fetch \xe3\x81\x97\xe3\x81\xa6\xe3\x81\x8f\xe3\x81\xa0\xe3\x81\x95\xe3\x81\x84\xe3\x80\x82\n')
L1763 (result.returncode == 0) == ok → (1 == 0) == False
L1763 (result.returncode == 0) == ok → (1 == 0) == False
L1763 (result.returncode == 0) == ok → (0 == 0) == True
L1817 git(bare, "rev-parse", "main") == current → b'7de4565f6de...cb83d0a8e427e' == b'7de4565f6de...cb83d0a8e427e'
```
