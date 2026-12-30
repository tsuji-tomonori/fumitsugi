function Edit-NewWorkbook($excel, $folder, $proof) {
    $book = Open-Synthetic $excel (Join-Path $folder "created.xlsx") "Excel"
    try {
        $excel.CalculateFullRebuild()
        $page = $book.Worksheets.Item("旅費")
        $proof.excelBefore = @($page.Range("B2").Value2, $page.Range("D2").Value2)
        $proof.currentFormula = $page.Range("D2").HasFormula
        $page.Range("B2").Formula = "4"
        $page.Range("B3").Formula = "1"
        $page.Range("C3").Formula = "500"
        $page.Range("D3").Formula = "=B3*C3"
        $page.Range("A3").Value2 = "開発"
        $excel.CalculateFullRebuild()
        $proof.excelAfter = @($page.Range("B2").Value2, $page.Range("D2").Value2, $page.Range("D3").Value2)
        $proof.excelFont = $page.Range("B2").Font.Name
        $proof.excelReadOnly = $book.ReadOnly
        $book.SaveCopyAs((Join-Path $folder "reverse.xlsx"))
    } finally { $book.Close($false) }
}

function Edit-NewPolicy($word, $folder, $proof) {
    $doc = Open-Synthetic $word (Join-Path $folder "created.docx") "Word"
    try {
        $proof.wordBefore = $doc.Content.Text.Contains("3営業日")
        $proof.headingBefore = $doc.Paragraphs.Item(1).OutlineLevel
        $proof.wordFont = $doc.Paragraphs.Item(1).Range.Font.NameFarEast
        $proof.wordReadOnly = $doc.ReadOnly
        $phrase = $doc.Content
        if (-not $phrase.Find.Execute("3営業日")) { throw "Missing travel text" }
        $doc.TrackRevisions = $true
        $phrase.Text = "5営業日"
        $doc.TrackRevisions = $false
        $doc.Comments.Add($phrase,"再編集の確認")
        $doc.Repaginate()
        $proof.wordAfter = @($doc.Revisions.Count,$doc.Comments.Count,$doc.ComputeStatistics(2))
        [IO.File]::WriteAllText((Join-Path $folder "reverse.flat"),$doc.WordOpenXML,[Text.UTF8Encoding]::new($false))
    } finally { $doc.Close(0) }
}
