# 掲載画像がない場合や、対照の未検出、認証値やメールの写り込み、文字認識の失敗で配布前の検査を止める。

検査項目 `tests/architecture/test_distribution.py::test_published_image_privacy[ocr-error]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L188 args == ["tesseract", str(image), "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L189 capture_output and text and check and timeout == 60 → (True and True and True and 60 == 60)
L190 env == os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"} → {'ACCEPT_EULA...ED': '1', ...} == {'ACCEPT_EULA...ED': '1', ...}
L188 args == ["tesseract", str(image), "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L189 capture_output and text and check and timeout == 60 → (True and True and True and 60 == 60)
L190 env == os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"} → {'ACCEPT_EULA...ED': '1', ...} == {'ACCEPT_EULA...ED': '1', ...}
L188 args == ["tesseract", str(image), "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L189 capture_output and text and check and timeout == 60 → (True and True and True and 60 == 60)
L190 env == os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"} → {'ACCEPT_EULA...ED': '1', ...} == {'ACCEPT_EULA...ED': '1', ...}
期待した例外 CalledProcessError → Command '['tesseract', '/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_o0/screenshots/guide-images/02-approve.png', 'stdout', '-l', 'eng']' returned non-zero exit status 1.
L224 observed[0] == control and sorted(observed[1:]) == sorted([overview, screenshot]) → (PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_o0/control.png') == PosixPath('/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_o0/control.png') and [PosixPath('/...approve.png')] == [PosixPath('/...approve.png')]
```
