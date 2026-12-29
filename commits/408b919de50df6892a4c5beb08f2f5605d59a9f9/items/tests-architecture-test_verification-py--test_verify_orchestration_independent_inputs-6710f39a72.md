# 公開生成器の独立境界試験。各別検査器は既知入力に対する結果を返し、本物のG5成功とは区別する。

検査項目 `tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L452 path == out → PosixPath('build/evidence') == PosixPath('build/evidence')
L483 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L484 steps == (plan if (out / "evidence.md").exists() else []) → [] == []
L463 actual == args → ({'openapi': ..., ...}, ...},) == ({'openapi': ..., ...}, ...},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...gi/packages')) == (PosixPath('b...gi/packages'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...ests/formal')) == (PosixPath('b...ests/formal'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L488 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L495 "操作案内の画像" not in (out / "quickstart.md").read_text() → '操作案内の画像' not in '# 役割別クイックスタ...\n\n確認して進む\n'
L496 "確認して進む" in (out / "quickstart.md").read_text() → '確認して進む' in '# 役割別クイックスタート\n\n[全受入条件と役割別の画面索引](guide-traceability.md)\n\n## fixture役割\n\n### 1. 操作名\n\n確認して進む\n'
L497 not (out / "coverage.md").exists() → not False
L498 "trace-design" in calls and "guide-design" in calls → ('trace-design' in ['trace-design', 'permissions', 'api_docs', 'database_docs', 'log_dictionary', 'architecture_docs', ...] and 'guide-design' in ['trace-design', 'permissions', 'api_docs', 'database_docs', 'log_dictionary', 'architecture_docs', ...])
L452 path == out → PosixPath('build/evidence') == PosixPath('build/evidence')
L483 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L484 steps == (plan if (out / "evidence.md").exists() else []) → [] == []
L463 actual == args → ({'openapi': ..., ...}, ...},) == ({'openapi': ..., ...}, ...},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...gi/packages')) == (PosixPath('b...gi/packages'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...ests/formal')) == (PosixPath('b...ests/formal'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L508 path == out and config == infrastructure → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'Resources':...S3::Bucket'}}} == {'Resources':...S3::Bucket'}}}
L509 evidence == (cap_result if (out / capacity.REPORT.name).exists() else None) → None == None
L463 actual == args → (PosixPath('b...i/fumitsugi')) == (PosixPath('b...i/fumitsugi'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L488 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L523 "demo-review/manifest.json" in (out / "README.md").read_text() → 'demo-review/manifest.json' in '# 文継の設計資料と検証結果\n\n- [開発環境・検証・配備と個別テスト](developer-guide.md)\n- [業務パッケージ間の依存](architecture.md)\n- [公開モジュールの責務](boundari...役割別クイックスタート](quickstart.md)\n- [全受入条件と操作ガイド・画面追試](guide-traceability.md)\n- [デモの承認場面と実画面](demo-review/manifest.json)\n'
L524 calls.count("infra") == 1 → 1 == 1
L452 path == out → PosixPath('build/evidence') == PosixPath('build/evidence')
L483 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L484 steps == (plan if (out / "evidence.md").exists() else []) → [] == []
L463 actual == args → ({'openapi': ..., ...}, ...},) == ({'openapi': ..., ...}, ...},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...gi/packages')) == (PosixPath('b...gi/packages'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...ests/formal')) == (PosixPath('b...ests/formal'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'Resources'...eaab4f08ad97') == ({'Resources'...eaab4f08ad97')
L464 actual_kwargs == (kwargs or {}) → {} == {}
L508 path == out and config == infrastructure → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'Resources':...S3::Bucket'}}} == {'Resources':...S3::Bucket'}}}
L509 evidence == (cap_result if (out / capacity.REPORT.name).exists() else None) → {'validated': 'capacity'} == {'validated': 'capacity'}
L463 actual == args → (PosixPath('b...i/fumitsugi')) == (PosixPath('b...i/fumitsugi'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
期待した例外 ValueError → 受入条件別の証跡を生成してください。
L452 path == out → PosixPath('build/evidence') == PosixPath('build/evidence')
L483 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L484 steps == (plan if (out / "evidence.md").exists() else []) → ['fixture plan'] == ['fixture plan']
L463 actual == args → ({'openapi': ..., ...}, ...},) == ({'openapi': ..., ...}, ...},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...gi/packages')) == (PosixPath('b...gi/packages'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...ests/formal')) == (PosixPath('b...ests/formal'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'Resources'...eaab4f08ad97') == ({'Resources'...eaab4f08ad97')
L464 actual_kwargs == (kwargs or {}) → {} == {}
L508 path == out and config == infrastructure → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'Resources':...S3::Bucket'}}} == {'Resources':...S3::Bucket'}}}
L509 evidence == (cap_result if (out / capacity.REPORT.name).exists() else None) → {'validated': 'capacity'} == {'validated': 'capacity'}
L463 actual == args → (PosixPath('b...i/fumitsugi')) == (PosixPath('b...i/fumitsugi'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...3::Bucket'}}}) == (PosixPath('b...3::Bucket'}}})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'attempt': ...mplate.json')) == ({'attempt': ...mplate.json'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('/...: 'local'}, 7) == (PosixPath('/...: 'local'}, 7)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('/...: 'local'}, 7) == (PosixPath('/...: 'local'}, 7)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('/...nt': 'local'}) == (PosixPath('/...nt': 'local'})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...90, 100, 85)}) == (PosixPath('b...90, 100, 85)})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('/...nt': 'local'}) == (PosixPath('/...nt': 'local'})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('/...aaaaaaaaaaaa') == (PosixPath('/...aaaaaaaaaaaa')
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'attempt': ...: 'local'}, 7) == ({'attempt': ...: 'local'}, 7)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('/...bbbbbbbbbbbb') == (PosixPath('/...bbbbbbbbbbbb')
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'fixture': ...nt': 'local'}) == ({'fixture': ...nt': 'local'})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L674 options == {"require_registered": True} → {'require_registered': True} == {'require_registered': True}
L671 args == ("build/unit-coverage.json",) and not options → (('build/unit-coverage.json',) == ('build/unit-coverage.json',)
L463 actual == args → ({'fixture': 'lambda'},) == ({'fixture': 'lambda'},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'fixture': ...-validated'},) == ({'fixture': ...-validated'},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'fixture': ...-validated'},) == ({'fixture': ...-validated'},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'fixture': 'browser'},) == ({'fixture': 'browser'},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'fixture': 'native'},) == ({'fixture': 'native'},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'fixture': 'wasm'},) == ({'fixture': 'wasm'},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L488 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L684 seen.index("synthetic") < seen.index("synthetic-tools") < seen.index("encoder") → 28 < 30
L685 (
        seen.index("encoder")
        < seen.index("operation-contract")
        < seen.index("encoder-tools")
        < seen.index("compat")
    ) → 32 < 35
L691 seen.index("lambda") < seen.index("lambda-summary") → 33 < 39
L692 seen.index("strict-full-coverage") < seen.index("unit-coverage") → 37 < 38
L693 (
        seen.index("history")
        < seen.index("obligations")
        < seen.index("spec_coverage")
        < seen.index("conflict_schedule")
        < seen.index("migration_report")
        < seen.index("finite_check")
        < seen.index("lean_proofs")
        < seen.index("sql_proofs")
        < seen.index("tutorial")
        < seen.index("development")
        < seen.index("static-analysis")
        < seen.index("decisions")
        < seen.index("browser-contract")
    ) → 24 < 25
L708 seen[-1] == "links" → 'links' == 'links'
L709 seen.index("guide-verify") > seen.index("wasm-summary") → 45 > 44
L710 seen.index("input-observations") > seen.index("guide-verify") → 46 > 45
L712 all(
        f"| {name} | {row['line'][0]}/100 | {row['branch'][0]}/100 |" in report
        for name, row in measurement.items()
    ) → True
L716 "94.00％" in report and "90.00％" in report → ('94.00％' in 'header1\nheader2\ncoverage fixture\n\n## 単体測定の対象モジュール\n\ncoverage fixture\n\n## 配布したエンコーダーの専用単体計測\n\n[単体の実測値](encoder...効版の独立ブラウザー計測\n\nNative fixture\n\n## 配布Wasm純処理の独立単体検査\n\n[全計測位置と独立fixture証跡](native-pyodide-unit.json)\nWasm fixture\n' and '90.00％' in 'header1\nheader2\ncoverage fixture\n\n## 単体測定の対象モジュール\n\ncoverage fixture\n\n## 配布したエンコーダーの専用単体計測\n\n[単体の実測値](encoder...効版の独立ブラウザ
L717 "Lambda fixture" in report and "Wasm fixture" in report → ('Lambda fixture' in 'header1\nheader2\ncoverage fixture\n\n## 単体測定の対象モジュール\n\ncoverage fixture\n\n## 配布したエンコーダーの専用単体計測\n\n[単体の実測値](encoder...効版の独立ブラウザー計測\n\nNative fixture\n\n## 配布Wasm純処理の独立単体検査\n\n[全計測位置と独立fixture証跡](native-pyodide-unit.json)\nWasm fixture\n' and 'Wasm fixture' in 'header1\nheader2\ncoverage fixture\n\n## 単体測定の対象モジュール\n\ncoverage fixture\n\n## 配布したエンコーダーの専用単体計測\n\n[単体の実測値](encod
L719 "demo-review/index.html" in index and "demo-review/manifest.json" not in index → ('demo-review/index.html' in '# 文継の設計資料と検証結果\n\n- [開発環境・検証・配備と個別テスト](developer-guide.md)\n- [業務パッケージ間の依存](architecture.md)\n- [公開モジュールの責務](boundari...servations.md)\n- [受入条件別の証跡](evidence.md)\n- [パッケージ別カバレッジ実測値](coverage.md)\n- [文継のデモと実画面の比較](demo-review/index.html)\n' and 'demo-review/manifest.json' not in '# 文継の設計資料と検...ndex.html)\n'
L720 "合成AWS経路の実測・未実行（本番G6とは別）" in index → '合成AWS経路の実測・未実行（本番G6とは別）' in '# 文継の設計資料と検証結果\n\n- [開発環境・検証・配備と個別テスト](developer-guide.md)\n- [業務パッケージ間の依存](architecture.md)\n- [公開モジュールの責務](boundari...servations.md)\n- [受入条件別の証跡](evidence.md)\n- [パッケージ別カバレッジ実測値](coverage.md)\n- [文継のデモと実画面の比較](demo-review/index.html)\n'
L721 "screenshots/fixture.png" in (out / "quickstart.md").read_text() → 'screenshots/fixture.png' in '# 役割別クイックスタート\n\n[全受入条件と役割別の画面索引](guide-traceability.md)\n\n## fixture役割\n\n### 1. 操作名\n\n確認して進む\n\n![操作名の操作箇所](screenshots/fixture.png)\n'
L452 path == out → PosixPath('build/evidence') == PosixPath('build/evidence')
L483 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L484 steps == (plan if (out / "evidence.md").exists() else []) → ['fixture plan'] == ['fixture plan']
L463 actual == args → ({'openapi': ..., ...}, ...},) == ({'openapi': ..., ...}, ...},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...gi/packages')) == (PosixPath('b...gi/packages'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...ests/formal')) == (PosixPath('b...ests/formal'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'Resources'...eaab4f08ad97') == ({'Resources'...eaab4f08ad97')
L464 actual_kwargs == (kwargs or {}) → {} == {}
L508 path == out and config == infrastructure → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'Resources':...S3::Bucket'}}} == {'Resources':...S3::Bucket'}}}
L509 evidence == (cap_result if (out / capacity.REPORT.name).exists() else None) → {'validated': 'capacity'} == {'validated': 'capacity'}
L463 actual == args → (PosixPath('b...i/fumitsugi')) == (PosixPath('b...i/fumitsugi'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...3::Bucket'}}}) == (PosixPath('b...3::Bucket'}}})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'attempt': ...mplate.json')) == ({'attempt': ...mplate.json'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('/...: 'local'}, 7) == (PosixPath('/...: 'local'}, 7)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('/...: 'local'}, 7) == (PosixPath('/...: 'local'}, 7)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('/...nt': 'local'}) == (PosixPath('/...nt': 'local'})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...90, 100, 85)}) == (PosixPath('b...90, 100, 85)})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('/...nt': 'local'}) == (PosixPath('/...nt': 'local'})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('/...aaaaaaaaaaaa') == (PosixPath('/...aaaaaaaaaaaa')
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'attempt': ...: 'local'}, 7) == ({'attempt': ...: 'local'}, 7)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('/...bbbbbbbbbbbb') == (PosixPath('/...bbbbbbbbbbbb')
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'fixture': ...nt': 'local'}) == ({'fixture': ...nt': 'local'})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L674 options == {"require_registered": True} → {'require_registered': True} == {'require_registered': True}
L671 args == ("build/unit-coverage.json",) and not options → (('build/unit-coverage.json',) == ('build/unit-coverage.json',)
L463 actual == args → ({'fixture': 'lambda'},) == ({'fixture': 'lambda'},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'fixture': ...-validated'},) == ({'fixture': ...-validated'},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'fixture': ...-validated'},) == ({'fixture': ...-validated'},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'fixture': 'browser'},) == ({'fixture': 'browser'},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'fixture': 'native'},) == ({'fixture': 'native'},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'fixture': 'wasm'},) == ({'fixture': 'wasm'},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L488 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
期待した例外 ValueError → 操作案内の画像がありません。screenshots/fixture.png
L452 path == out → PosixPath('build/evidence') == PosixPath('build/evidence')
L483 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L484 steps == (plan if (out / "evidence.md").exists() else []) → ['fixture plan'] == ['fixture plan']
L463 actual == args → ({'openapi': ..., ...}, ...},) == ({'openapi': ..., ...}, ...},)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...gi/packages')) == (PosixPath('b...gi/packages'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...ests/formal')) == (PosixPath('b...ests/formal'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'Resources'...eaab4f08ad97') == ({'Resources'...eaab4f08ad97')
L464 actual_kwargs == (kwargs or {}) → {} == {}
L508 path == out and config == infrastructure → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'Resources':...S3::Bucket'}}} == {'Resources':...S3::Bucket'}}}
L509 evidence == (cap_result if (out / capacity.REPORT.name).exists() else None) → {'validated': 'capacity'} == {'validated': 'capacity'}
L463 actual == args → (PosixPath('b...i/fumitsugi')) == (PosixPath('b...i/fumitsugi'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...3::Bucket'}}}) == (PosixPath('b...3::Bucket'}}})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b..., {'case': 1}) == (PosixPath('b..., {'case': 1})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L464 actual_kwargs == (kwargs or {}) → {} == {}
L463 actual == args → ({'attempt': ...mplate.json')) == ({'attempt': ...mplate.json'))
L464 actual_kwargs == (kwargs or {}) → {} == {}
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: 'build/evidence/synthetic-lifecycle-coverage.json'
L729 not (out / "coverage.md").exists() → not False
```
