function Test-OfficePackages($folder, $proof) {
    Add-Type -AssemblyName WindowsBase
    $sdk = Join-Path $env:ProgramFiles "Microsoft Office\root\Office16\ADDINS\Microsoft Power Query for Excel Integrated\bin\DocumentFormat.OpenXml.dll"
    $provided = Join-Path $root "DocumentFormat.OpenXml.dll"
    if (Test-Path -LiteralPath $provided) {
        $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $provided).Hash
        if ($hash -ne "379dfb830452b1b7476f1cd3f21423d9f99cf0c84bbf70b1611ba5e53d320f4b") {
            throw "Unexpected Open XML SDK"
        }
        $library = [Reflection.Assembly]::Load([IO.File]::ReadAllBytes($provided))
    } else {
        $library = [Reflection.Assembly]::LoadFrom($sdk)
    }
    $version = [DocumentFormat.OpenXml.FileFormatVersions]
    $choice = [enum]::GetNames($version) | Where-Object { $_ -match "^Office[0-9]{4}$" -and $_ -le "Office2019" } | Sort-Object | Select-Object -Last 1
    $validator = New-Object DocumentFormat.OpenXml.Validation.OpenXmlValidator ([enum]::Parse($version,$choice))
    $proof.sdkVersion = $library.GetName().Version.ToString()
    $proof.schema = $choice
    $proof.validations = @{}
    foreach ($file in Get-ChildItem -LiteralPath $folder -File) {
        if ($file.Extension -in @(".xlsx", ".xltx")) {
            $item = [DocumentFormat.OpenXml.Packaging.SpreadsheetDocument]::Open($file.FullName,$false)
        } elseif ($file.Extension -in @(".docx", ".dotx")) {
            $item = [DocumentFormat.OpenXml.Packaging.WordprocessingDocument]::Open($file.FullName,$false)
        } else { throw "Unexpected format" }
        try {
            $hits = @($validator.Validate($item))
            $locations = @($hits | Select-Object -First 20 | ForEach-Object {
                @{part=$_.Part.Uri.ToString(); id=$_.Id; position=$_.Path.XPath}
            })
            $proof.validations[$file.Name] = @{count=$hits.Length; locations=$locations}
        } finally { $item.Dispose() }
    }
}
