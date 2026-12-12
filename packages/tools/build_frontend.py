import argparse
import json
import shutil
import tarfile
import tempfile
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
    from packages.backend.src.schemas import (
        Fact,
        Group,
        Invitation,
        MetadataField,
        OrganizationChange,
        Query,
        Revision,
        Rule,
    )

    fields = {}
    for model, bindings in (
        (Invitation, {"invite-email": "email", "invite-name": "name", "invite-display_name": "display_name"}),
        (Group, {"name": "name", "kind": "kind", "leaders": "leaders", "members": "members"}),
        (Revision, {"title": "title", "body": "sections"}),
        (Rule, {"rule-title": "title", "checks": "checks", "rule-project": "project"}),
        (OrganizationChange, {"change-target": "target"}),
        (Query, {"question": "query"}),
        (MetadataField, {"field-label": "label", "visibility": "visibility"}),
        (Fact, {"quote": "quote"}),
    ):
        spec = model.model_json_schema()
        for field, attr in bindings.items():
            prop = spec["properties"][attr]
            fields[field] = dict(
                required=attr in spec.get("required", []),
                maximum=prop.get("maxLength"),
                default=prop.get("default"),
                model=model.__name__,
                attribute=attr,
            )
    schema = Revision.model_json_schema()
    section, attachment = (schema["$defs"][name]["properties"] for name in ("Section", "Attachment"))
    return {
        "FORM_FIELDS": fields,
        "TITLE_MAX": schema["properties"]["title"]["maxLength"],
        "TITLE_REQUIRED": "title" in schema["required"],
        "BODY_REQUIRED": "sections" in schema["required"],
        "IMPORT_LIMITS": {
            "attachment_pattern": attachment["name"]["pattern"],
            "attachment_base64": attachment["data"]["maxLength"],
            "attachments": schema["properties"]["attachments"]["maxItems"],
            "attachment_bytes": schema["x-files-max-bytes"],
            "text_bytes": schema["x-text-max-bytes"],
            "title": schema["properties"]["title"]["maxLength"],
            "sections": schema["properties"]["sections"]["maxItems"],
            "heading": section["heading"]["maxLength"],
            "section": section["text"]["maxLength"],
        },
    }


def prepare():
    cache = Path("build/vendor")
    cache.mkdir(parents=True, exist_ok=True)
    for name, (url, digest) in BUNDLES.items():
        archive = cache / (name + ".tgz")
        if not archive.exists():
            urllib.request.urlretrieve(url, archive)
        if sha256(archive.read_bytes()).hexdigest() != digest:
            raise ValueError(f"配布物のハッシュが一致しません。{name}")
    return cache


def build(dist, cache):
    public = Path("packages/frontend/public")
    if {p.name for p in public.iterdir()} != {"index.html", "ui.css"} or 'href="/ui.css"' not in (
        public / "index.html"
    ).read_text():
        raise ValueError("未参照の公開資材または不足があります。")
    shutil.copytree(public, dist)
    for name, (_, digest) in BUNDLES.items():
        archive = cache / (name + ".tgz")
        if sha256(archive.read_bytes()).hexdigest() != digest:
            raise ValueError(f"配布物のハッシュが一致しません。{name}")
        dest = dist / "vendor" / name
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
            dest = dist / "vendor" / ("puepy/LICENSE" if item.name.upper() == "LICENSE" else str(item))
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(pkg.locate_file(item), dest)
            if item.suffix == ".py":
                files["/" + dest.relative_to(dist).as_posix()] = "./" + item.as_posix()
    for path in Path("packages/frontend/src/web_app").glob("*.py"):
        shutil.copyfile(path, dist / path.name)
        if path.name != "app.py":
            files["/" + path.name] = "./" + path.name
    (dist / "editor_contract.py").write_text(
        "".join(f"{key} = {value!r}\n" for key, value in editor_contract().items())
    )
    files["/editor_contract.py"] = "./editor_contract.py"
    (dist / "pyscript.json").write_text(
        json.dumps({"interpreter": "/vendor/pyodide/pyodide.mjs", "files": files}, sort_keys=True)
    )


def inventory(directory):
    paths = sorted(directory.rglob("*"))
    if not paths or any(p.is_symlink() for p in paths):
        raise ValueError("配布元が空かリンクが含まれています。")
    return {p.relative_to(directory).as_posix(): sha256(p.read_bytes()).hexdigest() for p in paths if p.is_file()}


def compare(before, after):
    if before != after:
        raise ValueError(
            f"配布物の差異: {sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))}"
        )


def reproduce(cache, sha, images):
    from packages.tools.ci.guide_images import manifest
    from packages.tools.ci.release import marker

    manifest(images)
    browser = inventory(DIST)
    samples = []
    with tempfile.TemporaryDirectory() as folder:
        for n in ("a", "b"):
            work = Path(folder) / n
            shutil.copytree(cache, work / "vendor")
            target = work / "site"
            build(target, work / "vendor")
            shutil.copytree(images, target / "guide-images")
            (target / "release.json").write_text(json.dumps(marker(sha)))
            compare(browser, inventory(target))
            samples.append(inventory(target))
        compare(*samples)
        shutil.copytree(target, Path("build/verified-site"))
    report = {"sha": sha, "dependencies": BUNDLES, "puepy": distribution("puepy").version, "files": samples[0]}
    Path("build/frontend.json").write_text(json.dumps(report, sort_keys=True, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--reproduce")
    args = parser.parse_args()
    if args.reproduce:
        import sys

        def offline(event, args):
            if event in ("socket.connect", "socket.getaddrinfo", "subprocess.Popen"):
                raise RuntimeError("オフライン再生成中の外部接続です。")

        sys.addaudithook(offline)
        reproduce(Path("build/vendor"), args.reproduce, Path("build/evidence/screenshots/guide-images"))
    else:
        cache = prepare()
        if DIST.exists():
            shutil.rmtree(DIST)
        build(DIST, cache)
