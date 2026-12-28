# 通常・浅い取得で部分ステージを検査し、mainの削除と履歴消失を送信前に拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_repository_hooks`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1757 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'false' == b'false'
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (1 == 0) == False
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1774 git(repo, "rev-parse", "HEAD").decode() == initial → '09e7e73c1c40...d0489e470b00a' == '09e7e73c1c40...d0489e470b00a'
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (1 == 0) == False
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1774 git(repo, "rev-parse", "HEAD").decode() == initial → '09e7e73c1c40...d0489e470b00a' == '09e7e73c1c40...d0489e470b00a'
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (1 == 0) == False
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1780 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'full' == b'full'
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1784 current == git(repo, "rev-parse", "HEAD") → b'd76cf1ccdea...69b52d92da711' == b'd76cf1ccdea...69b52d92da711'
L1742 (result.returncode == 0) == ok → (1 == 0) == False
L1742 (result.returncode == 0) == ok → (1 == 0) == False
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1796 git(bare, "rev-parse", "main") == current → b'd76cf1ccdea...69b52d92da711' == b'd76cf1ccdea...69b52d92da711'
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1757 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'true' == b'true'
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (1 == 0) == False
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1774 git(repo, "rev-parse", "HEAD").decode() == initial → 'd76cf1ccdead...69b52d92da711' == 'd76cf1ccdead...69b52d92da711'
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (1 == 0) == False
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1774 git(repo, "rev-parse", "HEAD").decode() == initial → 'd76cf1ccdead...69b52d92da711' == 'd76cf1ccdead...69b52d92da711'
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (1 == 0) == False
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1780 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'shallow' == b'shallow'
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1784 current == git(repo, "rev-parse", "HEAD") → b'2342fb8da72...62ae323c74bd2' == b'2342fb8da72...62ae323c74bd2'
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1793 refusal.returncode != 0 and "履歴が不足".encode() in refusal.stderr → (1 != 0 and b'\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3' in b'main \xe3\x81\xae\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3\xe3\x81\x97\xe3\x81\xa6\xe3\x81\x84\xe...c\xe3\x83\x88\xe3\x82\x92 fetch \xe3\x81\x97\xe3\x81\xa6\xe3\x81\x8f\xe3\x81\xa0\xe3\x81\x95\xe3\x81\x84\xe3\x80\x82\n')
L1742 (result.returncode == 0) == ok → (1 == 0) == False
L1742 (result.returncode == 0) == ok → (1 == 0) == False
L1742 (result.returncode == 0) == ok → (0 == 0) == True
L1796 git(bare, "rev-parse", "main") == current → b'2342fb8da72...62ae323c74bd2' == b'2342fb8da72...62ae323c74bd2'
```
