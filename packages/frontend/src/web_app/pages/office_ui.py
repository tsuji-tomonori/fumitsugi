"""Office原本と共同下書きを分け、確認した公開範囲を通常の申請に渡す。"""

import asyncio
import base64
import json
from uuid import uuid4

import components.office_controls as office_controls
import components.office_mail as office_mail
import components.office_paper as office_paper
import components.office_reader as office_reader
import components.office_text as office_text
from apis.session import CLIENT_ERRORS, ResourceUnavailable, ServiceUnavailable, StaleDecision, request
from components.controls import edit_button
from components.office_view import add, details, draw, node, option, parameters, value
from components.ui import browser, t
from components.visuals import face, file_icon

WRITES = {"create", "import", "restore", "edit", "undo", "redo"}


def editable_sections(doc):
    return doc["sections"][: -doc["office"]["count"]] if doc.get("office") else doc["sections"]


def publication(doc):
    panel = node("panel")
    if panel and (panel.dataset.pending == "true" or panel.dataset.saving == "true"):
        raise ValueError("Officeの未送信の入力を保存するか、破棄してください。")
    if panel and panel.dataset.receipt and node("consent").checked:
        return {"office": json.loads(str(panel.dataset.receipt)) | {"consent": True}}
    if doc.get("office") or panel and panel.dataset.active == "true":
        raise ValueError("Officeの公開範囲を指定し、変換後の内容を確認してください。")
    return {}


async def call(key, payload):
    return await request("documents/" + key + "/office", "POST", payload, fresh=True)


def send_file(file, save):
    save(file["name"], base64.b64decode(file["data"], validate=True))


def document_controls(doc, save, work, scope):
    if not work and scope == "reader":
        office_mail.published(doc)
    if not doc.get("office"):
        return

    async def download(button, action):
        status = button.nextElementSibling
        button.disabled = True
        status.textContent = "取得しています…"
        try:
            request_data = {"action": action, "revision": doc["id"]}
            if action == "pdf":
                request_data.update(action="distribution", change={"kind": "printPreview", "target": "-"})
            result = await call(doc["document"], request_data)
            if button.isConnected:
                send_file(result["file"], save)
                status.textContent = "ダウンロードを開始しました。"
        except ValueError as exc:
            status.textContent = str(exc)
        finally:
            button.disabled = False

    def control(label, action):
        def display():
            if action != "pdf":
                file_icon("document." + fmt)
            face("download", label)

        edit_button(
            label,
            t,
            classes="office-distribution",
            on_click=lambda e: asyncio.ensure_future(download(e.currentTarget, action)),
            render_label=display,
        )
        t.span(role="status")

    fmt = doc["office"]["format"]
    if not work and scope == "reader":
        control(f"公開範囲をダウンロード（.{fmt}）", "distribution")
        control("公開範囲のPDFを取得", "pdf")
    elif work and (scope == "archive" or doc.get("editable") and doc["settings"]["published"] == doc["id"]):
        control(f"この公開版の編集用ファイルを取得（.{fmt}）", "editable")
        control("この公開版の原本を取得", "original")


class Office:
    def __init__(self, doc, save, archived, limits):
        self.limits = limits
        self.key = doc["settings"]["id"]
        self.save = save
        self.archive = (
            archived["id"] if archived and archived["document"] == self.key and archived.get("office") else None
        )
        self.token = uuid4().hex
        self.generation = 0
        self.source = None
        self.view: dict = {}
        self.commands = {}
        self.functions = []
        self.rows = {}
        self.waiting = None
        self.dirty = False
        self.busy = False
        self.serial = 0
        self.matches = None
        self.checking = False
        self.composing = False
        self.selection = self.anchor = self.copied = self.rich_clipboard = None
        self.sent_serial = 0
        self.controls()

    def mounted(self):
        panel = node("panel")
        return bool(panel and panel.dataset.context == self.token)

    def status(self, message):
        node("status").textContent = message
        if self.view:
            node("local-state").textContent = message

    def invalidate(self, _event=None):
        if self.view and node("pages"):
            office_paper.clear(node)
        node("panel").dataset.receipt = ""
        node("consent").checked = False
        node("confirm").hidden = True
        node("preview").replaceChildren()

    def pending(self, dirty):
        self.dirty = dirty
        for name in ("operation", "sheet", "mode", "region"):
            node(name).disabled = dirty
        node("panel").dataset.pending = "true" if dirty else "false"
        if dirty:
            node("panel").dataset.dirty = "true"
            self.invalidate()
        else:
            node("panel").removeAttribute("data-dirty")
            self.waiting = None
            node("retry").hidden = True
            node("conflict").hidden = True

    def clear_file(self, _event=None):
        self.source = None
        node("replace").checked = False
        node("import").disabled = True
        node("report").replaceChildren()

    async def inspect(self):
        self.clear_file()
        files = node("file").files
        if files.length != 1:
            raise ValueError("取込ファイルを1件選んでください。")
        file = files.item(0)
        maximum = self.limits["office"]["bytes"]
        if not 0 < file.size <= maximum:
            raise ValueError(f"原本は1〜{maximum:,}バイトで選んでください。")
        raw = browser.Uint8Array.new(await file.arrayBuffer()).to_py().tobytes()
        source = {"name": str(file.name), "data": base64.b64encode(raw).decode()}
        inspection = {"action": "inspect", "source": source}
        if value("sample-area").strip():
            inspection.update(sheet=value("sample-sheet").strip(), area=value("sample-area").strip())
        result = await call(self.key, inspection)
        if not self.mounted() or node("file").files.item(0) != file:
            return
        report = result["report"]
        details(report)
        if report["original"]:
            self.source = source | {"fingerprint": report["fingerprint"]}
            node("import").disabled = False
            self.status("取込結果を確認し、原本を保管して編集を開始できます。")
        else:
            self.status(report["guidance"])

    def select(self, kind, key):
        office_paper.clear(node)
        self.selection = self.rich_clipboard = None
        op = self.commands[kind]
        node("operation").value = kind
        node("editor").dataset.operation = kind
        if kind in {"printPreview", "restrict"}:
            key = "-"
        if kind in {
            "updateFields",
            "reviewInfo",
            "compare",
            "proofread",
            "accessibility",
            "saveTemplate",
            "mailMerge",
            "replace",
        }:
            key = "*"
        parameters(op)
        office_mail.select(kind, op)
        node("compare-box").hidden = kind != "compare"
        node("compare-file").value = ""
        node("image-box").hidden = kind not in {"shape", "picture", "controlImage"}
        node("image-file").value = ""
        node("target").value = key
        node("value").value = ""
        self.matches = None
        item = self.rows.get(key)
        if kind in {"cell", "paragraph"} and item is not None:
            if kind == "cell":
                formatter = node("option-type")
                formatter.value = (
                    "formula"
                    if item["formula"]
                    else item["kind"]
                    if item["kind"] in {"number", "boolean"}
                    else "text"
                )
                node("value").value = item["formula"] or item["value"]
                style = item.get("style", {})
                node("analysis").textContent = "　".join(
                    filter(
                        None,
                        (
                            item["problem"] or "表示形式　" + item["format"],
                            style.get("prompt"),
                            style.get("warning"),
                            "候補　" + "、".join(style["suggestions"]) if "suggestions" in style else "",
                            "保護されたセル" if item["locked"] else "",
                        ),
                    )
                )
            else:
                node("value").value = item["text"]
        for selected in node("paper").querySelectorAll('[aria-pressed="true"]'):
            selected.setAttribute("aria-pressed", "false")
        if key.isalnum():
            button = node("paper").querySelector('[data-office-target="' + key + '"]')
            if button:
                button.setAttribute("aria-pressed", "true")

    def operation(self, _event=None):
        self.serial += 1
        self.select(value("operation"), value("target"))
        self.pending(False)

    def pick(self, event):
        item = event.target.closest("[data-office-target]")
        if item and not self.busy:
            if item.dataset.officeKind == "fold":
                office_text.fold(item, node)
                return
            if self.dirty:
                self.status("未送信の変更を保存するか、入力を破棄してから移動してください。")
                return
            self.anchor = None
            if item.dataset.officeKind == "navigate":
                asyncio.ensure_future(self.navigate(str(item.dataset.officeTarget)))
                return
            self.select(str(item.dataset.officeKind), str(item.dataset.officeTarget))
            office_text.populate(item, self.view, node)
            if action := item.getAttribute("data-office-action"):
                node("option-action").value = action
            office_reader.choose(self, item)
            if item.dataset.officeKind == "tableText":
                key = str(item.dataset.officeTarget)
                record = next(
                    c
                    for tbl in self.view["wordTables"]
                    for row in tbl.get("rows", [])
                    for c in row["cells"]
                    if c["target"] == key
                )
                existing = self.rows.get(str(record["first"]))
                if existing:
                    node("value").value = existing["text"]
            if not node("substitute").hidden:
                node("typed").focus()
            elif item.dataset.officeKind == "controlImage":
                node("image-file").focus()
            else:
                node("value" if not node("value-box").hidden else "target").focus()

    async def navigate(self, key):
        if key not in self.rows:
            node("region").value = key + ":" + str(min(int(key) + 59, self.view["count"]))
            await self.perform("open")
        if not self.mounted() or key not in self.rows:
            return
        self.select("paragraph", key)
        row = node("paper").querySelector('[data-office-target="' + key + '"]')
        if row.hidden:
            for button in node("navigation").querySelectorAll('[aria-expanded="false"]'):
                if int(button.dataset.officeTarget) < int(key) <= int(button.dataset.end):
                    office_text.fold(button, node)
        row.focus()
        row.scrollIntoView()

    def input(self, event):
        office_reader.accept_input(event.target)
        office_mail.changed(event.target)
        office_text.synchronize(event.target, node)
        self.matches = None
        node("export-markdown").hidden = True
        node("export-template").hidden = True
        self.serial += 1
        self.pending(True)
        self.status("未送信")
        if value("operation") not in {"cell", "paragraph"} or not node("auto").checked or self.busy:
            return
        if event.target.id == "office-value" and not self.composing and not event.isComposing:
            asyncio.ensure_future(self.autosave(self.serial))

    def composition(self, event):
        self.composing = event.type == "compositionstart"
        self.serial += 1
        if not self.composing and self.dirty and value("operation") in {"cell", "paragraph"}:
            asyncio.ensure_future(self.autosave(self.serial))

    async def autosave(self, serial):
        await asyncio.sleep(0.85)
        if (
            self.mounted()
            and self.dirty
            and not self.composing
            and serial == self.serial
            and not self.busy
            and node("auto").checked
        ):
            await self.perform("edit")

    def shortcut(self, event):
        if event.isComposing or self.composing or not self.view or not node("editor").contains(event.target):
            return
        if office_reader.shortcut(self, event):
            return
        action = None
        if event.ctrlKey and event.key == "Enter":
            action = "edit"
        if event.ctrlKey and event.key.lower() in {"z", "y"} and not self.dirty:
            action = "undo" if event.key.lower() == "z" else "redo"
        if action:
            event.preventDefault()
            asyncio.ensure_future(self.perform(action))

    def suggestions(self, _event=None):
        term = value("function-search").upper()
        items = node("candidates")
        items.replaceChildren()
        matches = [row for row in self.functions if term in row["name"].upper() or term in row["group"]]
        for item in matches[:30]:
            args = item["arguments"]
            note = (f"引数 {args[0]}〜{args[1]}　" if args else "") + item["note"]
            add(items, "li", f"{item['name']}　{item['group']}　{note}")
        node("count").textContent = f"{len(matches)}件（先頭30件まで表示）"

    def region(self):
        excel = self.view and "sheets" in self.view
        return {
            "sheet": value("sheet") if excel else None,
            "area": value("region") or None,
            "mode": "after" if excel else value("mode"),
        }

    def encode(self, action):
        if action == "retry":
            return self.waiting
        if (
            action in {"edit", "analyze", "preview"}
            and "sheets" in self.view
            and value("sheet") != self.view["sheet"]
        ):
            raise ValueError("選択したシートを「範囲を表示」で開いてください。")
        if action == "edit" and self.commands[value("operation")]["analyze"]:
            action = "analyze"
        payload = {"action": action, "generation": self.generation}
        if action in WRITES:
            payload["retry_id"] = uuid4().hex
        if action in {"edit", "analyze"}:
            target = value("target").strip()
            if not target:
                raise ValueError("編集する位置を入力してください。")
            options = {
                str(opt.dataset.option): str(opt.value)
                for opt in node("options").querySelectorAll("[data-option]")
                if opt.value and not opt.disabled
            }
            change = {"kind": value("operation"), "target": target, "value": value("value"), "options": options}
            if action == "edit" and change["kind"] == "replace":
                if not self.matches:
                    raise ValueError("置換前に対象の件数を確認してください。")
                options["count"] = str(self.matches["count"])
                options["cells"] = self.matches["cells"]
            if action == "edit" and change["kind"] in {
                "split",
                "query",
                "replaceTable",
                "updateFields",
                "convertTable",
                "wordChart",
                "mathPicture",
                "compare",
            }:
                if not self.matches:
                    raise ValueError("変更前に出力結果を確認してください。")
                options["cells"] = str(self.matches)
            if change["kind"] == "wordPaste" and options.get("mode") == "source" and self.rich_clipboard:
                options["html"] = "1"
            if change["kind"] in {"paste", "wordPaste"} and options.get("html") and self.rich_clipboard:
                if change["value"] != self.rich_clipboard[0]:
                    raise ValueError("内容を変更した場合はHTML表の指定を解除してください。")
                change["value"] = self.rich_clipboard[1]
            payload.update(change=change, **self.region())
        elif action == "open" and self.view:
            payload.update(self.region())
        elif action in {"create", "import", "restore"}:
            payload["consent"] = bool(node("replace").checked)
            if action == "import":
                if not self.source or not payload["consent"]:
                    raise ValueError("取込結果を確認してください。")
                payload["source"] = self.source
            elif action == "create":
                if value("format") == "application":
                    payload.update(format="docx", change={"kind": "application", "target": "-"})
                else:
                    payload["format"] = value("format")
            else:
                payload["revision"] = self.archive
        elif action == "preview":
            payload.update(sheet=self.view.get("sheet"), area=value("publish-area").strip() or None)
        return payload

    def update(self, result, preserve=False):
        self.generation = result["generation"]
        if not self.generation:
            self.status("新規作成またはファイルの取込から始めてください。")
            return
        self.view = result["view"]
        self.anchor = self.selection = None
        excel = "sheets" in self.view
        node("panel").dataset.active = "true"
        node("panel").dataset.format = "excel" if excel else "word"
        node("editor").hidden = False
        if "commands" in result:
            self.commands = result["commands"]
            self.functions = result.get("functions", [])
            self.suggestions()
            if not preserve:
                actions = node("operation")
                actions.replaceChildren()
                groups = {}
                for kind, op in self.commands.items():
                    label = op["group"]
                    if label not in groups:
                        groups[label] = add(actions, "optgroup")
                        groups[label].label = label
                    option(groups[label], kind, op["label"])
        self.rows = {}
        for row in self.view["rows"]:
            for item in row if excel else [row]:
                self.rows[item["target"]] = item
        draw(result)
        office_reader.refresh(self)
        self.invalidate()
        if not preserve:
            default = "cell" if excel else "paragraph"
            chosen = value("target")
            self.select(default, chosen if chosen in self.rows else next(iter(self.rows)))
            self.pending(False)
        self.status(
            f"同期済み · 第{self.generation}世代"
            + (" · 別の位置の変更も反映しました" if result.get("merged") else "")
        )

    def public(self, preview):
        self.invalidate()
        panel = node("preview")
        add(panel, "p", preview["loss"])
        if review := preview.get("review"):
            add(
                panel,
                "p",
                f"本文全体で未解決の指摘 {review['unresolved']}件、未処理の変更 {review['pending']}件。履歴は配布しません。",
            )
        add(panel, "small", f"対象 {preview['selected']:,}件　原本 {preview['total']:,}件")
        if preview["excluded_parts"]:
            add(panel, "p", "除外する部品　" + "、".join(preview["excluded_parts"]))
        for section in preview["sections"]:
            add(panel, "h4", section["heading"])
            add(panel, "pre", section["text"])
        node("panel").dataset.receipt = json.dumps(preview["binding"])
        node("confirm").hidden = False
        self.status("本文に加わる抜粋と配布用ファイルの内容を確認してください。")

    async def conflict(self, payload, message):
        self.invalidate()
        if payload["action"] != "edit":
            self.status(message)
            return
        latest = await call(self.key, {"action": "open", **self.region()})
        if not self.mounted():
            return
        self.update(latest, preserve=True)
        local = payload["change"]
        target = local["target"]
        remote = self.rows.get(target) or {}
        theirs = remote.get("formula") or remote.get("text", "位置・構造を再確認してください")
        mine = local["value"] or self.commands[local["kind"]]["label"]
        node("mine").textContent = f"手元の入力　{target}\n" + mine
        node("theirs").textContent = f"現在の内容　{target}\n" + theirs
        node("conflict").hidden = False
        self.pending(True)
        self.status(message)

    def result(self, payload, result, serial):
        action = payload["action"]
        if action in {"original", "editable"}:
            send_file(result["file"], self.save)
            self.status("ダウンロードを開始しました。")
        elif action == "preview":
            self.public(result["preview"])
        elif action == "analyze":
            data = result["analysis"]
            if "file" in data:
                send_file(data["file"], self.save)
                self.status("版と権限を再確認してファイルを取得しました。")
                return
            if "pages" in data:
                office_paper.show(node, data["pages"], data["fingerprint"])
            if data.get("merge"):
                node("mail-export").hidden = False
            if "headers" in data and "fields" in data:
                office_mail.assign(data)
            if "template" in data:
                node("export-template").dataset.confirm = data["fingerprint"]
                node("export-template").hidden = False
            if "loss" in data and "excluded" in data:
                node("value").value = data["source"]
                node("export-markdown").hidden = False
                node("export-markdown").dataset.confirm = data["fingerprint"]
                message = "Markdownでは残せない要素　" + "、".join(data["excluded"])
                for row in data["loss"]:
                    label = "参照を維持" if row["fixed"] else "文言のみ変更可"
                    message += f"\nP{row['paragraph']}　{label}　" + "、".join(row["features"])
                self.pending(False)
            elif "count" in data and "paragraphs" in data:
                self.matches = data if data["count"] else None
                message = data["source"]
            else:
                message = data.get("source") or json.dumps(data, ensure_ascii=False, indent=2)
                self.matches = data.get("cells")
            node("analysis").textContent = message
            if payload["change"]["kind"] == "proofread":
                office_reader.suggestions(self, data, payload)
            if "image" in data and payload["change"]["kind"] == "mathPicture":
                photo = add(node("analysis"), "img")
                photo.alt = "画像に変換する数式"
                photo.src = data["image"]
            if "chart" in data and payload["change"]["kind"] == "chartData":
                from components.office_charts import plot

                canvas = add(node("analysis"), "canvas")
                canvas.setAttribute("aria-label", data["chart"]["title"] or "グラフ")
                plot(canvas, data["chart"]["series"])
            if self.commands[payload["change"]["kind"]]["analyze"]:
                self.pending(False)
            self.status("結果を確認してください。下書きは変更していません。")
        else:
            if action in {"create", "import", "restore"}:
                self.clear_file()
                node("file").value = ""
                node("publish-area").value = ""
            self.update(result, serial != self.serial)
            if serial != self.serial:
                self.status("新しい入力は未送信です。")
                if node("auto").checked:
                    asyncio.ensure_future(self.autosave(self.serial))

    def close(self, message):
        office_reader.stop(self)
        self.source = self.waiting = None
        self.view = {}
        self.rows = {}
        self.invalidate()
        self.pending(False)
        node("editor").replaceChildren()
        node("start").replaceChildren()
        node("report").replaceChildren()
        node("summary").replaceChildren()
        node("panel").dataset.active = "false"
        node("panel").dataset.context = ""
        self.status(message)

    async def perform(self, action):
        if not self.mounted() or self.busy or self.composing:
            return
        if self.dirty and action not in {"edit", "retry", "analyze", "discard", "columns"}:
            self.status("入力が未送信です。変更を保存するか、入力を破棄してください。")
            return
        if action == "discard":
            self.serial += 1
            self.pending(False)
            if self.view:
                self.update_selection()
            self.status("未送信の入力を破棄しました。")
            return
        self.busy = True
        node("panel").dataset.saving = "true"
        payload = {}
        serial = self.sent_serial if action == "retry" else self.serial
        try:
            self.status("保存中…" if action in WRITES else "確認中…")
            if action == "inspect":
                await self.inspect()
                return
            if action in {"pdf", "export-markdown", "export-template", "mail-export"}:
                payload = self.encode("analyze")
                payload["change"]["options"]["confirm"] = str(
                    node("pages" if action in {"pdf", "mail-export"} else action).dataset.confirm
                )
                payload["consent"] = True
            elif action == "columns":
                payload = self.encode("analyze")
                payload["change"]["options"]["columns"] = "1"
            else:
                payload = self.encode(action)
            if payload.get("change", {}).get("kind") == "mailMerge":
                await office_mail.attach(payload)
            if action in {"analyze", "edit"} and not node("compare-box").hidden:
                file = node("compare-file").files.item(0)
                if not file or not 0 < file.size <= 3000000:
                    raise ValueError("比較用のDOCXを3 MB以内で選んでください。")
                raw = browser.Uint8Array.new(await file.arrayBuffer()).to_py().tobytes()
                payload["source"] = {"name": str(file.name), "data": base64.b64encode(raw).decode()}
            if action == "edit" and not node("image-box").hidden and node("image-file").files.length:
                file = node("image-file").files.item(0)
                if not 0 < file.size <= 1_000_000:
                    raise ValueError("画像は1 MB以内で選んでください。")
                raw = browser.Uint8Array.new(await file.arrayBuffer()).to_py().tobytes()
                payload["source"] = {"name": str(file.name), "data": base64.b64encode(raw).decode()}
            if payload["action"] in WRITES:
                self.invalidate()
            result = await call(self.key, payload)
            if self.mounted():
                self.result(payload, result, serial)
        except StaleDecision as exc:
            if self.mounted():
                try:
                    await self.conflict(payload, str(exc))
                except ResourceUnavailable as denied:
                    self.close(str(denied))
                except ValueError as error:
                    self.status(str(error))
        except ResourceUnavailable as exc:
            if self.mounted():
                self.close(str(exc))
        except ServiceUnavailable as exc:
            if self.mounted():
                if payload.get("action") in WRITES:
                    self.waiting = payload
                    self.sent_serial = serial
                    node("retry").hidden = False
                    self.pending(True)
                self.status("未送信 · " + str(exc))
        except CLIENT_ERRORS as exc:
            if self.mounted():
                self.status(str(exc))
        finally:
            self.busy = False
            if self.mounted():
                node("panel").dataset.saving = "false"

    def update_selection(self):
        if "sheets" in self.view:
            node("sheet").value = self.view["sheet"]
        self.select("cell" if "sheets" in self.view else "paragraph", next(iter(self.rows)))

    def action(self, name):
        def run(event):
            event.preventDefault()
            asyncio.ensure_future(self.perform(name))

        return run

    async def refresh(self):
        if self.checking:
            return
        self.checking = True
        try:
            while self.mounted() and node("panel").open:
                if not self.busy and browser.document.visibilityState == "visible":
                    try:
                        request_body = {"action": "sync", "generation": self.generation}
                        if (
                            self.view
                            and value("operation") in {"cell", "paragraph"}
                            and value("target") in self.rows
                        ):
                            request_body.update(
                                sheet=self.view.get("sheet"),
                                change={"kind": value("operation"), "target": value("target")},
                            )
                        latest = await call(self.key, request_body)
                        if self.mounted() and self.view:
                            people = [item["actor"] + "（" + item["position"] + "）" for item in latest["people"]]
                            node("people").textContent = "編集中　" + "、".join(people) if people else ""
                        if self.mounted() and self.generation != latest["generation"] and not self.busy:
                            self.invalidate()
                            self.status(
                                "別の変更があります。入力中の内容を残したまま保存するか、最新の状態を読み込んでください。"
                            )
                    except ResourceUnavailable as exc:
                        if self.mounted():
                            self.close(str(exc))
                        return
                    except ValueError as exc:
                        if self.mounted():
                            self.status(str(exc))
                await asyncio.sleep(12)
        finally:
            self.checking = False

    def toggle(self, event):
        if event.target == node("panel") and event.target.open and self.mounted():
            node("panel").scrollIntoView()
            if not self.view:
                asyncio.ensure_future(self.perform("open"))
            asyncio.ensure_future(self.refresh())

    def controls(self):
        with t.details(
            id="office-panel",
            classes="office-panel",
            on_toggle=self.toggle,
            on_keydown=self.shortcut,
            data_context=self.token,
            data_active="false",
            data_pending="false",
            data_saving="false",
            data_receipt="",
        ):
            office_controls.office_heading(self)
            edit_button("未送信の操作を再試行", t, id="office-retry", on_click=self.action("retry"), hidden=True)
            office_controls.import_controls(self)
            with t.div(id="office-editor", hidden=True):
                office_controls.editor_controls(self)
