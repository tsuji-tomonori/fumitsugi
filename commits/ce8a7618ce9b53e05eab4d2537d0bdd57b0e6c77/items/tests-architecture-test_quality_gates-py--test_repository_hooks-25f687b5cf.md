# 通常・浅い取得で部分ステージを検査し、mainの削除と履歴消失を送信前に拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_repository_hooks`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L490 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'false' == b'false'
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (1 == 0) == False
L475 (result.returncode == 0) == ok → (0 == 0) == True
L507 git(repo, "rev-parse", "HEAD").decode() == initial → '29b73f41a882...7ccb5cf808b11' == '29b73f41a882...7ccb5cf808b11'
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (1 == 0) == False
L475 (result.returncode == 0) == ok → (0 == 0) == True
L507 git(repo, "rev-parse", "HEAD").decode() == initial → '29b73f41a882...7ccb5cf808b11' == '29b73f41a882...7ccb5cf808b11'
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (1 == 0) == False
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L513 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'full' == b'full'
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L517 current == git(repo, "rev-parse", "HEAD") → b'b7207bb2403...2fb45af436595' == b'b7207bb2403...2fb45af436595'
L475 (result.returncode == 0) == ok → (1 == 0) == False
L475 (result.returncode == 0) == ok → (1 == 0) == False
L475 (result.returncode == 0) == ok → (0 == 0) == True
L529 git(bare, "rev-parse", "main") == current → b'b7207bb2403...2fb45af436595' == b'b7207bb2403...2fb45af436595'
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L490 git(repo, "rev-parse", "--is-shallow-repository") == (b"true" if depth == "shallow" else b"false") → b'true' == b'true'
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (1 == 0) == False
L475 (result.returncode == 0) == ok → (0 == 0) == True
L507 git(repo, "rev-parse", "HEAD").decode() == initial → 'b7207bb2403c...2fb45af436595' == 'b7207bb2403c...2fb45af436595'
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (1 == 0) == False
L475 (result.returncode == 0) == ok → (0 == 0) == True
L507 git(repo, "rev-parse", "HEAD").decode() == initial → 'b7207bb2403c...2fb45af436595' == 'b7207bb2403c...2fb45af436595'
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (1 == 0) == False
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L513 git(repo, "show", "HEAD:example.txt") == depth.encode() → b'shallow' == b'shallow'
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L475 (result.returncode == 0) == ok → (0 == 0) == True
L517 current == git(repo, "rev-parse", "HEAD") → b'00f6d354934...d53b39c301603' == b'00f6d354934...d53b39c301603'
L475 (result.returncode == 0) == ok → (0 == 0) == True
L526 refusal.returncode != 0 and "履歴が不足".encode() in refusal.stderr → (1 != 0 and b'\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3' in b'main \xe3\x81\xae\xe5\xb1\xa5\xe6\xad\xb4\xe3\x81\x8c\xe4\xb8\x8d\xe8\xb6\xb3\xe3\x81\x97\xe3\x81\xa6\xe3\x81\x84\xe...c\xe3\x83\x88\xe3\x82\x92 fetch \xe3\x81\x97\xe3\x81\xa6\xe3\x81\x8f\xe3\x81\xa0\xe3\x81\x95\xe3\x81\x84\xe3\x80\x82\n')
L475 (result.returncode == 0) == ok → (1 == 0) == False
L475 (result.returncode == 0) == ok → (1 == 0) == False
L475 (result.returncode == 0) == ok → (0 == 0) == True
L529 git(bare, "rev-parse", "main") == current → b'00f6d354934...d53b39c301603' == b'00f6d354934...d53b39c301603'
```
