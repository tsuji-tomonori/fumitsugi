import json
import shutil
import tarfile
import urllib.request
from hashlib import sha256
from importlib.metadata import distribution
from pathlib import Path

DIST = Path("packages/frontend/dist")
BUNDLES = {
    "pyscript": (
        "https://registry.npmjs.org/@pyscript/core/-/core-0.5.7.tgz",
        "fc4de6cccd05a17b36a0b02ea4b458c97415d0ce6796574b3a06d169c831bda1",
    ),
    "pyodide": (
        "https://registry.npmjs.org/pyodide/-/pyodide-0.27.7.tgz",
        "89d5d952675eb08e11286e52c7238f1248ce71726e896db9703e73bef23dc343",
    ),
}


def editor_contract():
    from packages.backend.src.schemas import Revision

    schema = Revision.model_json_schema()
    return {
        "TITLE_MAX": schema["properties"]["title"]["maxLength"],
        "TITLE_REQUIRED": "title" in schema["required"],
        "BODY_REQUIRED": "sections" in schema["required"],
    }


def build():
    shutil.copytree("packages/frontend/public", DIST, dirs_exist_ok=True)
    cache = Path("build/vendor")
    cache.mkdir(parents=True, exist_ok=True)
    for name, (url, digest) in BUNDLES.items():
        archive = cache / (name + ".tgz")
        if not archive.exists():
            urllib.request.urlretrieve(url, archive)
        if sha256(archive.read_bytes()).hexdigest() != digest:
            raise ValueError(f"配布物のハッシュが一致しません。{name}")
        dest = DIST / "vendor" / name
        dest.mkdir(parents=True, exist_ok=True)
        with tarfile.open(archive) as tar:
            for member in tar:
                path = Path(member.name)
                if (
                    member.isfile()
                    and (
                        path.parent == Path("package/dist")
                        if name == "pyscript"
                        else path.parent == Path("package")
                    )
                    and not path.name.endswith(".map")
                ):
                    with tar.extractfile(member) as src:
                        (dest / path.name).write_bytes(src.read())
    files = {}
    pkg = distribution("puepy")
    for item in pkg.files or []:
        if (item.parts[0] == "puepy" and item.suffix == ".py") or item.name.upper() == "LICENSE":
            dest = DIST / "vendor" / ("puepy/LICENSE" if item.name.upper() == "LICENSE" else str(item))
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(pkg.locate_file(item), dest)
            if item.suffix == ".py":
                files["/" + dest.relative_to(DIST).as_posix()] = "./" + item.as_posix()
    for path in Path("packages/frontend/src/web_app").glob("*.py"):
        shutil.copyfile(path, DIST / path.name)
        if path.name != "app.py":
            files["/" + path.name] = "./" + path.name
    (DIST / "editor_contract.py").write_text(
        "".join(f"{key} = {value!r}\n" for key, value in editor_contract().items())
    )
    files["/editor_contract.py"] = "./editor_contract.py"
    (DIST / "pyscript.json").write_text(json.dumps({"interpreter": "/vendor/pyodide/pyodide.mjs", "files": files}))


if __name__ == "__main__":
    build()
