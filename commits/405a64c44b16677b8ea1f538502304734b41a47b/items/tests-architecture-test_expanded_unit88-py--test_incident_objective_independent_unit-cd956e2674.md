# 配備障害の起票再試行・受入条件の重複と欠落・掲載画像の機密検査を独立した外部境界で確認する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_incident_objective_independent_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L5239 summary.read_text() == "障害の記録 #4\n" → '\u969c\u5bb3...18\u9332 #4\n' == '\u969c\u5bb3...18\u9332 #4\n'
L5240 len(calls) == 1 → 1 == 1
L5232 args[:4] == ["gh", "api", endpoint, "-f"] → ['gh', 'api',...issues', '-f'] == ['gh', 'api',...issues', '-f']
L5233 args[4] == "title=配備の失敗を確認する（実行 123）" → 'title=\u914d...84c 123\uff09' == 'title=\u914d...84c 123\uff09'
L5234 args[5] == "-f" and marker in args[6] and "f" * 40 in args[6] → ('-f' == '-f'
L5243 len(calls) == 3 and summary.read_text() == "障害の記録 #4\n障害の記録 #5\n" → (3 == 3 and '\u969c\u5bb3...18\u9332 #5\n' == '\u969c\u5bb3...18\u9332 #5\n'
L5246 len(calls) == 4 and summary.read_text() == "障害の記録 #4\n障害の記録 #5\n障害の記録 #5\n" → (4 == 4 and '\u969c\u5bb3...18\u9332 #5\n' == '\u969c\u5bb3...18\u9332 #5\n'
L5261 "QA-1" in result and "値を照合" in result and "GET /api/me" in result → ('QA-1' in '# 要求と受入条件\n\n## QA\n目的\n\n利用者\u3000利用者  \n前提\u3000条件  \n用語\u3000意味\n\n- `GET /api/me`\n\n- **QA-1** 値を照合\n  - 検査：`tes...--test_a-normal--5c4be807c2.md)\n  - [実行結果 `test_a[refused]`](items/tests-example-py--test_a-refused--2b6bb9cd4c.md)\n' and '値を照合' in '# 要求と受入条件\n\n## QA\n目的\n\n利用者\u3000利用者  \n前提\u3000条件  \n用語\u3000意味\n\n- `GET /api/me`\n\n- **QA-1** 値を照合\n  - 検査：`tes...--test_a-norm
L5262 "test_a[normal]" in result and "test_a[refused]" in result and "対象外" not in result → ('test_a[normal]' in '# 要求と受入条件\n\n## QA\n目的\n\n利用者\u3000利用者  \n前提\u3000条件  \n用語\u3000意味\n\n- `GET /api/me`\n\n- **QA-1** 値を照合\n  - 検査：`tes...--test_a-normal--5c4be807c2.md)\n  - [実行結果 `test_a[refused]`](items/tests-example-py--test_a-refused--2b6bb9cd4c.md)\n' and 'test_a[refused]' in '# 要求と受入条件\n\n## QA\n目的\n\n利用者\u3000利用者  \n前提\u3000条件  \n用語\u3000意味\n\n- `GET /api/me`\n\n- **QA-1** 値を照合\n  - 検査
期待した例外 ValueError → テスト名が重複しています。tests/other.py::test_a
期待した例外 ValueError → 受入テストの要求が重複しています。
L5271 args == ["tesseract", "synthetic.png", "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5272 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
L5288 screen_privacy.inspect("synthetic.png") is blocked → False is False
L5271 args == ["tesseract", "synthetic.png", "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5272 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
L5288 screen_privacy.inspect("synthetic.png") is blocked → True is True
L5271 args == ["tesseract", "synthetic.png", "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5272 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
L5288 screen_privacy.inspect("synthetic.png") is blocked → True is True
L5271 args == ["tesseract", "synthetic.png", "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5272 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
L5288 screen_privacy.inspect("synthetic.png") is blocked → True is True
L5300 screen_privacy.png_pixels(path) == dimensions[0] * dimensions[1] → 1024 == (32 * 32)
L5300 screen_privacy.png_pixels(path) == dimensions[0] * dimensions[1] → 1024 == (32 * 32)
L5300 screen_privacy.png_pixels(path) == dimensions[0] * dimensions[1] → 1536 == (48 * 32)
L5305 args == ["tesseract", args[1], "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5306 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
L5305 args == ["tesseract", args[1], "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5306 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
L5305 args == ["tesseract", args[1], "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5306 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
L5321 observed[0] == str(control) and sorted(observed[1:]) == sorted([str(clean), str(other)]) → ('/tmp/pytest-.../positive.png' == '/tmp/pytest-.../positive.png'
L5305 args == ["tesseract", args[1], "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5306 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
L5305 args == ["tesseract", args[1], "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5306 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
L5305 args == ["tesseract", args[1], "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5306 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
L5327 observed == [str(control), str(clean), str(other)] → ['/tmp/pytest...es/other.png'] == ['/tmp/pytest...es/other.png']
L5305 args == ["tesseract", args[1], "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5306 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
期待した例外 ValueError → 掲載画像のPNG寸法が不正です: clean.png
L5334 observed == [str(control)] → ['/tmp/pytest...positive.png'] == ['/tmp/pytest...positive.png']
L5336 screen_privacy.png_pixels(clean) == 32 * 32 → 1024 == (32 * 32)
L5305 args == ["tesseract", args[1], "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5306 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
L5305 args == ["tesseract", args[1], "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5306 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
L5305 args == ["tesseract", args[1], "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5306 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
期待した例外 ValueError → 掲載画像に認証値・メールの候補があります: other.png
L5305 args == ["tesseract", args[1], "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5306 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
期待した例外 ValueError → 合成メールの写り込みを検出できません。
L5305 args == ["tesseract", args[1], "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L5306 kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        } → {'capture_out...out': 60, ...} == {'capture_out...out': 60, ...}
期待した例外 ValueError → 掲載画像がありません。
```
