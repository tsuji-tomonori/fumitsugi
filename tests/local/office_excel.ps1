function Test-ExcelBooks($excel,$folder,$proof) {
    foreach ($key in @("manual","grouped","named","rich","rules","template","local","dynamic")) {
        $book = Open-Synthetic $excel (Join-Path $folder ($key+".xlsx")) "Excel"
        try {
            $s=$book.Worksheets.Item(1)
            if ($key -eq "manual") {
                $proof.manual=@($excel.Calculation,$s.Range("B1").Value2)
                $s.Range("A1").Formula="11"
                $proof.manual+=@($s.Range("B1").Value2)
                $excel.CalculateFullRebuild()
                $proof.manual+=@($s.Range("B1").Value2)
            } else {
                $excel.Calculation=-4105
                $excel.CalculateFullRebuild()
            }
            if ($key -eq "grouped") {
                $proof.tabs=@($book.ActiveSheet.Name,$book.Worksheets.Item(2).Visible,$s.Tab.Color)
                $s.Activate()
                $proof.layout=@($excel.ActiveWindow.FreezePanes,$excel.ActiveWindow.SplitRow,$s.Range("A1").RowHeight,$s.Range("A1").ColumnWidth,$s.Range("A5").EntireRow.OutlineLevel,$s.Range("I3").EntireColumn.Hidden)
                $s.Range("C4").Formula="3"
                $proof.restored=$book.Worksheets.Item(3).Range("B1").Value2
            }
            if ($key -eq "named") {
                $s=$book.Worksheets.Item("東京'新 駅")
                $other=$book.Worksheets.Item("名簿")
                $proof.names=@($s.Index,$s.Range("A2").Value2,$other.Range("A2").Value2,$other.Range("D1").Hyperlinks.Item(1).SubAddress)
                $s.Range("A1").Formula="9"
                $proof.after=@($s.Range("A2").Value2,$other.Range("A2").Value2,$other.Range("A1").Value2)
            }
            if ($key -eq "rich") {
                $r=$s.Range("A1")
                $proof.rich=@($r.Value2,$r.Characters(1,1).Font.Bold,$r.Characters(2,1).Font.Bold,$r.Phonetics.Item(1).Text,$s.Range("C1").Value2)
                $s.Range("C1").Formula="6"
            }
            if ($key -eq "rules") {
                $r=$s.Range("A1")
                $proof.format=@($r.NumberFormat,$r.Orientation,$r.Font.Bold,$r.Font.Name,$r.WrapText,$r.Borders.Item(6).LineStyle)
                $f=$s.Range("A2").FormatConditions
                $proof.conditions=@($f.Count,$f.Item(1).Priority,$f.Item(1).StopIfTrue,$s.Range("B2").FormatConditions.Count)
                $proof.values=@($s.Range("C1").Value2,$s.Range("D2").Value2,$s.Range("E1").Value2,$s.Range("F1").Value2,$s.Range("G1").MergeArea.Address())
                $r.Font.Italic=$true
                $condition=$f.Item(1)
                $condition.StopIfTrue=$false
                $condition.Font.Color=32768
                $proof.revisedRule=@($r.Font.Italic,$condition.Formula1,$condition.StopIfTrue,$condition.Font.Color)
                $s.Range("A1").Formula="10"
                $proof.changed=@($s.Range("C1").Value2,$s.Range("E1").Value2)
            }
            if ($key -eq "template") {
                $r=$s.Range("B1")
                $proof.protection=@($book.ProtectStructure,$s.ProtectContents,$r.Locked,$s.Range("A1").Locked,$r.Validation.Formula1,$s.Range("C1").Value2)
                $proof.print=@($s.PageSetup.Orientation,$s.PageSetup.PrintArea,$book.Names.Item("数量").RefersToRange.Address())
                $r.Formula="5"
                $proof.result=$s.Range("C1").Value2
            }
            if ($key -eq "local") {
                $proof.local=@($book.Connections.Count,$s.QueryTables.Count,$s.Range("I2").Value2,$s.Range("I3").Value2)
                $s.Range("B2").Formula="3700"
            }
            if ($key -eq "dynamic") {
                $s.Range("G:J").ColumnWidth=22
                $proof.expanded=@($s.Range("G1").Text,$s.Range("H3").Text,$s.Range("I1").Text,$s.Range("J1").Text,$s.Range("J2").Text)
                $s.Range("A3").Formula="1"
                $excel.CalculateFullRebuild()
                $proof.shrunk=@($s.Range("G1").Text,$s.Range("H1").Text,$s.Range("I1").Text)
            }
            $book.SaveCopyAs((Join-Path $folder ($key+"-returned.xlsx")))
        } finally { $book.Close($false) }
    }
    Test-NewPivots $excel $folder $proof
    Test-ExpenseTemplate $excel $folder $proof
    New-ArrayControl $excel $folder $proof
}

function Test-NewPivots($excel,$folder,$proof) {
    foreach ($key in @("append","trim","selection")) {
        $book=Open-Synthetic $excel (Join-Path $folder ($key+".xlsx")) "Excel"
        try {
            if ($key -eq "selection") {
                $proof.selection=@($book.Worksheets.Count,$book.PivotCaches().Count,$book.Worksheets.Item(1).Range("A1").Value2)
            } else {
                $s=$book.Worksheets.Item("集計")
                $p=$s.PivotTables(1)
                $other=$s.PivotTables(2)
                Update-SyntheticPivot $excel $p
                Update-SyntheticPivot $excel $other
                $proof[$key]=@($book.PivotCaches().Count,$p.PivotFields("部署").PivotItems().Count,$p.GetPivotData($p.DataFields(1).Name).Value2,$other.GetPivotData($other.DataFields(1).Name).Value2)
                $book.Worksheets.Item("明細").Range("C4").Formula="4"
                $excel.CalculateFullRebuild()
                Update-SyntheticPivot $excel $p
                Update-SyntheticPivot $excel $other
                $proof[$key+"Revised"]=@($p.GetPivotData($p.DataFields(1).Name).Value2,$other.GetPivotData($other.DataFields(1).Name).Value2)
                $book.SaveCopyAs((Join-Path $folder ($key+"-returned.xlsx")))
            }
        } finally { $book.Close($false) }
    }
}


function Test-ExpenseTemplate($excel,$folder,$proof) {
    $path=Join-Path $folder "source.xltx"
    $original=(Get-FileHash -Algorithm SHA256 -LiteralPath $path).Hash
    $proof.initialAmounts=@()
    $previous=$excel.DisplayAlerts
    try {
        $excel.DisplayAlerts=$true
        foreach ($copy in @(1,2)) {
            $book=$excel.Workbooks.Add($path)
            try {
                if ($book.Path -or $book.ReadOnly) { throw "Expected an independent workbook" }
                $sheet=$book.Worksheets.Item("旅費")
                $quantity=$book.Names.Item("数量").RefersToRange
                $excel.CalculateFullRebuild()
                $proof.initialAmounts+=@($quantity.Value2,$sheet.Range("C1").Value2)
                if ($copy -eq 1) {
                    $proof.sourcePrint=@($sheet.PageSetup.Orientation,$sheet.PageSetup.PrintArea,$quantity.Address())
                    $proof.sourceLocks=@($book.ProtectStructure,$sheet.ProtectContents,$quantity.Locked,$quantity.Validation.Formula1)
                    $quantity.Formula="6"
                    $excel.CalculateFullRebuild()
                    $proof.fromTemplate=$sheet.Range("C1").Value2
                    $book.SaveAs((Join-Path $folder "native-template-returned.xlsx"),51)
                }
            } finally { $book.Close($false) }
        }
    } finally { Set-SyntheticAlerts $excel $previous }
    $proof.templateUnchanged=($original -eq (Get-FileHash -Algorithm SHA256 -LiteralPath $path).Hash)
}


function New-ArrayControl($excel,$folder,$proof) {
    $book=$excel.Workbooks.Add(-4167)
    try {
        $s=$book.Worksheets.Item(1)
        $s.Name="計算"
        $s.Range("G1:H3").FormulaArray="=ROW(A1:A3)*COLUMN(A1:B1)"
        $s.Range("I1").FormulaArray="=SUM(G1:H3)"
        $s.Range("J1").Formula="=10+1"
        $s.Range("J2").FormulaArray="=5*2"
        $excel.CalculateFullRebuild()
        $proof.arrayControl=@($s.Range("H3").Value2,$s.Range("I1").Value2,$s.Range("J1").Value2,$s.Range("J2").Value2)
        $book.SaveAs((Join-Path $folder "array-control.xlsx"),51)
    } finally { $book.Close($false) }
}
