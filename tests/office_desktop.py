"""Windows OfficeとWSLで合成検体だけを両方向に往復する。"""

import json
import re
import subprocess
from pathlib import Path

FIXTURES = Path(__file__).parent / "local"
BOOTSTRAP = r"""
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$ErrorActionPreference = "Stop"
$folder = Join-Path ([IO.Path]::GetTempPath()) ("fumitsugi-" + [guid]::NewGuid().ToString("N"))
$null = New-Item -ItemType Directory -Path $folder
$install = Get-ItemProperty "HKLM:\SOFTWARE\Microsoft\Office\ClickToRun\Configuration"
$proof = @{version=$install.VersionToReport; product=$install.ProductReleaseIds; language=$install.ClientCulture; utc=[DateTime]::UtcNow.ToString("o"); normalOpen=@()}
function Set-SyntheticAlerts($ui,$level) {
    for ($attempt=0; $attempt -lt 40; $attempt++) {
        try {
            $ui.DisplayAlerts=$level
            return
        } catch {
            if ($_.Exception.HResult -ne -2147418111 -and $_.Exception.Message -notmatch "0x80010001") { throw }
            Start-Sleep -Milliseconds 250
        }
    }
    throw "Office did not release the synthetic document"
}
function Open-Synthetic($ui, $path, $app) {
    $ui.AutomationSecurity = 3
    $previous = $ui.DisplayAlerts
    try {
        if ($app -eq "Excel") {
            $ui.DisplayAlerts=$true
            $item = $ui.Workbooks.Open($path,0,$false)
            Start-Sleep -Milliseconds 200
            $mode = "xlNormalLoad"
        } else {
            $ui.DisplayAlerts=-1
            $item = $ui.Documents.Open($path,$false,$false,$false)
            $mode = "OpenAndRepair=False"
        }
    } finally { Set-SyntheticAlerts $ui $previous }
    if (-not $item) { throw "Normal open failed" }
    if ($app -eq "Word") {
        $proof.wordFont = $item.Paragraphs.Item(1).Range.Characters.Item(1).Font.NameFarEast
    } else {
        $proof.excelFont = $item.Worksheets.Item(1).Range("A1").Font.Name
    }
    $proof.normalOpen += @{name=[IO.Path]::GetFileName($path); mode=$mode; alerts=$true; readOnly=[bool]$item.ReadOnly}
    $item
}
function Save-SyntheticWord($doc,$folder,$name) {
    if ($doc.ReadOnly -or $doc.Path -ne $folder) { throw "Expected a writable synthetic copy" }
    $doc.Saved=$false
    $doc.Save()
    for ($i=0; $i -lt 40 -and $doc.Application.BackgroundSavingStatus -gt 0; $i++) {
        Start-Sleep -Milliseconds 250
    }
    if (-not $doc.Saved -or $doc.Application.BackgroundSavingStatus -gt 0) { throw "Word save failed" }
    Copy-Item -LiteralPath $doc.FullName -Destination (Join-Path $folder $name)
    if (-not $proof.wordSaved) { $proof.wordSaved=@() }
    $proof.wordSaved += $name
}
function Update-SyntheticPivot($excel, $pivot) {
    $refreshed = $false
    for ($i=0; $i -lt 48; $i++) {
        Start-Sleep -Milliseconds 250
        try {
            if (-not $excel.Ready -or $excel.CalculationState -ne 0) { continue }
            if (-not $refreshed) {
                if (-not $pivot.RefreshTable()) { throw "Pivot refresh failed" }
                $refreshed = $true
                continue
            }
            if ($pivot.TableRange1.Rows.Count -gt 1) { return }
        } catch {
            if ($_.Exception.HResult -ne -2147418111 -and $_.Exception.Message -notmatch "0x80010001") { throw }
        }
    }
    throw "Pivot refresh timed out"
}
function Remove-SyntheticFolder($path) {
    for ($i=0; $i -lt 24; $i++) {
        try {
            Remove-Item -LiteralPath $path -Recurse -Force
            return
        } catch {
            if ($i -eq 23) { throw }
            Start-Sleep -Milliseconds 250
        }
    }
}
function Invoke-Fixtures($task) {
    foreach ($app in @("Excel", "Word")) {
        if ($task[[int]($app -eq "Word")] -eq "") { continue }
        $ui = New-Object -ComObject "$app.Application"
        try {
            $ui.Visible = $false
            $ui.AutomationSecurity = 3
            $ui.DisplayAlerts = 0
            $proof[$app] = @{build=$ui.Build; language=$ui.LanguageSettings.LanguageID(2)}
            if ($app -eq "Excel") {
                $ui.EnableEvents = $false
                & $task[0] $ui $folder $proof
            } else {
                & $task[1] $ui $folder $proof
            }
        } finally {
            if ($app -eq "Excel") { Set-SyntheticAlerts $ui $false }
            $ui.Quit()
            [void][Runtime.InteropServices.Marshal]::FinalReleaseComObject($ui)
        }
    }
}
"""


def desktop(directory, script, functions, inputs, outputs):
    if script not in {
        "office_validate.ps1",
        "office_source.ps1",
        "office_round.ps1",
        "office_release.ps1",
        "office_review.ps1",
        "office_reverse.ps1",
        "office_functions.ps1",
        "office_excel.ps1",
        "office_pages.ps1",
        "office_word.ps1",
    }:
        raise ValueError("合成検体の検査だけを選んでください。")
    if any(
        not re.fullmatch(r"[a-zA-Z0-9_-]+\.(?:xlsx|docx|xltx|dotx|flat|pdf|png)", name)
        for name in [*inputs, *outputs]
    ) or any(not re.fullmatch(r"[a-zA-Z-]*", name) for name in functions):
        raise ValueError("合成検体のファイルと検査名を確認してください。")
    location = subprocess.check_output(["wslpath", "-w", str(directory.resolve())], text=True).strip()
    commands = [
        BOOTSTRAP,
        (FIXTURES / script).read_text(),
        "$root = '" + location.replace("'", "''") + "'",
        "try {",
    ]
    for name in inputs:
        commands.append(f'Copy-Item -LiteralPath (Join-Path $root "{name}") -Destination $folder')
    if functions:
        commands.append('$null = Invoke-Fixtures @("' + '","'.join(functions) + '")')
    else:
        commands.append("Test-OfficePackages $folder $proof")
    for name in outputs:
        commands.append(f'Copy-Item -LiteralPath (Join-Path $folder "{name}") -Destination $root')
    commands += [
        "$proof | ConvertTo-Json -Depth 8 -Compress",
        "} catch { [Console]::Error.WriteLine($_.Exception.Message + $_.InvocationInfo.PositionMessage); throw } finally { Remove-SyntheticFolder $folder }",
    ]
    for attempt in range(3):
        result = subprocess.run(
            ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", "\n".join(commands)],
            timeout=360,
            capture_output=True,
            encoding="utf-8",
        )
        if not result.returncode:
            return json.loads(result.stdout) | {"retries": attempt}
        if "0x80010001" not in result.stderr:
            break
    raise RuntimeError(result.stderr)


def source(directory):
    blank(directory)
    return desktop(
        directory,
        "office_source.ps1",
        ["New-TravelWorkbook", "New-TravelPolicy"],
        ["blank.docx"],
        ["source.xlsx", "source.docx"],
    )


def blank(directory):
    """Wordが生成する白紙だけをパッケージ化し、合成検体の作成・保存はWordに任せる。"""
    from base64 import b64decode
    from zipfile import ZIP_DEFLATED, ZipFile

    from lxml import etree as xml

    desktop(directory, "office_source.ps1", ["", "New-Blank"], [], ["blank.flat"])
    pkg = "{http://schemas.microsoft.com/office/2006/xmlPackage}"
    ct = "http://schemas.openxmlformats.org/package/2006/content-types"
    manifest = xml.Element("{" + ct + "}Types", nsmap={None: ct})
    parser = xml.XMLParser(resolve_entities=False, no_network=True)
    parts = xml.fromstring((directory / "blank.flat").read_bytes(), parser)
    with ZipFile(directory / "blank.docx", "w", ZIP_DEFLATED) as out:
        for part in parts:
            name, content_type = part.attrib[pkg + "name"], part.attrib[pkg + "contentType"]
            xml.SubElement(manifest, "{" + ct + "}Override", PartName=name, ContentType=content_type)
            node = part[0]
            data = (
                b64decode(node.text or "")
                if node.tag == pkg + "binaryData"
                else xml.tostring(node[0], encoding="UTF-8")
            )
            out.writestr(str(name)[1:], data)
        out.writestr("[Content_Types].xml", xml.tostring(manifest))


def reverse(directory):
    from packages.model.src.office_create import document, workbook
    from packages.model.src.office_workspace import opened
    from tests.office_fixtures import edit

    new = opened(workbook({"旅費": [["部署", "数量", "単価", "金額"], ["営業", 3, 1000]]}), "xlsx")
    book = edit(new, "cell", "D2", "=B2*C2", type="formula")
    word = opened(document([(1, "出張規程"), (0, "出張の3営業日前に届け出てください。")]), "docx")
    (directory / "created.xlsx").write_bytes(book.pkg.raw)
    (directory / "created.docx").write_bytes(word.pkg.raw)
    return desktop(
        directory,
        "office_reverse.ps1",
        ["Edit-NewWorkbook", "Edit-NewPolicy"],
        ["created.xlsx", "created.docx"],
        ["reverse.xlsx", "reverse.docx"],
    )


def calculations(directory):
    from packages.model.src.office_book import Book
    from packages.model.src.office_create import workbook
    from packages.model.src.office_workspace import opened
    from tests.office_examples import CASES, DATA

    model = opened(workbook({"計算": DATA}), "xlsx")
    assert isinstance(model, Book)
    for index, formula in enumerate(CASES, 1):
        model.put(("計算", f"F{index}"), "=" + formula, "formula")
    (directory / "formulas.xlsx").write_bytes(model.pkg.save())
    return desktop(directory, "office_functions.ps1", ["Test-Calculations", ""], ["formulas.xlsx"], [])
