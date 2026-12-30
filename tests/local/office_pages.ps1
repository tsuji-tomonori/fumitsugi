function Test-PolicyPages($word,$folder,$proof) {
    Add-Type -AssemblyName System.Drawing
    foreach ($name in @("japanese","section","form")) {
        if (-not (Test-Path (Join-Path $folder ($name+".docx")))) { continue }
        $doc=Open-Synthetic $word (Join-Path $folder ($name+".docx")) "Word"
        try {
            $doc.Repaginate()
            $proof[$name+"Font"]=$doc.Paragraphs.Item(1).Range.Characters.Item(1).Font.NameFarEast
            $proof[$name+"Layout"]=@($doc.Sections.Count,$doc.Tables.Count,$doc.InlineShapes.Count)
            $proof[$name]=@()
            $pages=$doc.Windows.Item(1).Panes.Item(1).Pages
            for($i=1;$i -le $pages.Count;$i++) {
                $page=$pages.Item($i)
                $data=$page.EnhMetaFileBits
                $stream=[IO.MemoryStream]::new([byte[]]$data)
                $meta=[Drawing.Imaging.Metafile]::new($stream)
                $size=$meta.PhysicalDimension
                $proof[$name]+=,@($size.Width,$size.Height,$data.Length)
                $width=[int][math]::Round($size.Width*144/2540)
                $height=[int][math]::Round($size.Height*144/2540)
                $image=[Drawing.Bitmap]::new($width,$height)
                $image.SetResolution(144,144)
                $graphics=[Drawing.Graphics]::FromImage($image)
                try {
                    $graphics.Clear([Drawing.Color]::White)
                    $graphics.DrawImage($meta,0,0,$width,$height)
                    $image.Save((Join-Path $folder ("$name-$i.png")),[Drawing.Imaging.ImageFormat]::Png)
                } finally {
                    $graphics.Dispose()
                    $image.Dispose()
                    $meta.Dispose()
                    $stream.Dispose()
                }
            }
        } finally { $doc.Close(0) }
    }
}
