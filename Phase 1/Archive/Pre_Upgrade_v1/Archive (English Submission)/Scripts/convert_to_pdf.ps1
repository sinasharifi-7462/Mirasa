$word = New-Object -ComObject Word.Application
$word.Visible = $false
$docPath = (Resolve-Path "Smart_Active_Damper_Proposal_Ph1.docx").Path
$pdfPath = [System.IO.Path]::ChangeExtension($docPath, ".pdf")
$doc = $word.Documents.Open($docPath)
$doc.SaveAs([ref]$pdfPath, [ref]17) # wdFormatPDF = 17
$pageCount = $doc.ComputeStatistics(2) # wdStatisticPages = 2
$doc.Close()
$word.Quit()
Write-Host "Exported to PDF. Word page count: $pageCount"
