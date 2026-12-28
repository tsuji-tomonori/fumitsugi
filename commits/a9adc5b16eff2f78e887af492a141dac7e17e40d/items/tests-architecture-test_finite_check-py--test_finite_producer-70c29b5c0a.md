# 検証者は実行版、試行、コマンド、型検査、ログ、名前付き実行と実装の確定順を再照合できる。

検査項目 `tests/architecture/test_finite_check.py::test_finite_producer`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L157 check.command(sys.executable, ["-V"], tmp_path)["code"] == 0 → 0 == 0
L164 check.command("quint", [], tmp_path)["code"] == 124 → 124 == 124
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L60 (directory / args[1]).is_file() → True
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L65 check.read(directory / "config.json") == check.CONFIG → {'workers': '...e': '-Xss12m'} == {'workers': '...e': '-Xss12m'}
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L60 (directory / args[1]).is_file() → True
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L65 check.read(directory / "config.json") == check.CONFIG → {'workers': '...e': '-Xss12m'} == {'workers': '...e': '-Xss12m'}
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L60 (directory / args[1]).is_file() → True
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L65 check.read(directory / "config.json") == check.CONFIG → {'workers': '...e': '-Xss12m'} == {'workers': '...e': '-Xss12m'}
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L60 (directory / args[1]).is_file() → True
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L65 check.read(directory / "config.json") == check.CONFIG → {'workers': '...e': '-Xss12m'} == {'workers': '...e': '-Xss12m'}
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L60 (directory / args[1]).is_file() → True
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L65 check.read(directory / "config.json") == check.CONFIG → {'workers': '...e': '-Xss12m'} == {'workers': '...e': '-Xss12m'}
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L60 (directory / args[1]).is_file() → True
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L65 check.read(directory / "config.json") == check.CONFIG → {'workers': '...e': '-Xss12m'} == {'workers': '...e': '-Xss12m'}
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L60 (directory / args[1]).is_file() → True
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L65 check.read(directory / "config.json") == check.CONFIG → {'workers': '...e': '-Xss12m'} == {'workers': '...e': '-Xss12m'}
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L60 (directory / args[1]).is_file() → True
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L65 check.read(directory / "config.json") == check.CONFIG → {'workers': '...e': '-Xss12m'} == {'workers': '...e': '-Xss12m'}
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L60 (directory / args[1]).is_file() → True
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L65 check.read(directory / "config.json") == check.CONFIG → {'workers': '...e': '-Xss12m'} == {'workers': '...e': '-Xss12m'}
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L60 (directory / args[1]).is_file() → True
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L65 check.read(directory / "config.json") == check.CONFIG → {'workers': '...e': '-Xss12m'} == {'workers': '...e': '-Xss12m'}
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L60 (directory / args[1]).is_file() → True
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L65 check.read(directory / "config.json") == check.CONFIG → {'workers': '...e': '-Xss12m'} == {'workers': '...e': '-Xss12m'}
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L56 binary and directory.is_dir() → ('/home/runner/work/fumitsugi/fumitsugi/quint' and True)
L167 check.checked_traces(file) == expected → [{'model': 'a... 3, 0]]}, ...] == [{'model': 'a... 3, 0]]}, ...]
期待した例外 ValueError → 未来の試行です。
L172 len(raw["checks"]) == len(check.inventory()) + 1 → 11 == (10 + 1)
期待した例外 ValueError → 有限検査の版、実行、試行または設定が異なります。
期待した例外 ValueError → 有限検査の版、実行、試行または設定が異なります。
期待した例外 ValueError → 有限検査の版、実行、試行または設定が異なります。
期待した例外 ValueError → 有限検査の版、実行、試行または設定が異なります。
期待した例外 ValueError → zip() argument 2 is shorter than argument 1
期待した例外 ValueError → TLCの対象・順序・入力が異なります。
期待した例外 ValueError → TLCの対象・順序・入力が異なります。
期待した例外 ValueError → 形式検査の終了値または実行ログが不正です。
期待した例外 ValueError → 形式検査の終了値または実行ログが不正です。
期待した例外 ValueError → TLCの完走または反例ログが欠落しました。decision_race [TLC] Running TLC model checker...
期待した例外 ValueError → 固定seedの名前付きトレースが欠落しました。
期待した例外 ValueError → 固定seedの名前付きトレースが欠落しました。
期待した例外 ValueError → 固定seedの名前付きトレースが欠落しました。
期待した例外 ValueError → zip() argument 2 is shorter than argument 1
期待した例外 ValueError → 有限検査の版、実行、試行または設定が異なります。
L203 all(step["name"] in md for step in expected) and "有限集合全体" in md → (True and '有限集合全体' in '# 有限モデルと実装再生\n\n対象版 `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa`\u3000実行 42\u3000TLC 試行 2\u3000受入試行 3。\n\n[型検査とTLCログ、反例...む5段階\n- publication / returnedRequestTest\u30005操作、初期状態を含む6段階\n- publication / replacesVotesTest\u30003操作、初期状態を含む4段階\n')
期待した例外 ValueError → TLCと同版の名前付き操作・実装の保存結果が一致しません。
期待した例外 ValueError → 実装再生の原本が欠落または重複しています。
```
