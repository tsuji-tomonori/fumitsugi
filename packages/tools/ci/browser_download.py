"""Chromiumの配布物を取得する段階に限り、確認できた一時障害を再試行する。"""

import re
import subprocess
import time
from ipaddress import ip_address
from pathlib import Path
from urllib.parse import urlsplit

LABEL = r"(?:Chromium(?: Headless Shell)? [0-9]+(?:\.[0-9]+){2,3} \(playwright build v[0-9]+\)|FFMPEG playwright build v[0-9]+)"
DOWNLOAD = re.compile(rf"Downloading ({LABEL}) from (\S+)")
FINISHED = re.compile(rf"({LABEL}) downloaded to (?:/[^\s]+)")
ARCHIVE = re.compile(
    r"https://(?:cdn\.playwright\.dev/(?:dbazure/download/playwright/)?builds"
    r"|playwright\.download\.prss\.microsoft\.com/dbazure/download/playwright/builds)"
    r"/(chromium|ffmpeg)/([0-9]+)/([A-Za-z0-9_-]+)\.zip"
)
HTTP = re.compile(r"Error: Download failed: server returned code (502|503|504) body '([^']*)'\. URL: (\S+)")
REASONS = {"502": "Bad Gateway", "503": "Service Unavailable", "504": "Gateway Timeout"}
TIMED_OUT = re.compile(r"Error: Request to (\S+) timed out after [0-9]+ms")
CONNECT_TIMEOUT = re.compile(r"Error: connect ETIMEDOUT ([0-9.]+|\[[0-9a-fA-F:]+\]):443")
PROGRESS = re.compile(r"\|[ ■]+\|\s+[0-9]{1,3}% of [0-9.]+ (?:Bytes|[KMG]i?B)")
STACK = re.compile(
    r"\s{4}at (?:[A-Za-z0-9_.$<>]+ \()?"
    r"(?:node:[A-Za-z0-9_/:-]+|/[^\s()]+/playwright-core/lib/server/registry/"
    r"(?:oopDownloadBrowserMain|browserFetcher)\.js):[0-9]+:[0-9]+\)?"
)


def requested_archive(label, url):
    match = ARCHIVE.fullmatch(url)
    directory = "ffmpeg" if label.startswith("FFMPEG") else "chromium"
    revision = re.search(r"v([0-9]+)\)?$", label)
    if not match or not revision or match.groups()[:2] != (directory, revision[1]):
        return False
    artifact = "chromium-headless-shell" if label.startswith("Chromium Headless Shell") else directory
    return match[3].startswith(artifact + "-linux")


def network_error(line, url):
    if match := HTTP.fullmatch(line):
        code, body, actual = match.groups()
        return actual == url and body in ("", REASONS[code])
    if match := TIMED_OUT.fullmatch(line):
        return match[1] == url
    if match := CONNECT_TIMEOUT.fullmatch(line):
        try:
            ip_address(match[1].strip("[]"))
        except ValueError:
            return False
        return True
    return line in {"Error: read ECONNRESET", f"Error: getaddrinfo EAI_AGAIN {urlsplit(url).hostname}"}


def retryable_download(log):
    label, url, failed = "", "", False
    recap = 0
    for line in log.splitlines():
        if not line.strip() or ((failed or recap == 3) and STACK.fullmatch(line)):
            continue
        if recap:
            if recap == 1 and line == f"Error: Failed to download {label}, caused by":
                recap = 2
            elif recap == 2 and line == "Error: Download failure, code=1":
                recap = 3
            else:
                return False
        elif match := DOWNLOAD.fullmatch(line):
            if (label and not failed) or not requested_archive(*match.groups()):
                return False
            label, url = match.groups()
            failed = False
        elif label and not failed and (match := FINISHED.fullmatch(line)):
            if match[1] != label:
                return False
            label, url = "", ""
        elif label and not failed and PROGRESS.fullmatch(line):
            continue
        elif label and not failed and network_error(line, url):
            failed = True
        elif label and failed and line == "Failed to install browsers":
            recap = 1
        else:
            return False
    return recap == 3


def browser(command, run=subprocess.run, wait=time.sleep):
    if (
        len(command) != 4
        or list(command[1:]) != ["install", "chromium", "--with-deps"]
        or not Path(command[0]).is_absolute()
        or Path(command[0]).parts[-3:] != ("node_modules", ".bin", "playwright")
    ):
        raise ValueError("Chromiumの取得コマンドが一致しません。")
    tool = command[0]

    def step(*options):
        result = run([tool, *options], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        print(result.stdout, end="" if result.stdout.endswith("\n") else "\n")
        return result

    if step("install-deps", "chromium").returncode:
        raise RuntimeError("ChromiumのOS依存の準備に失敗しました。")
    for attempt in range(3):
        result = step("install", "chromium")
        if result.returncode == 0:
            if "Failed to install browsers" in result.stdout.splitlines():
                raise RuntimeError("Chromiumの配布物の取得結果と終了コードが一致しません。")
            return
        if attempt == 2 or not retryable_download(result.stdout):
            raise RuntimeError("Chromiumの配布物の取得に失敗しました。")
        wait(2**attempt)
