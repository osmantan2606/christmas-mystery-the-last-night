# Import all real high-res backgrounds (1280x720 PNG), transparent clues (256x256 RGBA PNG),
# and transparent character sprites (720x960 RGBA PNG).
# Preserves char_devin.png and never touches any .rpy file.

param(
    [string]$SrcDir1 = "C:\Users\osman\.gemini\antigravity\brain\e4359a18-1e45-4460-82d3-a5f7a3e2e58c\scratch\real_assets",
    [string]$SrcDir2 = "C:\Users\osman\.gemini\antigravity\brain\e4359a18-1e45-4460-82d3-a5f7a3e2e58c\scratch\real_assets2",
    [string]$SrcDir3 = "C:\Users\osman\.gemini\antigravity\brain\e4359a18-1e45-4460-82d3-a5f7a3e2e58c\scratch\real_assets3",
    [string]$GameImgDir = "C:\Users\osman\.gemini\antigravity\scratch\ChristmasMystery\game\images"
)

Add-Type -AssemblyName System.Drawing

$csharpCode = @"
using System;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;

public static class RealAssetImporter
{
    public static void ResizeBackground(string srcPath, string dstPath, int targetW, int targetH)
    {
        using (var src = new Bitmap(srcPath))
        using (var dst = new Bitmap(targetW, targetH, PixelFormat.Format32bppArgb))
        using (var g = Graphics.FromImage(dst))
        {
            g.CompositingMode = CompositingMode.SourceCopy;
            g.CompositingQuality = CompositingQuality.HighQuality;
            g.InterpolationMode = InterpolationMode.HighQualityBicubic;
            g.SmoothingMode = SmoothingMode.HighQuality;
            g.PixelOffsetMode = PixelOffsetMode.HighQuality;

            using (var attrs = new ImageAttributes())
            {
                attrs.SetWrapMode(WrapMode.TileFlipXY);
                g.DrawImage(src, new Rectangle(0, 0, targetW, targetH), 0, 0, src.Width, src.Height, GraphicsUnit.Pixel, attrs);
            }
            dst.Save(dstPath, ImageFormat.Png);
        }
    }

    public static void ImportTransparentClue(string srcPath, string dstPath, int size, int borderThreshold, bool clearLargePureBlackHoles, int holeMinPixels)
    {
        using (var orig = new Bitmap(srcPath))
        using (var bmp = new Bitmap(orig.Width, orig.Height, PixelFormat.Format32bppArgb))
        {
            using (var g0 = Graphics.FromImage(bmp))
            {
                g0.DrawImage(orig, 0, 0, orig.Width, orig.Height);
            }

            int w = bmp.Width;
            int h = bmp.Height;
            var rect = new Rectangle(0, 0, w, h);
            var data = bmp.LockBits(rect, ImageLockMode.ReadWrite, PixelFormat.Format32bppArgb);
            int stride = data.Stride;
            byte[] buf = new byte[stride * h];
            Marshal.Copy(data.Scan0, buf, 0, buf.Length);

            bool[] isBg = new bool[w * h];
            var q = new Queue<int>(w * 4);

            Func<int, int, int> maxRGB = (px, py) =>
            {
                int off = py * stride + px * 4;
                byte b = buf[off];
                byte g = buf[off + 1];
                byte r = buf[off + 2];
                int m = r > g ? r : g;
                return m > b ? m : b;
            };

            Action<int, int> trySeed = (px, py) =>
            {
                int idx = py * w + px;
                if (!isBg[idx] && maxRGB(px, py) <= borderThreshold)
                {
                    isBg[idx] = true;
                    q.Enqueue(idx);
                }
            };

            for (int x = 0; x < w; x++) { trySeed(x, 0); trySeed(x, h - 1); }
            for (int y = 1; y < h - 1; y++) { trySeed(0, y); trySeed(w - 1, y); }

            while (q.Count > 0)
            {
                int cur = q.Dequeue();
                int cx = cur % w;
                int cy = cur / w;

                if (cx > 0) { int ni = cur - 1; if (!isBg[ni] && maxRGB(cx - 1, cy) <= borderThreshold) { isBg[ni] = true; q.Enqueue(ni); } }
                if (cx + 1 < w) { int ni = cur + 1; if (!isBg[ni] && maxRGB(cx + 1, cy) <= borderThreshold) { isBg[ni] = true; q.Enqueue(ni); } }
                if (cy > 0) { int ni = cur - w; if (!isBg[ni] && maxRGB(cx, cy - 1) <= borderThreshold) { isBg[ni] = true; q.Enqueue(ni); } }
                if (cy + 1 < h) { int ni = cur + w; if (!isBg[ni] && maxRGB(cx, cy + 1) <= borderThreshold) { isBg[ni] = true; q.Enqueue(ni); } }
            }

            if (clearLargePureBlackHoles)
            {
                bool[] vis = new bool[w * h];
                var comp = new List<int>();
                var hq = new Queue<int>();
                for (int y = 1; y < h - 1; y++)
                {
                    for (int x = 1; x < w - 1; x++)
                    {
                        int idx = y * w + x;
                        if (isBg[idx] || vis[idx] || maxRGB(x, y) > 6) continue;
                        comp.Clear();
                        vis[idx] = true;
                        hq.Enqueue(idx);
                        while (hq.Count > 0)
                        {
                            int cur = hq.Dequeue();
                            comp.Add(cur);
                            int cx = cur % w;
                            int cy = cur / w;
                            int[] nbs = new int[] {
                                cx > 0 ? cur - 1 : -1,
                                cx + 1 < w ? cur + 1 : -1,
                                cy > 0 ? cur - w : -1,
                                cy + 1 < h ? cur + w : -1
                            };
                            for (int k = 0; k < 4; k++)
                            {
                                int ni = nbs[k];
                                if (ni >= 0 && !isBg[ni] && !vis[ni] && maxRGB(ni % w, ni / w) <= 6)
                                {
                                    vis[ni] = true;
                                    hq.Enqueue(ni);
                                }
                            }
                        }
                        if (comp.Count >= holeMinPixels)
                        {
                            foreach (int ci in comp) isBg[ci] = true;
                        }
                    }
                }
            }

            int minX = w, minY = h, maxX = -1, maxY = -1;
            for (int y = 0; y < h; y++)
            {
                int rowOff = y * stride;
                int rowIdx = y * w;
                for (int x = 0; x < w; x++)
                {
                    int off = rowOff + x * 4;
                    if (isBg[rowIdx + x])
                    {
                        buf[off] = 0; buf[off + 1] = 0; buf[off + 2] = 0; buf[off + 3] = 0;
                    }
                    else
                    {
                        buf[off + 3] = 255;
                        if (x < minX) minX = x;
                        if (x > maxX) maxX = x;
                        if (y < minY) minY = y;
                        if (y > maxY) maxY = y;
                    }
                }
            }

            Marshal.Copy(buf, 0, data.Scan0, buf.Length);
            bmp.UnlockBits(data);

            if (maxX < minX || maxY < minY) { minX = 0; minY = 0; maxX = w - 1; maxY = h - 1; }
            int bw = maxX - minX + 1;
            int bh = maxY - minY + 1;

            int pad = 10;
            int avail = size - pad * 2;
            double scale = Math.Min((double)avail / bw, (double)avail / bh);
            int dw = Math.Max(1, (int)Math.Round(bw * scale));
            int dh = Math.Max(1, (int)Math.Round(bh * scale));
            int dx = (size - dw) / 2;
            int dy = (size - dh) / 2;

            using (var cropped = new Bitmap(bw, bh, PixelFormat.Format32bppArgb))
            {
                using (var gc = Graphics.FromImage(cropped))
                {
                    gc.CompositingMode = CompositingMode.SourceCopy;
                    gc.DrawImage(bmp, new Rectangle(0, 0, bw, bh), new Rectangle(minX, minY, bw, bh), GraphicsUnit.Pixel);
                }

                using (var finalBmp = new Bitmap(size, size, PixelFormat.Format32bppArgb))
                using (var gf = Graphics.FromImage(finalBmp))
                {
                    gf.Clear(Color.Transparent);
                    gf.CompositingMode = CompositingMode.SourceOver;
                    gf.CompositingQuality = CompositingQuality.HighQuality;
                    gf.InterpolationMode = InterpolationMode.HighQualityBicubic;
                    gf.SmoothingMode = SmoothingMode.HighQuality;
                    gf.PixelOffsetMode = PixelOffsetMode.HighQuality;

                    gf.DrawImage(cropped, new Rectangle(dx, dy, dw, dh), new Rectangle(0, 0, bw, bh), GraphicsUnit.Pixel);
                    finalBmp.Save(dstPath, ImageFormat.Png);
                }
            }
        }
    }
}
"@

if (-not ([System.Management.Automation.PSTypeName]'RealAssetImporter').Type) {
    Add-Type -TypeDefinition $csharpCode -ReferencedAssemblies System.Drawing
}

$bgOut = Join-Path $GameImgDir "bg"
$charOut = Join-Path $GameImgDir "chars"
$clueOut = Join-Path $GameImgDir "clues"
New-Item -ItemType Directory -Force -Path $bgOut, $charOut, $clueOut | Out-Null

# 1. Preserve previous textless snowy manor + Devin image as bg_giris.png
$girisSrc = Join-Path $SrcDir1 "bg_menu.jpg"
$girisDst = Join-Path $bgOut "bg_giris.png"
if (Test-Path $girisSrc) {
    [RealAssetImporter]::ResizeBackground($girisSrc, $girisDst, 1280, 720)
    Write-Output "Imported BG:   bg_giris.png (1280x720 from textless manor+Devin)"
} elseif (Test-Path (Join-Path $bgOut "bg_menu.png")) {
    Copy-Item (Join-Path $bgOut "bg_menu.png") $girisDst -Force
    Write-Output "Copied BG:     bg_giris.png (from previous bg_menu.png)"
}

# 2. Import 3 new real backgrounds (1280x720 PNG)
$newBgs = @(
    @{ Src = (Join-Path $SrcDir2 "bg_menu_new.jpg");      Dst = "bg_menu.png" },
    @{ Src = (Join-Path $SrcDir2 "bg_bahce_new.jpg");     Dst = "bg_bahce.png" },
    @{ Src = (Join-Path $SrcDir2 "bg_kutuphane_new.jpg"); Dst = "bg_kutuphane.png" }
)
foreach ($item in $newBgs) {
    $dp = Join-Path $bgOut $item.Dst
    [RealAssetImporter]::ResizeBackground($item.Src, $dp, 1280, 720)
    Write-Output "Imported BG:   $($item.Dst) (1280x720)"
}

# 3. Import 5 new transparent RGBA suspect sprites (720x960 Format32bppArgb, lossless copy preserving alpha)
$newChars = @(
    @{ Src = "char_samuel_new.png";   Dst = "char_samuel.png" },
    @{ Src = "char_victor_new.png";   Dst = "char_victor.png" },
    @{ Src = "char_eleanor_new.png";  Dst = "char_eleanor.png" },
    @{ Src = "char_edward_new.png";   Dst = "char_edward.png" },
    @{ Src = "char_margaret_new.png"; Dst = "char_margaret.png" }
)
foreach ($item in $newChars) {
    $sp = Join-Path $SrcDir2 $item.Src
    $dp = Join-Path $charOut $item.Dst
    Copy-Item $sp $dp -Force
    Write-Output "Imported CHAR: $($item.Dst) (native transparent RGBA PNG)"
}

# 4. Split study room (with Aaron's body) into bg_calisma.png and use clean bg_salon_bos.png temporarily as bg_salon.png
$calismaSrc = Join-Path $SrcDir1 "bg_salon.jpg"
$calismaDst = Join-Path $bgOut "bg_calisma.png"
if (Test-Path $calismaSrc) {
    [RealAssetImporter]::ResizeBackground($calismaSrc, $calismaDst, 1280, 720)
    Write-Output "Imported BG:   bg_calisma.png (1280x720 study with Aaron's body)"
} elseif (Test-Path (Join-Path $bgOut "bg_salon.png")) {
    Copy-Item (Join-Path $bgOut "bg_salon.png") $calismaDst -Force
    Write-Output "Copied BG:     bg_calisma.png (from previous bg_salon.png)"
}
$salonYeniSrc = Join-Path $SrcDir3 "salon_yeni.jpg"
if (Test-Path $salonYeniSrc) {
    [RealAssetImporter]::ResizeBackground($salonYeniSrc, (Join-Path $bgOut "bg_salon.png"), 1280, 720)
    Write-Output "Imported BG:   bg_salon.png (1280x720 real living room with Christmas tree & fireplace)"
} elseif (Test-Path (Join-Path $bgOut "bg_salon_bos.png")) {
    Copy-Item (Join-Path $bgOut "bg_salon_bos.png") (Join-Path $bgOut "bg_salon.png") -Force
    Write-Output "Updated BG:    bg_salon.png (fallback clean room)"
}

# 6. Import updated transparent Edward with silver key ring (720x960 RGBA)
$edwardKeysSrc = Join-Path $SrcDir3 "edward_keys.png"
if (Test-Path $edwardKeysSrc) {
    Copy-Item $edwardKeysSrc (Join-Path $charOut "char_edward.png") -Force
    Write-Output "Imported CHAR: char_edward.png (updated transparent RGBA with silver key ring)"
}

# 5. Import 2 new final screens (1280x720 PNG)
$newFinals = @(
    @{ Src = (Join-Path $SrcDir3 "final_dogru_v2.jpg");  Dst = "bg_final_dogru.png" },
    @{ Src = (Join-Path $SrcDir3 "final_yanlis_v2.jpg"); Dst = "bg_final_yanlis.png" }
)
foreach ($item in $newFinals) {
    if (Test-Path $item.Src) {
        $dp = Join-Path $bgOut $item.Dst
        [RealAssetImporter]::ResizeBackground($item.Src, $dp, 1280, 720)
        Write-Output "Imported BG:   $($item.Dst) (1280x720 new final art)"
    }
}
