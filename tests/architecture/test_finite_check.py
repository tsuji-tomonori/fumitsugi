"""TLCを使う工程の受理条件を業務試験の実行前後で検査する。"""

import copy
import json
import shutil
import subprocess
import sys
from pathlib import Path

from packages.tools.ci import finite_check as check
from packages.tools.ci import finite_traces as named

SOURCE = {"repository": "local/test", "sha": "a" * 40, "run": "42", "pr": "1", "event": "pull_request"}


def response(text, code=0):
    return dict(code=code, seconds=0, log=text, sha256=check.sha(text))


def output(model, negative=False):
    _, generated, distinct, depth = check.FLOOR[model]
    start = f"[TLC] Running TLC model checker...\nLinting of module {model}\nComputing initial states...\n"
    if negative:
        return (
            start
            + "Error: Invariant q_inv is violated.\nState 1: <Initial predicate>\nState 2: <action>\naudits |-> 1\n[violation] Found an issue\nerror: found a counterexample"
        )
    return (
        start
        + f"""Model checking completed. No error has been found.
{generated} states generated, {distinct} distinct states found, 0 states left on queue.
The depth of the complete state graph search is {depth}.
Finished in 01s
[ok] No violation found"""
    )


def itf(step):
    model = step["model"]
    field = "request" if model == "access" else "state"
    meta = {"format": "ITF", "status": "passed", "source": f"tests/formal/{model}.qnt"}
    states = []
    for index, stage in enumerate(step["states"]):
        values = [{"#bigint": str(n)} if type(n) is int else n for n in stage]
        if model == "access":
            item = {"status": {"tag": values[0]}, "generation": values[1]}
        elif model == "decision_race":
            item = dict(zip(("result", "generation", "audits"), values, strict=True))
        else:
            item = dict(zip(("published", "draft", "votes"), values, strict=True))
        states.append({"#meta": {"index": index}, field: item})
    return {"#meta": meta, "vars": [field], "states": states}


def simulated(binary, args, directory):
    assert binary and directory.is_dir()
    if args == ["--version"]:
        return response(check.VERSION)
    if args[0] == "typecheck":
        assert (directory / args[1]).is_file()
        return response("")
    if args[0] == "verify":
        model = Path(args[1]).stem
        negative = "state.audits == 0 and" in (directory / args[1]).read_text()
        assert check.read(directory / "config.json") == check.CONFIG
        return response(output(model, negative), int(negative))
    [step] = [row for row in named.plan() if check.trace_command(row)[:-1] == args[:-1]]
    target = Path(args[-1].split("=", 1)[1].format(test=step["name"]))
    target.write_text(json.dumps(itf(step)))
    return response("ok " + step["name"] + " passed 1 test(s)")


def producer(tmp_path, monkeypatch):
    monkeypatch.setattr(check, "identity", lambda: SOURCE)
    monkeypatch.setattr(check, "attempt", lambda: 2)
    monkeypatch.setattr(check, "command", simulated)
    file = tmp_path / check.FILE
    check.main([str(file), "--binary", "quint"])
    return file


def test_finite_inventory(tmp_path, expected_error):
    """検証者は全モデルの到達数と探索完了を区別し、未登録・除外・未完走・不正な反例を拒否できる。"""
    paths = check.inventory()
    assert len(paths) == len(check.FLOOR)
    for path in paths:
        limit = check.FLOOR[path.stem][0]
        body = check.finite(path)
        if limit:
            assert f"depth < {limit}, step, depth' = depth + 1" in body
        else:
            assert body == path.read_text()
        check.counts(path.stem, output(path.stem), False)
    for file in paths:
        shutil.copy(file, tmp_path / file.name)
    assert len(check.inventory(tmp_path)) == len(paths)
    (tmp_path / "other.qnt").write_text("module other {}")
    with expected_error(ValueError, match="未対応"):
        check.inventory(tmp_path)
    (tmp_path / "other.qnt").unlink()
    (tmp_path / "admin.qnt").unlink()
    with expected_error(ValueError, match="欠落"):
        check.inventory(tmp_path)
    with expected_error(ValueError, match="反例"):
        check.finite(paths[0], True)
    (tmp_path / "access.qnt").write_text("module access {} suffix")
    with expected_error(ValueError, match="終端"):
        check.finite(tmp_path / "access.qnt")
    good = output("access")
    for text in ("", good.replace("0 states left", "1 states left"), good.replace("[ok]", ""), output("admin")):
        with expected_error(ValueError, match="ログ"):
            check.counts("access", text, False)
    for text in (
        good.replace("57 distinct", "56 distinct"),
        good.replace("is 17", "is 16"),
        good + "\nError: fail",
    ):
        with expected_error(ValueError, match="探索範囲"):
            check.counts("access", text, False)
    with expected_error(ValueError, match="ログ"):
        check.counts("decision_race", output("decision_race"), True)


def test_finite_named_traces(tmp_path, expected_error):
    """利用者は生成途中のITFによる期待値の改変、名前や操作の入替え、状態欠落を検出できる。"""
    entries = named.plan()
    assert {row["model"] for row in entries} == {"access", "publication", "decision_race"}
    for row in entries:
        assert named.validate_itf(row, itf(row)) == row
    for model in named.CASES:
        shutil.copy(named.ROOT / (model + ".qnt"), tmp_path / (model + ".qnt"))
    model = tmp_path / "access.qnt"
    model.write_text(model.read_text().replace(".then(withdraw)", ".then(grant)"))
    with expected_error(ValueError, match="操作"):
        named.plan(tmp_path)
    row = entries[0]
    trace = itf(row)
    trace["#meta"]["source"] = "tests/formal/publication.qnt"
    with expected_error(ValueError, match="生成元"):
        named.validate_itf(row, trace)
    trace = itf(row)
    trace["states"].reverse()
    with expected_error(ValueError, match="操作位置"):
        named.validate_itf(row, trace)
    trace = itf(row)
    trace["states"][1]["request"]["generation"]["#bigint"] = "01"
    with expected_error(ValueError, match="整数"):
        named.validate_itf(row, trace)
    trace = itf(row)
    trace["states"].pop()
    with expected_error(ValueError, match="独立例"):
        named.validate_itf(row, trace)


def test_finite_producer(monkeypatch, tmp_path, expected_error):
    """検証者は実行版、試行、コマンド、型検査、ログ、名前付き実行と実装の確定順を再照合できる。"""
    assert check.command(sys.executable, ["-V"], tmp_path)["code"] == 0
    with monkeypatch.context() as child:

        def timeout(*args, **kwargs):
            raise subprocess.TimeoutExpired("quint", 180)

        child.setattr(subprocess, "run", timeout)
        assert check.command("quint", [], tmp_path)["code"] == 124
    file = producer(tmp_path, monkeypatch)
    expected = named.plan()
    assert check.checked_traces(file) == expected
    check.main([str(file), "--check-attempt", "2"])
    with expected_error(ValueError, match="未来"):
        check.main([str(file), "--check-attempt", "3"])
    raw = check.read(file)
    assert len(raw["checks"]) == len(check.inventory()) + 1
    for source, attempt in [
        (SOURCE | {"sha": "b" * 40}, 2),
        (SOURCE | {"run": "43"}, 2),
        (SOURCE, 1),
        (SOURCE, True),
    ]:
        with expected_error(ValueError, match="試行"):
            check.validate(raw, source, attempt)
    for change in (
        lambda r: r["checks"].pop(),
        lambda r: r["checks"].reverse(),
        lambda r: r["checks"][0]["case"].update(bound=1),
        lambda r: r["checks"][0]["verify"].update(log=""),
        lambda r: r["checks"][0]["typecheck"].update(code=1),
        lambda r: r["checks"][-1].update(verify=response("timeout", 1)),
        lambda r: r["traces"][0].update(run=response("ok")),
        lambda r: r["traces"][0]["args"].remove("--seed=42"),
        lambda r: r["traces"].reverse(),
        lambda r: r["traces"].pop(),
        lambda r: r.update(version=response("0.29.1")),
    ):
        bad = copy.deepcopy(raw)
        change(bad)
        with expected_error(ValueError):
            check.validate(bad, SOURCE, 2)
    (tmp_path / "tools-cli-coverage.json").write_text('{"attempt":2}')
    values = [json.dumps(expected)]
    graph = {"source": SOURCE, "attempt": 3, "observations": {named.NODE: {"finite_replay": values}}}
    check.write(tmp_path, graph)
    md = (tmp_path / "finite-models.md").read_text()
    assert all(step["name"] in md for step in expected) and "有限集合全体" in md
    values[0] = "[]"
    with expected_error(ValueError, match="保存結果"):
        check.write(tmp_path, graph)
    values.clear()
    with expected_error(ValueError, match="再生の原本"):
        check.write(tmp_path, graph)
