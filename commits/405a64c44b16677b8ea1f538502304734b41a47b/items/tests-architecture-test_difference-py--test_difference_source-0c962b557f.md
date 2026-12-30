# 比較版の固定証跡と最新実行を照合し、欠測、実行中、失敗、別版・古い試行・原本改変時は全件を実行する。

検査項目 `tests/architecture/test_difference.py::test_difference_source`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 最新の同版検査が未確定・不一致・失効しています。
期待した例外 ValueError → 最新の同版検査が未確定・不一致・失効しています。
期待した例外 ValueError → 最新の同版検査が未確定・不一致・失効しています。
期待した例外 ValueError → 最新の同版検査が未確定・不一致・失効しています。
期待した例外 ValueError → 最新の同版検査が未確定・不一致・失効しています。
期待した例外 ValueError → 最新の同版検査が未確定・不一致・失効しています。
期待した例外 ValueError → 最新の同版検査が未確定・不一致・失効しています。
期待した例外 ValueError → 最新の同版検査が未確定・不一致・失効しています。
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/verification.json?ref=1111111111111111111111111111111111111111' and True)
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/obligations.json?ref=1111111111111111111111111111111111111111' and True)
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/test-plan.json?ref=1111111111111111111111111111111111111111' and True)
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/producers.json?ref=1111111111111111111111111111111111111111' and True)
L95 rows == calls and marker["revision"] == ref and marker["attempt"] == 2 → ({'tests/archi...ki.py', 42]]}} == {'tests/archi...ki.py', 42]]}}
L96 marker["sha256"] == expected["obligations.json"] → '8d5cf1afe36f...fb21670b29de3' == '8d5cf1afe36f...fb21670b29de3'
L98 diff.prepare(SOURCE, base)["parts"] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L98 diff.prepare(SOURCE, base)["parts"] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L98 diff.prepare(SOURCE, base)["parts"] == {"full": diff.SUITE} → {'full': ['te...uts.py', ...]} == {'full': ['te...uts.py', ...]}
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/verification.json?ref=1111111111111111111111111111111111111111' and True)
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/obligations.json?ref=1111111111111111111111111111111111111111' and True)
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/test-plan.json?ref=1111111111111111111111111111111111111111' and True)
期待した例外 ValueError → 直前の固定証跡と実測原本が一致しません。
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/verification.json?ref=1111111111111111111111111111111111111111' and True)
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/obligations.json?ref=1111111111111111111111111111111111111111' and True)
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/test-plan.json?ref=1111111111111111111111111111111111111111' and True)
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/producers.json?ref=1111111111111111111111111111111111111111' and True)
期待した例外 ValueError → 比較版の生成元・試行・実測分母が一致しません。
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/verification.json?ref=1111111111111111111111111111111111111111' and True)
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/obligations.json?ref=1111111111111111111111111111111111111111' and True)
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/test-plan.json?ref=1111111111111111111111111111111111111111' and True)
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
L90 f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref) → ('/commits/4444444444444444444444444444444444444444/' in 'repos/example/project/contents/commits/4444444444444444444444444444444444444444/producers.json?ref=1111111111111111111111111111111111111111' and True)
L105 diff.prepare(SOURCE, BASE)["reason"] == "比較元を確認できないため全件" → '\u6bd4\u8f03...1\u5168\u4ef6' == '\u6bd4\u8f03...1\u5168\u4ef6'
L83 command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None → (['gh', 'api'] == ['gh', 'api']
期待した例外 ValueError → 固定証跡の参照が不正です。
```
