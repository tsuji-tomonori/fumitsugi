# 規程の判定照合・競合結果・公開再生・認可モデルの入出力境界で、欠落・誤判定・変異の見逃しを拒否する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_formal_adapter_independent_units`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L5802 text and args == ["lean", "--run", "tests/formal/Decision.lean", *samples] → (True and ['lean', '--r...'1', '0', ...] == ['lean', '--r...'1', '0', ...]
L5807 "121件" in capsys.readouterr().out → '121件' in 'Leanで規程の適合・不適合を証明し、三値判定をPythonと121件照合しました。\n'
L5802 text and args == ["lean", "--run", "tests/formal/Decision.lean", *samples] → (True and ['lean', '--r...'1', '0', ...] == ['lean', '--r...'1', '0', ...]
L5809 "121件" in capsys.readouterr().out → '121件' in 'Leanで規程の適合・不適合を証明し、三値判定をPythonと121件照合しました。\n'
L5802 text and args == ["lean", "--run", "tests/formal/Decision.lean", *samples] → (True and ['lean', '--r...'1', '0', ...] == ['lean', '--r...'1', '0', ...]
期待した例外 AssertionError → 
L5802 text and args == ["lean", "--run", "tests/formal/Decision.lean", *samples] → (True and ['lean', '--r...'1', '0', ...] == ['lean', '--r...'1', '0', ...]
期待した例外 ValueError → zip() argument 2 is shorter than argument 1
L5823 args == ["quint", "repl", "-q", "-r", "tests/formal/decision_race.qnt::decision_race"] → ['quint', 're...ecision_race'] == ['quint', 're...ecision_race']
L5824 (
            kwargs["input"]
            == "List(outcomes(true)._1, outcomes(false)._1)\nList(outcomes(true)._2, outcomes(false)._2)\n"
        ) → 'List(outcome...(false)._2)\n' == 'List(outcome...(false)._2)\n'
L5828 kwargs["text"] and kwargs["capture_output"] and kwargs["check"] → (True and True and True)
L5823 args == ["quint", "repl", "-q", "-r", "tests/formal/decision_race.qnt::decision_race"] → ['quint', 're...ecision_race'] == ['quint', 're...ecision_race']
L5824 (
            kwargs["input"]
            == "List(outcomes(true)._1, outcomes(false)._1)\nList(outcomes(true)._2, outcomes(false)._2)\n"
        ) → 'List(outcome...(false)._2)\n' == 'List(outcome...(false)._2)\n'
L5828 kwargs["text"] and kwargs["capture_output"] and kwargs["check"] → (True and True and True)
L5823 args == ["quint", "repl", "-q", "-r", "tests/formal/decision_race.qnt::decision_race"] → ['quint', 're...ecision_race'] == ['quint', 're...ecision_race']
L5824 (
            kwargs["input"]
            == "List(outcomes(true)._1, outcomes(false)._1)\nList(outcomes(true)._2, outcomes(false)._2)\n"
        ) → 'List(outcome...(false)._2)\n' == 'List(outcome...(false)._2)\n'
L5828 kwargs["text"] and kwargs["capture_output"] and kwargs["check"] → (True and True and True)
期待した例外 ValueError → 競合結果・監査件数の期待値がQuintと一致しません。
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [False, False...se, True, ...] == [False, False...se, True, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [True, True, ...ue, True, ...] == [True, True, ...ue, True, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [True, True, ...ue, True, ...] == [True, True, ...ue, True, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [True, True, ...ue, True, ...] == [True, True, ...ue, True, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [True, True, ...ue, True, ...] == [True, True, ...ue, True, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [False, False...se, True, ...] == [False, False...se, True, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [True, True, ...ue, True, ...] == [True, True, ...ue, True, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [True, True, ...ue, True, ...] == [True, True, ...ue, True, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [True, True, ...ue, True, ...] == [True, True, ...ue, True, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [True, True, ...ue, True, ...] == [True, True, ...ue, True, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [False, False...e, False, ...] == [False, False...e, False, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [False, False...e, False, ...] == [False, False...e, False, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [True, True, ...e, False, ...] == [True, True, ...e, False, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [False, False...e, False, ...] == [False, False...e, False, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [False, False...e, False, ...] == [False, False...e, False, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [False, False...e, False, ...] == [False, False...e, False, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [False, False...e, False, ...] == [False, False...e, False, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [False, False...e, False, ...] == [False, False...e, False, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [False, False...e, False, ...] == [False, False...e, False, ...]
L5858 [authorization_cases.permitted(actor, stage, a) for a in actions] == expected → [False, False...e, False, ...] == [False, False...e, False, ...]
L5860 not authorization_cases.permitted("outside", "unknown", "read") → not False
L5861 not authorization_cases.permitted("unknown", "granted", "read") → not False
L5862 not authorization_cases.permitted("owner", "granted", "unknown") → not False
L5865 args == [
            "quint",
            "repl",
            "-q",
            "-r",
            "tests/formal/document_authorization.qnt::document_authorization",
        ] → ['quint', 're...uthorization'] == ['quint', 're...uthorization']
L5872 kwargs["text"] and kwargs["capture_output"] and kwargs["check"] → (True and True and True)
L5874 len(expressions) == 20 → 20 == 20
L5875 expressions[0] == "List(" + ",".join(f'permits("owner","draft","{a}")' for a in actions) + ")" → 'List(permits...ccess_vote"))' == 'List(permits...ccess_vote"))'
L5876 expressions[-1] == "List(" + ",".join(f'permits("outside","removed","{a}")' for a in actions) + ")" → 'List(permits...ccess_vote"))' == 'List(permits...ccess_vote"))'
L5880 authorization_cases.generate("quint") == authorization_cases.CASES → [{'actor': 'o...e, ...}}, ...] == [{'actor': 'o...e, ...}}, ...]
L5865 args == [
            "quint",
            "repl",
            "-q",
            "-r",
            "tests/formal/document_authorization.qnt::document_authorization",
        ] → ['quint', 're...uthorization'] == ['quint', 're...uthorization']
L5872 kwargs["text"] and kwargs["capture_output"] and kwargs["check"] → (True and True and True)
L5874 len(expressions) == 20 → 20 == 20
L5875 expressions[0] == "List(" + ",".join(f'permits("owner","draft","{a}")' for a in actions) + ")" → 'List(permits...ccess_vote"))' == 'List(permits...ccess_vote"))'
L5876 expressions[-1] == "List(" + ",".join(f'permits("outside","removed","{a}")' for a in actions) + ")" → 'List(permits...ccess_vote"))' == 'List(permits...ccess_vote"))'
L5883 "160判定" in capsys.readouterr().out → '160判定' in 'Quintの160判定を照合しました。\n'
L5865 args == [
            "quint",
            "repl",
            "-q",
            "-r",
            "tests/formal/document_authorization.qnt::document_authorization",
        ] → ['quint', 're...uthorization'] == ['quint', 're...uthorization']
L5872 kwargs["text"] and kwargs["capture_output"] and kwargs["check"] → (True and True and True)
L5874 len(expressions) == 20 → 20 == 20
L5875 expressions[0] == "List(" + ",".join(f'permits("owner","draft","{a}")' for a in actions) + ")" → 'List(permits...ccess_vote"))' == 'List(permits...ccess_vote"))'
L5876 expressions[-1] == "List(" + ",".join(f'permits("outside","removed","{a}")' for a in actions) + ")" → 'List(permits...ccess_vote"))' == 'List(permits...ccess_vote"))'
期待した例外 SystemExit → 形式モデルと実装の再生ケースが一致しません。
L5865 args == [
            "quint",
            "repl",
            "-q",
            "-r",
            "tests/formal/document_authorization.qnt::document_authorization",
        ] → ['quint', 're...uthorization'] == ['quint', 're...uthorization']
L5872 kwargs["text"] and kwargs["capture_output"] and kwargs["check"] → (True and True and True)
L5874 len(expressions) == 20 → 20 == 20
L5875 expressions[0] == "List(" + ",".join(f'permits("owner","draft","{a}")' for a in actions) + ")" → 'List(permits...ccess_vote"))' == 'List(permits...ccess_vote"))'
L5876 expressions[-1] == "List(" + ",".join(f'permits("outside","removed","{a}")' for a in actions) + ")" → 'List(permits...ccess_vote"))' == 'List(permits...ccess_vote"))'
期待した例外 ValueError → zip() argument 2 is shorter than argument 1
L5893 trace.count(".then(") == 11 and trace.count(".expect(") == 11 → (11 == 11 and 11 == 11)
L5894 (
        ".then(approve).expect(state.published == 1 and state.draft == 0 and state.queued == 1 and state.indexed == 0)"
        in trace
    ) → '.then(approve).expect(state.published == 1 and state.draft == 0 and state.queued == 1 and state.indexed == 0)' in 'run recoveryReplayTest = init.then(interrupt).expect(state.published == 0 and state.draft == 0 and state.queued == 0 ...d == 1).then(interrupt).expect(state.published == 1 and state.draft == 0 and state.queued == 0 and state.indexed == 1)'
L5898 trace.endswith(
        ".then(interrupt).expect(state.published == 1 and state.draft == 0 and state.queued == 0 and state.indexed == 1)"
    ) → True
L5905 f"run {name}ReplayTest = init" in expected → 'run twoStagesReplayTest = init' in '// 文書の公開・改訂と段階承認\nmodule publication {\n  var state: { paused: bool, published: int, draft: int, next: int, votes: in...t == 2 and state.votes == 0).then(approve).expect(state.published == 0 and state.draft == 2 and state.votes == 1)\n}\n'
期待した例外 ValueError → 操作順・観測結果の重複または欠落です。
L5905 f"run {name}ReplayTest = init" in expected → 'run rejectRetryReplayTest = init' in '// 文書の公開・改訂と段階承認\nmodule publication {\n  var state: { paused: bool, published: int, draft: int, next: int, votes: in...t == 2 and state.votes == 0).then(approve).expect(state.published == 0 and state.draft == 2 and state.votes == 1)\n}\n'
期待した例外 ValueError → 操作順・観測結果の重複または欠落です。
L5905 f"run {name}ReplayTest = init" in expected → 'run replaceReplayTest = init' in '// 文書の公開・改訂と段階承認\nmodule publication {\n  var state: { paused: bool, published: int, draft: int, next: int, votes: in...t == 2 and state.votes == 0).then(approve).expect(state.published == 0 and state.draft == 2 and state.votes == 1)\n}\n'
期待した例外 ValueError → 操作順・観測結果の重複または欠落です。
L5908 trace in expected → 'run recoveryReplayTest = init.then(interrupt).expect(state.published == 0 and state.draft == 0 and state.queued == 0 ...d == 1).then(interrupt).expect(state.published == 1 and state.draft == 0 and state.queued == 0 and state.indexed == 1)' in '// 文書の公開・改訂と段階承認\nmodule publication {\n  var state: { paused: bool, published: int, draft: int, next: int, votes: in...t == 2 and state.votes == 0).then(a
期待した例外 ValueError → モデルの終端が不正です。
L5915 args[:-1] == ["npx", "--yes", "--package", "@informalsystems/quint@0.29.1", "quint", "test"] → ['npx', '--ye...uint', 'test'] == ['npx', '--ye...uint', 'test']
L5916 kwargs["timeout"] == 180 → 180 == 180
L5920 observed == expected → '// \u6587\u6...es == 1)\n}\n' == '// \u6587\u6...es == 1)\n}\n'
L5915 args[:-1] == ["npx", "--yes", "--package", "@informalsystems/quint@0.29.1", "quint", "test"] → ['npx', '--ye...uint', 'test'] == ['npx', '--ye...uint', 'test']
L5916 kwargs["timeout"] == 180 → 180 == 180
L5922 kwargs["capture_output"] and kwargs["text"] → (True and True)
L5923 observed == expected.replace("state.votes + 1 == state.required", "true") → '// \u6587\u6...es == 1)\n}\n' == '// \u6587\u6...es == 1)\n}\n'
L5928 len(recorded) == 2 and recorded[0] != recorded[1] → (2 == 2 and '// 文書の公開・改訂と段階承認\nmodule publication {\n  var state: { paused: bool, published: int, draft: int, next: int, votes: in...t == 2 and state.votes == 0).then(approve).expect(state.published == 0 and state.draft == 2 and state.votes == 1)\n}\n' != '// 文書の公開・改訂と段階承認\nmodule publication {\n  var state: { paused: bool, published: int, draft: int, next: int, votes: in...t == 2 and state.votes 
L5915 args[:-1] == ["npx", "--yes", "--package", "@informalsystems/quint@0.29.1", "quint", "test"] → ['npx', '--ye...uint', 'test'] == ['npx', '--ye...uint', 'test']
L5916 kwargs["timeout"] == 180 → 180 == 180
L5920 observed == expected → '// \u6587\u6...es == 1)\n}\n' == '// \u6587\u6...es == 1)\n}\n'
L5915 args[:-1] == ["npx", "--yes", "--package", "@informalsystems/quint@0.29.1", "quint", "test"] → ['npx', '--ye...uint', 'test'] == ['npx', '--ye...uint', 'test']
L5916 kwargs["timeout"] == 180 → 180 == 180
L5922 kwargs["capture_output"] and kwargs["text"] → (True and True)
L5923 observed == expected.replace("state.votes + 1 == state.required", "true") → '// \u6587\u6...es == 1)\n}\n' == '// \u6587\u6...es == 1)\n}\n'
L5930 len(recorded) == 4 → 4 == 4
L5915 args[:-1] == ["npx", "--yes", "--package", "@informalsystems/quint@0.29.1", "quint", "test"] → ['npx', '--ye...uint', 'test'] == ['npx', '--ye...uint', 'test']
L5916 kwargs["timeout"] == 180 → 180 == 180
L5920 observed == expected → '// \u6587\u6...es == 1)\n}\n' == '// \u6587\u6...es == 1)\n}\n'
L5915 args[:-1] == ["npx", "--yes", "--package", "@informalsystems/quint@0.29.1", "quint", "test"] → ['npx', '--ye...uint', 'test'] == ['npx', '--ye...uint', 'test']
L5916 kwargs["timeout"] == 180 → 180 == 180
L5922 kwargs["capture_output"] and kwargs["text"] → (True and True)
L5923 observed == expected.replace("state.votes + 1 == state.required", "true") → '// \u6587\u6...es == 1)\n}\n' == '// \u6587\u6...es == 1)\n}\n'
期待した例外 ValueError → 早期公開の変異をモデルの再生で検出できません。
L5915 args[:-1] == ["npx", "--yes", "--package", "@informalsystems/quint@0.29.1", "quint", "test"] → ['npx', '--ye...uint', 'test'] == ['npx', '--ye...uint', 'test']
L5916 kwargs["timeout"] == 180 → 180 == 180
L5920 observed == expected → '// \u6587\u6...es == 1)\n}\n' == '// \u6587\u6...es == 1)\n}\n'
L5915 args[:-1] == ["npx", "--yes", "--package", "@informalsystems/quint@0.29.1", "quint", "test"] → ['npx', '--ye...uint', 'test'] == ['npx', '--ye...uint', 'test']
L5916 kwargs["timeout"] == 180 → 180 == 180
L5922 kwargs["capture_output"] and kwargs["text"] → (True and True)
L5923 observed == expected.replace("state.votes + 1 == state.required", "true") → '// \u6587\u6...es == 1)\n}\n' == '// \u6587\u6...es == 1)\n}\n'
期待した例外 ValueError → 早期公開の変異をモデルの再生で検出できません。
L5915 args[:-1] == ["npx", "--yes", "--package", "@informalsystems/quint@0.29.1", "quint", "test"] → ['npx', '--ye...uint', 'test'] == ['npx', '--ye...uint', 'test']
L5916 kwargs["timeout"] == 180 → 180 == 180
L5920 observed == expected → '// \u6587\u6...es == 1)\n}\n' == '// \u6587\u6...es == 1)\n}\n'
L5915 args[:-1] == ["npx", "--yes", "--package", "@informalsystems/quint@0.29.1", "quint", "test"] → ['npx', '--ye...uint', 'test'] == ['npx', '--ye...uint', 'test']
L5916 kwargs["timeout"] == 180 → 180 == 180
L5922 kwargs["capture_output"] and kwargs["text"] → (True and True)
L5923 observed == expected.replace("state.votes + 1 == state.required", "true") → '// \u6587\u6...es == 1)\n}\n' == '// \u6587\u6...es == 1)\n}\n'
期待した例外 ValueError → 早期公開の変異をモデルの再生で検出できません。
L5915 args[:-1] == ["npx", "--yes", "--package", "@informalsystems/quint@0.29.1", "quint", "test"] → ['npx', '--ye...uint', 'test'] == ['npx', '--ye...uint', 'test']
L5916 kwargs["timeout"] == 180 → 180 == 180
L5920 observed == expected → '// \u6587\u6...es == 1)\n}\n' == '// \u6587\u6...es == 1)\n}\n'
期待した例外 ValueError → 承認ガードが一意ではありません。
```
