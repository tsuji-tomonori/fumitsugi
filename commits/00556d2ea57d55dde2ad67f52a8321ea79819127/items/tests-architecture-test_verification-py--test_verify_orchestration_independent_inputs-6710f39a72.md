# 公開生成器の独立境界試験。各別検査器は既知入力に対する結果を返し、本物のG5成功とは区別する。

検査項目 `tests/architecture/test_verification.py::test_verify_orchestration_independent_inputs`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L363 path == out → PosixPath('build/evidence') == PosixPath('build/evidence')
L393 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L394 steps == (plan if (out / "evidence.md").exists() else []) → [] == []
L374 actual == args → ({'openapi': ..., ...}, ...},) == ({'openapi': ..., ...}, ...},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...gi/packages')) == (PosixPath('b...gi/packages'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...ests/formal')) == (PosixPath('b...ests/formal'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L398 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L405 "操作案内の画像" not in (out / "quickstart.md").read_text() → '操作案内の画像' not in '# 役割別クイックスタ...\n\n確認して進む\n'
L406 "確認して進む" in (out / "quickstart.md").read_text() → '確認して進む' in '# 役割別クイックスタート\n\n[全受入条件と役割別の画面索引](guide-traceability.md)\n\n## fixture役割\n\n### 1. 操作名\n\n確認して進む\n'
L407 not (out / "coverage.md").exists() → not False
L408 "trace-design" in calls and "guide-design" in calls → ('trace-design' in ['trace-design', 'permissions', 'api_docs', 'database_docs', 'log_dictionary', 'architecture_docs', ...] and 'guide-design' in ['trace-design', 'permissions', 'api_docs', 'database_docs', 'log_dictionary', 'architecture_docs', ...])
L363 path == out → PosixPath('build/evidence') == PosixPath('build/evidence')
L393 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L394 steps == (plan if (out / "evidence.md").exists() else []) → [] == []
L374 actual == args → ({'openapi': ..., ...}, ...},) == ({'openapi': ..., ...}, ...},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...gi/packages')) == (PosixPath('b...gi/packages'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...ests/formal')) == (PosixPath('b...ests/formal'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L418 path == out and config == infrastructure → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'Resources':...S3::Bucket'}}} == {'Resources':...S3::Bucket'}}}
L419 evidence == (cap_result if (out / capacity.REPORT.name).exists() else None) → None == None
L374 actual == args → (PosixPath('b...i/fumitsugi')) == (PosixPath('b...i/fumitsugi'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L398 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L433 "demo-review/manifest.json" in (out / "README.md").read_text() → 'demo-review/manifest.json' in '# 文継の設計資料と検証結果\n\n- [業務パッケージ間の依存](architecture.md)\n- [公開モジュールの責務](boundaries.md)\n- [リポジトリの責務と実配置](repository-layout...役割別クイックスタート](quickstart.md)\n- [全受入条件と操作ガイド・画面追試](guide-traceability.md)\n- [デモの承認場面と実画面](demo-review/manifest.json)\n'
L434 calls.count("infra") == 1 → 1 == 1
L363 path == out → PosixPath('build/evidence') == PosixPath('build/evidence')
L393 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L394 steps == (plan if (out / "evidence.md").exists() else []) → [] == []
L374 actual == args → ({'openapi': ..., ...}, ...},) == ({'openapi': ..., ...}, ...},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...gi/packages')) == (PosixPath('b...gi/packages'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...ests/formal')) == (PosixPath('b...ests/formal'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'Resources'...eaab4f08ad97') == ({'Resources'...eaab4f08ad97')
L375 actual_kwargs == (kwargs or {}) → {} == {}
L418 path == out and config == infrastructure → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'Resources':...S3::Bucket'}}} == {'Resources':...S3::Bucket'}}}
L419 evidence == (cap_result if (out / capacity.REPORT.name).exists() else None) → {'validated': 'capacity'} == {'validated': 'capacity'}
L374 actual == args → (PosixPath('b...i/fumitsugi')) == (PosixPath('b...i/fumitsugi'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
期待した例外 ValueError → 受入条件別の証跡を生成してください。
L363 path == out → PosixPath('build/evidence') == PosixPath('build/evidence')
L393 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L394 steps == (plan if (out / "evidence.md").exists() else []) → ['fixture plan'] == ['fixture plan']
L374 actual == args → ({'openapi': ..., ...}, ...},) == ({'openapi': ..., ...}, ...},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...gi/packages')) == (PosixPath('b...gi/packages'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...ests/formal')) == (PosixPath('b...ests/formal'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'Resources'...eaab4f08ad97') == ({'Resources'...eaab4f08ad97')
L375 actual_kwargs == (kwargs or {}) → {} == {}
L418 path == out and config == infrastructure → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'Resources':...S3::Bucket'}}} == {'Resources':...S3::Bucket'}}}
L419 evidence == (cap_result if (out / capacity.REPORT.name).exists() else None) → {'validated': 'capacity'} == {'validated': 'capacity'}
L374 actual == args → (PosixPath('b...i/fumitsugi')) == (PosixPath('b...i/fumitsugi'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'attempt': ...mplate.json')) == ({'attempt': ...mplate.json'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('/...: 'local'}, 7) == (PosixPath('/...: 'local'}, 7)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('/...: 'local'}, 7) == (PosixPath('/...: 'local'}, 7)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('/...nt': 'local'}) == (PosixPath('/...nt': 'local'})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('/...nt': 'local'}) == (PosixPath('/...nt': 'local'})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('/...aaaaaaaaaaaa') == (PosixPath('/...aaaaaaaaaaaa')
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'attempt': ...: 'local'}, 7) == ({'attempt': ...: 'local'}, 7)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('/...bbbbbbbbbbbb') == (PosixPath('/...bbbbbbbbbbbb')
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'fixture': ...nt': 'local'}) == ({'fixture': ...nt': 'local'})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L570 options == {"require_registered": True} → {'require_registered': True} == {'require_registered': True}
L567 args == ("build/unit-coverage.json",) and not options → (('build/unit-coverage.json',) == ('build/unit-coverage.json',)
L374 actual == args → ({'fixture': 'lambda'},) == ({'fixture': 'lambda'},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'fixture': ...-validated'},) == ({'fixture': ...-validated'},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'fixture': ...-validated'},) == ({'fixture': ...-validated'},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'fixture': 'browser'},) == ({'fixture': 'browser'},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'fixture': 'native'},) == ({'fixture': 'native'},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'fixture': 'wasm'},) == ({'fixture': 'wasm'},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L398 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L580 seen.index("synthetic") < seen.index("synthetic-tools") < seen.index("encoder") → 17 < 19
L581 seen.index("encoder") < seen.index("encoder-tools") < seen.index("compat") → 20 < 23
L582 seen.index("lambda") < seen.index("lambda-summary") → 21 < 27
L583 seen.index("strict-full-coverage") < seen.index("unit-coverage") → 25 < 26
L584 seen.index("guide-verify") > seen.index("wasm-summary") → 33 > 32
L586 all(
        f"| {name} | {row['line'][0]}/100 | {row['branch'][0]}/100 |" in report
        for name, row in measurement.items()
    ) → True
L590 "94.00％" in report and "90.00％" in report → ('94.00％' in 'header1\nheader2\ncoverage fixture\n\n## 単体測定の対象モジュール\n\ncoverage fixture\n\n## 配布したエンコーダーの専用単体計測\n\n[単体の実測値](encoder...効版の独立ブラウザー計測\n\nNative fixture\n\n## 配布Wasm純処理の独立単体検査\n\n[全計測位置と独立fixture証跡](native-pyodide-unit.json)\nWasm fixture\n' and '90.00％' in 'header1\nheader2\ncoverage fixture\n\n## 単体測定の対象モジュール\n\ncoverage fixture\n\n## 配布したエンコーダーの専用単体計測\n\n[単体の実測値](encoder...効版の独立ブラウザ
L591 "Lambda fixture" in report and "Wasm fixture" in report → ('Lambda fixture' in 'header1\nheader2\ncoverage fixture\n\n## 単体測定の対象モジュール\n\ncoverage fixture\n\n## 配布したエンコーダーの専用単体計測\n\n[単体の実測値](encoder...効版の独立ブラウザー計測\n\nNative fixture\n\n## 配布Wasm純処理の独立単体検査\n\n[全計測位置と独立fixture証跡](native-pyodide-unit.json)\nWasm fixture\n' and 'Wasm fixture' in 'header1\nheader2\ncoverage fixture\n\n## 単体測定の対象モジュール\n\ncoverage fixture\n\n## 配布したエンコーダーの専用単体計測\n\n[単体の実測値](encod
L593 "demo-review/index.html" in index and "demo-review/manifest.json" not in index → ('demo-review/index.html' in '# 文継の設計資料と検証結果\n\n- [業務パッケージ間の依存](architecture.md)\n- [公開モジュールの責務](boundaries.md)\n- [リポジトリの責務と実配置](repository-layout...aceability.md)\n- [受入条件別の証跡](evidence.md)\n- [パッケージ別カバレッジ実測値](coverage.md)\n- [文継のデモと実画面の比較](demo-review/index.html)\n' and 'demo-review/manifest.json' not in '# 文継の設計資料と検...ndex.html)\n'
L594 "合成AWS経路の実測・未実行（本番G6とは別）" in index → '合成AWS経路の実測・未実行（本番G6とは別）' in '# 文継の設計資料と検証結果\n\n- [業務パッケージ間の依存](architecture.md)\n- [公開モジュールの責務](boundaries.md)\n- [リポジトリの責務と実配置](repository-layout...aceability.md)\n- [受入条件別の証跡](evidence.md)\n- [パッケージ別カバレッジ実測値](coverage.md)\n- [文継のデモと実画面の比較](demo-review/index.html)\n'
L595 "screenshots/fixture.png" in (out / "quickstart.md").read_text() → 'screenshots/fixture.png' in '# 役割別クイックスタート\n\n[全受入条件と役割別の画面索引](guide-traceability.md)\n\n## fixture役割\n\n### 1. 操作名\n\n確認して進む\n\n![操作名の操作箇所](screenshots/fixture.png)\n'
L363 path == out → PosixPath('build/evidence') == PosixPath('build/evidence')
L393 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L394 steps == (plan if (out / "evidence.md").exists() else []) → ['fixture plan'] == ['fixture plan']
L374 actual == args → ({'openapi': ..., ...}, ...},) == ({'openapi': ..., ...}, ...},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...gi/packages')) == (PosixPath('b...gi/packages'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...ests/formal')) == (PosixPath('b...ests/formal'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'Resources'...eaab4f08ad97') == ({'Resources'...eaab4f08ad97')
L375 actual_kwargs == (kwargs or {}) → {} == {}
L418 path == out and config == infrastructure → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'Resources':...S3::Bucket'}}} == {'Resources':...S3::Bucket'}}}
L419 evidence == (cap_result if (out / capacity.REPORT.name).exists() else None) → {'validated': 'capacity'} == {'validated': 'capacity'}
L374 actual == args → (PosixPath('b...i/fumitsugi')) == (PosixPath('b...i/fumitsugi'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'attempt': ...mplate.json')) == ({'attempt': ...mplate.json'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('/...: 'local'}, 7) == (PosixPath('/...: 'local'}, 7)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('/...: 'local'}, 7) == (PosixPath('/...: 'local'}, 7)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('/...nt': 'local'}) == (PosixPath('/...nt': 'local'})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('/...nt': 'local'}) == (PosixPath('/...nt': 'local'})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('/...aaaaaaaaaaaa') == (PosixPath('/...aaaaaaaaaaaa')
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'attempt': ...: 'local'}, 7) == ({'attempt': ...: 'local'}, 7)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('/...bbbbbbbbbbbb') == (PosixPath('/...bbbbbbbbbbbb')
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'fixture': ...nt': 'local'}) == ({'fixture': ...nt': 'local'})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L570 options == {"require_registered": True} → {'require_registered': True} == {'require_registered': True}
L567 args == ("build/unit-coverage.json",) and not options → (('build/unit-coverage.json',) == ('build/unit-coverage.json',)
L374 actual == args → ({'fixture': 'lambda'},) == ({'fixture': 'lambda'},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'fixture': ...-validated'},) == ({'fixture': ...-validated'},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'fixture': ...-validated'},) == ({'fixture': ...-validated'},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'fixture': 'browser'},) == ({'fixture': 'browser'},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'fixture': 'native'},) == ({'fixture': 'native'},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'fixture': 'wasm'},) == ({'fixture': 'wasm'},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L398 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
期待した例外 ValueError → 操作案内の画像がありません。screenshots/fixture.png
L363 path == out → PosixPath('build/evidence') == PosixPath('build/evidence')
L393 path == out and actual == requirements → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'fixture::te...: 'FIX-001'}]} == {'fixture::te...: 'FIX-001'}]}
L394 steps == (plan if (out / "evidence.md").exists() else []) → ['fixture plan'] == ['fixture plan']
L374 actual == args → ({'openapi': ..., ...}, ...},) == ({'openapi': ..., ...}, ...},)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...gi/packages')) == (PosixPath('b...gi/packages'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...ests/formal')) == (PosixPath('b...ests/formal'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'Resources'...eaab4f08ad97') == ({'Resources'...eaab4f08ad97')
L375 actual_kwargs == (kwargs or {}) → {} == {}
L418 path == out and config == infrastructure → (PosixPath('build/evidence') == PosixPath('build/evidence') and {'Resources':...S3::Bucket'}}} == {'Resources':...S3::Bucket'}}}
L419 evidence == (cap_result if (out / capacity.REPORT.name).exists() else None) → {'validated': 'capacity'} == {'validated': 'capacity'}
L374 actual == args → (PosixPath('b...i/fumitsugi')) == (PosixPath('b...i/fumitsugi'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('build/evidence'),) == (PosixPath('build/evidence'),)
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → (PosixPath('b...}, ...}, ...}) == (PosixPath('b...}, ...}, ...})
L375 actual_kwargs == (kwargs or {}) → {} == {}
L374 actual == args → ({'attempt': ...mplate.json')) == ({'attempt': ...mplate.json'))
L375 actual_kwargs == (kwargs or {}) → {} == {}
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: 'build/evidence/synthetic-lifecycle-coverage.json'
L603 not (out / "coverage.md").exists() → not False
```
