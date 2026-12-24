"""OpenAPIに公開する操作ごとの認可条件。"""

PERMISSIONS = {
    "draft_read": "現在編集できる本人のみ",
    "draft_store": "現在編集できる本人、同一世代のみ",
    "public_history": "編集担当、確定した公開版のみ",
    "publication_control": "文書の管理担当",
    "my_profile": "本人の氏名と表示名",
    "save_profile": "利用中の本人、読込時と同じ世代のみ",
    "usage_summary": "閲覧できる公開文書の所有者または所属の監査担当",
    "audit_records": "当該組織に現在所属する管理者・監査担当のみ、再取得時も対象を再照合",
    "audit_export": "当該組織に現在所属する管理者・監査担当のみ",
    "messages_list": "現在の所属と要対応状況に応じた本人の通知",
    "read_message": "本人に現在表示できる通知だけ",
    "send_bulletin": "管理者、送信時に宛先の再照合が必要",
    "personal_shelf": "本人の履歴・お気に入りのうち現在も閲覧可能な文書",
    "change_shelf": "本人、現在の公開版を閲覧可能な場合のみ",
    "withdraw_access": "現在も閲覧対象である申請者本人、承認待ちの世代のみ",
    "withdraw_publication": "現在も編集権を持つ提出者本人、承認待ちの版のみ",
    "me": "認証した本人",
    "metadata": "認証済み利用者",
    "configure_metadata": "管理者",
    "approval_policy": "管理者",
    "set_policy": "管理者",
    "requests": "申請者または対象の承認担当",
    "request_access": "公開対象に含まれる閲覧申請者",
    "access_vote": "現在段の担当者、自己承認不可",
    "revoke_access": "公開対象内の承認管理者",
    "groups": "本人に表示可能な所属先",
    "preview_change": "管理者",
    "commit_change": "管理者、影響確認の受領票が必要",
    "invite_member": "管理者",
    "group_members": "管理者、所属者または所属先の管理担当",
    "group_new": "設定種別・親所属の作成条件を満たす利用者",
    "group_edit": "管理者または所属先のリーダー",
    "doc_new": "プロジェクト所属者",
    "doc_settings": "文書の管理担当",
    "approval_preview": "文書の管理担当本人、他の申請者は管理者だけが試行可能",
    "documents": "本人が閲覧できる公開版または作業版",
    "doc_read": "本人が閲覧できる公開版または作業版、節を含む",
    "download": "添付を含む版の閲覧権限",
    "revision": "文書の編集担当",
    "vote": "現在段の担当者、自己承認不可",
    "activity_list": "本人または所属内の監査担当・管理者",
    "activity_detail": "現在も参照できる本人または組織の履歴",
    "submit_inquiry": "現在も参照できる要求IDの問い合わせ",
    "inquiry_threads": "本人・運営担当者。回答と経緯は本人または現在の担当者のみ",
    "inquiry_action": "本人の完了確認と、運営管理者の引受・引継・担当中の回答",
    "operator_inbox": "運営管理者、本文を含まない受付一覧",
    "metrics": "所属内の監査担当・管理者または文書の所有者",
    "audit": "所属内の監査担当・管理者",
    "search": "本人が閲覧できる公開版の節",
    "answer": "本人が閲覧できる公開版の節からの引用",
    "notices": "本人が閲覧できる公開版",
    "rules": "規程のプロジェクト所属者",
    "new_rule": "プロジェクト所属者",
    "approve_rule": "規程作成者以外のプロジェクトリーダー",
    "evaluate": "プロジェクトリーダー、承認済みの規程",
    "replay": "プロジェクト所属者、根拠の閲覧権限",
}


def annotate(spec, routes):
    operations = {route.name for route in routes}
    if operations != PERMISSIONS.keys():
        raise ValueError(f"権限定義とAPIの差分: {sorted(operations ^ PERMISSIONS.keys())}")
    for route in routes:
        for method in route.methods:
            spec["paths"][route.path][method.lower()]["x-fumitsugi-permission"] = PERMISSIONS[route.name]
