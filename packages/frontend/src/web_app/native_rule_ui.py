"""表計算の範囲規則・順序・保護の編集と表示専用書式。"""

import json
from datetime import date, datetime, time

from js import document
from native_data_model import rule_engine
from native_format import css_style, typed_special
from native_state import checked_input, input_error, required_label
from native_tables import typed_cell
from puepy import t

GROUPS = {"validation_rules": "入力規則", "format_rules": "条件書式", "protections": "セル保護"}
VALIDATIONS = {
    "list": "選択肢",
    "integer": "整数",
    "number": "小数を含む数値",
    "date": "日付",
    "length": "文字数",
    "formula": "数式",
}
FORMATS = {"value": "値の比較", "duplicate": "重複", "blank": "空欄", "formula": "数式"}
ICONS = {"check": "✓", "warning": "!", "dot": "●"}


def element(key):
    return document.getElementById("grid-rule-" + key)


def text(key):
    return str(element(key).value)


def parsed_value(raw, kind):
    if not raw or len(raw) > 8000:
        raise ValueError("1〜8,000文字の値を指定してください。")
    if kind in ("text", "number"):
        result = typed_cell(raw, kind == "number")
        if result["kind"] != kind:
            raise ValueError("値の型を確認してください。")
        return result
    if kind == "date":
        date.fromisoformat(raw)
        return {"kind": kind, "value": raw}
    return typed_special(raw, kind)


def rule_style(cell, overlay):
    return css_style(
        {
            **(cell.get("style") or {}),
            **{key: overlay[key] for key in ("foreground", "background") if key in overlay},
        }
    )


def append_decorations(cell, overlay, append):
    if icon := overlay.get("icon"):
        append(
            cell,
            "span",
            ICONS[icon],
            data_rule_icon=icon,
            aria_label="条件書式 " + icon,
            **{"class": "native-rule-icon"},
        )
    if "bar" in overlay:
        node = append(
            cell,
            "span",
            data_rule_bar="true",
            role="img",
            aria_label=f"データバー {overlay['bar']:g}%",
            **{"class": "native-rule-bar"},
        )
        node.style.width = str(overlay["bar"]) + "%"


def draw_decorations(overlay):
    if icon := overlay.get("icon"):
        t.span(ICONS[icon], data_rule_icon=icon, aria_label="条件書式 " + icon, classes="native-rule-icon")
    if "bar" in overlay:
        t.span(
            data_rule_bar=True,
            role="img",
            aria_label=f"データバー {overlay['bar']:g}%",
            classes="native-rule-bar",
            style=f"width:{overlay['bar']}%",
        )


class RuleControls:
    def __init__(self, grid, render, report, guard):
        self.grid, self.render, self.report, self.guard = grid, render, report, guard
        self.removal = None

    def safe(self, action):
        def run(event):
            try:
                action(event)
            except (ValueError, KeyError, IndexError, StopIteration) as exc:
                self.report(str(exc) or "規則を選択してください。")

        return run

    def group(self):
        return text("group")

    def refresh(self):
        sheet = self.grid().sheet
        current = text("existing")
        options = element("existing")
        options.replaceChildren()
        for key, label in [("", "新しい規則")] + [
            (r["id"], f"{i + 1}. {rule_engine.label(sheet, r)} {r.get('kind', '保護')}")
            for i, r in enumerate(sheet.get(self.group(), []))
        ]:
            item = document.createElement("option")
            item.value = key
            item.textContent = label
            options.appendChild(item)
        options.value = current if any(r["id"] == current for r in sheet.get(self.group(), [])) else ""
        element("validation").hidden = self.group() != "validation_rules"
        element("format").hidden = self.group() != "format_rules"
        self.visibility()
        if self.removal and self.removal[:2] != (self.group(), sheet["id"]):
            self.cancel_remove(None)
        element("info").textContent = (
            "選択範囲: " + self.grid().selection + "。" + (rule_engine.warnings(sheet) or "規則違反なし。")
        )

    def visibility(self, _=None):
        vk, fk = text("validation-kind"), text("format-kind")
        element("choice-fields").hidden = vk != "list"
        element("bound-fields").hidden = vk not in ("integer", "number", "date", "length")
        element("validation-formula-field").hidden = vk != "formula"
        element("compare-fields").hidden = fk != "value"
        element("format-formula-field").hidden = fk != "formula"
        validation = self.group() == "validation_rules"
        formatting = self.group() == "format_rules"
        if not formatting:
            for key in ("foreground", "background", "format-style"):
                element(key).removeAttribute("aria-invalid")
        for key, active in (
            ("choices", validation and vk == "list"),
            ("minimum", validation and vk in ("integer", "number", "date", "length")),
            ("maximum", validation and vk in ("integer", "number", "date", "length")),
            ("validation-formula", validation and vk == "formula"),
            ("value", formatting and fk == "value"),
            ("format-formula", formatting and fk == "formula"),
        ):
            node = element(key)
            if active:
                node.setAttribute("aria-required", "true")
            else:
                node.removeAttribute("aria-required")
                node.removeAttribute("aria-invalid")

    def switch(self, _=None):
        self.cancel_remove(None)
        self.refresh()
        self.restore(None)

    def restore(self, _):
        self.cancel_remove(None)
        current = text("existing")
        item = next((r for r in self.grid().sheet.get(self.group(), []) if r["id"] == current), {})
        if self.group() == "validation_rules":
            element("validation-kind").value = item.get("kind", "integer")
            choices = item.get("choices", [])
            kinds = {v["kind"] for v in choices}
            mixed = (
                len(kinds) > 1
                or bool(kinds - {"text", "number", "date", "boolean"})
                or any("\n" in str(v["value"]) or "\r" in str(v["value"]) for v in choices)
            )
            element("choice-kind").value = "mixed" if mixed else next(iter(kinds), "text")
            element("choices").value = (
                json.dumps(choices, ensure_ascii=False) if mixed else "\n".join(str(v["value"]) for v in choices)
            )
            for key in ("minimum", "maximum"):
                element(key).value = str(item[key]["value"]) if item.get(key) else ""
            element("validation-formula").value = item.get("formula") or ""
            element("allow-blank").checked = item.get("allow_blank", True)
            element("mode").value = item.get("mode", "reject")
        elif self.group() == "format_rules":
            element("format-kind").value = item.get("kind", "value")
            element("operator").value = item.get("operator", "gt")
            element("value-kind").value = (item.get("value") or {}).get("kind", "number")
            element("value").value = str(item["value"]["value"]) if item.get("value") else ""
            element("format-formula").value = item.get("formula") or ""
            for key in ("foreground", "background", "icon"):
                element(key).value = item.get(key) or ""
            element("bar").checked = item.get("bar", False)
        self.visibility()
        for key in ("choices", "minimum", "maximum", "validation-formula", "value", "format-formula"):
            element(key).removeAttribute("aria-invalid")

    def read_choices(self):
        if text("choice-kind") == "mixed":
            choices = json.loads(text("choices"))
            if not isinstance(choices, list):
                raise ValueError("型付き選択肢は配列で入力してください。")
            for item in choices:
                if not isinstance(item, dict) or set(item) != {"kind", "value"}:
                    raise ValueError("型付き選択肢の項目を確認してください。")
                value = item["value"]
                kind = item["kind"]
                if kind == "number" and type(value) in (int, float):
                    if not -(10**15) <= value <= 10**15:
                        raise ValueError("数値の保存範囲を確認してください。")
                elif kind == "boolean" and type(value) is bool:
                    pass
                elif (
                    kind in ("text", "date", "time", "datetime") and isinstance(value, str) and len(value) <= 8000
                ):
                    if kind == "date":
                        date.fromisoformat(value)
                    if kind == "time":
                        time.fromisoformat(value)
                    if kind == "datetime":
                        datetime.fromisoformat(value)
                else:
                    raise ValueError("選択肢の型を確認してください。")
        else:
            choices = [parsed_value(raw, text("choice-kind")) for raw in text("choices").splitlines()]
        if len(choices) > 100:
            raise ValueError("選択肢は100件以内です。")
        return choices

    def save(self, _):
        self.guard()
        self.cancel_remove(None)
        group = self.group()
        current = text("existing") or None
        if group == "validation_rules":
            kind = text("validation-kind")
            config = {
                "kind": kind,
                "choices": [],
                "minimum": None,
                "maximum": None,
                "formula": None,
                "allow_blank": bool(element("allow-blank").checked),
                "mode": text("mode"),
            }
            if kind == "list":
                config["choices"] = checked_input(element("choices"), self.read_choices)
                checked_input(element("choices"), lambda: rule_engine.valid_config(config, group))
            elif kind == "formula":
                config["formula"] = text("validation-formula")
                checked_input(element("validation-formula"), lambda: rule_engine.valid_config(config, group))
            else:
                field = "date" if kind == "date" else "number"
                for key in ("minimum", "maximum"):
                    value = checked_input(element(key), lambda: parsed_value(text(key), field))
                    checked_input(
                        element(key),
                        lambda: rule_engine.valid_config(config | {"minimum": value, "maximum": value}, group),
                    )
                    config[key] = value
                checked_input(element("maximum"), lambda: rule_engine.valid_config(config, group))
        elif group == "format_rules":
            kind = text("format-kind")
            config = {
                "kind": kind,
                "operator": text("operator"),
                "value": checked_input(element("value"), lambda: parsed_value(text("value"), text("value-kind")))
                if kind == "value"
                else None,
                "formula": text("format-formula") if kind == "formula" else None,
                "foreground": text("foreground") or None,
                "background": text("background") or None,
                "icon": text("icon") or None,
                "bar": bool(element("bar").checked),
            }
            if kind == "formula":
                # 述語だけを先に検査する。実際の書式を含む完全な設定は従来どおりrule_setで検査する。
                checked_input(
                    element("format-formula"),
                    lambda: rule_engine.valid_config(
                        config | {"foreground": "#000000", "background": None, "icon": None, "bar": False}, group
                    ),
                )
        else:
            config = {}
        if group == "format_rules":
            for key in ("foreground", "background", "format-style"):
                element(key).removeAttribute("aria-invalid")
        try:
            saved = self.grid().rule_set(group, config, current)
        except rule_engine.RuleColorError as exc:
            input_error(element(exc.field), str(exc))
        except rule_engine.RuleFormatSelectionError as exc:
            input_error(element("format-style"), str(exc))
        self.render()
        self.refresh()
        element("existing").value = saved

    def remove(self, _):
        self.guard()
        sheet = self.grid().sheet
        group = self.group()
        selected = text("existing")
        rule = next((r for r in sheet.get(group, []) if r["id"] == selected), None)
        if not rule:
            raise ValueError("解除する規則を選択してください。")
        self.removal = (group, sheet["id"], selected)
        element("remove-message").textContent = (
            rule_engine.label(sheet, rule)
            + " の "
            + GROUPS[group]
            + " を解除します。"
            + ("保護セルを編集できるようになります。" if group == "protections" else "")
        )
        element("remove-confirm").hidden = False
        element("remove-cancel").focus()

    def confirm_remove(self, _):
        self.guard()
        if self.removal != (self.group(), self.grid().sheet["id"], text("existing")):
            self.cancel_remove(None)
            raise ValueError("解除する対象が変わりました。再度選んでください。")
        self.grid().rule_remove(self.group(), text("existing"))
        self.cancel_remove(None)
        self.render()
        self.refresh()

    def cancel_remove(self, _):
        self.removal = None
        node = element("remove-confirm")
        if node is not None:
            node.hidden = True

    def move(self, direction):
        self.guard()
        self.cancel_remove(None)
        self.grid().rule_move(self.group(), text("existing"), direction)
        self.render()
        self.refresh()

    def select(self, key, label, choices, on_change=None):
        t.label(label, for_="grid-rule-" + key)
        with t.select(id="grid-rule-" + key, **({"on_change": on_change} if on_change else {})):
            for value, name in choices:
                t.option(name, value=value)

    def input(self, key, label, multi=False, *, required=False):
        identifier = "grid-rule-" + key
        attrs = {}
        if required:
            required_label(identifier, label)
            attrs["aria_describedby"] = "grid-message"
        else:
            t.label(label, for_=identifier)
        if multi:
            t.textarea(id="grid-rule-" + key, rows=3, **attrs)
        else:
            t.input(id="grid-rule-" + key, type="text", **attrs)

    def controls(self):
        with t.details(on_toggle=lambda e: self.refresh() if e.target.open and self.grid() else None):
            t.summary("入力規則・条件書式・セル保護")
            t.p(
                "選択した長方形の範囲に設定します。保護・非表示は閲覧権限ではありません。解除には編集操作が必要です。"
            )
            t.label("規則の種類", for_="grid-rule-group")
            with t.select(id="grid-rule-group", on_change=self.safe(self.switch)):
                for value, name in GROUPS.items():
                    t.option(name, value=value)
            t.label("既存の規則", for_="grid-rule-existing")
            t.select(id="grid-rule-existing", on_change=self.safe(self.restore))
            with t.div(id="grid-rule-validation"):
                self.select("validation-kind", "入力制限", VALIDATIONS.items(), self.visibility)
                with t.div(id="grid-rule-choice-fields"):
                    self.select(
                        "choice-kind",
                        "選択肢の型",
                        (
                            ("text", "文字列"),
                            ("number", "数値"),
                            ("date", "日付"),
                            ("boolean", "真偽値"),
                            ("mixed", "型付き配列(JSON)"),
                        ),
                    )
                    self.input("choices", "選択肢（1行に1件、型付き配列はJSON）", True, required=True)
                with t.div(id="grid-rule-bound-fields"):
                    self.input("minimum", "下限（数値・日付・文字数）", required=True)
                    self.input("maximum", "上限（数値・日付・文字数）", required=True)
                with t.div(id="grid-rule-validation-formula-field"):
                    self.input("validation-formula", "数式条件（=で開始、選択範囲の左上基準）", required=True)
                t.label("空欄を許可", for_="grid-rule-allow-blank")
                t.input(id="grid-rule-allow-blank", type="checkbox", checked=True)
                self.select("mode", "違反時", (("reject", "拒否"), ("warn", "警告のみ")))
            with t.div(id="grid-rule-format", hidden=True):
                self.select("format-kind", "適用条件", FORMATS.items(), self.visibility)
                with t.div(id="grid-rule-compare-fields"):
                    self.select(
                        "operator",
                        "比較",
                        (
                            ("eq", "一致"),
                            ("ne", "不一致"),
                            ("gt", "より大"),
                            ("ge", "以上"),
                            ("lt", "未満"),
                            ("le", "以下"),
                        ),
                    )
                    self.select(
                        "value-kind",
                        "比較する値の型",
                        (("number", "数値"), ("text", "文字列"), ("date", "日付"), ("boolean", "真偽値")),
                    )
                    self.input("value", "比較する値", required=True)
                with t.div(id="grid-rule-format-formula-field"):
                    self.input("format-formula", "条件数式（=で開始、選択範囲の左上基準）", required=True)
                with t.div(
                    id="grid-rule-format-style",
                    role="group",
                    tabindex="-1",
                    aria_label="適用する書式（いずれか一つ以上必須）",
                    aria_describedby="grid-message",
                ):
                    t.p("文字色・背景色・アイコン・データバーのいずれか一つ以上を指定してください（必須）。")
                    self.input("foreground", "文字色（#RRGGBB）")
                    self.input("background", "背景色（#RRGGBB）")
                    self.select(
                        "icon",
                        "アイコン",
                        (("", "なし"), ("check", "チェック"), ("warning", "注意"), ("dot", "丸")),
                    )
                    t.label("データバー（範囲内の最大絶対値を100%）", for_="grid-rule-bar")
                    t.input(id="grid-rule-bar", type="checkbox")
            t.p("後の規則による色・アイコンを優先し、元の書式は変更しません。")
            t.button("選択範囲に規則を設定", type="button", on_click=self.safe(self.save))
            t.button("選択した規則を解除", type="button", on_click=self.safe(self.remove))
            with t.div(id="grid-rule-remove-confirm", hidden=True, role="group", aria_label="規則の解除確認"):
                t.p(id="grid-rule-remove-message")
                t.button("解除を取消", id="grid-rule-remove-cancel", type="button", on_click=self.cancel_remove)
                t.button("規則の解除を確定", type="button", on_click=self.safe(self.confirm_remove))
            t.button("規則を上へ", type="button", on_click=self.safe(lambda _: self.move(-1)))
            t.button("規則を下へ", type="button", on_click=self.safe(lambda _: self.move(1)))
            t.p(id="grid-rule-info", role="status", aria_live="polite")
