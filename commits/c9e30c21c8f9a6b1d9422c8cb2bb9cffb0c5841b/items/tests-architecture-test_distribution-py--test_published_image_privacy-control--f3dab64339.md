# 対照を認識し、公開用PNGにメールや認証値が写る場合、または文字認識が失敗した場合は配布前に止める。

検査項目 `tests/architecture/test_distribution.py::test_published_image_privacy[control]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L155 args == ["tesseract", str(image), "stdout", "-l", "eng"] → ['tesseract',..., '-l', 'eng'] == ['tesseract',..., '-l', 'eng']
L156 capture_output and text and check and timeout == 60 → (True and True and True and 60 == 60)
期待した例外 ValueError → 合成メールの写り込みを検出できません。
L174 observed == [control] → [PosixPath('/...control.png')] == [PosixPath('/...control.png')]
```
