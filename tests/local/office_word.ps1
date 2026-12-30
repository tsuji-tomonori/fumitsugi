function Open-Generated($word,$file) {
    Open-Synthetic $word $file "Word"
}

function Save-Generated($doc,$folder,$name) {
    Save-SyntheticWord $doc $folder ($name+"-returned.docx")
}

function Test-PolicyOutline($word,$folder,$proof) {
    $doc=Open-Generated $word (Join-Path $folder "outline.docx")
    try {
        $doc.Repaginate()
        $proof.outlinePages=$doc.ComputeStatistics(2)
        $proof.outlineLabels=@()
        foreach ($p in $doc.Paragraphs) {
            $label=$p.Range.ListFormat.ListString
            if ($label) { $proof.outlineLabels+=@([string]$label) }
        }
        $proof.outlineTables=@($doc.TablesOfContents.Count,$doc.TablesOfFigures.Count,$doc.Indexes.Count,$doc.Hyperlinks.Count)
        $proof.outlineBookmark=@($doc.Bookmarks.Item("Travel").Range.Text,$doc.Bookmarks.Item("Travel").Range.Information(3))
        $proof.beforeContents=$doc.TablesOfContents.Item(1).Range.Text
        $null=$doc.Fields.Update()
        $doc.Repaginate()
        $doc.TablesOfContents.Item(1).Update()
        $proof.afterContents=$doc.TablesOfContents.Item(1).Range.Text
        $proof.captions=$doc.TablesOfFigures.Item(1).Range.Text
        $proof.links=@()
        foreach ($link in $doc.Hyperlinks) {
            if ($link.SubAddress -eq "Travel") { $proof.links+=@($link.SubAddress) }
        }
        $proof.references=@()
        foreach ($f in $doc.Fields) {
            if ($f.Code.Text -match "Travel") { $proof.references+=@($f.Result.Text) }
        }
        $mark=$doc.Bookmarks.Item("Travel").Range
        $mark.ListFormat.ListTemplate.ListLevels.Item(1).StartAt=3
        $mark.Text="出張旅費"
        $null=$doc.Bookmarks.Add("Travel",$mark)
        $null=$doc.Fields.Update()
        $doc.Repaginate()
        $doc.TablesOfContents.Item(1).Update()
        $proof.revisedContents=$doc.TablesOfContents.Item(1).Range.Text
        $proof.revisedRefs=@()
        foreach ($field in $doc.Fields) {
            if ($field.Code.Text -match "Travel") { $proof.revisedRefs+=@($field.Result.Text) }
        }
        Save-Generated $doc $folder "outline"
    } finally { $doc.Close(0) }
}

function Test-PolicyForm($word,$folder,$proof) {
    $doc=Open-Generated $word (Join-Path $folder "form.docx")
    try {
        $doc.Repaginate()
        $proof.formPages=$doc.ComputeStatistics(2)
        $tab=$doc.Tables.Item(1)
        $proof.formRows=$tab.Rows.Count
        $proof.formHeading=$tab.Cell(1,1).Range.Rows.HeadingFormat
        $proof.formStyle=$tab.Style.NameLocal
        $proof.formNested=$tab.Cell(6,4).Range.Tables.Count
        $proof.formGrid=@($tab.Cell(1,2).Width,$tab.Cell(2,2).Width,$tab.Cell(2,3).Width)
        $proof.formPositions=@()
        for($i=3;$i -le 28;$i++) {
            $r=$tab.Cell($i,1).Range.Duplicate
            $r.Collapse(1)
            $proof.formPositions+=,@($i,$r.Information(3),$r.Information(5),$r.Information(6))
        }
        $null=$doc.Fields.Update()
        $proof.formTotal=$tab.Cell(28,2).Range.Text.Trim([char]13,[char]7)
        $tab.Cell(25,1).Range.Select()
        $word.Selection.InsertRowsBelow(1)
        $tab.Cell(26,1).Range.Text="追加"
        $tab.Cell(26,2).Range.Text="5"
        $null=$doc.Fields.Update()
        $proof.formAfter=@($tab.Rows.Count,$tab.Cell(29,2).Range.Text.Trim([char]13,[char]7))
        $proof.splitWidths=@($tab.Cell(23,4).Width)
        $tab.Cell(23,4).Split(1,2)
        $tab.Cell(23,5).Range.Text="済"
        $proof.splitWidths+=@($tab.Cell(23,4).Width,$tab.Cell(23,5).Width)
        Save-Generated $doc $folder "form"
    } finally { $doc.Close(0) }
}

function Test-PolicyImages($word,$folder,$proof) {
    foreach ($stem in @("images","images-after")) {
        $doc=Open-Generated $word (Join-Path $folder ($stem+".docx"))
        try {
            $doc.Repaginate()
            $proof[$stem]=@{pages=$doc.ComputeStatistics(2);floating=@();inline=$doc.InlineShapes.Count}
            foreach ($sh in $doc.Shapes) {
                $proof[$stem].floating+=,@($sh.Name,$sh.Anchor.Information(3),$sh.WrapFormat.Type,$sh.RelativeVerticalPosition,$sh.Left,$sh.Top)
            }
            $in=$doc.InlineShapes.Item(1)
            $proof[$stem].labels=@($in.AlternativeText,$in.PictureFormat.CropLeft,$in.PictureFormat.CropTop)
            if ($stem -eq "images-after") {
                $in.AlternativeText="再確認"
                Save-Generated $doc $folder "images"
            }
        } finally { $doc.Close(0) }
    }
}

function Test-PolicyShapes($word,$folder,$proof) {
    $doc=Open-Generated $word (Join-Path $folder "drawings.docx")
    try {
        $proof.drawingCount=$doc.Shapes.Count
        $proof.shapes=@()
        foreach ($shape in $doc.Shapes) {
            $proof.shapes+=,@($shape.Name,$shape.Type,$shape.Left,$shape.Top,$shape.ZOrderPosition)
            if ($shape.Type -eq 6) {
                $proof.members=$shape.GroupItems.Count
                $proof.inGroup=$shape.GroupItems.Item(2).TextFrame.TextRange.Text
                $shape.GroupItems.Item(2).TextFrame.TextRange.Text="可決"
            }
            if ($shape.Type -eq 20) {
                $proof.canvasShapes=$shape.CanvasItems.Count
                $box=$shape.CanvasItems.Item(2)
                $proof.inBox=@($box.TextFrame.TextRange.Text,$box.TextFrame.TextRange.Font.Size)
                $box.TextFrame.TextRange.Text="確認済"
                $line=$shape.CanvasItems.Item(3)
                $proof.connector=@($line.ConnectorFormat.BeginConnected,$line.ConnectorFormat.EndConnected)
            }
        }
        Save-Generated $doc $folder "drawings"
    } finally { $doc.Close(0) }
}

function Test-PolicyChart($word,$folder,$proof) {
    $doc=Open-Generated $word (Join-Path $folder "graph.docx")
    try {
        $plot=$doc.InlineShapes.Item(1).Chart
        $proof.seriesCount=$plot.SeriesCollection().Count
        $proof.seriesBefore=@($plot.SeriesCollection(1).Values)
        $proof.hasTable=$plot.HasDataTable
        $source=$plot.ChartData
        $proof.linked=$source.IsLinked
        if ($source.IsLinked) { throw "external" }
        $source.Activate()
        $book=$source.Workbook
        try {
            $sheet=$book.Worksheets.Item(1)
            $proof.graphCell=$sheet.Range("B3").Value2
            $sheet.Range("B3").Value2=4500
            $sheet.Calculate()
        } finally { $book.Close($true) }
        $plot.Refresh()
        $proof.seriesAfter=@($plot.SeriesCollection(1).Values)
        Save-Generated $doc $folder "graph"
    } finally { $doc.Close(0) }
}

function New-PolicyArt($word,$folder,$proof) {
    $doc=Open-Generated $word (Join-Path $folder "blank.docx")
    try {
        $doc.Content.Text="合成図版"+[char]13+"本文"
        $diagram=$doc.Shapes.AddSmartArt($word.SmartArtLayouts.Item(1),30,80,205,80)
        $diagram.SmartArt.AllNodes.Item(1).TextFrame2.TextRange.Text="経理"
        $art=$doc.Shapes.AddTextEffect(1,"旅費","Yu Gothic",22,0,0,30,200)
        $path=Join-Path $folder "shape.svg"
        [IO.File]::WriteAllText($path,'<svg xmlns="http://www.w3.org/2000/svg" width="70" height="40" viewBox="0 0 70 40"><circle cx="23" cy="20" r="19" fill="#003399"/></svg>')
        $img=$doc.InlineShapes.AddPicture($path,$false,$true,$doc.Paragraphs.Item(2).Range)
        $proof.artShapes=@($doc.Shapes.Count,$doc.InlineShapes.Count)
        Save-Generated $doc $folder "art"
    } finally { $doc.Close(0) }
}

function Test-PolicyArt($word,$folder,$proof) {
    $doc=Open-Generated $word (Join-Path $folder "art.docx")
    try {
        $proof.artShapes=@($doc.Shapes.Count,$doc.InlineShapes.Count)
        foreach ($shape in $doc.Shapes) {
            if ($shape.HasSmartArt -eq -1) {
                $proof.smart=$shape.SmartArt.AllNodes.Item(1).TextFrame2.TextRange.Text
            } else {
                $proof.effect=$shape.TextEffect.Text
            }
        }
        $proof.artLast=$doc.Paragraphs.Last.Range.Text
        Save-Generated $doc $folder "artcheck"
    } finally { $doc.Close(0) }
}

function Test-PolicyChanges($word,$folder,$proof) {
    foreach ($name in @("track","choice")) {
        $doc=Open-Generated $word (Join-Path $folder ($name+".docx"))
        try {
            $kinds=@()
            foreach ($item in $doc.Revisions) {
                $kinds+=@($item.Type)
            }
            $proof[$name+"Kinds"]=$kinds
            $proof[$name+"Words"]=@($doc.Paragraphs.Item(2).Range.Text,$doc.Paragraphs.Item(3).Range.Text)
            $proof[$name+"Scope"]=$doc.Comments.Item(1).Scope.Text
            Save-Generated $doc $folder $name
            $doc.Revisions.AcceptAll()
            if ($name -eq "choice") {
                $doc.Comments.Item(1).Range.Text="締切日を確認"
                $proof.accepted=@($doc.Revisions.Count,$doc.Comments.Item(1).Range.Text,$doc.Comments.Item(1).Scope.Text)
                Save-Generated $doc $folder "accepted"
            }
            $proof[$name+"End"]=@($doc.Paragraphs.Item(4).Range.Text,$doc.Paragraphs.Item(6).Range.Text,$doc.Tables.Item(1).Rows.Count,$doc.Revisions.Count)
        } finally { $doc.Close(0) }
    }
}

function Test-PolicyNotes($word,$folder,$proof) {
    foreach ($name in @("note-before","note")) {
        $doc=Open-Generated $word (Join-Path $folder ($name+".docx"))
        try {
            $doc.Repaginate()
            $null=$doc.Fields.Update()
            $proof[$name+"Reference"]=$doc.Fields.Item(1).Result.Text
            $proof[$name+"Footer"]=$doc.Footnotes.Separator.Text
            $proof[$name+"Footnotes"]=@()
            foreach ($f in $doc.Footnotes) {
                $proof[$name+"Footnotes"]+=,@($f.Range.Text,$f.Reference.Information(2))
            }
            $proof[$name+"Endnote"]=$doc.Endnotes.Item(1).Range.Text
            if ($name -eq "note") {
                $doc.Footnotes.Item(1).Range.InsertAfter("を確認")
                Save-Generated $doc $folder $name
            }
        } finally { $doc.Close(0) }
    }
}

function Test-PolicyCitation($word,$folder,$proof) {
    foreach ($name in @("cite","cite-index")) {
        $doc=Open-Generated $word (Join-Path $folder ($name+".docx"))
        try {
            $proof[$name+"Sources"]=$doc.Bibliography.Sources.Count
            $proof[$name+"Style"]=$doc.Bibliography.BibliographyStyle
            $null=$doc.Fields.Update()
            $proof[$name+"Text"]=@()
            foreach ($field in $doc.Fields) {
                $proof[$name+"Text"]+=@($field.Result.Text)
            }
            $field=$doc.Fields.Item(1)
            $field.Code.Text=$field.Code.Text.Replace("12","14")
            $null=$doc.Fields.Update()
            $proof[$name+"Revised"]=$field.Result.Text
            Save-Generated $doc $folder $name
        } finally { $doc.Close(0) }
    }
}

function Test-PolicyMath($word,$folder,$proof) {
    $doc=Open-Generated $word (Join-Path $folder "equations.docx")
    try {
        $proof.equations=$doc.OMaths.Count
        $proof.equationKinds=@()
        foreach ($formula in $doc.OMaths) {
            $proof.equationKinds+=,@($formula.Functions.Count,$formula.Range.Text)
        }
        $matrix=$doc.OMaths.Item(9)
        foreach ($letter in $matrix.Range.Characters) {
            if ($letter.Text -eq "6") {
                $letter.Text="9"
                break
            }
        }
        $proof.updatedMatrix=$matrix.Range.Text
        Save-Generated $doc $folder "equations"
    } finally { $doc.Close(0) }
}

function Test-PolicyText($word,$folder,$proof) {
    $doc=Open-Generated $word (Join-Path $folder "text.docx")
    try {
        $proof.lines=@()
        $proof.levels=@()
        foreach ($line in $doc.Paragraphs) {
            $proof.lines+=@($line.Range.Text.Trim())
            $proof.levels+=@($line.OutlineLevel)
        }
        $r=$doc.Paragraphs.Item(7).Range
        $proof.pasted=@($r.Characters.Item(1).Font.Bold,$r.Characters.Item(3).Font.Italic,$r.Characters.Item(5).Font.StrikeThrough,$r.Characters.Item(7).Font.Underline,$r.Characters.Item(1).Font.Size,$r.ParagraphFormat.Alignment)
        $proof.destination=@($doc.Paragraphs.Item(8).Range.Characters.Item(1).Font.Bold,$doc.Paragraphs.Item(9).Range.Characters.Item(1).Font.Bold)
        $r.Characters.Item(3).Text="確"
        $r.Characters.Item(4).Text="認"
        Save-Generated $doc $folder "text"
    } finally { $doc.Close(0) }
}

function Test-PolicyControls($word,$folder,$proof) {
    foreach ($stem in @("controls","filled")) {
        $doc=Open-Generated $word (Join-Path $folder ($stem+".docx"))
        try {
            $proof[$stem]=@{protection=$doc.ProtectionType;types=@();ids=@();required=@();locked=@();shown=@()}
            foreach ($c in $doc.ContentControls) {
                $proof[$stem].types+=@($c.Type)
                $proof[$stem].ids+=@($c.ID)
                $proof[$stem].required+=@($c.Tag -eq "文継・必須")
                $proof[$stem].locked+=@($c.LockContentControl)
                $proof[$stem].shown+=@($c.ShowingPlaceholderText)
            }
            if ($doc.ContentControls.Count -ne 7) { continue }
            $proof[$stem].choices=$doc.ContentControls.Item(5).DropdownListEntries.Count
            if ($stem -eq "controls") {
                $doc.ContentControls.Item(1).Range.Text="申請者乙"
                $doc.ContentControls.Item(4).Range.Text="2026-12-30"
                $doc.ContentControls.Item(5).DropdownListEntries.Item(2).Select()
            }
            $proof[$stem].applicant=$doc.ContentControls.Item(1).Range.Text
            $proof[$stem].rich=$doc.ContentControls.Item(2).Range.Font.Bold
            $proof[$stem].checked=$doc.ContentControls.Item(3).Checked
            $proof[$stem].date=$doc.ContentControls.Item(4).Range.Text
            $proof[$stem].destination=$doc.ContentControls.Item(5).Range.Text
            $proof[$stem].pictures=$doc.ContentControls.Item(6).Range.InlineShapes.Count
            $proof[$stem].rows=$doc.ContentControls.Item(7).RepeatingSectionItems.Count
            Save-Generated $doc $folder $stem
        } finally { $doc.Close(0) }
    }
}

function Test-PolicyTemplate($word,$folder,$proof) {
    $word.AutomationSecurity=3
    $path=Join-Path $folder "template.dotx"
    $prior=$word.DisplayAlerts
    $word.DisplayAlerts=-1
    $template=$word.Documents.Add($path,$false,0,$false)
    try {
        $proof.templateCount=$template.ContentControls.Count
        $proof.templateProtection=$template.ProtectionType
        $payload=[xml]$template.WordOpenXML
        $proof.templateVersion=$payload.SelectSingleNode("//*[local-name()='property' and @name='FumitsugiTemplateVersion']").InnerText
        $template.ContentControls.Item(1).Range.Text="独立した申請書"
        $proof.templateEdited=$template.ContentControls.Item(1).Range.Text
    } finally { $template.Close(0) }
    $second=$word.Documents.Add($path,$false,0,$false)
    try {
        $proof.secondWaiting=$second.ContentControls.Item(1).ShowingPlaceholderText
    } finally { $second.Close(0); Set-SyntheticAlerts $word $prior }
    $doc=Open-Generated $word (Join-Path $folder "instance.docx")
    try {
        $proof.waiting=$doc.ContentControls.Item(1).ShowingPlaceholderText
        $doc.ContentControls.Item(1).Range.Text="申請者丙"
        $doc.ContentControls.Item(4).Range.Text="2026-12-31"
        $proof.instanceProtection=$doc.ProtectionType
        Save-Generated $doc $folder "instance"
    } finally { $doc.Close(0) }
    foreach ($stem in @("readonly","comments","tracked")) {
        $doc=Open-Generated $word (Join-Path $folder ($stem+".docx"))
        try {
            $proof[$stem]=@{protection=$doc.ProtectionType;changes=$doc.Revisions.Count;comments=$doc.Comments.Count}
            if ($stem -eq "readonly") {
                $proof.readonly.exceptions=$doc.Paragraphs.Item(2).Range.Editors.Count
                $proof.readonly.protected=$doc.Paragraphs.Item(1).Range.Editors.Count
                $doc.Paragraphs.Item(2).Range.Characters.Item(1).Text="新"
                Save-Generated $doc $folder $stem
            }
        } finally { $doc.Close(0) }
    }
}

function Test-PolicyLetters($word,$folder,$proof) {
    foreach ($stem in @("mail-template","mail-letter","mail-label","mail-envelope")) {
        $doc=Open-Generated $word (Join-Path $folder ($stem+".docx"))
        try {
            $doc.Repaginate()
            $proof[$stem]=@{pages=$doc.ComputeStatistics(2);size=@($doc.PageSetup.PageWidth,$doc.PageSetup.PageHeight);fields=$doc.Fields.Count;state=$doc.MailMerge.State;rows=@()}
            foreach ($p in $doc.Paragraphs) {
                $proof[$stem].rows+=,@($p.Range.Information(3),$p.Range.Text.Trim())
            }
            if ($stem -eq "mail-template") {
                $proof.fields=@()
                foreach ($f in $doc.Fields) { $proof.fields+=@($f.Code.Text.Trim()) }
                $r=$doc.Paragraphs.Item(4).Range
                $r.Characters.Item(1).Text="研"
                $r.Characters.Item(2).Text="修"
            } else {
                $r=$doc.Paragraphs.Item(2).Range
                $r.Characters.Item(3).Text="夏"
            }
            $proof[$stem].revised=$r.Text.Trim()
            Save-Generated $doc $folder $stem
        } finally { $doc.Close(0) }
    }
}

function Test-PolicyFonts($word,$folder,$proof) {
    $doc=Open-Generated $word (Join-Path $folder "fonts.docx")
    try {
        $r=$doc.Paragraphs.Item(2).Range.Characters.Item(1)
        $proof.character=@($r.Font.NameFarEast,$r.Font.NameAscii,$r.Font.Size,$r.Font.Bold,$r.Font.Italic,$r.Font.Underline,$r.Font.StrikeThrough,$r.Font.Superscript,$r.Font.Spacing,$r.HighlightColorIndex)
        $p=$r.ParagraphFormat
        $proof.paragraph=@($p.Alignment,$p.LeftIndent,$p.FirstLineIndent,$p.RightIndent,$p.SpaceBefore,$p.SpaceAfter,$p.LineSpacing,$p.TabStops.Count)
        $proof.styles=@($doc.Paragraphs.Item(1).Range.Style.NameLocal,$doc.Paragraphs.Item(3).Range.Style.NameLocal)
        $proof.sizes=@()
        foreach ($size in @(16,18)) {
            if ($size -eq 18) { $doc.Styles.Item(-2).Font.Size=18 }
            $proof.sizes+=,@($doc.Paragraphs.Item(1).Range.Characters.Item(1).Font.Size,$doc.Paragraphs.Item(3).Range.Characters.Item(1).Font.Size)
        }
        $r.Font.Size=14
        $r.ParagraphFormat.SpaceAfter=12
        $proof.revisedFormat=@($r.Font.Size,$r.ParagraphFormat.SpaceAfter)
        Save-Generated $doc $folder "fonts"
    } finally { $doc.Close(0) }
}

function Test-PolicyLayout($word,$folder,$proof) {
    $doc=Open-Generated $word (Join-Path $folder "section.docx")
    try {
        $s=$doc.Sections.Item(2)
        $r=$s.Headers.Item(1).Range
        $f=$doc.Paragraphs.Item(3).Range.ParagraphFormat
        $proof.pageSetup=@($s.PageSetup.TopMargin,$r.Text.Trim(),$f.KeepTogether)
        $s.PageSetup.TopMargin=$word.CentimetersToPoints(2.7)
        $r.Characters.Item(1).Text="旅"
        $r.Characters.Item(2).Text="費"
        $f.KeepTogether=-1
        $doc.Repaginate()
        $proof.pageSetup+=@($s.PageSetup.TopMargin,$r.Text.Trim(),$f.KeepTogether,$doc.ComputeStatistics(2))
        Save-Generated $doc $folder "section"
    } finally { $doc.Close(0) }

    $doc=Open-Generated $word (Join-Path $folder "japanese.docx")
    try {
        $p=$doc.Paragraphs.Item(2).Range.ParagraphFormat
        $e=$doc.Paragraphs.Item(5).Range.Characters.Item(1).Font
        $proof.spacing=@($p.AddSpaceBetweenFarEastAndAlpha,$e.EmphasisMark)
        $p.AddSpaceBetweenFarEastAndAlpha=0
        $e.EmphasisMark=1
        $doc.Repaginate()
        $proof.spacing+=@($p.AddSpaceBetweenFarEastAndAlpha,$e.EmphasisMark,$doc.ComputeStatistics(2))
        Save-Generated $doc $folder "japanese"
    } finally { $doc.Close(0) }
}

function Test-WordFeatures($word,$folder,$proof) {
    Test-PolicyFonts $word $folder $proof
    Test-PolicyOutline $word $folder $proof
    Test-PolicyForm $word $folder $proof
    Test-PolicyImages $word $folder $proof
    Test-PolicyShapes $word $folder $proof
    Test-PolicyChart $word $folder $proof
    Test-PolicyArt $word $folder $proof
    Test-PolicyChanges $word $folder $proof
    Test-PolicyNotes $word $folder $proof
    Test-PolicyCitation $word $folder $proof
    Test-PolicyMath $word $folder $proof
    Test-PolicyText $word $folder $proof
    Test-PolicyControls $word $folder $proof
    Test-PolicyTemplate $word $folder $proof
    Test-PolicyLetters $word $folder $proof
    Test-PolicyLayout $word $folder $proof
}
