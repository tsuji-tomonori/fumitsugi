# レビュー担当者は日本語の対象業務と、Quintの不変条件・Leanの定理を検証対象のソースと照合できる。

検査項目 `tests/architecture/test_design_docs.py::test_formal_docs`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L186 f"## {title[3:]}\n" in report → '## 文書の公開・改訂と段階承認\n' in '# 形式仕様の検証条件\n\n## 規程レビューの三値判定\n\nLeanによる証明 · `Decision.lean`\n\n```lean\nimport Std\n\ninductive Verdict where\n  | p...ion == 3 and not(complete(state)))\n    .then(cast("b", 3, 3)).then(cast("a", 1, 4)).expect(readable(state))\n}\n```\n'
L187 body.rstrip("\n") in report → 'module publication {\n  var state: { paused: bool, published: int, draft: int, next: int, votes: int, required: int, ...lacesVotesTest = init.then(save(2)).then(approve).then(save(2))\n    .expect(state.votes == 0 and state.draft == 2)\n}' in '# 形式仕様の検証条件\n\n## 規程レビューの三値判定\n\nLeanによる証明 · `Decision.lean`\n\n```lean\nimport Std\n\ninductive Verdict where\n  | p...ion == 3 and not(complete(state)))\
L186 f"## {title[3:]}\n" in report → '## 規程レビューの三値判定\n' in '# 形式仕様の検証条件\n\n## 規程レビューの三値判定\n\nLeanによる証明 · `Decision.lean`\n\n```lean\nimport Std\n\ninductive Verdict where\n  | p...ion == 3 and not(complete(state)))\n    .then(cast("b", 3, 3)).then(cast("a", 1, 4)).expect(readable(state))\n}\n```\n'
L187 body.rstrip("\n") in report → "import Std\n\ninductive Verdict where\n  | pass | fail | unknown\n  deriving DecidableEq, Repr\n\ndef policyVerdict (... => if c == '1' then some true else if c == '0' then some false else none\n    IO.println (repr (policyVerdict facts))" in '# 形式仕様の検証条件\n\n## 規程レビューの三値判定\n\nLeanによる証明 · `Decision.lean`\n\n```lean\nimport Std\n\ninductive Verdict where\n  | p...ion == 3 and not(complete(state)))\
````
