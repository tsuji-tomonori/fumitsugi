"""表示中の版に固定した添付の取得と画面への通知。"""

from urllib.parse import quote


async def fetch_attachment(request, key, name, work, revision):
    path = f"documents/{key}/attachments/{quote(name, safe='')}?workspace={str(work).lower()}"
    if revision:
        path += "&revision=" + quote(revision, safe="")
    return await request(path, binary=True)


async def transfer_attachment(request, notify, save, key, name, work, revision):
    notify(f"「{name}」を取得しています…")
    try:
        data = await fetch_attachment(request, key, name, work, revision)
    except ValueError as exc:
        raise ValueError(
            f"「{name}」を取得できませんでした。同じ添付ファイルのボタンから再試行できます。{exc}"
        ) from exc
    save(name, data)
    notify(f"「{name}」を取得し、ブラウザーでダウンロードを開始しました。")
