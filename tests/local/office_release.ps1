function Close-ReleasedBook($excel,$book) {
    for ($n=0; $n -lt 40; $n++) {
        Start-Sleep -Milliseconds 200
        try {
            $excel.DisplayAlerts=$false
            if (-not $excel.Ready -or $excel.CalculationState -ne 0) { continue }
            $book.Saved=$true
            $book.Close($false)
            return
        } catch {
            if ($_.Exception.HResult -ne -2147418111 -and $_.Exception.Message -notmatch "0x80010001") { throw }
        }
    }
    throw "Timeout while closing the synthetic workbook"
}

function Test-ReleasedBooks($excel, $folder, $proof) {
    $proof.books=@{}
    foreach ($key in @("first","approved","restored","recovered")) {
        $book=Open-Synthetic $excel (Join-Path $folder ($key+".xlsx")) "Excel"
        try {
            $main=$book.Worksheets.Item(1)
            if ($key -eq "recovered") { $main=$book.Worksheets.Item("提出用") }
            $excel.CalculateFullRebuild()
            if ($key -eq "recovered") {
                $sheet=$book.Worksheets.Item("集計")
                Start-Sleep -Milliseconds 600
                foreach ($p in $sheet.PivotTables()) { Update-SyntheticPivot $excel $p }
                Start-Sleep -Milliseconds 500
                $detail=$book.Worksheets.Item("明細")
                $proof.detail=@($sheet.Range("B6").Value2,$sheet.Range("B15").Value2,$detail.Range("F2").Value2,$detail.Range("G2").Value2,$detail.Range("C4").Comment.Text())
            }
            $proof.books[$key]=@($main.Name, $main.Range("B1").Value2, $main.Range("B2").Value2, $main.Range("B1").HasFormula, $book.Worksheets.Count, $book.PivotCaches().Count, $main.ChartObjects().Count, $main.Comments.Count, $book.Connections.Count)
        } finally { Close-ReleasedBook $excel $book }
    }
}

function Test-ReleasedDocs($word, $folder, $proof) {
    $proof.docs=@{}
    foreach ($key in @("first","approved","restored","recovered")) {
        $doc=Open-Synthetic $word (Join-Path $folder ($key+".docx")) "Word"
        try {
            $doc.Repaginate()
            $proof.docs[$key]=@($doc.Content.Text.Contains("3営業日"),$doc.Content.Text.Contains("5営業日"),$doc.Comments.Count,$doc.Revisions.Count,$doc.Footnotes.Count,$doc.InlineShapes.Count,$doc.Tables.Count,$doc.ComputeStatistics(2))
        } finally { $doc.Close(0) }
    }
}
