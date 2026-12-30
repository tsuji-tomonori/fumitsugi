function New-TravelWorkbook($excel, $folder, $proof) {
    $book = $excel.Workbooks.Add(-4167)
    try {
        $items = $book.Worksheets.Item(1)
        $items.Name = "明細"
        $summary = $book.Worksheets.Add([Type]::Missing, $items)
        $summary.Name = "集計"
        $submit = $book.Worksheets.Add([Type]::Missing, $summary)
        $submit.Name = "提出用"
        $rows = @(("部署","月","数量","単価","金額"),("営業","4月",2,1000),("開発","4月",1,3000),("営業","5月",3,500))
        for ($r = 1; $r -le $rows.Length; $r++) {
            for ($c = 1; $c -le $rows[$r-1].Length; $c++) {
                $v = $rows[$r-1][$c-1]
                $items.Cells.Item($r,$c).Formula = [string]$v
            }
            if ($r -gt 1) { $items.Cells.Item($r,5).Formula = "=C$r*D$r" }
        }
        $items.Range("A1:E4").Font.Name = "Yu Gothic"
        $items.Range("D2:E4").NumberFormat = "#,##0"
        $items.Range("A1:E1").Font.Bold = $true
        $items.Range("C2:C4").Validation.Add(1,1,1,1,99)
        $items.Range("C2:C4").Validation.ErrorMessage = "数量の範囲は1から99です。"
        $items.Range("E2:E4").FormatConditions.Add(1,5,1900).Interior.Color = 65535
        $items.Range("A1:E4").Borders.Item(9).LineStyle = -4119
        $items.Range("A1:E4").Columns.ColumnWidth = 15
        $items.Range("C4").AddComment("合成メモ")
        $items.Tab.Color = 16711680
        $items.PageSetup.PaperSize = 9
        $items.PageSetup.PrintTitleRows = '$1:$1'
        $items.PageSetup.PrintArea = '$A$1:$E$4'
        $table = $items.ListObjects.Add(1, $items.Range("A1:E4"), [Type]::Missing, 1)
        $table.Name = "Travel"
        $book.Names.Add("旅費","='明細'!" + '$E$2:$E$4')
        $items.Names.Add("数量","='明細'!" + '$C$2:$C$4')
        $summary.Names.Add("数量","='明細'!" + '$C$4')
        $cache = $book.PivotCaches().Create(1, "Travel")
        $cache.MissingItemsLimit = 0
        $pivot = $cache.CreatePivotTable($summary.Range("A3"), "部署別")
        $pivot.PivotFields("部署").Orientation = 1
        $pivot.AddDataField($pivot.PivotFields("金額"), "合計金額",-4157)
        $pivot.RefreshTable()
        $second = $cache.CreatePivotTable($summary.Range("A12"), "月別")
        $second.PivotFields("月").Orientation = 1
        $second.AddDataField($second.PivotFields("金額"), "金額計",-4157)
        $second.RefreshTable()
        $summary.Range("A1").Value2 = "旅費集計"
        $submit.Range("A1").Value2 = "合計"
        $submit.Range("B1").Formula = "=SUM('明細'!E2:E4)"
        $submit.Range("A2").Value2 = "営業"
        $submit.Range("B2").Formula = '=SUMIF(明細!A2:A4,A2,明細!E2:E4)'
        $submit.Range("A3").Value2 = "開発"
        $submit.Range("B3").Formula = '=SUMIF(明細!A2:A4,A3,明細!E2:E4)'
        $chart = $submit.ChartObjects().Add(20,80,330,210).Chart
        $chart.ChartType = 51
        $chart.SetSourceData($submit.Range("A2:B3"))
        $chart.HasTitle = $true
        $chart.ChartTitle.Text = "部署別旅費"
        $submit.PageSetup.Orientation = 2
        $items.Activate()
        $excel.ActiveWindow.SplitRow = 1
        $excel.ActiveWindow.FreezePanes = $true
        $excel.CalculateFull()
        $proof.initial = @($submit.Range("B1").Value2, $submit.Range("B2").Value2, $pivot.TableRange1.Cells.Item(4,2).Value2)
        $proof.excelFont = $items.Range("A1").Font.Name
        $book.SaveAs((Join-Path $folder "source.xlsx"),51)
    } finally { $book.Close($false) }
}

function New-Blank($word,$folder,$proof) {
    $doc = $word.Documents.Add()
    try {
        [IO.File]::WriteAllText((Join-Path $folder "blank.flat"),$doc.WordOpenXML,[Text.UTF8Encoding]::new($false))
    } finally { $doc.Close(0) }
}

function New-TravelPolicy($word, $folder, $proof) {
    $doc = Open-Synthetic $word (Join-Path $folder "blank.docx") "Word"
    try {
        $s = $word.Selection
        $s.Font.NameFarEast = "游明朝"
        $s.TypeText("出張規程")
        $s.InsertBreak(7)
        $s.TypeText("目次")
        $s.TypeParagraph()
        $toc = $doc.TablesOfContents.Add($s.Range,$true,1,3)
        $s.EndKey(6)
        $s.InsertBreak(2)
        $s.Style = -2
        $s.TypeText("申請期限")
        $s.TypeParagraph()
        $s.Style = -1
        $s.TypeText("出張の3営業日前までに申請します。")
        $doc.Footnotes.Add($s.Range,[Type]::Missing,"土日を除きます。")
        $s.EndKey(6)
        $s.TypeParagraph()
        $png = Join-Path $folder "mark.png"
        Add-Type -AssemblyName System.Drawing
        $mark = New-Object Drawing.Bitmap 48, 24
        $g = [Drawing.Graphics]::FromImage($mark)
        try {
            $g.Clear([Drawing.Color]::Navy)
            $mark.Save($png,[Drawing.Imaging.ImageFormat]::Png)
        } finally { $g.Dispose(); $mark.Dispose() }
        $logo = $doc.InlineShapes.AddPicture($png,$false,$true,$s.Range)
        $logo.AlternativeText = "合成標識"
        $s.EndKey(6)
        $s.InsertBreak(2)
        $s.Sections.Item(1).PageSetup.Orientation = 1
        $s.Style = -2
        $s.TypeText("別表")
        $s.TypeParagraph()
        $s.Style = -1
        $t = $doc.Tables.Add($s.Range,3,2)
        $t.Cell(1,1).Range.Text = "項目"
        $t.Cell(1,2).Range.Text = "上限"
        $t.Cell(2,1).Range.Text = "旅費"
        $t.Cell(2,2).Range.Text = "7000"
        $t.Rows.Item(1).HeadingFormat = -1
        $t.Borders.Enable = 1
        $toc.Update()
        $target = $doc.Content
        if (-not $target.Find.Execute("3営業日")) { throw "Missing text" }
        $doc.Comments.Add($target,"期限の見直し")
        $doc.TrackRevisions = $true
        $target.Text = "5営業日"
        $doc.TrackRevisions = $false
        $doc.Repaginate()
        $proof.pages = $doc.ComputeStatistics(2)
        $proof.wordFont = $doc.Paragraphs.Item(1).Range.Font.NameFarEast
        $proof.changes = @($doc.Revisions.Count, $doc.Comments.Count, $doc.Footnotes.Count, $doc.InlineShapes.Count)
        Save-SyntheticWord $doc $folder "source.docx"
    } finally { $doc.Close(0) }
}
