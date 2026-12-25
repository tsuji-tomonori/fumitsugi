# 実行元・再試行・要件変更・再生成・公開証跡を独立期待値で照合し、欠測や改変を拒む。

検査項目 `tests/architecture/test_expanded_unit88.py::test_expanded_provenance_unit_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L627 producer["source"] == source and producer["attempt"] == 3 → ({'event': 'pu...n': '42', ...} == {'repository'...'pr': '', ...}
L628 producer["jobs"]["distribution"]["artifact"] == "2" → '2' == '2'
L629 producer["reachability"]["artifact"] == "6" → '6' == '6'
L661 capsys.readouterr().out.strip() == "artifact=2" → 'artifact=2' == 'artifact=2'
L662 [call[-1].split("?")[0].split("/")[-1] for call in requests] == [
            "jobs",
            "artifacts",
            "producers.json",
        ] → ['jobs', 'art...oducers.json'] == ['jobs', 'art...oducers.json']
L668 capsys.readouterr().out.strip() == "artifact=10" → 'artifact=10' == 'artifact=10'
L697 json.loads((out / "requirements.json").read_text()) == {"tests/test_case.py::test_case": "初版条件"} → {'tests/test_...case': '初版条件'} == {'tests/test_...case': '初版条件'}
L705 json.loads((out / "requirements.json").read_text()) == {"tests/test_case.py::test_case": "改訂条件"} → {'tests/test_...case': '改訂条件'} == {'tests/test_...case': '改訂条件'}
L757 (dest / "screenshots/image.png").read_bytes() == b"synthetic" → b'synthetic' == b'synthetic'
L758 not (dest / name).exists() → not False
L757 (dest / "screenshots/image.png").read_bytes() == b"synthetic" → b'synthetic' == b'synthetic'
L758 not (dest / name).exists() → not False
L757 (dest / "screenshots/image.png").read_bytes() == b"synthetic" → b'synthetic' == b'synthetic'
L758 not (dest / name).exists() → not False
L757 (dest / "screenshots/image.png").read_bytes() == b"synthetic" → b'synthetic' == b'synthetic'
L758 not (dest / name).exists() → not False
L779 order == list(expected_outputs) → ['requirement..., 'design.md'] == ['requirement..., 'design.md']
L757 (dest / "screenshots/image.png").read_bytes() == b"synthetic" → b'synthetic' == b'synthetic'
L758 not (dest / name).exists() → not False
L757 (dest / "screenshots/image.png").read_bytes() == b"synthetic" → b'synthetic' == b'synthetic'
L758 not (dest / name).exists() → not False
L757 (dest / "screenshots/image.png").read_bytes() == b"synthetic" → b'synthetic' == b'synthetic'
L758 not (dest / name).exists() → not False
L757 (dest / "screenshots/image.png").read_bytes() == b"synthetic" → b'synthetic' == b'synthetic'
L758 not (dest / name).exists() → not False
L766 not list(dest.iterdir()) → not []
L766 not list(dest.iterdir()) → not []
L757 (dest / "screenshots/image.png").read_bytes() == b"synthetic" → b'synthetic' == b'synthetic'
L758 not (dest / name).exists() → not False
L757 (dest / "screenshots/image.png").read_bytes() == b"synthetic" → b'synthetic' == b'synthetic'
L758 not (dest / name).exists() → not False
L757 (dest / "screenshots/image.png").read_bytes() == b"synthetic" → b'synthetic' == b'synthetic'
L758 not (dest / name).exists() → not False
L757 (dest / "screenshots/image.png").read_bytes() == b"synthetic" → b'synthetic' == b'synthetic'
L758 not (dest / name).exists() → not False
L807 public.find("./properties/property[@name='nodeid']").get("value") == point → 'tests/test_c...py::test_case' == 'tests/test_c...py::test_case'
L808 (
        public.find("./properties/property[@name='observation']").get("value")
        == "HTTP 403 Basic [非表示] password=[非表示] [非表示] [非表示]"
    ) → 'HTTP 403 Bas...\u8868\u793a]' == 'HTTP 403 Bas...\u8868\u793a]'
L812 public.find("system-err") is None → None is None
L813 all(
        public.find(kind).text is None and not public.find(kind).attrib for kind in ("error", "failure", "skipped")
    ) → True
L832 revision["source"] == source and revision["attempt"] == 3 → ({'repository'...'pr': '', ...} == {'repository'...'pr': '', ...}
L833 revision["coverage"]["line"] == {"covered": 90, "total": 100, "minimum_percent": 90} → {'covered': 9..._percent': 90} == {'covered': 9..._percent': 90}
L834 revision["coverage"]["branch"] == {"covered": 85, "total": 100, "minimum_percent": 85} → {'covered': 8..._percent': 85} == {'covered': 8..._percent': 85}
L835 "90/100" in capsys.readouterr().out → '90/100' in '### 配布・公開証跡の照合（別プロセスを含む）\n- C0（行） 90/100、下限 90％\n- C1（分岐） 85/100、下限 85％\n'
L837 "一致しました" in capsys.readouterr().out → '一致しました' in '独立計測の元データ・検証元・試行が記録と一致しました。\n'
```
