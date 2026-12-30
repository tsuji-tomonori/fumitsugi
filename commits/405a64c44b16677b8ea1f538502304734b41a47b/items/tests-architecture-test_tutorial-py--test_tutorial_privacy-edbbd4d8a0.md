# 撮影担当者は隔離した新規合成環境でのみ素材を作成でき、禁止入力や異常の後に素材が残らない。

検査項目 `tests/architecture/test_tutorial.py::test_tutorial_privacy`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L110 "tutorial" in jobs["reports"]["needs"] → 'tutorial' in ['acceptance', 'distribution', 'scale', 'architecture', 'replay', 'references', ...]
L113 'ip -n "$network" link set lo up' in run and "env -i" in run and "RECORD_BROWSER" not in run → ('ip -n "$network" link set lo up' in 'network="tutorial-$GITHUB_RUN_ID-$GITHUB_RUN_ATTEMPT"\nsudo ip netns add "$network"\ntrap \'sudo ip netns delete "$ne...NNER_TEMP/fumitsugi-browser/node_modules" \\\n  .venv/bin/python -m packages.tools.ci.video "$RUNNER_TEMP/tutorials"\n' and 'env -i' in 'network="tutorial-$GITHUB_RUN_ID-$GITHUB_RUN_ATTEMPT"\nsudo ip netns add "$network"\ntrap \'sudo ip netn
L114 "WIKI_DB" not in run and "DSQL" not in run and "AWS_" not in run → ('WIKI_DB' not in 'network="tu...tutorials"\n'
L116 artifact["path"] == "${{ runner.temp }}/tutorials/" and "VERIFIED_COMMIT" in artifact["name"] → ('${{ runner.t...}}/tutorials/' == '${{ runner.t...}}/tutorials/'
L118 proof["path"] == "build/evidence/tutorial-proof.json" → 'build/eviden...al-proof.json' == 'build/eviden...al-proof.json'
L119 "tutorial" not in str(jobs["distribution-capture"]) → 'tutorial' not in "{'outputs':....png\\n'}}]}"
L122 any(s.get("env", {}).get("TUTORIAL_PRODUCER_REQUIRED") == "1" for s in jobs["reports"]["steps"]) → True
L130 set(origin["jobs"]) == {"acceptance", "distribution", "scale"} → {'acceptance'...ion', 'scale'} == {'acceptance'...ion', 'scale'}
L131 origin["tutorial"] == outputs["tutorial"]["outputs"] → {'artifact': ...attempt': '1'} == {'artifact': ...attempt': '1'}
期待した例外 ValueError → 操作動画の過去試行を採用できません。
期待した例外 ValueError → 独立計測の生成元が重複しています。
期待した例外 ValueError → 操作動画の生成元が不足しています。
L147 set(options["env"]) == {"HOME", "TMPDIR", "LANG", "PATH"} → {'HOME', 'LAN...TH', 'TMPDIR'} == {'HOME', 'LAN...TH', 'TMPDIR'}
L148 Path(cmd[3]) == Path(options["env"]["HOME"]) → PosixPath('/tmp/pytest-of-runner/pytest-0/test_tutorial_privacy0/tmprr1wllrm/approve') == PosixPath('/tmp/pytest-of-runner/pytest-0/test_tutorial_privacy0/tmprr1wllrm/approve')
L149 options["capture_output"] → True
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
L157 list(tmp_path.iterdir()) == [] → [] == []
L158 "boundary-canary" not in str(capsys.readouterr()) → 'boundary-canary' not in "CaptureResu...='', err='')"
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
L162 dest.is_dir() → True
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
期待した例外 ValueError → 許可されていない分岐です。
期待した例外 ValueError → 字幕の文字または長さが不正です。
L174 record["checks"] == [
        "external",
        "production",
        "session",
        "role",
        "unknown",
        "secret",
        "qr",
        "mfa",
        "link",
        "value",
        "office-input",
        "office-pending",
        "offline",
    ] → ['external', ...'secret', ...] == ['external', ...'secret', ...]
L193 actual["identity"] == record["identity"] → ['0912c5c2816...7c170092d3be'] == ['0912c5c2816...7c170092d3be']
期待した例外 ValueError → 撮影した操作と申請版・原本の照合に失敗しました。
L198 not (private / "film.mp4").exists() → not False
```
