# 通常・浅い取得で部分ステージを検査し、mainの削除と履歴消失を送信前に拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_repository_hooks`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L439 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'false' == b'false'
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (1 == 0) == False
L424 (result.returncode == 0) == ok → (0 == 0) == True
L456 git(repo, "rev-parse", "HEAD").decode() == initial → '842edb1408b7...94530230d44a5' == '842edb1408b7...94530230d44a5'
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (1 == 0) == False
L424 (result.returncode == 0) == ok → (0 == 0) == True
L456 git(repo, "rev-parse", "HEAD").decode() == initial → '842edb1408b7...94530230d44a5' == '842edb1408b7...94530230d44a5'
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (1 == 0) == False
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L462 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'full' == b'full'
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L466 current == git(repo, "rev-parse", "HEAD") → b'acb39846b69...0f4946ff1532e' == b'acb39846b69...0f4946ff1532e'
L424 (result.returncode == 0) == ok → (1 == 0) == False
L424 (result.returncode == 0) == ok → (1 == 0) == False
L424 (result.returncode == 0) == ok → (0 == 0) == True
L478 git(bare, "rev-parse", "main") == current → b'acb39846b69...0f4946ff1532e' == b'acb39846b69...0f4946ff1532e'
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L439 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'true' == b'true'
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (1 == 0) == False
L424 (result.returncode == 0) == ok → (0 == 0) == True
L456 git(repo, "rev-parse", "HEAD").decode() == initial → 'acb39846b695...0f4946ff1532e' == 'acb39846b695...0f4946ff1532e'
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (1 == 0) == False
L424 (result.returncode == 0) == ok → (0 == 0) == True
L456 git(repo, "rev-parse", "HEAD").decode() == initial → 'acb39846b695...0f4946ff1532e' == 'acb39846b695...0f4946ff1532e'
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (1 == 0) == False
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L462 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'shallow' == b'shallow'
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L424 (result.returncode == 0) == ok → (0 == 0) == True
L466 current == git(repo, "rev-parse", "HEAD") → b'bac532fcf63...dbefd49b41bfc' == b'bac532fcf63...dbefd49b41bfc'
L424 (result.returncode == 0) == ok → (0 == 0) == True
L475 refusal.returncode != 0 and "履歴が不足".encode() in refusal.stderr → (1 != 0 and b'\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3' in b'main \xe3\x81\xae\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3\xe3\x81\x97\xe3\x81\xa6\xe3\x81\x84\xe...c\xe3\x83\x88\xe3\x82\x92 fetch \xe3\x81\x97\xe3\x81\xa6\xe3\x81\x8f\xe3\x81\xa0\xe3\x81\x95\xe3\x81\x84\xe3\x80\x82\n')
L424 (result.returncode == 0) == ok → (1 == 0) == False
L424 (result.returncode == 0) == ok → (1 == 0) == False
L424 (result.returncode == 0) == ok → (0 == 0) == True
L478 git(bare, "rev-parse", "main") == current → b'bac532fcf63...dbefd49b41bfc' == b'bac532fcf63...dbefd49b41bfc'
```
