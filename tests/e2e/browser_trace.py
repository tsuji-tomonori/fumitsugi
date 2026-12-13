"""合成ブラウザーでGit管理下のPythonの行間遷移だけを集める。"""

import json as _trace_json
import os as _trace_os
import sys as _trace_sys

from js import console as _trace_console

_TRACE_MARK = "fumitsugi-e2e-trace:"
_trace_prefix = _trace_os.getcwd().rstrip("/") + "/"
_trace_seen: dict[str, set[tuple[int, int]]] = {}


def _trace_output(value):
    _trace_console.debug(_TRACE_MARK + _trace_json.dumps(value))


def _trace_call(frame, event, _value):
    if event != "call":
        return None
    name = frame.f_code.co_filename
    if name.startswith(_trace_prefix):
        name = name[len(_trace_prefix) :]
    elif name.startswith("./") or name.startswith("/"):
        name = name.removeprefix("./").removeprefix("/")
    if name not in _trace_seen:
        return None
    start = -frame.f_code.co_firstlineno
    previous = start
    arcs = set()

    def lines(current, kind, _argument):
        nonlocal previous
        if kind == "line":
            following = current.f_lineno
            arcs.add((previous, following))
            previous = following
        elif kind == "return":
            arcs.add((previous, start))
            fresh = arcs - _trace_seen[name]
            if fresh:
                _trace_seen[name].update(fresh)
                _trace_output([name, sorted(fresh)])
        return lines

    return lines


def trace_start(names):
    _trace_seen.update({name: set() for name in names})
    _trace_output(_trace_sys.version.split()[0])
    _trace_sys.settrace(_trace_call)
