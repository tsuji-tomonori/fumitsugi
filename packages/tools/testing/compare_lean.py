import itertools
import subprocess

from packages.model.src.decision import Verdict, decide


def main():
    samples = ["".join(word) for n in range(5) for word in itertools.product("10?", repeat=n)]
    lean = subprocess.check_output(["lean", "--run", "tests/formal/Decision.lean", *samples], text=True)
    names = {Verdict.PASS: "Verdict.pass", Verdict.FAIL: "Verdict.fail", Verdict.UNKNOWN: "Verdict.unknown"}
    for sample, result in zip(samples, lean.splitlines(), strict=True):
        keys = [str(i) for i in range(len(sample))]
        facts = {k: value == "1" for k, value in zip(keys, sample, strict=True) if value != "?"}
        assert result == names[decide(keys, facts)], sample


if __name__ == "__main__":
    main()
