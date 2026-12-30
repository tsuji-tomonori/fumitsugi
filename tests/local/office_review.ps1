function Open-Book($excel,$file) {
    Open-Synthetic $excel $file "Excel"
}

function Test-UneditedWorkbook($excel,$folder,$proof) {
    $untouched = Join-Path $folder "unchanged.xlsx"
    if (Test-Path -LiteralPath $untouched) {
        $base = Open-Book $excel $untouched
        try {
            $proof.excelFont = $base.Worksheets.Item("明細").Range("A1").Font.Name
            $proof.originalBook = @($base.Worksheets.Item("提出用").Range("B1").Value2, $base.PivotCaches().Count, $base.Worksheets.Item("提出用").ChartObjects().Count)
        } finally { $base.Close($false) }
    }
}
function Test-TravelWorkbook($excel,$folder,$proof) {
    $path = Join-Path $folder "edited.xlsx"
    $book = Open-Book $excel $path
    try {
        $data = $book.Worksheets.Item("明細")
        $submit = $book.Worksheets.Item("提出用")
        $sheet = $book.Worksheets.Item("集計")
        $pivots = $sheet.PivotTables()
        $proof.beforeRefresh = @($sheet.Range("B6").Value2, $sheet.Range("B15").Value2)
        $proof.names = $book.Names.Count
        $proof.excelFont = $data.Range("A1").Font.Name
        $proof.validation = @($data.Range("C4").Validation.Formula1, $data.Range("C4").Validation.Formula2)
        $proof.pivotCaches = $book.PivotCaches().Count
        $proof.pivotTables = $pivots.Count
        $proof.charts = $submit.ChartObjects().Count
        $submit.Activate()
        $series = $submit.ChartObjects(1).Chart.SeriesCollection().Item(1)
        $proof.chartFormula = ([string]$series.Formula).Contains("B")
        $data.Activate()
        $proof.editable = $data.Range("E4").HasFormula -and $submit.Range("B1").HasFormula
        $excel.CalculateFullRebuild()
        foreach ($table in $pivots) {
            if (-not $table.RefreshTable()) { throw "Pivot refresh failed" }
        }
        $proof.afterRefresh = @($submit.Range("B1").Value2, $submit.Range("B2").Value2, $sheet.Range("B6").Value2, $sheet.Range("B15").Value2)
        $proof.chart = @($series.Values)
        $data.Range("C4").Formula = "3"
        $excel.CalculateFullRebuild()
        foreach ($table in $pivots) { $table.RefreshTable() }
        $proof.restored = @($sheet.Range("B6").Value2, $submit.Range("B1").Value2, $submit.Range("B2").Value2)
        $book.SaveCopyAs((Join-Path $folder "returned.xlsx"))
    } finally { $book.Close($false) }
}

function Open-Policy($word,$file) {
    Open-Synthetic $word $file "Word"
}

function Test-UneditedPolicy($word,$folder,$proof) {
    $untouched = Join-Path $folder "unchanged.docx"
    if (Test-Path -LiteralPath $untouched) {
        $base = Open-Policy $word $untouched
        try {
            $proof.wordFont = $base.Paragraphs.Item(1).Range.Font.NameFarEast
            $base.Repaginate()
            $proof.originalPolicy = @($base.ComputeStatistics(2),$base.Revisions.Count,$base.Comments.Count)
        } finally { $base.Close(0) }
    }
}
function Test-TravelPolicy($word,$folder,$proof) {
    $doc = Open-Policy $word (Join-Path $folder "edited.docx")
    try {
        $doc.Repaginate()
        $proof.wordPages = $doc.ComputeStatistics(2)
        $proof.wordFont = $doc.Paragraphs.Item(1).Range.Font.NameFarEast
        $proof.wordRevisions = $doc.Revisions.Count
        $proof.wordComments = $doc.Comments.Count
        $proof.wordReplies = $doc.Comments.Item(1).Replies.Count
        $proof.wordHeading = $doc.TablesOfContents.Count
        $proof.wordFootnotes = $doc.Footnotes.Count
        $proof.wordImages = $doc.InlineShapes.Count
        $proof.wordSections = $doc.Sections.Count
        $proof.wordTables = $doc.Tables.Count
        $proof.wordAccepted = $doc.Content.Text.Contains("5営業日") -and -not $doc.Content.Text.Contains("3営業日")
        $s = $word.Selection
        $s.EndKey(6)
        $s.TypeParagraph()
        $s.Style = -2
        $s.TypeText("補足")
        $doc.TablesOfContents.Item(1).Update()
        $doc.Repaginate()
        $proof.wordUpdated = $doc.TablesOfContents.Item(1).Range.Text.Contains("補足")
        $proof.finalPages = $doc.ComputeStatistics(2)
        [IO.File]::WriteAllText((Join-Path $folder "returned.flat"), $doc.WordOpenXML, [Text.UTF8Encoding]::new($false))
    } finally { $doc.Close(0) }
}

function Test-TravelTable($excel,$folder,$proof) {
    $book = Open-Book $excel (Join-Path $folder "rows.xlsx")
    try {
        $sheet=$book.Worksheets.Item("明細")
        $table=$sheet.ListObjects.Item(1)
        $proof.name=$table.DisplayName
        $proof.rows=$table.ListRows.Count
        $proof.amountFormula=$sheet.Range("E5").Formula
        $proof.totalFormula=$sheet.Range("E6").Formula
        $proof.font=$sheet.Range("A1").Font.Name
        $excel.CalculateFullRebuild()
        $proof.total=$sheet.Range("E6").Value2
        $table.Range.AutoFilter(1,"営業") | Out-Null
        $excel.CalculateFullRebuild()
        $proof.sales=$sheet.Range("E6").Value2
        $table.AutoFilter.ShowAllData()
        $table.ListColumns.Item(3).Name="数量"
        $values=@()
        foreach ($value in @(0,1,99,100)) {
            $sheet.Range("C4").Formula=[string]$value
            $values+=@($sheet.Range("C4").Validation.Value)
        }
        $proof.valid=$values
        $sheet.Range("C4").Formula="3"
        $excel.CalculateFullRebuild()
        $proof.renamed=$sheet.Range("E5").Formula
        $proof.cleared=$sheet.Range("E6").Value2
        $book.SaveCopyAs((Join-Path $folder "rows-returned.xlsx"))
    } finally { $book.Close($false) }
}

function New-TravelPivot($excel,$folder,$proof) {
    $book = Open-Book $excel (Join-Path $folder "source.xlsx")
    try {
        $rows=$book.Worksheets.Item("明細")
        $rows.Range("F1").Value2="日付"
        $table=$rows.ListObjects.Item(1)
        $table.Resize($rows.Range("A1:F4"))
        $rows.Range("F2:F4").NumberFormat="yyyy/mm/dd"
        $rows.Range("F2").Formula="46113"
        $rows.Range("F3").Formula="46114"
        $rows.Range("F4").Formula="46143"
        $summary=$book.Worksheets.Item("集計")
        $p=$summary.PivotTables(1)
        $other=$summary.PivotTables(2)
        $p.RefreshTable()
        $p.PivotFields("月").Orientation=2
        $p.PivotFields("数量").Orientation=3
        $p.PivotFields("数量").CurrentPage="3"
        $p.CalculatedFields().Add("消費税","=金額*0.1")
        $p.DataFields(1).NumberFormat="#,##0"
        $slice=$book.SlicerCaches.Add2($p,"部署")
        $slice.PivotTables.AddPivotTable($other)
        $slice.Slicers.Add($summary,[Type]::Missing,"部署抽出","部署",10,400,120,130)
        $slice.SlicerItems.Item("開発").Selected=$false
        $timeline=$book.SlicerCaches.Add2($p,"日付",[Type]::Missing,2)
        $timeline.Slicers.Add($summary,[Type]::Missing,"日付指定","日付",170,400,350,120)
        $timeline.TimelineState.SetFilterDateRange([datetime]::new(2026,4,1),[datetime]::new(2026,5,31))
        $proof.slicers=$book.SlicerCaches.Count
        $proof.linked=$slice.PivotTables.Count
        $proof.pivot=$p.TableRange1.Cells.Item($p.TableRange1.Rows.Count,$p.TableRange1.Columns.Count).Value2
        $book.SaveCopyAs((Join-Path $folder "pivot.xlsx"))
    } finally { $book.Close($false) }
}

function New-Groups($excel,$folder,$proof) {
    $book = Open-Book $excel (Join-Path $folder "source.xlsx")
    try {
        $sheet=$book.Worksheets.Item("集計")
        $p=$sheet.PivotTables("部署別")
        $p.PivotFields("数量").Orientation=1
        $p.PivotFields("数量").Position=1
        $p.PivotFields("数量").DataRange.Cells.Item(1,1).Group(1,4,2)
        $p.PivotFields("数量").PivotItems().Item(1).ShowDetail=$false
        $p.RowGrand=$false
        $proof.group=$p.TableRange1.Rows.Count
        $book.SaveCopyAs((Join-Path $folder "groups.xlsx"))
    } finally { $book.Close($false) }
}

function New-Months($excel,$folder,$proof) {
    $book = Open-Book $excel (Join-Path $folder "source.xlsx")
    try {
        $rows=$book.Worksheets.Item("明細")
        $rows.Range("F1").Value2="日付"
        $table=$rows.ListObjects.Item(1)
        $table.Resize($rows.Range("A1:F4"))
        $rows.Range("F2:F4").NumberFormat="yyyy/mm/dd"
        $rows.Range("F2").Formula="46113"
        $rows.Range("F3").Formula="46114"
        $rows.Range("F4").Formula="46508"
        $sheet=$book.Worksheets.Item("集計")
        $p=$sheet.PivotTables("部署別")
        $p.RefreshTable()
        $p.PivotFields("部署").Orientation=0
        $p.PivotFields("日付").Orientation=1
        $p.PivotFields("日付").DataRange.Cells.Item(1,1).Group($true,$true,1,@($false,$false,$false,$false,$true,$false,$true))
        $proof.group=$p.TableRange1.Rows.Count
        $book.SaveCopyAs((Join-Path $folder "months.xlsx"))
    } finally { $book.Close($false) }
}

function Test-TravelPivot($excel,$folder,$proof) {
    $book = Open-Book $excel (Join-Path $folder "pivot-update.xlsx")
    try {
        $sheet=$book.Worksheets.Item("集計")
        $p=$sheet.PivotTables("部署別")
        $monthly=$sheet.PivotTables("月別")
        $proof.count=$book.PivotCaches().Count
        $proof.slicers=$book.SlicerCaches.Count
        $proof.linked=$book.SlicerCaches.Item(1).PivotTables.Count
        $proof.calculated=$p.CalculatedFields().Count
        $proof.first=@($p.TableRange1.Cells.Item($p.TableRange1.Rows.Count,2).Value2,$monthly.TableRange1.Cells.Item($monthly.TableRange1.Rows.Count,2).Value2)
        $monthly.PivotFields("数量").ClearAllFilters()
        $monthly.PivotFields("月").Orientation=1
        $monthly.PivotFields("部署").Orientation=2
        $p.PivotFields("月").Orientation=2
        $slice=$book.SlicerCaches.Item("スライサー_部署")
        $slice.SlicerItems.Item("開発").Selected=$true
        $slice.SlicerItems.Item("営業").Selected=$false
        $timeline=$book.SlicerCaches.Item("NativeTimeline_日付")
        $timeline.TimelineState.SetFilterDateRange([datetime]::new(2026,4,1),[datetime]::new(2026,4,30))
        $p.RefreshTable()
        $monthly.RefreshTable()
        $proof.swapped=@($monthly.PivotFields("月").Orientation,$monthly.PivotFields("部署").Orientation)
        $proof.after=@($p.TableRange1.Cells.Item($p.TableRange1.Rows.Count,$p.TableRange1.Columns.Count).Value2,$monthly.TableRange1.Cells.Item($monthly.TableRange1.Rows.Count,$monthly.TableRange1.Columns.Count).Value2)
        $book.SaveCopyAs((Join-Path $folder "pivot-returned.xlsx"))
    } finally { $book.Close($false) }
}

function Test-TravelGroups($excel,$folder,$proof) {
    foreach ($kind in @("groups","months")) {
        $book = Open-Book $excel (Join-Path $folder ($kind+"-update.xlsx"))
        try {
            $sheet=$book.Worksheets.Item("集計")
            $p=$sheet.PivotTables("部署別")
            $p.RefreshTable()
            $proof[$kind]=@($p.TableRange1.Rows.Count,$p.TableRange1.Cells.Item($p.TableRange1.Rows.Count,2).Value2)
        } finally { $book.Close($false) }
    }
}

function Test-CreatedPivot($excel,$folder,$proof) {
    foreach ($file in Get-ChildItem -Path $folder -Filter "native-*.xlsx") {
        $book=Open-Book $excel $file.FullName
        try {
            $sheet=$book.Worksheets.Item("集計")
            $pivot=$sheet.PivotTables(1)
            $pivot.RefreshTable()
            $proof[$file.BaseName]=@($book.PivotCaches().Count,$sheet.PivotTables().Count,$sheet.Range("B4").Value2,$sheet.Range("B6").Value2,$sheet.Range("B7").Value2)
        } finally { $book.Close($false) }
    }
}

function New-TravelCharts($excel,$folder,$proof) {
    $book=Open-Book $excel (Join-Path $folder "source.xlsx")
    try {
        $sheet=$book.Worksheets.Item("提出用")
        $data=$book.Worksheets.Item("明細")
        $chart=$sheet.ChartObjects(1).Chart
        $chart.ChartType=4
        $chart.SeriesCollection(1).Format.Line.ForeColor.RGB=255
        $chart.HasLegend=$true
        $chart.Axes(2).MinimumScale=0
        $chart.Axes(2).MaximumScale=5000
        $chart.Axes(2).MajorUnit=1000
        $chart.SeriesCollection(1).Trendlines().Add(-4132)
        $chart.SeriesCollection(1).ApplyDataLabels()
        $chart.DisplayBlanksAs=2
        $shape=$sheet.Shapes.AddShape(1,430,10,80,45)
        $shape.TextFrame2.TextRange.Text="精算"
        $shape.AlternativeText="精算額の内訳"
        $text=$sheet.Shapes.AddTextbox(1,430,70,130,45)
        $text.TextFrame2.TextRange.Text="承認時の金額"
        $summary=$book.Worksheets.Item("集計")
        $summary.Activate()
        $pivot=$summary.PivotTables("部署別")
        $summary.Range("A3:B5").Select()
        $pc=$summary.Shapes.AddChart2([Type]::Missing,51,100,180,360,220).Chart
        $pc.SetSourceData($pivot.TableRange1)
        $proof.pivotSeries=$pc.SeriesCollection().Count
        $proof.pivotLinked=$null -ne $pc.PivotLayout
        $data.Activate()
        $data.Range("C2:E4").Select()
        $sg=$data.Range("G2:G4").SparklineGroups.Add(1,'明細!C2:E4')
        $data.Range("E2:E4").Select()
        $hist=$data.Shapes.AddChart2(-1,118,150,180,350,200).Chart
        $data.Range("D2:E4").Select()
        $water=$data.Shapes.AddChart2(-1,119,150,410,350,200).Chart
        $proof.excelCharts=@($hist.ChartType,$water.ChartType,$chart.ChartType,$pc.ChartType)
        $book.SaveCopyAs((Join-Path $folder "charts.xlsx"))
    } finally { $book.Close($false) }
}

function Test-CreatedCharts($excel,$folder,$proof) {
    $book=Open-Book $excel (Join-Path $folder "native-charts.xlsx")
    try {
        $sheet=$book.Worksheets.Item(1)
        $types=@()
        $series=@()
        foreach ($obj in $sheet.ChartObjects()) {
            $types+=@($obj.Chart.ChartType)
            $series+=@($obj.Chart.SeriesCollection().Count)
        }
        $proof.types=$types
        $proof.series=$series
        $proof.shapes=$sheet.Shapes.Count
        $proof.spark=$sheet.Range("A7").SparklineGroups.Count
        $proof.alt=$sheet.Shapes.Item($sheet.Shapes.Count).AlternativeText
        $chart=$sheet.ChartObjects(1).Chart
        $proof.unit=$chart.Axes(2).MajorUnit
        $proof.trend=$chart.SeriesCollection(1).Trendlines().Count
        $proof.error=$chart.SeriesCollection(1).HasErrorBars
        $proof.secondary=$sheet.ChartObjects(9).Chart.SeriesCollection(2).AxisGroup
        $chart.ChartType=4
        $chart.SeriesCollection(1).Values=$sheet.Range("C2:C5")
        $sheet.Range("C3").Formula="70"
        $excel.CalculateFullRebuild()
        $proof.after=@($chart.SeriesCollection(1).Values)
        $book.SaveCopyAs((Join-Path $folder "native-charts-returned.xlsx"))
    } finally { $book.Close($false) }
}

function Test-TravelCharts($excel,$folder,$proof) {
    $book=Open-Book $excel (Join-Path $folder "charts-edit.xlsx")
    try {
        $sheet=$book.Worksheets.Item("提出用")
        $chart=$sheet.ChartObjects(1).Chart
        $proof.unit=$chart.Axes(2).MajorUnit
        $proof.text=$chart.ChartTitle.Text
        $proof.values=@($chart.SeriesCollection(1).Values)
        $proof.position=$sheet.Shapes.Item(3).TopLeftCell.Address()
        $proof.alt=$sheet.Shapes.Item(3).AlternativeText
        $pc=$book.Worksheets.Item("集計").ChartObjects(1).Chart
        $proof.pivotLinked=$null -ne $pc.PivotLayout
        $proof.pivotValues=@($pc.SeriesCollection(1).Values)
        $data=$book.Worksheets.Item("明細")
        $proof.extended=@($data.ChartObjects(1).Chart.ChartType,$data.ChartObjects(2).Chart.ChartType)
        $proof.spark=$data.Range("G2:G4").SparklineGroups.Count
        $chart.SeriesCollection(1).Values=$sheet.Range("B2:B3")
        $chart.ChartType=51
        $chart.Axes(2).MaximumScale=8000
        $book.SaveCopyAs((Join-Path $folder "charts-returned.xlsx"))
    } finally { $book.Close($false) }
}

function Test-TravelNotes($excel,$folder,$proof) {
    $book=Open-Book $excel (Join-Path $folder "notes.xlsx")
    try {
        $sheet=$book.Worksheets.Item(1)
        $proof.note=$sheet.Range("D3").Comment.Text()
        $proof.location=$sheet.Hyperlinks.Item(1).SubAddress
        try { $proof.threads=$sheet.CommentsThreaded.Count } catch { $proof.threads="unsupported" }
        $book.SaveCopyAs((Join-Path $folder "notes-returned.xlsx"))
    } finally { $book.Close($false) }
}

function Test-TravelPrint($excel,$folder,$proof) {
    $book=Open-Book $excel (Join-Path $folder "print.xlsx")
    try {
        foreach ($key in @("portrait","landscape")) {
            $sheet=$book.Worksheets.Item(1+[int]($key -eq "landscape"))
            $setup=$sheet.PageSetup
            $proof[$key]=@($setup.PaperSize,$setup.Orientation,$setup.PrintTitleRows,$setup.PrintArea,$setup.CenterHorizontally,$setup.PrintGridlines,$sheet.Range("A2").Font.Name)
            $sheet.ExportAsFixedFormat(0,(Join-Path $folder ($key+"-excel.pdf")),0,$false,$false)
        }
    } finally { $book.Close($false) }
}

function New-TravelAnalysis($excel,$folder,$proof) {
    $book=$excel.Workbooks.Add(-4167)
    try {
        $s=$book.Worksheets.Item(1)
        $s.Range("A1").Formula = "500"
        $s.Range("A2").Formula = "3"
        $s.Range("A3").Formula = "=A1*A2"
        $s.Range("D1").Formula = "=A3"
        $s.Range("E1").Formula = "500"
        $s.Range("F1").Formula = "700"
        $s.Range("D2").Formula = "3"
        $s.Range("D3").Formula = "4"
        $s.Range("D1:F3").Table($s.Range("A1"),$s.Range("A2"))
        $s.Range("H2").Formula = "3"
        $s.Range("H3").Formula = "4"
        $s.Range("I1").Formula = "=A3"
        $s.Range("H1:I3").Table([type]::Missing,$s.Range("A2"))
        $s.Scenarios().Add("出張",$s.Range("A1:A2"),@(500,4))
        $excel.Watches.Add($s.Range("A3"))
        $excel.CalculateFullRebuild()
        $proof.results=@($s.Range("F3").Value2,$s.Range("I3").Value2)
        $book.SaveAs((Join-Path $folder "xl-native.xlsx"),51)
    } finally { $book.Close($false) }
}

function Test-TravelAnalysis($excel,$folder,$proof) {
    $book=Open-Book $excel (Join-Path $folder "analysis.xlsx")
    try {
        $s=$book.Worksheets.Item(1)
        $excel.CalculateFullRebuild()
        $proof.watchCount=$excel.Watches.Count
        $proof.sensitivity=@($s.Range("F3").Value2,$s.Range("I3").Value2,$s.Range("F7").Value2)
        $s.Scenarios("増加").Show()
        $excel.CalculateFullRebuild()
        $proof.scenario=@($s.Range("A2").Value2,$s.Range("A3").Value2,$s.Range("F7").Value2)
        $s.Scenarios("標準").Show()
        $excel.CalculateFullRebuild()
        $proof.regular=$s.Range("A3").Value2
        $s.Range("A1").Formula="600"
        $excel.CalculateFullRebuild()
        $proof.revised=@($s.Range("A3").Value2,$s.Range("I3").Value2)
        $book.SaveCopyAs((Join-Path $folder "analysis-returned.xlsx"))
    } finally { $book.Close($false) }
}

function Test-PolicyType($word,$folder,$proof) {
    $doc=Open-Policy $word (Join-Path $folder "type.docx")
    try {
        $first=$doc.Paragraphs.Item(1).Range.Characters.Item(1)
        $heading=$doc.Paragraphs.Item(3).Range
        $label=$heading.Characters.Item(1)
        $other=$heading.Characters.Item(4)
        $proof.typeBefore=@($first.Font.Size,$label.Font.Size,$other.Font.Size,$first.Font.NameFarEast,$first.Font.NameAscii)
        $p=$doc.Paragraphs.Item(2).Range
        $r=$p.Characters.Item(2)
        $proof.typeText=@($r.Bold,$r.Italic,$r.Underline,$r.Font.StrikeThrough,$r.Font.Superscript,$r.Font.Spacing,$r.HighlightColorIndex)
        $para=$p.ParagraphFormat
        $proof.typeParagraph=@($para.Alignment,$para.SpaceBefore,$para.SpaceAfter,$para.LeftIndent,$para.RightIndent,$para.FirstLineIndent,$para.LineSpacing,$para.TabStops.Count)
        $doc.Styles.Item(-2).Font.Size=19
        $proof.typeAfter=@($first.Font.Size,$label.Font.Size,$other.Font.Size)
        [IO.File]::WriteAllText((Join-Path $folder "type-returned.flat"),$doc.WordOpenXML,[Text.UTF8Encoding]::new($false))
    } finally { $doc.Close(0) }
}

function Test-PolicySections($word,$folder,$proof) {
    $doc=Open-Policy $word (Join-Path $folder "section.docx")
    try {
        $doc.Repaginate()
        $proof.layoutPages=$doc.ComputeStatistics(2)
        $proof.layoutSections=$doc.Sections.Count
        $proof.layout=@()
        foreach($sec in $doc.Sections) {
            $setup=$sec.PageSetup
            $f=$sec.Footers.Item(1)
            $h=$sec.Headers.Item(1)
            $proof.layout+=,@($setup.Orientation,$setup.TextColumns.Count,$setup.TopMargin,$setup.LeftMargin,$setup.Gutter,$f.LinkToPrevious,$h.Shapes.Count,$f.Range.Fields.Count)
        }
        $proof.anchors=@()
        foreach ($p in $doc.Paragraphs) {
            $r=$p.Range.Duplicate
            $r.Collapse(1)
            $proof.anchors+=,@($r.Information(3),$r.Information(5),$r.Information(6))
        }
        [IO.File]::WriteAllText((Join-Path $folder "section-returned.flat"),$doc.WordOpenXML,[Text.UTF8Encoding]::new($false))
    } finally { $doc.Close(0) }
}

function Test-PolicyJapanese($word,$folder,$proof) {
    $doc=Open-Policy $word (Join-Path $folder "japanese.docx")
    try {
        $doc.Repaginate()
        $proof.noticePages=$doc.ComputeStatistics(2)
        $proof.noticePositions=@()
        foreach($p in $doc.Paragraphs) {
            $r=$p.Range.Duplicate
            $r.Collapse(1)
            $proof.noticePositions+=,@($r.Information(3),$r.Information(5),$r.Information(6),$p.Range.ComputeStatistics(1))
        }
        $proof.noticeRuns=@($doc.WordOpenXML.Contains("ふみつぎ"),$doc.WordOpenXML.Contains("tbRl"),$doc.Content.Text.Contains("株式会社"))
        $proof.noticeFonts=@($doc.Paragraphs.Item(1).Range.Font.NameFarEast,$doc.Paragraphs.Item(1).Range.Font.NameAscii)
        $proof.noticeRenders=@()
        try {
            $pages=$doc.Windows.Item(1).Panes.Item(1).Pages
            foreach ($page in $pages) { $proof.noticeRenders+=$page.EnhMetaFileBits.Length }
        } catch { $proof.noticeRenders=@() }
        [IO.File]::WriteAllText((Join-Path $folder "japanese-returned.flat"),$doc.WordOpenXML,[Text.UTF8Encoding]::new($false))
    } finally { $doc.Close(0) }
}
