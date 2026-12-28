# 通常・浅い取得で部分ステージを検査し、mainの削除と履歴消失を送信前に拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_repository_hooks`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1743 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'false' == b'false'
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (1 == 0) == False
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1760 git(repo, "rev-parse", "HEAD").decode() == initial → '61bcd2ade368...945145247bcfd' == '61bcd2ade368...945145247bcfd'
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (1 == 0) == False
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1760 git(repo, "rev-parse", "HEAD").decode() == initial → '61bcd2ade368...945145247bcfd' == '61bcd2ade368...945145247bcfd'
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (1 == 0) == False
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1766 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'full' == b'full'
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1770 current == git(repo, "rev-parse", "HEAD") → b'6744629cb5e...1826ca5715ae9' == b'6744629cb5e...1826ca5715ae9'
L1728 (result.returncode == 0) == ok → (1 == 0) == False
L1728 (result.returncode == 0) == ok → (1 == 0) == False
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1782 git(bare, "rev-parse", "main") == current → b'6744629cb5e...1826ca5715ae9' == b'6744629cb5e...1826ca5715ae9'
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1743 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'true' == b'true'
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (1 == 0) == False
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1760 git(repo, "rev-parse", "HEAD").decode() == initial → '6744629cb5e0...1826ca5715ae9' == '6744629cb5e0...1826ca5715ae9'
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (1 == 0) == False
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1760 git(repo, "rev-parse", "HEAD").decode() == initial → '6744629cb5e0...1826ca5715ae9' == '6744629cb5e0...1826ca5715ae9'
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (1 == 0) == False
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1766 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'shallow' == b'shallow'
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1770 current == git(repo, "rev-parse", "HEAD") → b'916a549b15a...cdd0ba24c2f52' == b'916a549b15a...cdd0ba24c2f52'
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1779 refusal.returncode != 0 and "履歴が不足".encode() in refusal.stderr → (1 != 0 and b'\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3' in b'main \xe3\x81\xae\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3\xe3\x81\x97\xe3\x81\xa6\xe3\x81\x84\xe...c\xe3\x83\x88\xe3\x82\x92 fetch \xe3\x81\x97\xe3\x81\xa6\xe3\x81\x8f\xe3\x81\xa0\xe3\x81\x95\xe3\x81\x84\xe3\x80\x82\n')
L1728 (result.returncode == 0) == ok → (1 == 0) == False
L1728 (result.returncode == 0) == ok → (1 == 0) == False
L1728 (result.returncode == 0) == ok → (0 == 0) == True
L1782 git(bare, "rev-parse", "main") == current → b'916a549b15a...cdd0ba24c2f52' == b'916a549b15a...cdd0ba24c2f52'
```
