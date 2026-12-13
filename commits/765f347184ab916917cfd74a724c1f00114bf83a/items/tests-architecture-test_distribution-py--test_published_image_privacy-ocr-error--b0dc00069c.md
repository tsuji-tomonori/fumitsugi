# 対照を認識し、公開用PNGにメールや認証値が写る場合、または文字認識が失敗した場合は配布前に止める。

検査項目 `tests/architecture/test_distribution.py::test_published_image_privacy[ocr-error]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L155 args == ["tesseract", str(image), "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L156 capture_output and text and check and timeout == 60 → (True and True and True and 60 == 60)
L155 args == ["tesseract", str(image), "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L156 capture_output and text and check and timeout == 60 → (True and True and True and 60 == 60)
L155 args == ["tesseract", str(image), "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L156 capture_output and text and check and timeout == 60 → (True and True and True and 60 == 60)
期待した例外 CalledProcessError → Command '['tesseract', '/tmp/pytest-of-runner/pytest-0/test_published_image_privacy_o0/screenshots/guide-images/02-approve.png', 'stdout', '-l', 'eng']' returned non-zero exit status 1.
L178 observed == [control, overview, screenshot] → [PosixPath('/...approve.png')] == [PosixPath('/...approve.png')]
```
