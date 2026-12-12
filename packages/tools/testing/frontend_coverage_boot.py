"""Browser-only collection in a disposable route override. No measurement changes to the app."""

import hashlib
import json
import os
import sys
from pathlib import Path

from js import window
from pyodide.ffi import create_proxy


def measure():
    os.environ["COVERAGE_CORE"] = "pytrace"
    from coverage import Coverage, __version__

    names = json.loads(Path("_coverage_sources.json").read_text())
    root = Path.cwd().resolve()
    sources = [str(root / name) for name in names]
    if any(not Path(source).is_file() for source in sources):
        raise RuntimeError("the source inventory was not delivered to the browser")
    recorder = Coverage(branch=True, include=sources, data_file=None, config_file=False)

    def response():
        recorder.stop()
        data = recorder.get_data()
        measured = sorted(data.measured_files())
        if not measured or not data.has_arcs():
            raise RuntimeError("missing browser measurement or arcs")
        if not set(measured) <= set(sources):
            raise RuntimeError("trace escaped source inventory")
        data.touch_files(sources)
        filename = "_poc_browser_coverage.json"
        recorder.json_report(outfile=filename)
        return json.dumps(
            {
                "coverage": json.loads(Path(filename).read_text()),
                "source_hashes": {name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in names},
                "measured_before_touch": [Path(name).name for name in measured],
                "runtime": sys.version.split()[0],
                "platform": sys.platform,
                "coverage_version": __version__,
                "trace_core": os.environ["COVERAGE_CORE"],
            }
        )

    window.fumiCoverageReport = create_proxy(response)
    entry = root / "app.py"
    recorder.start()
    exec(
        compile(entry.read_text(encoding="utf-8"), str(entry), "exec"),
        {"__file__": str(entry), "__name__": "__main__"},
    )


measure()
