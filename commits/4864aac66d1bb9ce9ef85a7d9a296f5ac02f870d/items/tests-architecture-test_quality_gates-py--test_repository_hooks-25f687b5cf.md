# 通常・浅い取得で部分ステージを検査し、mainの削除と履歴消失を送信前に拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_repository_hooks`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L727 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'false' == b'false'
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (1 == 0) == False
L712 (result.returncode == 0) == ok → (0 == 0) == True
L744 git(repo, "rev-parse", "HEAD").decode() == initial → '243c0f073673...7f9c35e2ed6f5' == '243c0f073673...7f9c35e2ed6f5'
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (1 == 0) == False
L712 (result.returncode == 0) == ok → (0 == 0) == True
L744 git(repo, "rev-parse", "HEAD").decode() == initial → '243c0f073673...7f9c35e2ed6f5' == '243c0f073673...7f9c35e2ed6f5'
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (1 == 0) == False
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L750 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'full' == b'full'
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L754 current == git(repo, "rev-parse", "HEAD") → b'43967496600...5ebe30e7a9127' == b'43967496600...5ebe30e7a9127'
L712 (result.returncode == 0) == ok → (1 == 0) == False
L712 (result.returncode == 0) == ok → (1 == 0) == False
L712 (result.returncode == 0) == ok → (0 == 0) == True
L766 git(bare, "rev-parse", "main") == current → b'43967496600...5ebe30e7a9127' == b'43967496600...5ebe30e7a9127'
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L727 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'true' == b'true'
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (1 == 0) == False
L712 (result.returncode == 0) == ok → (0 == 0) == True
L744 git(repo, "rev-parse", "HEAD").decode() == initial → '43967496600b...5ebe30e7a9127' == '43967496600b...5ebe30e7a9127'
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (1 == 0) == False
L712 (result.returncode == 0) == ok → (0 == 0) == True
L744 git(repo, "rev-parse", "HEAD").decode() == initial → '43967496600b...5ebe30e7a9127' == '43967496600b...5ebe30e7a9127'
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (1 == 0) == False
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L750 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'shallow' == b'shallow'
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L712 (result.returncode == 0) == ok → (0 == 0) == True
L754 current == git(repo, "rev-parse", "HEAD") → b'9423b96ca0a...8bf7fa40ac649' == b'9423b96ca0a...8bf7fa40ac649'
L712 (result.returncode == 0) == ok → (0 == 0) == True
L763 refusal.returncode != 0 and "履歴が不足".encode() in refusal.stderr → (1 != 0 and b'\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3' in b'main \xe3\x81\xae\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3\xe3\x81\x97\xe3\x81\xa6\xe3\x81\x84\xe...c\xe3\x83\x88\xe3\x82\x92 fetch \xe3\x81\x97\xe3\x81\xa6\xe3\x81\x8f\xe3\x81\xa0\xe3\x81\x95\xe3\x81\x84\xe3\x80\x82\n')
L712 (result.returncode == 0) == ok → (1 == 0) == False
L712 (result.returncode == 0) == ok → (1 == 0) == False
L712 (result.returncode == 0) == ok → (0 == 0) == True
L766 git(bare, "rev-parse", "main") == current → b'9423b96ca0a...8bf7fa40ac649' == b'9423b96ca0a...8bf7fa40ac649'
```
