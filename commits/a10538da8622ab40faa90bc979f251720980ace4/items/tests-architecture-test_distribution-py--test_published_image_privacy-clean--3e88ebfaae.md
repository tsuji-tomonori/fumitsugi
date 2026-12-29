# 掲載画像がない場合や、対照の未検出、認証値やメールの写り込み、文字認識の失敗で配布前の検査を止める。

検査項目 `tests/architecture/test_distribution.py::test_published_image_privacy[clean]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L183 args == ["tesseract", str(image), "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L184 capture_output and text and check and timeout == 60 → (True and True and True and 60 == 60)
L185 env == os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"} → {'ACCEPT_EULA...ED': '1', ...} == {'ACCEPT_EULA...ED': '1', ...}
L183 args == ["tesseract", str(image), "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L184 capture_output and text and check and timeout == 60 → (True and True and True and 60 == 60)
L185 env == os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"} → {'ACCEPT_EULA...ED': '1', ...} == {'ACCEPT_EULA...ED': '1', ...}
L183 args == ["tesseract", str(image), "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L184 capture_output and text and check and timeout == 60 → (True and True and True and 60 == 60)
L185 env == os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"} → {'ACCEPT_EULA...ED': '1', ...} == {'ACCEPT_EULA...ED': '1', ...}
L228 observed[0] == control and sorted(observed[1:]) == sorted([overview, screenshot]) → (PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/control.png') == PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/control.png') and [PosixPath('/...approve.png')] == [PosixPath('/...approve.png')]
L242 screen_privacy.png_pixels(low) == 5_998_000 → 5998000 == 5998000
L243 screen_privacy.png_pixels(high) == 6_000_000 → 6000000 == 6000000
L244 screen_privacy.png_pixels(giant) == 25_082_880 → 25082880 == 25082880
期待した例外 ValueError → 掲載画像のPNG寸法が不正です: 06-invalid.png
期待した例外 ValueError → 掲載画像のPNG寸法が不正です: 06-invalid.png
L267 not (set(large) & active) → not ({PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/04-large.png'), PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/05-giant.png')} & set())
L267 not (set(large) & active) → not ({PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/04-large.png'), PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/05-giant.png')} & {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png')})
L267 not (set(large) & active) → not ({PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/04-large.png'), PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/05-giant.png')} & {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png')})
L265 not active and small <= completed → (not set() and {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png'), PosixPath('/...PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/guide-images/03-near-limit.png')} <= {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png'), PosixPath('/...PosixPath('/tmp/pyte
L265 not active and small <= completed → (not set() and {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png'), PosixPath('/...PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/guide-images/03-near-limit.png')} <= {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png'), PosixPath('/...PosixPath('/tmp/pyte
L292 completed == small | set(large) → {PosixPath('/...r-limit.png')} == {PosixPath('/...r-limit.png')}
L299 called[0] == control and called[-2:] == large → (PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/control.png') == PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/control.png') and [PosixPath('/...5-giant.png')] == [PosixPath('/...5-giant.png')]
L300 len(called) == len(set(called)) == 6 → 6 == 6
L267 not (set(large) & active) → not ({PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/04-large.png'), PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/05-giant.png')} & set())
L267 not (set(large) & active) → not ({PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/04-large.png'), PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/05-giant.png')} & {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png')})
L267 not (set(large) & active) → not ({PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/04-large.png'), PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/05-giant.png')} & {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png')})
L265 not active and small <= completed → (not set() and {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png'), PosixPath('/...PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/guide-images/03-near-limit.png')} <= {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png'), PosixPath('/...PosixPath('/tmp/pyte
L265 not active and small <= completed → (not set() and {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png'), PosixPath('/...PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/guide-images/03-near-limit.png')} <= {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png'), PosixPath('/...PosixPath('/tmp/pyte
期待した例外 ValueError → 掲載画像に認証値・メールの候補があります: 05-giant.png
L299 called[0] == control and called[-2:] == large → (PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/control.png') == PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/control.png') and [PosixPath('/...5-giant.png')] == [PosixPath('/...5-giant.png')]
L300 len(called) == len(set(called)) == 6 → 6 == 6
L267 not (set(large) & active) → not ({PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/04-large.png'), PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/05-giant.png')} & set())
L267 not (set(large) & active) → not ({PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/04-large.png'), PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/05-giant.png')} & {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png')})
L267 not (set(large) & active) → not ({PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/04-large.png'), PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/05-giant.png')} & set())
L265 not active and small <= completed → (not set() and {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png'), PosixPath('/...PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/guide-images/03-near-limit.png')} <= {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png'), PosixPath('/...PosixPath('/tmp/pyte
L265 not active and small <= completed → (not set() and {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png'), PosixPath('/...PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/guide-images/03-near-limit.png')} <= {PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/01-overview.png'), PosixPath('/...PosixPath('/tmp/pyte
期待した例外 TimeoutExpired → Command '['tesseract', '/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/screenshots/05-giant.png']' timed out after 60 seconds
L299 called[0] == control and called[-2:] == large → (PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/control.png') == PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_c0/control.png') and [PosixPath('/...5-giant.png')] == [PosixPath('/...5-giant.png')]
L300 len(called) == len(set(called)) == 6 → 6 == 6
```
