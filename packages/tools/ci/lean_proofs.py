"""比較元の業務命題を固定し、提出した証明を二つのカーネルで再検査する。"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

from packages.tools.ci.native_distribution import attempt
from packages.tools.ci.obligation_scope import digest, unique
from packages.tools.ci.provenance import identity
from packages.tools.design_docs import save

ROOT = Path("tests/formal/proofs")
REPORT = "lean-proofs.json"
FLOOR = {
    "Contracts.lean": "0315a78ed6fb22b0beaa90e2e581fb85522704d1a30a150c7a0ba510603b6277",
    "SqlSpec.lean": "c9abe8bdefdd88c62c2b76571eb5b16f506bae7c8254818bbc8f3ee2f262dbc1",
    "Audit.lean": "c93d257679fea9873b4db48b815882ae3ebc572ff94d25d92fd28a2335698a84",
}
CHAIN = {
    "Lean": "d024af099ca4bf2c86f649261ebf59565dc8c622",
    "lean4lean": "54a532a1e33e2de95efae8f24f4523df697e6880",
    "batteries": "32dc18cde3684679f3c003de608743b57498c56f",
}
GOALS = {
    "keepOne": ("AdminSafety", ["ACCESS-028", "QA-516", "QA-536"]),
    "finalOnce": ("SingleDecision", ["PUB-001", "ACCESS-014", "QA-548"]),
    "denyReturns": ("RevocationSafety", ["ACCESS-014", "ACCESS-030", "ACCESS-031", "QA-516"]),
    "examples": ("Witnesses", ["QA-516", "QA-548"]),
    "noCasMiss": ("RefusedWrite", ["QA-522", "QA-523"]),
    "sqlExamples": ("SqlWitnesses", ["QA-520", "QA-521", "QA-524", "QA-525"]),
}
AXIOMS = {"propext", "Quot.sound", "Classical.choice"}


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def git(*args, root=Path(".")):
    return subprocess.check_output(["git", *args], cwd=root, text=True, timeout=30)


def approve(current, prior, proof):
    for inputs in (current, prior):
        if {k: sha(v) for k, v in inputs.items()} != FLOOR:
            raise ValueError("命題、遷移、独立検査器の変更は証明と別に審査してください。")
    forbidden = r"\b(sorry|admit|axiom|opaque|unsafe|partial|macro|syntax|elab|import|set_option|instance|def|run_tac|native_decide|implemented_by|extern)\b|[#@]"
    if re.search(forbidden, proof):
        raise ValueError("許可しない証明宣言です。")
    statements = [line for line in proof.splitlines() if line.strip() and not line[0].isspace()]
    expected = [f"theorem {k} : {v[0]} := by" for k, v in GOALS.items()]
    public = []
    for line in statements:
        if line in ("namespace Fumitsugi", "end Fumitsugi") or line.startswith("private theorem "):
            continue
        public.append(line.split(" := by")[0] + " := by" if " := by" in line else line)
    if public != expected:
        raise ValueError("証明すべき宣言、順序または型が異なります。")


def inputs(base):
    if not re.fullmatch("[a-f0-9]{40}", base):
        raise ValueError("命題の比較元が不正です。")
    current = {k: (ROOT / k).read_text() for k in FLOOR}
    prior = {k: git("show", base + ":" + str(ROOT / k)) for k in FLOOR}
    proof = (ROOT / "Proofs.lean").read_text()
    approve(current, prior, proof)
    module = current["Contracts.lean"] + current["SqlSpec.lean"] + proof
    inspector = current["Audit.lean"]
    for name, (claim, _) in GOALS.items():
        module += f"\n#print axioms Fumitsugi.{name}\n"
        inspector += f"\n#eval inspectProof `Fumitsugi.{name} `Fumitsugi.{claim}\n"
    return module, inspector


def toolchain(root):
    version = subprocess.check_output(["lean", "--version"], text=True, timeout=30)
    if "version 4.30.0," not in version or CHAIN["Lean"] not in version:
        raise ValueError("固定Leanと実行版が異なります。")
    paths = []
    for name, path in (("lean4lean", root), ("batteries", root / ".lake/packages/batteries")):
        if git("rev-parse", "HEAD", root=path).strip() != CHAIN[name] or git("status", "--porcelain", root=path):
            raise ValueError("独立検査器の依存版が異なります。")
        paths.append(path / ".lake/build/lib/lean")
    return paths


def invoke(folder, extra, *args):
    search = os.pathsep.join(map(str, [folder, *extra]))
    run = subprocess.run(
        args,
        env=os.environ | {"LEAN_PATH": search},
        cwd=folder,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=360,
        check=False,
    )
    return {"args": list(args), "exit": run.returncode, "log": run.stdout}


def compile_steps(module, audit, libraries):
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        (folder / "Claims.lean").write_text(module)
        (folder / "Audit.lean").write_text(audit)
        (folder / "Challenge.lean").write_text(
            (ROOT / "Audit.lean").read_text()
            + "\n#eval inspectProof `Fumitsugi.keepOne `Fumitsugi.SingleDecision\n"
        )
        return [
            invoke(folder, [], "lean", "-DwarningAsError=true", "-o", "Claims.olean", "Claims.lean"),
            invoke(folder, [], "leanchecker", "-v", "Claims"),
            invoke(folder, libraries, "lean", "-s", "65536", "Audit.lean"),
            invoke(folder, libraries, "lean", "-s", "65536", "Challenge.lean"),
        ]


def checked(steps):
    commands = [
        ["lean", "-DwarningAsError=true", "-o", "Claims.olean", "Claims.lean"],
        ["leanchecker", "-v", "Claims"],
        ["lean", "-s", "65536", "Audit.lean"],
        ["lean", "-s", "65536", "Challenge.lean"],
    ]
    if [x["args"] for x in steps] != commands or [x["exit"] for x in steps] != [0, 0, 0, 1]:
        raise ValueError("証明と独立検査または負例の実行に失敗しました。")
    compiled, native, other, negative = (x["log"] for x in steps)
    if native.strip() != "replaying Claims" or "different goal Fumitsugi.keepOne" not in negative:
        raise ValueError("カーネル再検査または型の取違えの検出が欠落しています。")
    rows = {}
    for (name, (goal, ids)), line, detail in zip(
        GOALS.items(), compiled.splitlines(), other.splitlines(), strict=True
    ):
        proof = "Fumitsugi." + name
        match = re.fullmatch(r"'" + re.escape(proof) + r"' depends on axioms: \[([^\]]+)\]", line)
        if not match or not (axioms := set(match[1].split(", "))) <= AXIOMS:
            raise ValueError(f"公理の追加または出力の欠落です。{name}")
        mark, key, contract, number, deps = detail.split("|")
        paths = deps.split(",")
        if (
            mark != "checked"
            or key != proof
            or contract != "Fumitsugi." + goal
            or int(number) <= 0
            or paths != sorted(set(paths))
            or not {key, contract, *axioms} <= set(paths)
            or (set(paths) & AXIOMS) != axioms
            or "sorryAx" in paths
        ):
            raise ValueError(f"独立検査の依存先または命題が異なります。{name}")
        rows[name] = dict(
            goal=goal, conditions=ids, axioms=sorted(axioms), replayed=int(number), dependencies=paths
        )
    return rows


def receipt(base, source, producer, module, audit, steps):
    return dict(
        source=source,
        attempt=producer,
        base=base,
        tools=CHAIN,
        approved=FLOOR,
        inputs={"Claims": sha(module), "Audit": sha(audit)},
        executions=steps,
        results=checked(steps),
    )


def validate(raw, base, source, producer):
    if (
        type(producer) is not int
        or producer < 1
        or digest(raw) != digest(receipt(base, source, producer, *inputs(base), raw["executions"]))
    ):
        raise ValueError("証明、実行元または同版の再検査記録が一致しません。")
    return raw["results"]


def write(out, graph):
    def read(file):
        return json.loads((out / file).read_text(), object_pairs_hook=unique)

    producer = read("tools-cli-coverage.json")
    raw = read(REPORT)
    source = graph["source"]
    rows = validate(raw, producer["base"], source, producer["attempt"])
    lines = [
        "# 業務命題・実装例と独立したカーネル検査",
        "",
        f"対象版 `{source['sha']}`　実行 {source['run']}　証明試行 {raw['attempt']}　受入試行 {graph['attempt']}。",
        f"比較元 `{raw['base']}`。Lean 4.30.0 で構築、leanchecker と固定版 lean4lean で宣言と依存を再検査。[命題、版、ログと依存先](lean-proofs.json)。",
        "",
        "|定理|命題|再検査した宣言|公理|実装照合の受入条件|",
        "|---|---|---:|---|---|",
    ]
    for name, row in rows.items():
        for cid in row["conditions"]:
            claim = graph["forward"][cid]
            if not claim["case"] or any(
                not any(graph["observations"][node]["checked"].values()) for node in claim["case"]
            ):
                raise ValueError(f"実装照合が未実行です。{cid}")
        lines.append(
            f"|{name}|{row['goal']}|{row['replayed']}|{'、'.join(row['axioms'])}|{'、'.join(row['conditions'])}|"
        )
    lines += [
        "",
        "初期の有効な管理者が一人以上いて、管理者が自分以外を世代一致で変更する。付与・剥奪・利用停止を有効性の更新として扱う。認証元が独立に消滅する事象は含まない。",
        "公開は文書と版、閲覧は申請と開始世代を同一単位とし、担当可否・最終段階は確定済みの入力とする。他の版や再申請は別のキーである。同じキーでの任意有限列に対し、差戻しと最終承認を合わせて高々一度だけ確定する。",
        "閲覧許可後の正当な取消を起点に、同じ権利で本文・添付・節・検索・引用を新たに返さない。取消前の返却、外部送信の原子性、新たな申請世代は含まない。",
        "SQLの版不一致では件数0と全行の不変を証明する。[具体例と判定表](decision-space.md)、[名前付き実装再生](finite-models.md)、[確定順](conflicts.md) は実装例の照合であり、全実装の形式証明は行わない。",
    ]
    for filename in ("Contracts.lean", "SqlSpec.lean", "Proofs.lean"):
        lines += ["", f"## {filename}", "", "```lean", (ROOT / filename).read_text(), "```"]
    save(out / "lean-proofs.md", lines)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path)
    parser.add_argument("--base", required=True)
    parser.add_argument("--check-attempt", type=int)
    args = parser.parse_args(argv)
    if args.check_attempt is not None:
        if args.check_attempt > attempt():
            raise ValueError("未来の証明試行です。")
        raw = json.loads(args.file.read_text(), object_pairs_hook=unique)
        validate(raw, args.base, identity(), args.check_attempt)
        return
    source = identity()
    module, audit = inputs(args.base)
    steps = compile_steps(module, audit, toolchain(Path(os.environ["LEAN4LEAN"]).resolve()))
    raw = receipt(args.base, source, attempt(), module, audit, steps)
    validate(raw, args.base, identity(), attempt())
    args.file.write_text(json.dumps(raw, ensure_ascii=False, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
