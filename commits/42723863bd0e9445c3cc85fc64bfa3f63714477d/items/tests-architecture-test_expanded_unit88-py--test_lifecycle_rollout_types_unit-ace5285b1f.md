# 本番検証の同版・失敗時片付け、引継ぎ案内、型検査の誤検出や起動失敗を独立境界で検査する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_lifecycle_rollout_types_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L7683 lifecycle.verify({"sha": sha, "checks": native_checks}, sha, native=True) == sha → 'aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
期待した例外 ValueError → 本番検証のSHAまたは検査集合が一致しません。
期待した例外 ValueError → 本番検証のSHAまたは検査集合が一致しません。
期待した例外 ValueError → 本番検証のSHAまたは検査集合が一致しません。
期待した例外 ValueError → 本番検証のSHAまたは検査集合が一致しません。
L7746 command == ["node", "tests/e2e/lifecycle.cjs"] → ['node', 'tes...ifecycle.cjs'] == ['node', 'tes...ifecycle.cjs']
L7748 (
            config["sha"] == sha
            and config["portal"] == outputs["PortalUrl"]
            and config["origin"] == outputs["OriginUrl"]
        ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L7753 len(config["accounts"]) == 3 and len({a["id"] for a in config["accounts"]}) == 3 → (3 == 3 and 3 == 3)
L7754 kwargs["check"] and kwargs["text"] and kwargs["timeout"] == 360 → (True and True and 360 == 360)
L7757 config["native"] is lifecycle.native_required() → False is False
L7720 set(payload["users"]) == {a["username"] for a in accounts.values()} → {'[非表示]'} == {'[非表示]'}
L7721 payload["marker"].startswith("FT-") → True
L7740 payload["id"] == accounts.pop(run)["id"] → '3' == '3'
L7740 payload["id"] == accounts.pop(run)["id"] → '2' == '2'
L7740 payload["id"] == accounts.pop(run)["id"] → '1' == '1'
L7764 lifecycle.run(outputs, client, sha) == sha and not accounts → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L7765 [p["action"] for name, p in calls if name == outputs["TestIdentityFunction"]] == ["create"] * 3 + [
        "remove"
    ] * 3 → ['create', 'c...ve', 'remove'] == ['create', 'c...ve', 'remove']
L7768 json.loads((diagnostic / "片付け.json").read_text())["status"] == "成功" → '\u6210\u529f' == '\u6210\u529f'
L7746 command == ["node", "tests/e2e/lifecycle.cjs"] → ['node', 'tes...ifecycle.cjs'] == ['node', 'tes...ifecycle.cjs']
L7748 (
            config["sha"] == sha
            and config["portal"] == outputs["PortalUrl"]
            and config["origin"] == outputs["OriginUrl"]
        ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L7753 len(config["accounts"]) == 3 and len({a["id"] for a in config["accounts"]}) == 3 → (3 == 3 and 3 == 3)
L7754 kwargs["check"] and kwargs["text"] and kwargs["timeout"] == 360 → (True and True and 360 == 360)
L7720 set(payload["users"]) == {a["username"] for a in accounts.values()} → {'[非表示]'} == {'[非表示]'}
L7721 payload["marker"].startswith("FT-") → True
L7740 payload["id"] == accounts.pop(run)["id"] → '3' == '3'
L7740 payload["id"] == accounts.pop(run)["id"] → '2' == '2'
L7740 payload["id"] == accounts.pop(run)["id"] → '1' == '1'
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/lifecycle.cjs']' returned non-zero exit status 1.
L7779 not accounts → not {}
L7780 json.loads((diagnostic / "片付け.json").read_text())["status"] == (
            "失敗" if mode in ("cleanup_fail", "dual_fail") else "成功"
        ) → '\u6210\u529f' == '\u6210\u529f'
L7783 json.loads((diagnostic / "利用者準備.json").read_text())["status"] == (
            "失敗" if mode == "create_fail" else "成功"
        ) → '\u6210\u529f' == '\u6210\u529f'
L7746 command == ["node", "tests/e2e/lifecycle.cjs"] → ['node', 'tes...ifecycle.cjs'] == ['node', 'tes...ifecycle.cjs']
L7748 (
            config["sha"] == sha
            and config["portal"] == outputs["PortalUrl"]
            and config["origin"] == outputs["OriginUrl"]
        ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L7753 len(config["accounts"]) == 3 and len({a["id"] for a in config["accounts"]}) == 3 → (3 == 3 and 3 == 3)
L7754 kwargs["check"] and kwargs["text"] and kwargs["timeout"] == 360 → (True and True and 360 == 360)
L7757 config["native"] is lifecycle.native_required() → False is False
L7720 set(payload["users"]) == {a["username"] for a in accounts.values()} → {'[非表示]'} == {'[非表示]'}
L7721 payload["marker"].startswith("FT-") → True
L7740 payload["id"] == accounts.pop(run)["id"] → '3' == '3'
L7740 payload["id"] == accounts.pop(run)["id"] → '2' == '2'
L7740 payload["id"] == accounts.pop(run)["id"] → '1' == '1'
期待した例外 RuntimeError → 検証専用関数の処理に失敗しました。
L7779 not accounts → not {}
L7780 json.loads((diagnostic / "片付け.json").read_text())["status"] == (
            "失敗" if mode in ("cleanup_fail", "dual_fail") else "成功"
        ) → '\u5931\u6557' == '\u5931\u6557'
L7783 json.loads((diagnostic / "利用者準備.json").read_text())["status"] == (
            "失敗" if mode == "create_fail" else "成功"
        ) → '\u6210\u529f' == '\u6210\u529f'
L7746 command == ["node", "tests/e2e/lifecycle.cjs"] → ['node', 'tes...ifecycle.cjs'] == ['node', 'tes...ifecycle.cjs']
L7748 (
            config["sha"] == sha
            and config["portal"] == outputs["PortalUrl"]
            and config["origin"] == outputs["OriginUrl"]
        ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L7753 len(config["accounts"]) == 3 and len({a["id"] for a in config["accounts"]}) == 3 → (3 == 3 and 3 == 3)
L7754 kwargs["check"] and kwargs["text"] and kwargs["timeout"] == 360 → (True and True and 360 == 360)
L7720 set(payload["users"]) == {a["username"] for a in accounts.values()} → {'[非表示]'} == {'[非表示]'}
L7721 payload["marker"].startswith("FT-") → True
L7740 payload["id"] == accounts.pop(run)["id"] → '3' == '3'
L7740 payload["id"] == accounts.pop(run)["id"] → '2' == '2'
L7740 payload["id"] == accounts.pop(run)["id"] → '1' == '1'
期待した例外 CalledProcessError → Command '['node', 'tests/e2e/lifecycle.cjs']' returned non-zero exit status 1.
L7779 not accounts → not {}
L7780 json.loads((diagnostic / "片付け.json").read_text())["status"] == (
            "失敗" if mode in ("cleanup_fail", "dual_fail") else "成功"
        ) → '\u5931\u6557' == '\u5931\u6557'
L7783 json.loads((diagnostic / "利用者準備.json").read_text())["status"] == (
            "失敗" if mode == "create_fail" else "成功"
        ) → '\u6210\u529f' == '\u6210\u529f'
L7740 payload["id"] == accounts.pop(run)["id"] → '1' == '1'
期待した例外 RuntimeError → 検証専用関数の処理に失敗しました。
L7779 not accounts → not {}
L7780 json.loads((diagnostic / "片付け.json").read_text())["status"] == (
            "失敗" if mode in ("cleanup_fail", "dual_fail") else "成功"
        ) → '\u6210\u529f' == '\u6210\u529f'
L7783 json.loads((diagnostic / "利用者準備.json").read_text())["status"] == (
            "失敗" if mode == "create_fail" else "成功"
        ) → '\u5931\u6557' == '\u5931\u6557'
L7746 command == ["node", "tests/e2e/lifecycle.cjs"] → ['node', 'tes...ifecycle.cjs'] == ['node', 'tes...ifecycle.cjs']
L7748 (
            config["sha"] == sha
            and config["portal"] == outputs["PortalUrl"]
            and config["origin"] == outputs["OriginUrl"]
        ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L7753 len(config["accounts"]) == 3 and len({a["id"] for a in config["accounts"]}) == 3 → (3 == 3 and 3 == 3)
L7754 kwargs["check"] and kwargs["text"] and kwargs["timeout"] == 360 → (True and True and 360 == 360)
L7757 config["native"] is lifecycle.native_required() → True is True
L7720 set(payload["users"]) == {a["username"] for a in accounts.values()} → {'[非表示]'} == {'[非表示]'}
L7721 payload["marker"].startswith("FT-") → True
L7740 payload["id"] == accounts.pop(run)["id"] → '4' == '4'
L7740 payload["id"] == accounts.pop(run)["id"] → '3' == '3'
L7740 payload["id"] == accounts.pop(run)["id"] → '2' == '2'
期待した例外 ValueError → 検証した表計算の二版を確認できません。
L7798 not saved.exists() and not accounts → (not False and not {})
L7746 command == ["node", "tests/e2e/lifecycle.cjs"] → ['node', 'tes...ifecycle.cjs'] == ['node', 'tes...ifecycle.cjs']
L7748 (
            config["sha"] == sha
            and config["portal"] == outputs["PortalUrl"]
            and config["origin"] == outputs["OriginUrl"]
        ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L7753 len(config["accounts"]) == 3 and len({a["id"] for a in config["accounts"]}) == 3 → (3 == 3 and 3 == 3)
L7754 kwargs["check"] and kwargs["text"] and kwargs["timeout"] == 360 → (True and True and 360 == 360)
L7757 config["native"] is lifecycle.native_required() → True is True
L7720 set(payload["users"]) == {a["username"] for a in accounts.values()} → {'[非表示]'} == {'[非表示]'}
L7721 payload["marker"].startswith("FT-") → True
L7740 payload["id"] == accounts.pop(run)["id"] → '7' == '7'
L7740 payload["id"] == accounts.pop(run)["id"] → '6' == '6'
L7740 payload["id"] == accounts.pop(run)["id"] → '5' == '5'
期待した例外 RuntimeError → 本番検証の対象版と片付けの結果が一致しません。
L7798 not saved.exists() and not accounts → (not False and not {})
L7746 command == ["node", "tests/e2e/lifecycle.cjs"] → ['node', 'tes...ifecycle.cjs'] == ['node', 'tes...ifecycle.cjs']
L7748 (
            config["sha"] == sha
            and config["portal"] == outputs["PortalUrl"]
            and config["origin"] == outputs["OriginUrl"]
        ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L7753 len(config["accounts"]) == 3 and len({a["id"] for a in config["accounts"]}) == 3 → (3 == 3 and 3 == 3)
L7754 kwargs["check"] and kwargs["text"] and kwargs["timeout"] == 360 → (True and True and 360 == 360)
L7757 config["native"] is lifecycle.native_required() → True is True
L7720 set(payload["users"]) == {a["username"] for a in accounts.values()} → {'[非表示]'} == {'[非表示]'}
L7721 payload["marker"].startswith("FT-") → True
L7740 payload["id"] == accounts.pop(run)["id"] → '10' == '10'
L7740 payload["id"] == accounts.pop(run)["id"] → '9' == '9'
L7740 payload["id"] == accounts.pop(run)["id"] → '8' == '8'
期待した例外 RuntimeError → 本番検証の対象版と片付けの結果が一致しません。
L7798 not saved.exists() and not accounts → (not False and not {})
L7746 command == ["node", "tests/e2e/lifecycle.cjs"] → ['node', 'tes...ifecycle.cjs'] == ['node', 'tes...ifecycle.cjs']
L7748 (
            config["sha"] == sha
            and config["portal"] == outputs["PortalUrl"]
            and config["origin"] == outputs["OriginUrl"]
        ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L7753 len(config["accounts"]) == 3 and len({a["id"] for a in config["accounts"]}) == 3 → (3 == 3 and 3 == 3)
L7754 kwargs["check"] and kwargs["text"] and kwargs["timeout"] == 360 → (True and True and 360 == 360)
L7757 config["native"] is lifecycle.native_required() → True is True
L7720 set(payload["users"]) == {a["username"] for a in accounts.values()} → {'[非表示]'} == {'[非表示]'}
L7721 payload["marker"].startswith("FT-") → True
L7740 payload["id"] == accounts.pop(run)["id"] → '13' == '13'
L7740 payload["id"] == accounts.pop(run)["id"] → '12' == '12'
L7740 payload["id"] == accounts.pop(run)["id"] → '11' == '11'
期待した例外 RuntimeError → 検証用の利用者を削除できませんでした。
L7798 not saved.exists() and not accounts → (not False and not {})
L7746 command == ["node", "tests/e2e/lifecycle.cjs"] → ['node', 'tes...ifecycle.cjs'] == ['node', 'tes...ifecycle.cjs']
L7748 (
            config["sha"] == sha
            and config["portal"] == outputs["PortalUrl"]
            and config["origin"] == outputs["OriginUrl"]
        ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L7753 len(config["accounts"]) == 3 and len({a["id"] for a in config["accounts"]}) == 3 → (3 == 3 and 3 == 3)
L7754 kwargs["check"] and kwargs["text"] and kwargs["timeout"] == 360 → (True and True and 360 == 360)
L7757 config["native"] is lifecycle.native_required() → True is True
L7720 set(payload["users"]) == {a["username"] for a in accounts.values()} → {'[非表示]'} == {'[非表示]'}
L7721 payload["marker"].startswith("FT-") → True
L7740 payload["id"] == accounts.pop(run)["id"] → '16' == '16'
L7740 payload["id"] == accounts.pop(run)["id"] → '15' == '15'
L7740 payload["id"] == accounts.pop(run)["id"] → '14' == '14'
L7800 lifecycle.run(outputs, client, sha, receipt=saved) == sha → 'aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L7801 json.loads(saved.read_text()) == {
            "deployment": {"sha": sha},
            "sha": sha,
            "checks": native_checks,
            "native_revisions": "a" * 64,
            "users_removed": 3,
            "data_removed": True,
        } → {'checks': ['...aaaaaaa', ...} == {'deployment'...aaaaaaa', ...}
L7746 command == ["node", "tests/e2e/lifecycle.cjs"] → ['node', 'tes...ifecycle.cjs'] == ['node', 'tes...ifecycle.cjs']
L7748 (
            config["sha"] == sha
            and config["portal"] == outputs["PortalUrl"]
            and config["origin"] == outputs["OriginUrl"]
        ) → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L7753 len(config["accounts"]) == 3 and len({a["id"] for a in config["accounts"]}) == 3 → (3 == 3 and 3 == 3)
L7754 kwargs["check"] and kwargs["text"] and kwargs["timeout"] == 360 → (True and True and 360 == 360)
L7757 config["native"] is lifecycle.native_required() → False is False
L7720 set(payload["users"]) == {a["username"] for a in accounts.values()} → {'[非表示]'} == {'[非表示]'}
L7721 payload["marker"].startswith("FT-") → True
L7740 payload["id"] == accounts.pop(run)["id"] → '3' == '3'
L7740 payload["id"] == accounts.pop(run)["id"] → '2' == '2'
L7740 payload["id"] == accounts.pop(run)["id"] → '1' == '1'
L7816 (tmp_path / "github-output").read_text() == f"lifecycle_sha={sha}\n" and not accounts → ('lifecycle_sh...aaaaaaaaaaa\n' == 'lifecycle_sh...aaaaaaaaaaa\n'
L7821 "工程の保存に失敗" in capsys.readouterr().err → '工程の保存に失敗' in '工程の保存に失敗しました。\n'
L7828 "G6" in raw and f"/blob/{sha}/" in raw and "共同床" in raw and "旧非対応API" in raw → ('G6' in '# 品質ゲートの運用\n\n基準版 [9ae3cd0ac3febcce9f6a3563c17fc9761e2e880d](https://github.com/tsuji-tomonori/fumitsugi/commit/9ae3c...を保持できないため使わない。\n\n## 条件の追加例\n\nregistry.py の対象要求に新しい「要求ID-連番」とテスト名を登録。pytestの日本語docstringに主体・条件・期待結果を書き、観測をassertする。\n' and '/blob/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/' in '# 品質ゲートの運用\n\n基準版 [9ae3cd0ac3febcce9f6a3563c17fc9761e2e880d](https://github.com/tsuji-tomono
L7832 "/blob/main/" in Path("build/evidence/quality-gates.md").read_text() → '/blob/main/' in '# 品質ゲートの運用\n\n基準版 [9ae3cd0ac3febcce9f6a3563c17fc9761e2e880d](https://github.com/tsuji-tomonori/fumitsugi/commit/9ae3c...を保持できないため使わない。\n\n## 条件の追加例\n\nregistry.py の対象要求に新しい「要求ID-連番」とテスト名を登録。pytestの日本語docstringに主体・条件・期待結果を書き、観測をassertする。\n'
L7840 kwargs["capture_output"] and kwargs["text"] and kwargs["timeout"] == 120 → (True and True and 120 == 120)
L7842 len(list(target.glob("*.py"))) == 8 → 8 == 8
L7840 kwargs["capture_output"] and kwargs["text"] and kwargs["timeout"] == 120 → (True and True and 120 == 120)
L7842 len(list(target.glob("*.py"))) == 8 → 8 == 8
L7887 type_detection.compare(root) == dict.fromkeys(
        ("Pyright", "ty"), ["inferred_attribute", "typed_argument", "typed_result"]
    ) → {'Pyright': [...yped_result']} == {'Pyright': [...yped_result']}
L7840 kwargs["capture_output"] and kwargs["text"] and kwargs["timeout"] == 120 → (True and True and 120 == 120)
L7842 len(list(target.glob("*.py"))) == 8 → 8 == 8
期待した例外 ValueError → Pyrightが正常例を拒否しました。
L7840 kwargs["capture_output"] and kwargs["text"] and kwargs["timeout"] == 120 → (True and True and 120 == 120)
L7842 len(list(target.glob("*.py"))) == 8 → 8 == 8
期待した例外 ValueError → Pyrightが型付きSDKの誤りを見逃しました。['typed_result']
L7840 kwargs["capture_output"] and kwargs["text"] and kwargs["timeout"] == 120 → (True and True and 120 == 120)
L7842 len(list(target.glob("*.py"))) == 8 → 8 == 8
期待した例外 ValueError → Pyrightの比較対象外のエラー: typed_attribute.py:1
L7840 kwargs["capture_output"] and kwargs["text"] and kwargs["timeout"] == 120 → (True and True and 120 == 120)
L7842 len(list(target.glob("*.py"))) == 8 → 8 == 8
期待した例外 ValueError → Pyrightの比較対象外のエラー: unregistered.py:4
L7840 kwargs["capture_output"] and kwargs["text"] and kwargs["timeout"] == 120 → (True and True and 120 == 120)
L7842 len(list(target.glob("*.py"))) == 8 → 8 == 8
期待した例外 RuntimeError → Pyrightの起動に失敗しました。fixture crash
L7840 kwargs["capture_output"] and kwargs["text"] and kwargs["timeout"] == 120 → (True and True and 120 == 120)
L7842 len(list(target.glob("*.py"))) == 8 → 8 == 8
L7840 kwargs["capture_output"] and kwargs["text"] and kwargs["timeout"] == 120 → (True and True and 120 == 120)
L7842 len(list(target.glob("*.py"))) == 8 → 8 == 8
L7903 "Pyright" in summary.read_text() and "未検出" in summary.read_text() and "ty" in summary.read_text() → ('Pyright' in '# Lambda SDKの型誤り検出\n\n| 検査器 | スタブの明示 | 引数 | 属性 | 戻り値 |\n|---|---|---|---|---|\n| Pyright | なし | 未検出 | 検出 | 未検出 |\n| Pyright | あり | 検出 | 未検出 | 検出 |\n| ty | なし | 未検出 | 検出 | 未検出 |\n| ty | あり | 検出 | 未検出 | 検出 |\n' and '未検出' in '# Lambda SDKの型誤り検出\n\n| 検査器 | スタブの明示 | 引数 | 属性 | 戻り値 |\n|---|---|---|---|---|\n| Pyright | なし | 未検出 | 検出 | 未検出 |\n| Pyright | あり | 検出 | 未検出 | 検出 |\n| ty | なし | 未検
L7840 kwargs["capture_output"] and kwargs["text"] and kwargs["timeout"] == 120 → (True and True and 120 == 120)
L7842 len(list(target.glob("*.py"))) == 8 → 8 == 8
L7840 kwargs["capture_output"] and kwargs["text"] and kwargs["timeout"] == 120 → (True and True and 120 == 120)
L7842 len(list(target.glob("*.py"))) == 8 → 8 == 8
L7906 "| ty |" in capsys.readouterr().out → '| ty |' in '# Lambda SDKの型誤り検出\n\n| 検査器 | スタブの明示 | 引数 | 属性 | 戻り値 |\n|---|---|---|---|---|\n| Pyright | なし | 未検出 | 検出 | 未検出 |\n| P...なし | 未検出 | 検出 | 未検出 |\n| Pyright | あり | 検出 | 未検出 | 検出 |\n| ty | なし | 未検出 | 検出 | 未検出 |\n| ty | あり | 検出 | 未検出 | 検出 |\n\n'
```
