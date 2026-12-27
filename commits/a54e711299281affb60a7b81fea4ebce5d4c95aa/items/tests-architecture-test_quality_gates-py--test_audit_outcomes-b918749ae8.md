# 固定依存の脆弱性と取得失敗を区別し、ブラウザーの一時的な取得障害だけを最大3回試す。

検査項目 `tests/architecture/test_quality_gates.py::test_audit_outcomes`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1743 audit_step["if"] == "${{ !cancelled() }}" → '${{ !cancelled() }}' == '${{ !cancelled() }}'
L1744 audit_step["env"]["AUDIT_PREREQUISITES"] == "${{ job.status == 'success' }}" → "${{ job.stat... 'success' }}" == "${{ job.stat... 'success' }}"
L1793 {job for job, commands in installs.items() if commands} == jobs → {'distributio...erage-b', ...} == {'distributio...erage-b', ...}
L1796 installs[job] == [command] → ['.venv/bin/p... --with-deps'] == ['.venv/bin/p... --with-deps']
L1796 installs[job] == [command] → ['.venv/bin/p... --with-deps'] == ['.venv/bin/p... --with-deps']
L1796 installs[job] == [command] → ['.venv/bin/p... --with-deps'] == ['.venv/bin/p... --with-deps']
L1796 installs[job] == [command] → ['python -m p... --with-deps'] == ['python -m p... --with-deps']
L1796 installs[job] == [command] → ['.venv/bin/p... --with-deps'] == ['.venv/bin/p... --with-deps']
L1796 installs[job] == [command] → ['.venv/bin/p... --with-deps'] == ['.venv/bin/p... --with-deps']
L1796 installs[job] == [command] → ['.venv/bin/p... --with-deps'] == ['.venv/bin/p... --with-deps']
L1793 {job for job, commands in installs.items() if commands} == jobs → {'deploy'} == {'deploy'}
L1796 installs[job] == [command] → ['python -m p... --with-deps'] == ['python -m p... --with-deps']
L1849 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
L1867 run.call_args_list == [setup, get, get] and wait.call_args_list == [call(1)] → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
L1867 run.call_args_list == [setup, get, get] and wait.call_args_list == [call(1)] → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
L1867 run.call_args_list == [setup, get, get] and wait.call_args_list == [call(1)] → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
L1867 run.call_args_list == [setup, get, get] and wait.call_args_list == [call(1)] → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
L1867 run.call_args_list == [setup, get, get] and wait.call_args_list == [call(1)] → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
L1867 run.call_args_list == [setup, get, get] and wait.call_args_list == [call(1)] → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
L1867 run.call_args_list == [setup, get, get] and wait.call_args_list == [call(1)] → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1873 run.call_args_list == [setup, get, get, get] and wait.call_args_list == [call(1), call(2)] → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1897 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得に失敗しました。
L1904 run.call_args_list == [setup, get, get] and wait.call_args_list == [call(1)] → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → Chromiumの配布物の取得結果と終了コードが一致しません。
L1909 run.call_args_list == [setup, get] and not wait.called → ([call(['/tmp/... timeout=120)] == [call(['/tmp/... timeout=120)]
期待した例外 RuntimeError → ChromiumのOS依存の準備に失敗しました。
L1916 run.call_args_list == [setup] and not wait.called → ([call(['/tmp/... timeout=180)] == [call(['/tmp/... timeout=180)]
期待した例外 RuntimeError → ChromiumのOS依存の準備に失敗しました。
L1916 run.call_args_list == [setup] and not wait.called → ([call(['/tmp/... timeout=180)] == [call(['/tmp/... timeout=180)]
期待した例外 ValueError → Chromiumの取得コマンドが一致しません。
L1927 not run.called and not wait.called → (not False and not False)
期待した例外 ValueError → Chromiumの取得コマンドが一致しません。
L1927 not run.called and not wait.called → (not False and not False)
期待した例外 ValueError → Chromiumの取得コマンドが一致しません。
L1927 not run.called and not wait.called → (not False and not False)
期待した例外 ValueError → Chromiumの取得コマンドが一致しません。
L1927 not run.called and not wait.called → (not False and not False)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L2054 candidate["status"] == expected and candidate["commit"] == head → ('\u5408\u683c' == '\u5408\u683c'
L2055 encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"} → ('\u5408\u683c' == '\u5408\u683c'
L2056 comparison["status"] == "復元" and comparison["commit"] == base → ('\u5fa9\u5143' == '\u5fa9\u5143'
L2062 old["lock"] == old_hash and old["requirements"] → ('794ede943fee...14d01cc5ca3d8' == '794ede943fee...14d01cc5ca3d8'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'requirements-sample': '1'} == {'requirements-sample': '1'}
L2062 old["lock"] == old_hash and old["requirements"] → ('b1e69dd74138...78d6af8ac05fd' == 'b1e69dd74138...78d6af8ac05fd'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'encoder-sample': '1'} == {'encoder-sample': '1'}
L2064 ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls → (('audit', 'encoder_sample', '2') in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1'), ('base', 'encoder_sample', '1')] and ('audit', 'encoder_sample', '1') not in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample'
L2065 candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest() → '7b63fd756b2d...46e08ffeaef81' == '7b63fd756b2d...46e08ffeaef81'
L2066 len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        ) → 1 == 1
L2070 artifacts.exists() == (expected != "取得失敗") → True == ('合格' != '取得失敗')
L2071 all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json")) → True
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2054 candidate["status"] == expected and candidate["commit"] == head → ('\u8106\u5f31\u6027' == '\u8106\u5f31\u6027'
L2055 encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"} → ('\u5408\u683c' == '\u5408\u683c'
L2056 comparison["status"] == "復元" and comparison["commit"] == base → ('\u5fa9\u5143' == '\u5fa9\u5143'
L2062 old["lock"] == old_hash and old["requirements"] → ('794ede943fee...14d01cc5ca3d8' == '794ede943fee...14d01cc5ca3d8'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'requirements-sample': '1'} == {'requirements-sample': '1'}
L2062 old["lock"] == old_hash and old["requirements"] → ('b1e69dd74138...78d6af8ac05fd' == 'b1e69dd74138...78d6af8ac05fd'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'encoder-sample': '1'} == {'encoder-sample': '1'}
L2064 ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls → (('audit', 'encoder_sample', '2') in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1'), ('base', 'encoder_sample', '1')] and ('audit', 'encoder_sample', '1') not in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample'
L2065 candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest() → '7b63fd756b2d...46e08ffeaef81' == '7b63fd756b2d...46e08ffeaef81'
L2066 len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        ) → 1 == 1
L2070 artifacts.exists() == (expected != "取得失敗") → True == ('脆弱性' != '取得失敗')
L2071 all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json")) → True
L2074 audited["name"] == "requirements-sample" and audited["version"] == "2" → ('requirements-sample' == 'requirements-sample'
L2075 audited["vulns"] == [
                dict(id="FIXTURE-001", fix_versions=["3"] if outcome == "vulnerability" else [])
            ] → [{'id': 'FIXT...ions': ['3']}] == [{'id': 'FIXT...ions': ['3']}]
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2054 candidate["status"] == expected and candidate["commit"] == head → ('\u8106\u5f31\u6027' == '\u8106\u5f31\u6027'
L2055 encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"} → ('\u5408\u683c' == '\u5408\u683c'
L2056 comparison["status"] == "復元" and comparison["commit"] == base → ('\u5fa9\u5143' == '\u5fa9\u5143'
L2062 old["lock"] == old_hash and old["requirements"] → ('794ede943fee...14d01cc5ca3d8' == '794ede943fee...14d01cc5ca3d8'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'requirements-sample': '1'} == {'requirements-sample': '1'}
L2062 old["lock"] == old_hash and old["requirements"] → ('b1e69dd74138...78d6af8ac05fd' == 'b1e69dd74138...78d6af8ac05fd'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'encoder-sample': '1'} == {'encoder-sample': '1'}
L2064 ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls → (('audit', 'encoder_sample', '2') in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1'), ('base', 'encoder_sample', '1')] and ('audit', 'encoder_sample', '1') not in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample'
L2065 candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest() → '7b63fd756b2d...46e08ffeaef81' == '7b63fd756b2d...46e08ffeaef81'
L2066 len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        ) → 1 == 1
L2070 artifacts.exists() == (expected != "取得失敗") → True == ('脆弱性' != '取得失敗')
L2071 all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json")) → True
L2074 audited["name"] == "requirements-sample" and audited["version"] == "2" → ('requirements-sample' == 'requirements-sample'
L2075 audited["vulns"] == [
                dict(id="FIXTURE-001", fix_versions=["3"] if outcome == "vulnerability" else [])
            ] → [{'id': 'FIXT...ersions': []}] == [{'id': 'FIXT...ersions': []}]
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2054 candidate["status"] == expected and candidate["commit"] == head → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L2055 encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"} → ('\u5408\u683c' == '\u5408\u683c'
L2056 comparison["status"] == "復元" and comparison["commit"] == base → ('\u5fa9\u5143' == '\u5fa9\u5143'
L2062 old["lock"] == old_hash and old["requirements"] → ('794ede943fee...14d01cc5ca3d8' == '794ede943fee...14d01cc5ca3d8'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'requirements-sample': '1'} == {'requirements-sample': '1'}
L2062 old["lock"] == old_hash and old["requirements"] → ('b1e69dd74138...78d6af8ac05fd' == 'b1e69dd74138...78d6af8ac05fd'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'encoder-sample': '1'} == {'encoder-sample': '1'}
L2064 ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls → (('audit', 'encoder_sample', '2') in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1'), ('base', 'encoder_sample', '1')] and ('audit', 'encoder_sample', '1') not in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample'
L2065 candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest() → '7b63fd756b2d...46e08ffeaef81' == '7b63fd756b2d...46e08ffeaef81'
L2066 len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        ) → 1 == 1
L2070 artifacts.exists() == (expected != "取得失敗") → False == ('取得失敗' != '取得失敗')
L2071 all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json")) → True
L2085 candidate["error"] == ("TimeoutExpired" if outcome == "timeout" else "FileNotFoundError") → 'FileNotFoundError' == 'FileNotFoundError'
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2054 candidate["status"] == expected and candidate["commit"] == head → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L2055 encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"} → ('\u5408\u683c' == '\u5408\u683c'
L2056 comparison["status"] == "復元" and comparison["commit"] == base → ('\u5fa9\u5143' == '\u5fa9\u5143'
L2062 old["lock"] == old_hash and old["requirements"] → ('794ede943fee...14d01cc5ca3d8' == '794ede943fee...14d01cc5ca3d8'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'requirements-sample': '1'} == {'requirements-sample': '1'}
L2062 old["lock"] == old_hash and old["requirements"] → ('b1e69dd74138...78d6af8ac05fd' == 'b1e69dd74138...78d6af8ac05fd'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'encoder-sample': '1'} == {'encoder-sample': '1'}
L2064 ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls → (('audit', 'encoder_sample', '2') in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1'), ('base', 'encoder_sample', '1')] and ('audit', 'encoder_sample', '1') not in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample'
L2065 candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest() → '7b63fd756b2d...46e08ffeaef81' == '7b63fd756b2d...46e08ffeaef81'
L2066 len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        ) → 1 == 1
L2070 artifacts.exists() == (expected != "取得失敗") → False == ('取得失敗' != '取得失敗')
L2071 all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json")) → True
L2085 candidate["error"] == ("TimeoutExpired" if outcome == "timeout" else "FileNotFoundError") → 'TimeoutExpired' == 'TimeoutExpired'
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2054 candidate["status"] == expected and candidate["commit"] == head → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L2055 encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"} → ('\u5408\u683c' == '\u5408\u683c'
L2056 comparison["status"] == "復元" and comparison["commit"] == base → ('\u5fa9\u5143' == '\u5fa9\u5143'
L2062 old["lock"] == old_hash and old["requirements"] → ('794ede943fee...14d01cc5ca3d8' == '794ede943fee...14d01cc5ca3d8'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'requirements-sample': '1'} == {'requirements-sample': '1'}
L2062 old["lock"] == old_hash and old["requirements"] → ('b1e69dd74138...78d6af8ac05fd' == 'b1e69dd74138...78d6af8ac05fd'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'encoder-sample': '1'} == {'encoder-sample': '1'}
L2064 ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls → (('audit', 'encoder_sample', '2') in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1'), ('base', 'encoder_sample', '1')] and ('audit', 'encoder_sample', '1') not in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample'
L2065 candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest() → '7b63fd756b2d...46e08ffeaef81' == '7b63fd756b2d...46e08ffeaef81'
L2066 len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        ) → 1 == 1
L2070 artifacts.exists() == (expected != "取得失敗") → False == ('取得失敗' != '取得失敗')
L2071 all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json")) → True
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2054 candidate["status"] == expected and candidate["commit"] == head → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L2055 encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"} → ('\u5408\u683c' == '\u5408\u683c'
L2056 comparison["status"] == "復元" and comparison["commit"] == base → ('\u5fa9\u5143' == '\u5fa9\u5143'
L2062 old["lock"] == old_hash and old["requirements"] → ('794ede943fee...14d01cc5ca3d8' == '794ede943fee...14d01cc5ca3d8'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'requirements-sample': '1'} == {'requirements-sample': '1'}
L2062 old["lock"] == old_hash and old["requirements"] → ('b1e69dd74138...78d6af8ac05fd' == 'b1e69dd74138...78d6af8ac05fd'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'encoder-sample': '1'} == {'encoder-sample': '1'}
L2064 ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls → (('audit', 'encoder_sample', '2') in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1'), ('base', 'encoder_sample', '1')] and ('audit', 'encoder_sample', '1') not in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample'
L2065 candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest() → '7b63fd756b2d...46e08ffeaef81' == '7b63fd756b2d...46e08ffeaef81'
L2066 len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        ) → 1 == 1
L2070 artifacts.exists() == (expected != "取得失敗") → False == ('取得失敗' != '取得失敗')
L2071 all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json")) → True
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2054 candidate["status"] == expected and candidate["commit"] == head → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L2055 encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"} → ('\u5408\u683c' == '\u5408\u683c'
L2056 comparison["status"] == "復元" and comparison["commit"] == base → ('\u5fa9\u5143' == '\u5fa9\u5143'
L2062 old["lock"] == old_hash and old["requirements"] → ('794ede943fee...14d01cc5ca3d8' == '794ede943fee...14d01cc5ca3d8'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'requirements-sample': '1'} == {'requirements-sample': '1'}
L2062 old["lock"] == old_hash and old["requirements"] → ('b1e69dd74138...78d6af8ac05fd' == 'b1e69dd74138...78d6af8ac05fd'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'encoder-sample': '1'} == {'encoder-sample': '1'}
L2064 ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls → (('audit', 'encoder_sample', '2') in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1'), ('base', 'encoder_sample', '1')] and ('audit', 'encoder_sample', '1') not in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample'
L2065 candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest() → '7b63fd756b2d...46e08ffeaef81' == '7b63fd756b2d...46e08ffeaef81'
L2066 len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        ) → 1 == 1
L2070 artifacts.exists() == (expected != "取得失敗") → False == ('取得失敗' != '取得失敗')
L2071 all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json")) → True
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2054 candidate["status"] == expected and candidate["commit"] == head → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L2055 encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"} → ('\u5408\u683c' == '\u5408\u683c'
L2056 comparison["status"] == "復元" and comparison["commit"] == base → ('\u5fa9\u5143' == '\u5fa9\u5143'
L2062 old["lock"] == old_hash and old["requirements"] → ('794ede943fee...14d01cc5ca3d8' == '794ede943fee...14d01cc5ca3d8'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'requirements-sample': '1'} == {'requirements-sample': '1'}
L2062 old["lock"] == old_hash and old["requirements"] → ('b1e69dd74138...78d6af8ac05fd' == 'b1e69dd74138...78d6af8ac05fd'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'encoder-sample': '1'} == {'encoder-sample': '1'}
L2064 ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls → (('audit', 'encoder_sample', '2') in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1'), ('base', 'encoder_sample', '1')] and ('audit', 'encoder_sample', '1') not in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample'
L2065 candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest() → '7b63fd756b2d...46e08ffeaef81' == '7b63fd756b2d...46e08ffeaef81'
L2066 len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        ) → 1 == 1
L2070 artifacts.exists() == (expected != "取得失敗") → False == ('取得失敗' != '取得失敗')
L2071 all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json")) → True
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2054 candidate["status"] == expected and candidate["commit"] == head → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L2055 encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"} → ('\u5408\u683c' == '\u5408\u683c'
L2056 comparison["status"] == "復元" and comparison["commit"] == base → ('\u5fa9\u5143' == '\u5fa9\u5143'
L2062 old["lock"] == old_hash and old["requirements"] → ('794ede943fee...14d01cc5ca3d8' == '794ede943fee...14d01cc5ca3d8'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'requirements-sample': '1'} == {'requirements-sample': '1'}
L2062 old["lock"] == old_hash and old["requirements"] → ('b1e69dd74138...78d6af8ac05fd' == 'b1e69dd74138...78d6af8ac05fd'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'encoder-sample': '1'} == {'encoder-sample': '1'}
L2064 ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls → (('audit', 'encoder_sample', '2') in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1'), ('base', 'encoder_sample', '1')] and ('audit', 'encoder_sample', '1') not in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample'
L2065 candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest() → '7b63fd756b2d...46e08ffeaef81' == '7b63fd756b2d...46e08ffeaef81'
L2066 len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        ) → 1 == 1
L2070 artifacts.exists() == (expected != "取得失敗") → False == ('取得失敗' != '取得失敗')
L2071 all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json")) → True
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2054 candidate["status"] == expected and candidate["commit"] == head → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L2055 encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"} → ('\u5408\u683c' == '\u5408\u683c'
L2056 comparison["status"] == "復元" and comparison["commit"] == base → ('\u5fa9\u5143' == '\u5fa9\u5143'
L2062 old["lock"] == old_hash and old["requirements"] → ('794ede943fee...14d01cc5ca3d8' == '794ede943fee...14d01cc5ca3d8'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'requirements-sample': '1'} == {'requirements-sample': '1'}
L2062 old["lock"] == old_hash and old["requirements"] → ('b1e69dd74138...78d6af8ac05fd' == 'b1e69dd74138...78d6af8ac05fd'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'encoder-sample': '1'} == {'encoder-sample': '1'}
L2064 ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls → (('audit', 'encoder_sample', '2') in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1'), ('base', 'encoder_sample', '1')] and ('audit', 'encoder_sample', '1') not in [('head', 'requirements_sample', '2'), ('audit', 'requirements_sample', '2'), ('head', 'encoder_sample'
L2065 candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest() → '7b63fd756b2d...46e08ffeaef81' == '7b63fd756b2d...46e08ffeaef81'
L2066 len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        ) → 1 == 1
L2070 artifacts.exists() == (expected != "取得失敗") → False == ('取得失敗' != '取得失敗')
L2071 all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json")) → True
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2054 candidate["status"] == expected and candidate["commit"] == head → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L2055 encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"} → ('\u5408\u683c' == '\u5408\u683c'
L2056 comparison["status"] == "復元" and comparison["commit"] == base → ('\u5fa9\u5143' == '\u5fa9\u5143'
L2062 old["lock"] == old_hash and old["requirements"] → ('794ede943fee...14d01cc5ca3d8' == '794ede943fee...14d01cc5ca3d8'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'requirements-sample': '1'} == {'requirements-sample': '1'}
L2062 old["lock"] == old_hash and old["requirements"] → ('b1e69dd74138...78d6af8ac05fd' == 'b1e69dd74138...78d6af8ac05fd'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'encoder-sample': '1'} == {'encoder-sample': '1'}
L2064 ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls → (('audit', 'encoder_sample', '2') in [('head', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1'), ('base', 'encoder_sample', '1')] and ('audit', 'encoder_sample', '1') not in [('head', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1')
L2065 candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest() → '7b63fd756b2d...46e08ffeaef81' == '7b63fd756b2d...46e08ffeaef81'
L2066 len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        ) → 0 == 0
L2070 artifacts.exists() == (expected != "取得失敗") → False == ('取得失敗' != '取得失敗')
L2071 all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json")) → True
L2079 (
                candidate["stage"] == "固定一覧出力"
                and candidate["requirements"] is None
                and candidate["exit"] == 3
            ) → ('\u56fa\u5b9a...7\u51fa\u529b' == '\u56fa\u5b9a...7\u51fa\u529b'
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2054 candidate["status"] == expected and candidate["commit"] == head → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L2055 encoder["status"] == "合格" and encoder["packages"] == {"encoder-sample": "2"} → ('\u5408\u683c' == '\u5408\u683c'
L2056 comparison["status"] == "復元" and comparison["commit"] == base → ('\u5fa9\u5143' == '\u5fa9\u5143'
L2062 old["lock"] == old_hash and old["requirements"] → ('794ede943fee...14d01cc5ca3d8' == '794ede943fee...14d01cc5ca3d8'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'requirements-sample': '1'} == {'requirements-sample': '1'}
L2062 old["lock"] == old_hash and old["requirements"] → ('b1e69dd74138...78d6af8ac05fd' == 'b1e69dd74138...78d6af8ac05fd'
L2063 old["packages"] == {f"{name}-sample": "1"} → {'encoder-sample': '1'} == {'encoder-sample': '1'}
L2064 ("audit", "encoder_sample", "2") in calls and ("audit", "encoder_sample", "1") not in calls → (('audit', 'encoder_sample', '2') in [('head', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1'), ('base', 'encoder_sample', '1')] and ('audit', 'encoder_sample', '1') not in [('head', 'requirements_sample', '2'), ('head', 'encoder_sample', '2'), ('audit', 'encoder_sample', '2'), ('base', 'requirements_sample', '1')
L2065 candidate["lock"] == hashlib.sha256((root / "uv.lock").read_bytes()).hexdigest() → '7b63fd756b2d...46e08ffeaef81' == '7b63fd756b2d...46e08ffeaef81'
L2066 len([call for call in calls if call[0] == "audit" and call[1] == "requirements_sample"]) == (
            0 if outcome.startswith("export-") else 1
        ) → 0 == 0
L2070 artifacts.exists() == (expected != "取得失敗") → False == ('取得失敗' != '取得失敗')
L2071 all("DO_NOT_PUBLISH" not in f.read_text() for f in dest.glob("*.json")) → True
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2091 json.loads((dest / "comparison-result.json").read_text())["status"] == "取得失敗" → '\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L2097 json.loads((dest / "comparison-result.json").read_text())["status"] == "対象外" → '\u5bfe\u8c61\u5916' == '\u5bfe\u8c61\u5916'
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2103 not calls → not []
L2106 blocked["status"] == "取得失敗" and blocked["stage"] == "前提条件" → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L2107 blocked["lock"] and blocked["requirements"] is None → ('7b63fd756b2da8da311c3d753daca21ee0e74ecf9052d0db64646e08ffeaef81' and None is None)
L2108 not (dest / f"{name}.json").exists() → not False
L2106 blocked["status"] == "取得失敗" and blocked["stage"] == "前提条件" → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L2107 blocked["lock"] and blocked["requirements"] is None → ('e44fd0c7b197bb73cc0bdf8a4106a38c5282a41c9276be01a2c45f5142325ae3' and None is None)
L2108 not (dest / f"{name}.json").exists() → not False
L2110 blocked_base["status"] == "取得失敗" and blocked_base["projects"]["encoder"]["lock"] → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
L1987 args[:4] == ["uvx", "--python", sys.executable, "pip-audit==2.10.0"] → ['uvx', '--py...udit==2.10.0'] == ['uvx', '--py...udit==2.10.0']
L1988 "--no-deps" in args and "--disable-pip" in args and kwargs["timeout"] == 300 → ('--no-deps' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and '--disable-pip' in ['uvx', '--python', '/home/runner/work/fumitsugi/fumitsugi/.venv/bin/python', 'pip-audit==2.10.0', '--disable-pip', '--no-deps', ...] and 300 == 300)
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...] and '--no-header' in ['uv', 'export', '--locked', '--all-groups', '--no-emit-project', '--no-hashes', ...])
L1980 "--locked" in args and "--no-header" in args → ('--locked' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...] and '--no-header' in ['uv', 'export', '--locked', '--no-emit-project', '--no-hashes', '--no-header', ...])
期待した例外 SystemExit → 固定依存の監査結果を確認してください。
L2117 failed["status"] == "取得失敗" and failed["stage"] == "チェックアウト照合" → ('\u53d6\u5f97\u5931\u6557' == '\u53d6\u5f97\u5931\u6557'
L2118 failed["commit"] == head and failed["lock"] and failed["requirements"] is None → ('b1bd376be0d7...7f5e3bd25717b' == 'b1bd376be0d7...7f5e3bd25717b'
```
