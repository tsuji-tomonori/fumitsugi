from puepy import t


def render_comparison(doc):
    details = doc.get("publication_comparison")
    if not details or details["proposed"] != doc["id"]:
        return
    with t.section(classes="publication-comparison", aria_label="公開承認の差分"):
        t.h2("公開承認の差分")
        if details["reason"]:
            t.p(details["reason"], role="status")
            return
        old = f"現行 第{details['base_number']}版" if details["base"] else "現行公開版なし"
        t.p(f"{old} → 申請 第{doc['number']}版")
        if not details["changes"]:
            t.p("文書名・本文に差分はありません。")
        for change in details["changes"]:
            with t.div(classes="publication-change"):
                with t.div():
                    t.h3("− 削除")
                    for line in change["removed"]:
                        t.p(line)
                    if not change["removed"]:
                        t.p("なし")
                with t.div():
                    t.h3("＋ 追加")
                    for line in change["added"]:
                        t.p(line)
                    if not change["added"]:
                        t.p("なし")
