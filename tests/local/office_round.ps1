function Test-LongBook($excel, $folder, $proof) {
    $book=Open-Synthetic $excel (Join-Path $folder "large-original.xlsx") "Excel"
    try {
        $excel.CalculateFullRebuild()
        $proof.initial=$book.Worksheets.Item("提出用").Range("B1").Value2
        $book.Worksheets.Item("明細").Range("A1").Formula="1"
        $excel.CalculateFull()
        $proof.control=$book.Worksheets.Item("提出用").Range("B1").Value2
        $book.SaveAs((Join-Path $folder "baseline.xlsx"),51)
    } finally { $book.Close($false) }
    $book=Open-Synthetic $excel (Join-Path $folder "large.xlsx") "Excel"
    try {
        $items=$book.Worksheets.Item("明細")
        $output=$book.Worksheets.Item("提出用")
        $excel.CalculateFullRebuild()
        $proof.ledger=@($book.Worksheets.Count,$items.UsedRange.Rows.Count,$items.UsedRange.Columns.Count,$items.Range("T1:T10000").SpecialCells(-4123).Count,$output.ChartObjects().Count,$output.Range("B1").Value2)
        $items.Range("A1").Formula="1"
        $excel.CalculateFull()
        $proof.after=$output.Range("B1").Value2
        $book.SaveAs((Join-Path $folder "recalculated.xlsx"),51)
    } finally { $book.Close($false) }
    $book=Open-Synthetic $excel (Join-Path $folder "literal.xlsx") "Excel"
    try {
        $s=$book.Worksheets.Item("集計")
        $proof.literal=@($s.Range("A2").Value2,$s.Range("B2").Value2,$s.Range("B2").HasFormula,$s.Range("B3").Value2,$book.Connections.Count)
    } finally { $book.Close($false) }
    $source=$excel.Workbooks.Add(-4167)
    try {
        $table=$source.Worksheets.Item(1)
        $table.Name="精算"
        $table.Range("A1").Formula="88"
        $source.SaveAs((Join-Path $folder "amount.xlsx"),51)
        $dest=$excel.Workbooks.Add(-4167)
        try {
            $cell=$dest.Worksheets.Item(1).Range("B1")
            $cell.Formula="='[amount.xlsx]精算'!" + '$A$1'
            $excel.CalculateFull()
            $proof.external=@($cell.HasFormula,$cell.Value2)
            $dest.SaveAs((Join-Path $folder "linked.xlsx"),51)
        } finally { $dest.Close($false) }
    } finally { $source.Close($false) }
}

function Test-LongDocuments($word, $folder, $proof) {
    foreach ($name in @("long","markup","ruby-edit","merged","replaced","proofread")) {
        $doc=Open-Synthetic $word (Join-Path $folder ($name+".docx")) "Word"
        try {
            $doc.Repaginate()
            switch ($name) {
                "long" {
                    $proof.length=@($doc.ComputeStatistics(2),$doc.Tables.Count,$doc.InlineShapes.Count,$doc.Content.Text.Contains("100ページの確認項目6"),$doc.Paragraphs.Item(2).Range.Text.Trim())
                    $range=$doc.Paragraphs.Item(2).Range
                    $range.End=$range.End-1
                    $range.Text="実機の再編集"
                    $doc.Repaginate()
                    $proof.pages=$doc.ComputeStatistics(2)
                }
                "markup" {
                    $text=$doc.Paragraphs.Item(2).Range
                    $proof.markup=@($doc.Paragraphs.Item(1).OutlineLevel,$text.Text.Trim(),$text.Characters.Item(4).Bold,$text.Characters.Item(6).Italic,$text.Characters.Item(8).Font.StrikeThrough,$doc.Comments.Count,$doc.InlineShapes.Count,$doc.Tables.Count)
                }
                "ruby-edit" {
                    $tree=[xml]$doc.WordOpenXML
                    $ruby=$tree.SelectSingleNode("//*[local-name()='ruby']")
                    $proof.ruby=@($ruby.SelectSingleNode("*[local-name()='rubyBase']").InnerText,$ruby.SelectSingleNode("*[local-name()='rt']").InnerText)
                }
                "merged" {
                    $proof.authors=@($doc.Revisions | ForEach-Object { [string]$_.Author } | Sort-Object -Unique)
                    $proof.pending=@($doc.Revisions.Count,$doc.Comments.Count)
                    $doc.AcceptAllRevisions()
                    $proof.decision=@($doc.Revisions.Count,$doc.Paragraphs.Item(2).Range.Text.Trim())
                }
                "replaced" { $proof.matches=@($doc.Paragraphs | ForEach-Object { [string]$_.Range.Text.Trim() }) }
                "proofread" { $proof.correction=@($doc.Paragraphs.Item(5).Range.Text.Trim(),$doc.Paragraphs.Item(6).Range.Text.Trim()) }
            }
            [IO.File]::WriteAllText((Join-Path $folder ($name+"-return.flat")),$doc.WordOpenXML,[Text.UTF8Encoding]::new($false))
        } finally { $doc.Close(0) }
    }
}
