# Extract real high-res pixel-art portrait for Detective Devin Vance (and optionally framed suspect sheets).
# By default ONLY extracts char_devin.png so the 5 transparent RGBA suspect sprites in game/images/chars/ are NEVER overwritten!
# Usage: powershell -ExecutionPolicy Bypass -File tools\extract_real_portraits.ps1

param(
    [string]$DevinSrc    = "C:\Users\osman\.gemini\antigravity\brain\e4359a18-1e45-4460-82d3-a5f7a3e2e58c\scratch\devin_sheet.jpg",
    [string]$MargaretSrc = "C:\Users\osman\.gemini\antigravity\brain\e4359a18-1e45-4460-82d3-a5f7a3e2e58c\scratch\margaret_sheet.jpg",
    [string]$EdwardSrc   = "C:\Users\osman\.gemini\antigravity\brain\e4359a18-1e45-4460-82d3-a5f7a3e2e58c\scratch\edward_sheet.jpg",
    [string]$EleanorSrc  = "C:\Users\osman\.gemini\antigravity\brain\e4359a18-1e45-4460-82d3-a5f7a3e2e58c\scratch\eleanor_sheet.jpg",
    [string]$VictorSrc   = "C:\Users\osman\.gemini\antigravity\brain\e4359a18-1e45-4460-82d3-a5f7a3e2e58c\scratch\victor_sheet.jpg",
    [string]$SamuelSrc   = "C:\Users\osman\.gemini\antigravity\brain\e4359a18-1e45-4460-82d3-a5f7a3e2e58c\scratch\samuel_sheet.jpg",
    [string]$OutDir      = "C:\Users\osman\.gemini\antigravity\scratch\ChristmasMystery\game\images\chars",
    [switch]$IncludeOldFramedSuspects
)

Add-Type -AssemblyName System.Drawing
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

function Export-Portrait {
    param(
        [string]$SrcPath,
        [string]$DstPath,
        [int]$CropX,
        [int]$CropY,
        [int]$CropW,
        [int]$CropH
    )

    if (-not (Test-Path $SrcPath)) {
        throw "Kaynak dosya bulunamadi: $SrcPath"
    }

    $src = [System.Drawing.Bitmap]::new($SrcPath)
    try {
        if ($CropX + $CropW -gt $src.Width)  { $CropW = $src.Width - $CropX }
        if ($CropY + $CropH -gt $src.Height) { $CropH = $src.Height - $CropY }

        $dst = [System.Drawing.Bitmap]::new($CropW, $CropH, [System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
        $g = [System.Drawing.Graphics]::FromImage($dst)
        try {
            $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::NearestNeighbor
            $g.PixelOffsetMode   = [System.Drawing.Drawing2D.PixelOffsetMode]::Half
            $g.CompositingMode   = [System.Drawing.Drawing2D.CompositingMode]::SourceCopy
            $srcRect = [System.Drawing.Rectangle]::new($CropX, $CropY, $CropW, $CropH)
            $dstRect = [System.Drawing.Rectangle]::new(0, 0, $CropW, $CropH)
            $g.DrawImage($src, $dstRect, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)
        } finally {
            $g.Dispose()
        }

        $dst.Save($DstPath, [System.Drawing.Imaging.ImageFormat]::Png)
        Write-Output "Saved: $DstPath ($($dst.Width)x$($dst.Height))"
        $dst.Dispose()
    } finally {
        $src.Dispose()
    }
}

# Detective Devin Vance (1536x1024): left portrait + gothic gold/bronze frame x=12..562 (551px), y=9..1009 (1001px)
Export-Portrait -SrcPath $DevinSrc -DstPath (Join-Path $OutDir "char_devin.png") -CropX 12 -CropY 9 -CropW 551 -CropH 1001

if ($IncludeOldFramedSuspects) {
    Export-Portrait -SrcPath $MargaretSrc -DstPath (Join-Path $OutDir "char_margaret.png") -CropX 7 -CropY 7 -CropW 391 -CropH 661
    Export-Portrait -SrcPath $EdwardSrc   -DstPath (Join-Path $OutDir "char_edward.png")   -CropX 7 -CropY 7 -CropW 392 -CropH 665
    Export-Portrait -SrcPath $EleanorSrc  -DstPath (Join-Path $OutDir "char_eleanor.png")  -CropX 8 -CropY 8 -CropW 392 -CropH 666
    Export-Portrait -SrcPath $VictorSrc   -DstPath (Join-Path $OutDir "char_victor.png")   -CropX 8 -CropY 7 -CropW 388 -CropH 671
    Export-Portrait -SrcPath $SamuelSrc   -DstPath (Join-Path $OutDir "char_samuel.png")   -CropX 8 -CropY 7 -CropW 387 -CropH 671
}
