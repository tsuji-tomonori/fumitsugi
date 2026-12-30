# 一時Git履歴への保存・無変更の再実行・欠落だけの復旧を区別し、別版や破損証跡を拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_archive_recovery`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L930 len(recover(artifact, archive, source, [pull])) == 4 → 4 == 4
L947 recover(artifact, archive, source, [pull]) == [] → [] == []
L950 recover(artifact, archive, source, [pull]) == ["evidence.md"] → ['evidence.md'] == ['evidence.md']
L951 subprocess.check_output(["git", "-C", str(archive), "status", "--porcelain"]) == b"" → b'' == b''
期待した例外 ValueError → 既存証跡の内容が異なります。
期待した例外 ValueError → 版・実行元・内容の不一致: verification
期待した例外 ValueError → 統合版とマージ済みPRが一致しません。
期待した例外 ValueError → PR影響証跡と生成元台帳の対が不足しています。
期待した例外 ValueError → PR影響証跡と生成元台帳の対が不足しています。
期待した例外 ValueError → PR影響証跡の保存する検証元・試行が不一致です。
期待した例外 ValueError → PR影響証跡の保存する検証元・試行が不一致です。
期待した例外 ValueError → PR影響証跡の保存する検証元・試行が不一致です。
期待した例外 ValueError → PR影響証跡の保存する検証元・試行が不一致です。
期待した例外 ValueError → PR影響候補の分母・未追跡・宣言対象の分類が不一致です。
期待した例外 ValueError → PR影響証跡の保存する検証元・試行が不一致です。
L1060 (artifact / "verification.json").read_bytes() == before → b'{\n  "files...cc"\n  }\n}\n' == b'{\n  "files...cc"\n  }\n}\n'
L1061 set(recover(artifact, archive, source, [pull])) == {*originals, "verification.json"} → {'README.md',...ge.json', ...} == {'README.md',...ge.json', ...}
L1063 pointers.keys() == {"native-spreadsheet-coverage.json", "pr-impact.json", "tests.xml", "raw.bin"} | (
        {"producers.json"} if len(originals["producers.json"]) > limit else set()
    ) → dict_keys(['n... 'tests.xml']) == {'native-spre..., 'tests.xml'}
L1066 all(part["size"] <= limit for ptr in pointers.values() for part in ptr["parts"]) → True
L1067 {part["encoding"] for ptr in pointers.values() for part in ptr["parts"]} == {"gzip", "raw"} → {'gzip', 'raw'} == {'gzip', 'raw'}
L1068 (dest / "verification.json").read_bytes() == before → b'{\n  "files...cc"\n  }\n}\n' == b'{\n  "files...cc"\n  }\n}\n'
L1069 (artifact / "verification.json").read_bytes() == before → b'{\n  "files...cc"\n  }\n}\n' == b'{\n  "files...cc"\n  }\n}\n'
L1070 (dest / "image.png").read_bytes() == originals["image.png"] → b'\x89PNG\r\n...a\x1b\x1c\x1d' == b'\x89PNG\r\n...a\x1b\x1c\x1d'
L1072 (artifact / name).read_bytes() == raw → b'README' == b'README'
L1075 output.read_bytes() == raw → b'README' == b'README'
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_archive_recovery0/README.md.restored'
L1072 (artifact / name).read_bytes() == raw → b'Evidence' == b'Evidence'
L1075 output.read_bytes() == raw → b'Evidence' == b'Evidence'
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_archive_recovery0/evidence.md.restored'
L1072 (artifact / name).read_bytes() == raw → b'actual item' == b'actual item'
L1075 output.read_bytes() == raw → b'actual item' == b'actual item'
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_archive_recovery0/items_QA-001.md.restored'
L1072 (artifact / name).read_bytes() == raw → b'{"rows":[1,...1,1,1,1,1,2]}' == b'{"rows":[1,...1,1,1,1,1,2]}'
L1075 output.read_bytes() == raw → b'{"rows":[1,...1,1,1,1,1,2]}' == b'{"rows":[1,...1,1,1,1,1,2]}'
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_archive_recovery0/native-spreadsheet-coverage.json.restored'
L1072 (artifact / name).read_bytes() == raw → b'{"source": ...equired": []}' == b'{"source": ...equired": []}'
L1075 output.read_bytes() == raw → b'{"source": ...equired": []}' == b'{"source": ...equired": []}'
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_archive_recovery0/pr-impact.json.restored'
L1072 (artifact / name).read_bytes() == raw → b'{"source": ...tempt": "1"}}' == b'{"source": ...tempt": "1"}}'
L1075 output.read_bytes() == raw → b'{"source": ...tempt": "1"}}' == b'{"source": ...tempt": "1"}}'
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_archive_recovery0/producers.json.restored'
L1072 (artifact / name).read_bytes() == raw → b'<tests><tes...est/></tests>' == b'<tests><tes...est/></tests>'
L1075 output.read_bytes() == raw → b'<tests><tes...est/></tests>' == b'<tests><tes...est/></tests>'
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_archive_recovery0/tests.xml.restored'
L1072 (artifact / name).read_bytes() == raw → b'\x9dy\xb1\x...5i#\xa8Pp\x82' == b'\x9dy\xb1\x...5i#\xa8Pp\x82'
L1075 output.read_bytes() == raw → b'\x9dy\xb1\x...5i#\xa8Pp\x82' == b'\x9dy\xb1\x...5i#\xa8Pp\x82'
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_archive_recovery0/raw.bin.restored'
L1072 (artifact / name).read_bytes() == raw → b'\x89PNG\r\n...a\x1b\x1c\x1d' == b'\x89PNG\r\n...a\x1b\x1c\x1d'
L1075 output.read_bytes() == raw → b'\x89PNG\r\n...a\x1b\x1c\x1d' == b'\x89PNG\r\n...a\x1b\x1c\x1d'
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_archive_recovery0/image.png.restored'
L1072 (artifact / name).read_bytes() == raw → b'{"source": ...-001.md"}]}}}' == b'{"source": ...-001.md"}]}}}'
L1075 output.read_bytes() == raw → b'{"source": ...-001.md"}]}}}' == b'{"source": ...-001.md"}]}}}'
期待した例外 FileExistsError → [Errno 17] File exists: '/tmp/pytest-of-runner/pytest-0/test_archive_recovery0/condition-results.json.restored'
期待した例外 ValueError → 証跡の復元対象または出力先が不正です。
期待した例外 ValueError → 証跡の復元対象または出力先が不正です。
L1082 recover(artifact, archive, source, [pull]) == [] → [] == []
期待した例外 ValueError → 証跡の片に欠落・改変があります: archive-parts/035e64355a4fa814379afaec027d91b72467fd19c14c12672be432312807e17d/000000.part
L1094 recover(artifact, archive, source, [pull]) == [key] → ['native-spre...overage.json'] == ['native-spre...overage.json']
L1095 part.read_bytes() == chunk → b'\x1f\x8b\x0...0\x01\x00\x00' == b'\x1f\x8b\x0...0\x01\x00\x00'
期待した例外 ValueError → 証跡がありません: native-spreadsheet-coverage.json
L1099 recover(artifact, archive, source, [pull]) == [key] → ['native-spre...overage.json'] == ['native-spre...overage.json']
L1100 pointer.read_bytes() == encoded → b'{\n  "chunk...d74810d"\n}\n' == b'{\n  "chunk...d74810d"\n}\n'
期待した例外 ValueError → 証跡の片に欠落・改変があります: archive-parts/035e64355a4fa814379afaec027d91b72467fd19c14c12672be432312807e17d/000000.part
期待した例外 ValueError → 既存証跡の内容が異なります。
L1107 part.read_bytes() == changed → b'xxxxxxxxxxx...xxxxxxxxxxxxx' == b'xxxxxxxxxxx...xxxxxxxxxxxxx'
期待した例外 ValueError → 証跡の片に欠落・改変があります: archive-parts/035e64355a4fa814379afaec027d91b72467fd19c14c12672be432312807e17d/000000.part
期待した例外 ValueError → 既存証跡の内容が異なります。
L1107 part.read_bytes() == changed → b'\x1f\x8b\x0...6\x00\x01\x00' == b'\x1f\x8b\x0...6\x00\x01\x00'
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の原本が異なります: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の分割記録が不正です: native-spreadsheet-coverage.json
期待した例外 ValueError → 証跡の片を復元できません: archive-parts/035e64355a4fa814379afaec027d91b72467fd19c14c12672be432312807e17d/000000.part
期待した例外 ValueError → 片の復元サイズ超過
期待した例外 ValueError → 片の復元サイズが不一致です。
期待した例外 ValueError → 証跡の復元原本が不一致です。
期待した例外 ValueError → 証跡の余剰・二重表現があります。
期待した例外 ValueError → 既存証跡の内容が異なります。
期待した例外 ValueError → 証跡の余剰・二重表現があります。
期待した例外 ValueError → 証跡のリンク・特殊ファイルを保存しません。
L1179 storage.verify(legacy, limit=limit) == {} → {} == {}
L1180 storage.store(artifact, legacy, limit=limit) == [] → [] == []
期待した例外 ValueError → 証跡の分割上限が不正です。
期待した例外 ValueError → 証跡の分割上限が不正です。
期待した例外 ValueError → 証跡の分割上限が不正です。
L1196 not storage.safe_key(unsafe) → not False
L1196 not storage.safe_key(unsafe) → not False
L1196 not storage.safe_key(unsafe) → not False
L1196 not storage.safe_key(unsafe) → not False
L1196 not storage.safe_key(unsafe) → not False
L1196 not storage.safe_key(unsafe) → not False
L1196 not storage.safe_key(unsafe) → not False
L1196 not storage.safe_key(unsafe) → not False
L1196 not storage.safe_key(unsafe) → not False
L1196 not storage.safe_key(unsafe) → not False
期待した例外 ValueError → 検証原本の論理ファイル一覧が不正です。
L1209 "PART_BYTES = MANIFEST_BYTES" not in helper → 'PART_BYTES ...NIFEST_BYTES' not in '"""Gitの保存上限...    main()\n'
L1275 not (checkout / "commits/earlier").exists() → not False
L1276 "- 以前の記録" in (checkout / "README.md").read_text() → '- 以前の記録' in '# 文継の設計資料と検証履歴\n\n- [cccccccccccccccccccccccccccccccccccccccc](commits/cccccccccccccccccccccccccccccccccccccccc/README.md) · [項目別の証跡](commits/cccccccccccccccccccccccccccccccccccccccc/evidence.md)\n- 以前の記録\n'
L1277 (
        subprocess.check_output(["git", "-C", str(bare), "show", "evidence:commits/earlier/item"], text=True)
        == "保管済み"
    ) → '\u4fdd\u7ba1\u6e08\u307f' == '\u4fdd\u7ba1\u6e08\u307f'
L1282 storage.verify(copied, limit=limit) == pointers → {'native-spre...。', ...}, ...} == {'native-spre...。', ...}, ...}
L1283 not (shell_dir / "archive_storage.py").exists() → not False
L1290 (tmp_path / "cli-restored").read_bytes() == originals[key] → b'{"rows":[1,...1,1,1,1,1,2]}' == b'{"rows":[1,...1,1,1,1,1,2]}'
L1292 subprocess.check_output(["git", "-C", str(checkout), "status", "--porcelain"]) == b"" → b'' == b''
L1293 storage.verify(copied, limit=limit) == pointers → {'native-spre...。', ...}, ...} == {'native-spre...。', ...}, ...}
L1308 cli_out.read_bytes() == originals["image.png"] → b'\x89PNG\r\n...a\x1b\x1c\x1d' == b'\x89PNG\r\n...a\x1b\x1c\x1d'
期待した例外 ValueError → 証跡の保存先が不正です。
期待した例外 ValueError → 証跡の記録に重複項目があります。
期待した例外 ValueError → 保存する検証原本が不一致です。
期待した例外 ValueError → 検証manifestが保存上限を超えています。
期待した例外 OSError → 合成転送中断
L1339 not output.exists() → not False
```
