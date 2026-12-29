# 開発者は正常系の水増しや境界の一致、独立条件、連続二遷移、検査式の欠測を拒否できる。

検査項目 `tests/architecture/test_spec_coverage.py::test_spec_coverage`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L17 len(pairs) == 15 → 15 == 15
L18 pairs["publish", "request", "grant", "read", "read"] == [
        "draft",
        "released",
        "pending",
        "granted",
        "granted",
        "granted",
    ] → ['draft', 're...d', 'granted'] == ['draft', 're...d', 'granted']
L26 len({tuple(steps[-2:]) for steps in pairs}) < len(pairs) → 11 < 15
期待した例外 ValueError → 各段階の最後の検査式がありません。
期待した例外 ValueError → 遷移が重複または非決定的です。
期待した例外 ValueError → 到達不能な始点があります。
期待した例外 ValueError → 条件の独立した正負を構成できません。
L43 len(missing) == 2 → 2 == 2
L49 report["counts"] == {
        key: dict(required=n, observed=n)
        for key, n in dict(
            inputs=930, decisions=35, conditions=114, boundaries=27, independence=57, pairs=15
        ).items()
    } → {'boundaries'...ed': 57}, ...} == {'inputs': {'...ed': 27}, ...}
L55 not report["missing"] and report["attempt"] == 2 → (not [] and 2 == 2)
L56 "15|15" in (tmp_path / "spec-coverage.md").read_text() → '15|15' in '# 有限仕様の観測\n\n対象版 `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa`\u3000実行 3\u3000試行 2\n\n決定表の各入力、優先規則、各述語の真偽、境界の前後と一致、他の入力を...ence|57|57|\n|pairs|15|15|\n\n意図した欠落から再生成・実行した回帰 2件。\n[観測対と入力の指紋](spec-coverage.json) ・ [入力と実装](decision-space.json)\n'
L57 spec.observations({}, expressions, line) == ({}, {}) → ({}, {}) == ({}, {})
L58 spec.observations(events, expressions, 0)[1] == {} → {} == {}
期待した例外 ValueError → 観測した操作が違います。
期待した例外 ValueError → 実入力の重複です。
期待した例外 ValueError → 独立した期待値と実装が異なります。
期待した例外 ValueError → 遷移対の重複です。
期待した例外 ValueError → 未定義の実入力です。
期待した例外 ValueError → 遷移の順序または各段階の状態が違います。
期待した例外 ValueError → 仕様上の未観測があります。test_missing_spec.py で再生できます。
L86 not omitted["coverage"]["boundaries"]["publish/sequence/0"] → not None
L87 omitted["counts"]["independence"]["observed"] < 57 → 49 < 57
L88 omitted["counts"]["pairs"]["observed"] == 14 → 14 == 14
L89 (tmp_path / "test_missing_spec.py").read_text() == spec.generate(omitted["missing"]) → 'import json\...expected\']\n' == 'import json\...expected\']\n'
期待した例外 ValueError → 自動生成した回帰の実行証跡が異なります。
```
