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
SOURCE = Path("packages/frontend/src/web_app")
SHARED_FORMULA = Path("packages/model/src/spreadsheet_formula.py")
SHARED_FUNCTIONS = Path("packages/model/src/spreadsheet_functions.py")
SHARED_TABLES = Path("packages/model/src/spreadsheet_data_table.py")
SHARED_PIVOT = Path("packages/model/src/spreadsheet_pivot.py")
SHARED_CHART = Path("packages/model/src/spreadsheet_chart.py")
SHARED_DISPLAY = Path("packages/model/src/spreadsheet_display.py")
SHARED_RULES = Path("packages/model/src/spreadsheet_rules.py")
SHARED_LAYOUT = Path("packages/model/src/spreadsheet_layout.py")
SHARED_WORKBOOK = Path("packages/model/src/spreadsheet_workbook.py")
SHARED_IMPORT = Path("packages/model/src/spreadsheet_import.py")
SHARED_EXPORT = Path("packages/model/src/spreadsheet_export.py")
SHARED_LIMITS = Path("packages/model/src/spreadsheet_limits.py")
SHARED_MODELS = (
    SHARED_FORMULA,
    SHARED_FUNCTIONS,
    SHARED_TABLES,
    SHARED_PIVOT,
    SHARED_CHART,
    SHARED_DISPLAY,
    SHARED_RULES,
    SHARED_LAYOUT,
    SHARED_WORKBOOK,
    SHARED_IMPORT,
    SHARED_EXPORT,
    SHARED_LIMITS,
)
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
    from packages.backend.src.cover_image import MAX_BYTES as COVER_MAX_BYTES
    from packages.backend.src.cover_image import MAX_PIXELS as COVER_MAX_PIXELS
    from packages.backend.src.cover_image import MAX_SIDE as COVER_MAX_SIDE
    from packages.backend.src.schemas import (
        CUSTOM_METADATA_KEY,
        CUSTOM_METADATA_KEY_MAX,
        PERSONAL_DRAFT_TEXT_MAX_BYTES,
        AccessVote,
        AnswerQuery,
        ApprovalPreview,
        ApprovalStage,
        Bulletin,
        Fact,
        Group,
        InquiryAction,
        Invitation,
        MetadataField,
        OrganizationChange,
        ProfileUpdate,
        Query,
        Revision,
        RouteSettings,
        Rule,
        Vote,
    )
    from packages.model.src.office_package import budgets

    fields = {}
    for model, bindings in (
        (Invitation, {"invite-email": "email", "invite-name": "name", "invite-display_name": "display_name"}),
        (ApprovalPreview, {"approval-preview-applicant": "applicant"}),
        (ApprovalStage, {"graph-" + name: name for name in ("id", "assignee", "after", "when_any", "unless_any")}),
        (
            Group,
            {
                key: key
                for key in ("name", "kind", "leaders", "members", "aliases", "keywords", "exclusions", "viewers")
            },
        ),
        (Revision, {"title": "title", "body": "sections"}),
        (
            RouteSettings,
            {
                "publish-order": "steps",
                "read-order": "access_steps",
                "step-order": "steps",
                "access-order": "access_steps",
                "auto-values": "auto_values",
            },
        ),
        (Rule, {"rule-title": "title", "checks": "checks", "rule-project": "project"}),
        (OrganizationChange, {"change-target": "target"}),
        (Query, {"question": "query"}),
        (AnswerQuery, {"reader-question": "query"}),
        (MetadataField, {"field-label": "label", "field-scope": "visibility"}),
        (Fact, {"quote": "quote"}),
        (Bulletin, {"audience-id": "target", "bulletin-title": "title"}),
        (ProfileUpdate, {"my-name": "name", "my-display": "display_name"}),
    ):
        spec = model.model_json_schema()
        for field, attr in bindings.items():
            prop = spec["properties"][attr]
            items = prop.get("items", {})
            if model is RouteSettings and attr in {"steps", "access_steps"}:
                # 順次入力の1行は短い文字列。構造化段階や保存用のstage:文字列の上限を流用しない。
                (items,) = (
                    item
                    for item in items["anyOf"]
                    if item.get("type") == "string" and item.get("x-strip-whitespace") is True
                )
            item_maximum = items.get("maxLength")
            fields[field] = dict(
                required=attr in spec.get("required", []),
                maximum=prop.get("maxLength"),
                maximum_items=prop.get("maxItems"),
                maximum_item_length=item_maximum,
                unique_items=prop.get("uniqueItems", False),
                pattern=prop.get("pattern"),
                default=prop.get("default"),
                model=model.__name__,
                attribute=attr,
            )
    for key in ("search", "screen-search"):
        # 空欄は検索APIを呼ばない操作なので、画面の必須性とAPIの必須性を分ける。
        fields[key] = fields["question"] | {
            "required": False,
            "request_required": fields["question"]["required"],
            "send_when": "nonempty",
            "default": "",
        }
    fields["quote"] = fields["quote"] | {
        "required": False,
        "request_required": fields["quote"]["required"],
        "send_when": "yes-or-no",
    }
    source_attributes = ("document", "revision", "section")
    fields["source"] = dict(
        required=False,
        request_required=all(name in Fact.model_json_schema()["required"] for name in source_attributes),
        send_when="yes-or-no",
        model=Fact.__name__,
        attributes=source_attributes,
        default="",
    )
    fields["field-key"] = dict(
        required=True,
        maximum=CUSTOM_METADATA_KEY_MAX,
        maximum_items=None,
        pattern=rf"^(?:{CUSTOM_METADATA_KEY})$",
        default=None,
        model=None,
        source="path",
        operation="PUT /api/metadata/{key}",
        attribute="key",
    )
    inquiry = InquiryAction.model_json_schema()
    (response_text,) = (item for item in inquiry["properties"]["answer"]["anyOf"] if item["type"] == "string")
    fields["inquiry-answer"] = dict(
        required="answer" in inquiry["then"]["required"],
        maximum=response_text["maxLength"],
        maximum_items=None,
        pattern=None,
        default=inquiry["properties"]["answer"]["default"],
        model=InquiryAction.__name__,
        attribute="answer",
        action=inquiry["if"]["properties"]["action"]["const"],
    )
    schema = Revision.model_json_schema()
    metadata_schema = schema["properties"]["metadata"]
    (metadata_array,) = (item for item in metadata_schema["anyOf"] if item["type"] == "array")
    fields["doc-metadata"] = dict(
        required="metadata" in schema.get("required", []),
        maximum=None,
        maximum_items=metadata_array["maxItems"],
        maximum_item_length=metadata_array["items"]["maxLength"],
        pattern=None,
        default=metadata_schema.get("default"),
        model=Revision.__name__,
        attribute="metadata",
    )
    revision_reason = schema["properties"]["reason"]
    (reason_text,) = (option for option in revision_reason["anyOf"] if option["type"] == "string")
    fields["revision-reason"] = dict(
        required="reason" in schema.get("required", []),
        maximum=reason_text["maxLength"],
        maximum_items=None,
        pattern=reason_text.get("pattern"),
        default=revision_reason.get("default"),
        model=Revision.__name__,
        attribute="reason",
    )
    vote_reason = Vote.model_json_schema()["properties"]["reason"]
    (vote_text,) = (option for option in vote_reason["anyOf"] if option["type"] == "string")
    fields["vote-reason"] = dict(
        # この欄は差し戻す操作だけが使う。承認は理由を送らない。
        required=True,
        maximum=vote_text["maxLength"],
        maximum_items=None,
        pattern=vote_text.get("pattern"),
        default=vote_reason.get("default"),
        model=Vote.__name__,
        attribute="reason",
        accept=False,
    )
    access_schema = AccessVote.model_json_schema()
    access_reason = access_schema["properties"]["reason"]
    (access_text,) = (option for option in access_reason["anyOf"] if option["type"] == "string")
    fields["access-reason"] = dict(
        required="reason" in access_schema.get("required", []),
        maximum=access_text["maxLength"],
        maximum_items=None,
        pattern=access_text.get("pattern"),
        default=access_reason.get("default"),
        model=AccessVote.__name__,
        attribute="reason",
    )
    section, attachment = (schema["$defs"][name]["properties"] for name in ("Section", "Attachment"))
    return {
        "FORM_FIELDS": fields,
        "OFFICE_LIMITS": budgets(),
        "TITLE_MAX": schema["properties"]["title"]["maxLength"],
        "TITLE_REQUIRED": "title" in schema["required"],
        "BODY_REQUIRED": "sections" in schema["required"],
        "PERSONAL_DRAFT_BODY_MAX_BYTES": PERSONAL_DRAFT_TEXT_MAX_BYTES,
        "COVER_MAX_BYTES": COVER_MAX_BYTES,
        "COVER_MAX_PIXELS": COVER_MAX_PIXELS,
        "COVER_MAX_SIDE": COVER_MAX_SIDE,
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


def python_sources(checkout=Path(".")):
    """配置した階層を保って、配布対象のPython正本を列挙する。"""
    root = checkout / SOURCE
    paths = sorted(root.rglob("*"))
    if root.is_symlink() or any(path.is_symlink() for path in paths):
        raise ValueError("画面Pythonの正本にリンクを含められません。")
    files = {path.relative_to(root).as_posix(): path for path in paths if path.is_file() and path.suffix == ".py"}
    if "app.py" not in files or len(files) < 2:
        raise ValueError("画面Pythonの正本が不足しています。")
    reserved = {
        "vendor",
        "guide-images",
        "guide-pages",
        "guide-vocabulary.json",
        "editor_contract.py",
        "_coverage_boot.py",
    }
    if any(name.split("/", 1)[0] in reserved for name in files):
        raise ValueError("画面Pythonの正本が生成物または依存資材と重複しています。")
    if "native_formula.py" in files:
        for model in SHARED_MODELS:
            shared = checkout / model
            if not shared.is_file() or shared.is_symlink() or shared.name in files:
                raise ValueError("表計算の共通数式正本を確認してください。")
            files[shared.name] = shared
    return files


def copy_python_sources(dist, checkout=Path(".")):
    """同名ファイルでも相対パスを保ち、ブラウザーが読み込む位置に写す。"""
    files = {}
    for name, path in python_sources(checkout).items():
        target = dist / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
        if name != "app.py":
            files["/" + name] = "./" + name
    return files


def build(dist, cache):
    from packages.tools.ci import guide_pages, manual_catalog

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
    files.update(copy_python_sources(dist))
    (dist / "editor_contract.py").write_text(
        "".join(f"{key} = {value!r}\n" for key, value in editor_contract().items())
    )
    files["/editor_contract.py"] = "./editor_contract.py"
    (dist / "manual.json").write_bytes(manual_catalog.serialize(manual_catalog.build()))
    (dist / "guide-vocabulary.json").write_bytes(manual_catalog.serialize(guide_pages.vocabulary()))
    files["/manual.json"] = "./manual.json"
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
    from packages.tools.ci.guide_pages import install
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
            install(target, images, sha)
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
