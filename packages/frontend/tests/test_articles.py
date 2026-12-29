"""案内の実効権限と検索。"""

from packages.frontend.src.web_app.runtime.articles import (
    allowed_guides,
    articles,
    matches,
    quick_start,
    related,
    screen_names,
)


def test_article_permissions(expected_error):
    """許可が変わると案内、開始手順と検索結果から対象の画面を取り除き、別の条件で操作できる手順を残す。"""
    assert screen_names({"文書": ["検索", "質問"], "操作": ["申請"]}) == ("検索", "質問", "申請")
    for bad in (None, {"文書": "質問"}, {"文書": ["検索", "検索"]}, {"操作": [""]}):
        with expected_error(ValueError, match="メニュー"):
            screen_names(bad)
    steps = {
        "閲覧する人": [("質問", "question", "根拠を調べる"), ("文書", "search", "文書を検索")],
        "管理者": [("設定", "metadata", "項目を設定")],
        "監査担当": [("組織", "100-activity-org", "所属監査")],
        "執筆する人": [("編集・承認", "title", "文書の題名を設定")],
        "承認する人": [("編集・承認", "approval", "版を承認")],
    }
    catalog = {
        "procedures": {
            "question": [["送信", "根拠を質問する", "引用が表示される"]],
            "metadata": [["設定を確定", "公開範囲を確認", "保存完了"]],
        },
        "articles": {
            "KNOW-003": {"steps": {"question": ["質問する"]}, "result": "節を引用"},
            "ACCESS-004": {"steps": {"metadata": ["設定"]}, "result": "承認経路を更新"},
            "UI-003": {"steps": {"search": ["検索"], "title": ["題名を設定"]}, "result": "文書の表示"},
            "OPS-010": {"steps": {"100-activity-org": ["監査"]}, "result": "出力"},
            "UI-001": {"steps": {"search": ["探す"]}, "result": "見つけた文書を読む"},
        },
    }
    all_screens = {"質問", "文書", "設定", "組織", "編集・承認"}
    user = {"admin": False, "auditor": False}
    admin = allowed_guides(steps, user | {"admin": True}, all_screens)
    assert admin == steps
    writer = allowed_guides(steps, user, all_screens)
    assert set(writer) == {"閲覧する人", "執筆する人", "承認する人"}
    allowed = allowed_guides(steps, user, {"質問", "文書", "組織"})
    assert set(allowed) == {"閲覧する人"}
    assert "監査担当" in allowed_guides(steps, user | {"auditor": True}, {"組織"})
    assert "管理者" not in allowed_guides(steps, user | {"admin": True}, {"組織"})
    filtered = articles(catalog, allowed)
    assert set(filtered) == {"KNOW-003", "UI-001", "UI-003"}
    assert [s["page"] for s in filtered["UI-003"]["steps"]] == ["文書"]
    assert matches(filtered, "  know-003  引用 質問 ") == ["KNOW-003"]
    assert matches(filtered, "送信 引用") == ["KNOW-003"]
    assert not matches(filtered, "設定を確定") and not matches(filtered, "公開範囲")
    assert matches(articles(catalog, admin), "設定を確定") == ["ACCESS-004"]
    assert not matches(filtered, "題名") and not matches(filtered, "ACCESS-004")
    assert matches(filtered, "") == list(filtered)
    assert related(filtered, "UI-003") == ["UI-001"]
    assert list(quick_start(filtered, allowed)) == [("閲覧する人", [("UI-003", "検索"), ("KNOW-003", "質問する")])]
    assert list(quick_start({}, admin)) == []
