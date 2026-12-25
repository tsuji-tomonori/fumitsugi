"""専用ロックで作った配布版のPythonコードを、実モデルの順位検証とは別に測る。"""

import hashlib
import json
import sys
import tomllib
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

SOURCE = Path("packages/model/encoder")
REPORT = Path("build/evidence/encoder-unit-coverage.json")
PROBE = Path("build/evidence/encoder.json")
NATIVE = ("numpy", "onnxruntime", "tokenizers")
CASES = ("test_request_bounds", "test_two_dimensions", "test_masked_pooling", "test_model_cache")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def locked_versions(root):
    locked = tomllib.loads((root / SOURCE / "uv.lock").read_text(encoding="utf-8"))["package"]
    by_name = {row["name"]: row["version"] for row in locked}
    return [by_name[name] for name in NATIVE]


def check_report(root, report, probe, source):
    from packages.tools.build_encoder import ASSETS
    from packages.tools.testing.coverage_gate import METRICS, inventory

    sources = {
        path.relative_to(root / SOURCE).as_posix()
        for path in (root / SOURCE).rglob("*.py")
        if not any(part.startswith(".") for part in path.relative_to(root / SOURCE).parts)
    }
    lock = root / SOURCE / "uv.lock"
    if not lock.is_file():
        raise ValueError("検証するチェックアウトにエンコーダーの固定ロックがありません。")
    hashes = {path: sha(root / SOURCE / path) for path in sources}
    hashes["lock"] = sha(lock)
    hashes.update({target: digest for _, _, _, target, digest in ASSETS})
    if (
        report.get("source") != source
        or report.get("hashes") != hashes
        or probe.get("hashes") != hashes
        or report.get("versions") != locked_versions(root)
        or report["versions"] != probe.get("versions")
    ):
        raise ValueError("単体とモデル順位の検査で配布元・ロック・実行版が一致しません。")
    if report.get("cases") != dict.fromkeys(CASES, "合格"):
        raise ValueError("エンコーダーの単体条件に未実行または未達があります。")
    coverage = report["coverage"]
    if coverage.get("meta", {}).get("branch_coverage") is not True:
        raise ValueError("エンコーダーの分岐測定がありません。")
    files = coverage["files"]
    inventory(files, sources)
    if not sources or set(files) != sources:
        raise ValueError("エンコーダーの単体計測に配布元以外のコードがあります。")
    for row in files.values():
        for label, covered, missing in (
            ("line", "executed_lines", "missing_lines"),
            ("branch", "executed_branches", "missing_branches"),
        ):
            count, total = METRICS[label]
            ran, not_run = row[covered], row[missing]
            reached = {tuple(value) if isinstance(value, list) else value for value in ran}
            unreached = {tuple(value) if isinstance(value, list) else value for value in not_run}
            if (
                reached & unreached
                or len(reached) != len(ran)
                or len(unreached) != len(not_run)
                or len(ran) != row["summary"][count]
                or len(ran) + len(not_run) != row["summary"][total]
            ):
                raise ValueError(f"encoder {label}: 計測値と実行箇所が一致しません。")
    limits = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))["tool"]["fumitsugi"]["coverage"]
    results = {}
    for metric, (covered, total) in METRICS.items():
        count = sum(row["summary"][covered] for row in files.values())
        denominator = sum(row["summary"][total] for row in files.values())
        if not denominator or count * 100 < limits[metric] * denominator:
            raise ValueError(f"encoder {metric}: {count}/{denominator} が {limits[metric]}％を満たしません。")
        results[metric] = (count, denominator, limits[metric])
    # 公開用に再取得した証跡も実モデルの順位・原本引用から再照合する。
    from packages.tools.testing.encoder_journey import validate_report

    validate_report(root, probe, source)
    return results


def run_cases(handler, np):
    def model_with(values):
        tokens = [
            SimpleNamespace(ids=[11, 12], attention_mask=[1, 1]),
            SimpleNamespace(ids=[17, 3], attention_mask=[1, 0]),
            SimpleNamespace(ids=[3, 3], attention_mask=[0, 0]),
        ]
        batch = ["本文1", "本文2", "本文3"]

        class Session:
            def get_inputs(self):
                return [SimpleNamespace(name=name) for name in ("attention_mask", "input_ids", "token_type_ids")]

            def run(self, output, inputs):
                if output is not None or set(inputs) != {item.name for item in self.get_inputs()}:
                    raise ValueError("モデルの入力名が一致しません。")
                for name, expected in {
                    "input_ids": [[11, 12], [17, 3], [3, 3]],
                    "attention_mask": [[1, 1], [1, 0], [0, 0]],
                    "token_type_ids": [[0, 0], [0, 0], [0, 0]],
                }.items():
                    np.testing.assert_array_equal(inputs[name], np.asarray(expected, dtype=np.int64), strict=True)
                return [np.asarray(values, dtype=np.float64)]

        def encode(texts):
            if texts != batch:
                raise ValueError("入出力の順序が一致しません。")
            return tokens

        with patch.object(handler, "model", return_value=(Session(), SimpleNamespace(encode_batch=encode))):
            return handler.handler({"texts": batch}, None)

    class Contract(unittest.TestCase):
        def test_request_bounds(self):
            with patch.object(handler, "model") as load:
                for texts in ([], ["a"] * 25, [17], ["字" * 601]):
                    with (
                        self.subTest(kind=type(texts[0]).__name__ if texts else "empty"),
                        self.assertRaisesRegex(ValueError, "範囲外"),
                    ):
                        handler.handler({"texts": texts}, None)
                with self.assertRaises(KeyError):
                    handler.handler({}, None)
                load.assert_not_called()
            for texts in (["字" * 600], ["文章"] * 24):
                result = np.asarray(handler.handler({"texts": texts}, None))
                self.assertEqual(result.shape[0], len(texts))
                self.assertTrue(np.allclose(np.linalg.norm(result, axis=1), 1, atol=1e-5))

        def test_two_dimensions(self):
            actual = model_with([[3, 4], [0, 0], [-5, 0]])
            self.assertEqual(actual, [[0.6, 0.8], [0.0, 0.0], [-1.0, 0.0]])

        def test_masked_pooling(self):
            actual = model_with([[[3, 0], [0, 4]], [[0, 10], [600, 800]], [[99, 99], [7, 9]]])
            self.assertEqual(actual, [[0.6, 0.8], [0.0, 1.0], [0.0, 0.0]])

        def test_model_cache(self):
            handler.model.cache_clear()
            self.addCleanup(handler.model.cache_clear)
            session, tokenizer = handler.model()
            other_session, other_tokenizer = handler.model()
            self.assertIs(other_session, session)
            self.assertIs(other_tokenizer, tokenizer)
            self.assertEqual(handler.model.cache_info().hits, 1)
            self.assertEqual(session.get_providers(), ["CPUExecutionProvider"])
            first, second = tokenizer.encode_batch(["字" * 600, "文"])
            self.assertEqual(len(first.ids), 192)
            self.assertEqual(len(second.ids), 192)
            self.assertGreater(sum(first.attention_mask), sum(second.attention_mask))
            self.assertEqual(
                {key for key, mask in zip(second.ids, second.attention_mask, strict=True) if not mask}, {3}
            )

    suite = unittest.TestSuite(Contract(name) for name in CASES)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if result.testsRun != len(CASES) or not result.wasSuccessful() or result.skipped or result.expectedFailures:
        raise ValueError("エンコーダーの単体条件に未実行または未達があります。")
    return dict.fromkeys(CASES, "合格")


def main(recorder=None):
    from coverage import Coverage

    from packages.tools.ci.provenance import identity

    source = identity()
    root = Path.cwd()
    dist = (root / "build/encoder").resolve()
    coverage = recorder or Coverage(
        branch=True, include=[str(dist / "handler.py")], config_file=False, data_file=None
    )
    original_path = sys.path[:]
    sys.path[:] = [
        str(dist),
        *(
            path
            for path in original_path
            if path and "site-packages" not in Path(path).parts and Path(path).resolve() != root
        ),
    ]
    if recorder is None:
        coverage.start()
    try:
        import handler
        import numpy as np
        import onnxruntime
        import tokenizers

        modules = (handler, np, onnxruntime, tokenizers)
        if any(not Path(module.__file__).resolve().is_relative_to(dist) for module in modules):
            raise ValueError("配布物以外のコードが読み込まれました。")
        cases = run_cases(handler, np)
    finally:
        if recorder is None:
            coverage.stop()
        sys.path[:] = original_path
    with TemporaryDirectory() as tmp:
        raw = Path(tmp) / "coverage.json"
        coverage.json_report(morfs=[str(dist / "handler.py")], outfile=str(raw))
        observed = json.loads(raw.read_text(encoding="utf-8"))
    observed["files"] = {
        Path(name).resolve().relative_to(dist).as_posix(): row for name, row in observed["files"].items()
    }
    report = {
        "source": source,
        "hashes": {name: sha(dist / name) for name in ("handler.py", "model.onnx", "tokenizer.json")}
        | {"lock": sha(root / SOURCE / "uv.lock")},
        "versions": [module.__version__ for module in modules[1:]],
        "cases": cases,
        "coverage": observed,
    }
    probe = json.loads(PROBE.read_text())
    for metric, (count, total, limit) in check_report(root, report, probe, source).items():
        print(f"encoder {metric}: {count}/{total} ({count * 100 / total:.2f}%, threshold {limit}%)")
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
