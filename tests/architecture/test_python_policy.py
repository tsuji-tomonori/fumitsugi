"""配布対象の構文規則を正常な境界と単独の違反で確認する。"""

import ast
import subprocess
from pathlib import Path

from packages.infra.approval_graph_floor import reader_contract
from packages.tools.ci import python_policy as policy
from packages.tools.ci.development import suppression_checks


def test_delivery_limits(expected_error, monkeypatch):
    """開発者は配布する関数・モジュールの規模上限と旧実装の限定範囲を確認し、上限の緩和を拒否できる。"""
    assert policy.LIMITS == {"module": 850, "branch": 65, "function": 320}
    assert policy.sizes("unit", ast.parse("\n" * 849 + "i=1\n# end"), {})[1]["module"] == 850
    for source in (
        "\n" * 850 + "i=1",
        "def many():\n" + "    i=0\n" * 320,
        "def f(x):\n" + "    if x: return x\n" * 66,
    ):
        with expected_error(ValueError, match="規模"):
            policy.sizes("unit", ast.parse(source), {})
    maxima = policy.sizes(
        "unit", ast.parse("def many(x):\n" + "    if x: return x\n" * 65 + "    x=0\n" * 254), {}
    )[1]
    assert maxima == dict(branch=65, module=320, function=320)
    allowed = {("unit", "", "module"): (851, "移動前の範囲")}
    active, _ = policy.sizes("unit", ast.parse("\n" * 850 + "i=1"), allowed)
    assert active == {("unit", "", "module"): 851}
    for n in (851, 852):
        with expected_error(ValueError, match="規模"):
            policy.sizes("unit", ast.parse("\n" * n + "i=1"), allowed)
    with expected_error(ValueError, match="理由"):
        policy.audit_limits({("x", "", "module"): (851, " ")}, policy.EMPTY)
    with expected_error(ValueError, match="無断"):
        policy.audit_limits(allowed | policy.LEGACY, policy.EMPTY)
    with monkeypatch.context() as patch:
        patch.setitem(policy.LIMITS, "branch", 66)
        with expected_error(ValueError, match="閾値"):
            policy.audit_limits(policy.LEGACY, policy.EMPTY)
    tree = ast.parse("async def fetch(xs):\n    return [x async for x in xs if x]\n")
    assert policy.sizes("unit", tree, {})[1]["branch"] == 1


def test_delivery_handlers(expected_error):
    """開発者は規約に合うHTTP処理と例外の報告を保ち、同期入出力・期限なし通信・空の例外処理・曖昧な命名を防げる。"""
    failures = {
        '@app.get("/")\nasync def get():\n    open("secrets")': "同期ファイル操作",
        'from pathlib import Path as File\n@app.post("/")\ndef save():\n    File("x").write_text("y")': "同期ファイル操作",
        "import requests as r\nr.get(url)": "有限タイムアウト",
        "import urllib.request as r\nr.urlopen(url, timeout=None)": "有限タイムアウト",
        "from urllib.request import urlopen as read\nread(url, timeout=False)": "有限タイムアウト",
        "from http.client import HTTPSConnection\nHTTPSConnection(host,timeout=0)": "有限タイムアウト",
        'import httpx\nhttpx.get(url,timeout=float("inf"))': "有限タイムアウト",
        "import requests\nrequests.Session().post(url,timeout=-1)": "有限タイムアウト",
        "try: x()\nexcept OSError: pass": "空の例外",
        "try: x()\nexcept: ...": "空の例外",
        "def run():\n    try: x()\n    except (Exception, ValueError): return {}": "空の結果",
        "def run():\n    try: x()\n    except: return []": "空の結果",
        "def run():\n    try: x()\n    except BaseException: return None": "空の結果",
        "def run():\n    try: x()\n    except Exception: return": "空の結果",
        "class badName: pass": "クラス名",
        "def GetUser(): pass": "関数名",
        'def pending(): raise NotImplementedError("later")': "未実装例外",
        "def pending(): raise NotImplementedError": "未実装例外",
        "process=lambda row: row": "名前付きlambda",
        "process:object=lambda row: row": "名前付きlambda",
    }
    for source, phrase in failures.items():
        [(line, reason)] = policy.inspect_source("entry.py", source)
        assert phrase in reason and line > 0
    for code in (
        "from urllib.request import urlopen\nDEADLINE=5\nurlopen(url,timeout=DEADLINE)",
        'import http.client\nhttp.client.HTTPConnection("localhost",80,3.0)',
        "from requests import post\npost(url,timeout=2)",
        "def read(path): return path.read_text()",
        "def dispatch(rows): return sorted(rows,key=lambda row:row.id)",
        "def run():\n    try: x()\n    except KeyError: return None",
        'def run():\n    try: x()\n    except Exception as e:\n        logger.exception("failure")\n        return {}',
        "def run():\n    try: x()\n    except Exception as e: raise ValueError() from e",
        '@app.get("/")\ndef read(cache): return cache.get("saved")',
        "class HttpAPI: pass",
    ):
        assert list(policy.inspect_source("entry.py", code)) == []
    policy.descriptions({"tests/test_api.py::test_me": "本人を確認する。"})
    for value in ("", "test case", "説明不足"):
        with expected_error(ValueError, match="日本語"):
            policy.descriptions({"tests/test_api.py::test_me": value})
    with expected_error(ValueError, match="理由"):
        suppression_checks("@pytest.mark.skip\ndef test_a(): pass", "tests/test_a.py")
    suppression_checks("@pytest.mark.skip(reason='#152 非対応の端末')\ndef test_a(): pass", "tests/test_a.py")


def test_delivery_measurements(tmp_path, monkeypatch, expected_error):
    """開発者は実際のビルド対象から規模を再測定し、配布漏れや理由を失った例外と読取契約の変更を検出できる。"""
    import json

    paths = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    result = policy.inspect_all(paths, {})
    assert set(result) == {
        p
        for p in paths
        if p.startswith(
            (
                "packages/agent/",
                "packages/backend/",
                "packages/database/",
                "packages/frontend/",
                "packages/model/",
                "packages/infra/",
                "packages/tools/ci/cognito/",
            )
        )
        and p.endswith(".py")
        and p.split("/")[2] != "tests"
    }
    assert "packages/frontend/tests/test_reader_state.py" in paths
    assert "packages/frontend/tests/test_reader_state.py" not in result
    assert result["packages/model/encoder/handler.py"]["delivery"] == ["独立推論"]
    assert result["packages/model/src/spreadsheet_formula.py"]["delivery"] == ["業務Lambda", "画面"]
    assert result["packages/backend/src/api.py"]["delivery"] == ["業務Lambda"]
    assert result["packages/frontend/src/web_app/app.py"]["delivery"] == ["画面"]
    assert (
        reader_contract(Path("."))
        == json.loads(Path("deploy/approval-graph.json").read_text())["floor"]["reader_contract"]
    )
    policy.write(tmp_path, result)
    rendered = (tmp_path / "development-python.md").read_text()
    assert all(name in rendered for name in result)
    assert all(why in rendered for _, why in policy.LEGACY.values())
    assert all(why in rendered for _, why in policy.EMPTY.values())
    with expected_error(ValueError, match="未追跡"):
        policy.inspect_all([], {})
    with monkeypatch.context() as patch:
        patch.setattr(policy, "layout_python", lambda *_: [Path("packages/frontend/src/other.py")])
        with expected_error(ValueError, match="未確定"):
            policy.inventory()
    file = tmp_path / "new.py"
    file.write_text("def broken(): raise NotImplementedError")
    monkeypatch.setattr(policy, "inventory", lambda: {str(file): ["配布テスト"]})
    with expected_error(ValueError, match="構文規則"):
        policy.inspect_all([str(file)], {})
    file.write_text("def ready(): return 1")
    with expected_error(ValueError, match="不要"):
        policy.inspect_all([str(file)], {})
