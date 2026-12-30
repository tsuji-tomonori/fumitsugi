function Test-Calculations($excel, $folder, $proof) {
    $book = Open-Synthetic $excel (Join-Path $folder "formulas.xlsx") "Excel"
    try {
        $sheet = $book.Worksheets.Item(1)
        $sheet.Range("F:F").ColumnWidth = 70
        $excel.CalculateFullRebuild()
        $values = @()
        for ($i=1; $i -le $sheet.UsedRange.Rows.Count; $i++) {
            $cell = $sheet.Cells.Item($i,6)
            if ($cell.Text.StartsWith("#")) { $values += @($cell.Text) }
            else { $values += @($cell.Value2) }
        }
        $proof.results = $values
        $proof.formulaRows = $sheet.UsedRange.Rows.Count
        $proof.excelFont = $sheet.Range("F1").Font.Name
        $dates = @()
        foreach ($mode in @($false,$true)) {
            $book.Date1904 = $mode
            foreach ($value in @(59,60,61)) {
                $cell = $sheet.Range("H1")
                $cell.Formula = [string]$value
                $cell.NumberFormat = "yyyy-mm-dd"
                $cell.ColumnWidth = 24
                $dates += @($cell.Text)
            }
        }
        $proof.dateDisplays = $dates
    } finally { $book.Close($false) }
}


function Test-Arguments($excel, $folder, $proof) {
    $book = Open-Synthetic $excel (Join-Path $folder "arguments.xlsx") "Excel"
    try {
        $sheet = $book.Worksheets.Item(1)
        $sheet.Range("F:F").ColumnWidth = 70
        foreach ($mode in @($false,$true)) {
            $book.Date1904 = $mode
            $excel.CalculateFullRebuild()
            $values = @()
            for ($i=1; $i -le $sheet.UsedRange.Rows.Count; $i+=4) {
                $cell = $sheet.Cells.Item($i,6)
                if ($cell.Text.StartsWith("#")) { $values += @($cell.Text) }
                else { $values += @($cell.Value2) }
            }
            if ($mode) { $proof.serial1904=$values }
            else { $proof.serial1900=$values }
        }
    } finally { $book.Close($false) }
}
