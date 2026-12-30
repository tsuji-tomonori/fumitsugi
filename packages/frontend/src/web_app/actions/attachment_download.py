"""表示中の版に固定した添付の取得と画面への通知。"""

import base64
from urllib.parse import quote

UNAVAILABLE = "この添付を取得できません。文書一覧から開き直してください。"


async def fetch_attachment(request, key, name, work, revision):
    path = f"documents/{key}/attachments/{quote(name, safe='')}?workspace={str(work).lower()}"
    if revision:
        path += "&revision=" + quote(revision, safe="")
    return await request(path, binary=True)


async def transfer_attachment(request, notify, save, key, name, work, revision, *, unavailable=()):
    notify(f"「{name}」を取得しています…")
    try:
        data = await fetch_attachment(request, key, name, work, revision)
    except unavailable:
        raise
    except ValueError as exc:
        raise ValueError(
            f"「{name}」を取得できませんでした。同じ添付ファイルのボタンから再試行できます。{exc}"
        ) from exc
    save(name, data)
    notify(f"「{name}」を取得し、ブラウザーでダウンロードを開始しました。")


def attachment_saver(document):
    def save_attachment(name, data):
        anchor = document.createElement("a")
        anchor.download = name
        anchor.href = "data:application/octet-stream;base64," + base64.b64encode(data).decode()
        anchor.click()

    return save_attachment
