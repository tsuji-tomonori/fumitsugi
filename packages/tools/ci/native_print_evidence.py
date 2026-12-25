"""隔離ブラウザーが実際に出力したPDFと抽出内容を同じ版の証跡として保存する。"""

from hashlib import sha256
from pathlib import Path

DIRECTORY = Path("build/evidence/native-print")
NAMES = {
    f"{stem}-{width}.{kind}"
    for stem in ("export", "export-chart")
    for width in (1280, 320)
    for kind in ("pdf", "txt")
}


def hashes(directory):
    """両幅のPDFと抽出原本を欠測・余剰・リンクなしで保全する。"""
    if not directory.is_dir() or directory.is_symlink() or {entry.name for entry in directory.iterdir()} != NAMES:
        raise ValueError("隔離印刷のPDFまたは抽出内容が不足・余剰です。")
    result = {}
    for name in sorted(NAMES):
        path = directory / name
        if not path.is_file() or path.is_symlink():
            raise ValueError("隔離印刷の証跡が通常ファイルではありません。")
        content = path.read_bytes()
        if path.suffix == ".pdf":
            if not content.startswith(b"%PDF-") or not content.rstrip().endswith(b"%%EOF"):
                raise ValueError("隔離印刷のPDF形式が不正です。")
        else:
            pages = [page for page in content.decode("utf-8").split("\f") if page.strip()]
            compact = "".join("".join(pages).split())
            if "秘密行" in compact or "秘密列" in compact:
                raise ValueError("隔離印刷の非表示範囲が抽出証跡に混入しました。")
            if name.startswith("export-chart-"):
                if not all(value in compact for value in ("3500", "総計", "売上")):
                    raise ValueError("隔離印刷のグラフと集計の抽出証跡が不正です。")
            elif (
                len(pages) < 2
                or compact.count("見出し") < 2
                or "最後まで印刷されます" not in compact
                or "結合の原文" not in compact
            ):
                raise ValueError("隔離印刷の複数ページ・見出し・範囲の抽出証跡が不正です。")
        result[name] = sha256(content).hexdigest()
    return result
