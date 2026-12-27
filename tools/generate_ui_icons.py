#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Christmas Mystery: The Last Midnight — UI Pixel-Art Icon Generator
Saf Python (zlib, struct, os). Harici kutuphane gerektirmez.
game/images/ui/ altina 9 adet seffaf RGBA pixel-art UI ikonu uretir.
"""

import os
import struct
import zlib

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UI_DIR = os.path.join(ROOT_DIR, "game", "images", "ui")


def hex_rgba(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


class PixelGrid:
    def __init__(self, w, h):
        self.w = w
        self.h = h
        self.px = [[0, 0, 0, 0] for _ in range(w * h)]

    def put(self, x, y, col):
        ix, iy = int(x), int(y)
        if 0 <= ix < self.w and 0 <= iy < self.h:
            self.px[iy * self.w + ix] = [col[0], col[1], col[2], col[3]]

    def rect(self, x0, y0, x1, y1, col):
        for y in range(int(y0), int(y1) + 1):
            for x in range(int(x0), int(x1) + 1):
                self.put(x, y, col)

    def draw_pattern(self, lines, palette, ox=0, oy=0):
        for y, row in enumerate(lines):
            for x, ch in enumerate(row):
                if ch in palette:
                    self.put(ox + x, oy + y, palette[ch])

    def save_png(self, path, scale=2):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        out_w = self.w * scale
        out_h = self.h * scale
        raw = bytearray()
        for y in range(self.h):
            row = bytearray(1 + out_w * 4)
            row[0] = 0
            pos = 1
            base = y * self.w
            for x in range(self.w):
                r, g, b, a = self.px[base + x]
                for _ in range(scale):
                    row[pos] = r
                    row[pos + 1] = g
                    row[pos + 2] = b
                    row[pos + 3] = a
                    pos += 4
            for _ in range(scale):
                raw.extend(row)

        def chunk(tag, data):
            return (
                struct.pack("!I", len(data))
                + tag
                + data
                + struct.pack("!I", zlib.crc32(tag + data) & 0xFFFFFFFF)
            )

        ihdr = struct.pack("!IIBBBBB", out_w, out_h, 8, 6, 0, 0, 0)
        idat = zlib.compress(bytes(raw), 9)
        png = (
            b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", idat)
            + chunk(b"IEND", b"")
        )
        with open(path, "wb") as f:
            f.write(png)
        print(f"Generated {os.path.relpath(path, ROOT_DIR)} ({out_w}x{out_h})")


# UI Palette (matching reference UI screenshot)
DARK = hex_rgba("#120C16")
RED_D = hex_rgba("#7C1B2D")
RED_M = hex_rgba("#B83248")
RED_H = hex_rgba("#E05A70")

GOLD_D = hex_rgba("#9A6C38")
GOLD_M = hex_rgba("#C89B6E")
GOLD_B = hex_rgba("#E8B86D")
GOLD_H = hex_rgba("#FFF0C2")

CREAM_D = hex_rgba("#B59E82")
CREAM_M = hex_rgba("#DFCBB0")
CREAM_H = hex_rgba("#F6EBDA")


def gen_icon_snowflake():
    """36x36 (18x18 -> 2x) koyu kirmizi/bordo pixel-art kar tanesi."""
    g = PixelGrid(18, 18)
    pat = [
        "........H.........",
        "......M.R.M.......",
        "..M....RHR....M...",
        "..R.M...R...M.R...",
        "...RR..DRD..RR....",
        "....MR..R..RM.....",
        ".M...R.MRM.R...M..",
        "..R...RRHRR...R...",
        "HRRRDRRHHHRRDRRRH.",
        "..R...RRHRR...R...",
        ".M...R.MRM.R...M..",
        "....MR..R..RM.....",
        "...RR..DRD..RR....",
        "..R.M...R...M.R...",
        "..M....RHR....M...",
        "......M.R.M.......",
        "........H.........",
        "..................",
    ]
    g.draw_pattern(pat, {"D": RED_D, "M": RED_M, "R": RED_M, "H": RED_H})
    g.save_png(os.path.join(UI_DIR, "icon_snowflake.png"), scale=2)


def gen_icon_moon():
    """32x32 (16x16 -> 2x) sicak altin pixel-art hilal ay."""
    g = PixelGrid(16, 16)
    pat = [
        "................",
        "......DDD.......",
        "....DDGHGG......",
        "...DGHBGGD......",
        "..DGHBGD........",
        "..GHBGD.........",
        ".DGHBD..........",
        ".DGHBD..........",
        ".DGHBD..........",
        ".DGHBD..........",
        "..GHBGD.........",
        "..DGHBGD....D...",
        "...DGHBGGDDGGD..",
        "....DDGHBBGGD...",
        "......DDDDDD....",
        "................",
    ]
    g.draw_pattern(pat, {"D": GOLD_D, "G": GOLD_B, "B": GOLD_M, "H": GOLD_H})
    g.save_png(os.path.join(UI_DIR, "icon_moon.png"), scale=2)


def gen_icon_mansion_crest():
    """220x40 (110x20 -> 2x) bakir-altin malikane silueti, cam agaclari ve sus cizgisi."""
    g = PixelGrid(110, 20)
    COPPER_D = hex_rgba("#6E4438")
    COPPER_M = hex_rgba("#A86C54")
    COPPER_H = hex_rgba("#D4A17A")
    ROOF_R = hex_rgba("#7C2232")
    WIN_G = hex_rgba("#F5D08A")
    WIN_H = hex_rgba("#FFF5CF")

    # Alt ince bakir-altin sus cizgisi ve yan elmas uclari
    g.rect(4, 17, 105, 17, GOLD_M)
    g.rect(18, 18, 91, 18, COPPER_D)
    for ex in (2, 107):
        g.put(ex, 17, GOLD_B)
        g.put(ex + (1 if ex < 50 else -1), 16, GOLD_M)
        g.put(ex + (1 if ex < 50 else -1), 18, GOLD_M)
    for dx in (24, 85):
        g.put(dx, 16, GOLD_B)
        g.put(dx, 18, GOLD_B)

    # Kucuk cam agaclari (malikanenin solunda ve saginda 2'ser adet)
    def small_pine(cx, h, base_y=16):
        g.put(cx, base_y, COPPER_D)
        for dy in range(1, h):
            w = 1 + (dy // 2)
            y = base_y - h + dy
            col = COPPER_M if dy % 2 else ROOF_R
            g.rect(cx - w, y, cx + w, y, col)
        g.put(cx, base_y - h, COPPER_H)

    small_pine(28, 7)
    small_pine(36, 10)
    small_pine(73, 10)
    small_pine(81, 7)

    # Ortada gotik malikane silueti (x=42..67)
    # Yan kanatlar
    g.rect(42, 9, 67, 16, COPPER_D)
    g.rect(43, 10, 66, 16, COPPER_M)
    # Orta yuksek cati ve kule
    g.rect(49, 6, 60, 16, COPPER_D)
    g.rect(50, 7, 59, 16, COPPER_M)
    # Ucgen cati
    for step in range(5):
        g.rect(50 + step, 6 - step, 59 - step, 6 - step, ROOF_R)
        g.put(50 + step, 6 - step, COPPER_H)
        g.put(59 - step, 6 - step, COPPER_H)
    g.put(54, 1, GOLD_B)
    g.put(55, 1, GOLD_B)
    # Yan kucuk cati egimleri ve bacalar
    for sx0, sx1 in ((41, 49), (60, 68)):
        g.rect(sx0, 8, sx1, 9, ROOF_R)
        g.rect(sx0 + 1, 7, sx1 - 1, 7, COPPER_H)
    g.rect(45, 4, 46, 7, COPPER_D)
    g.rect(63, 4, 64, 7, COPPER_D)

    # Sicak parlayan minik pencereler
    for wx, wy in ((45, 11), (45, 14), (52, 8), (57, 8), (52, 11), (57, 11), (64, 11), (64, 14)):
        g.put(wx, wy, WIN_G)
        g.put(wx, wy - 1 if wy > 10 else wy, WIN_H if wx in (52, 57) else WIN_G)
    # Ana giris kapisi
    g.rect(54, 13, 55, 16, DARK)
    g.put(54, 13, WIN_G)
    g.put(55, 13, WIN_G)

    g.save_png(os.path.join(UI_DIR, "icon_mansion_crest.png"), scale=2)


def gen_icon_magnifier():
    """38x38 (19x19 -> 2x) bakir-kirmizi mercekli pixel-art buyutec."""
    g = PixelGrid(19, 19)
    RIM_D = hex_rgba("#6E2428")
    RIM_M = hex_rgba("#B84A42")
    RIM_H = hex_rgba("#E38C74")
    GLASS_D = hex_rgba("#1A1828")
    GLASS_M = hex_rgba("#382C42")
    GLASS_H = hex_rgba("#F2D8D5")
    HANDLE_D = hex_rgba("#4A251D")
    HANDLE_M = hex_rgba("#8C4838")

    pat = [
        "...................",
        ".......DDDDD.......",
        ".....DDHHMRRDD.....",
        "....DHMGGGGMRRD....",
        "...DHMGGHHGGMRRD...",
        "...DMGGHGGGGGMRD...",
        "..DHMGGGGGMMGGMRD..",
        "..DMGGGGGGMMGGMRD..",
        "..DMGGGGGGGGGGMRD..",
        "...DMGGGGGGGGMRD...",
        "...DRMMGGGGMMRRD...",
        "....DRRMMMMRRRD....",
        "....DHKDRRRRRD.....",
        "...DHKHD.DDD.......",
        "..DHKHD............",
        ".DHKHD.............",
        ".DKHD..............",
        "..DD...............",
        "...................",
    ]
    g.draw_pattern(
        pat,
        {
            "D": DARK,
            "R": RIM_D,
            "M": RIM_M,
            "H": RIM_H,
            "G": GLASS_D,
            "K": HANDLE_M,
        },
    )
    # Mercek ici yumusak parlama ve cam derinligi
    g.put(8, 4, GLASS_H)
    g.put(9, 4, GLASS_H)
    g.put(7, 5, GLASS_H)
    g.put(10, 6, GLASS_M)
    g.put(11, 6, GLASS_M)
    g.put(10, 7, GLASS_M)
    g.put(11, 7, GLASS_M)
    g.put(3, 15, HANDLE_D)
    g.put(2, 16, HANDLE_D)
    g.save_png(os.path.join(UI_DIR, "icon_magnifier.png"), scale=2)


def gen_icon_pin():
    """18x18 (9x9 -> 2x) altin konum ikonu."""
    g = PixelGrid(9, 9)
    pat = [
        "..DHHHD..",
        ".DHGGHGD.",
        ".DGDDGGD.",
        ".DGDDGGD.",
        "..DGGGD..",
        "..DGGGD..",
        "...DGD...",
        "....D....",
        ".........",
    ]
    g.draw_pattern(pat, {"D": GOLD_D, "G": GOLD_B, "H": GOLD_H})
    g.save_png(os.path.join(UI_DIR, "icon_pin.png"), scale=2)


def gen_icon_sofa():
    """22x18 (11x9 -> 2x) salon koltuk ikonu."""
    g = PixelGrid(11, 9)
    pat = [
        "...........",
        "..HHHHHHH..",
        ".HCCCCCCCH.",
        "DHCCCCCCCHD",
        "DHDDDDDDDHD",
        "DCCCCCCCCCD",
        "DCCCCCCCCCD",
        ".DD.....DD.",
        "...........",
    ]
    g.draw_pattern(pat, {"D": CREAM_D, "C": CREAM_M, "H": CREAM_H})
    g.save_png(os.path.join(UI_DIR, "icon_sofa.png"), scale=2)


def gen_icon_book():
    """22x18 (11x9 -> 2x) kutuphane acik kitap ikonu."""
    g = PixelGrid(11, 9)
    pat = [
        "...........",
        ".HHHH.HHHH.",
        "HCDCHDHCDCH",
        "HCCCHDHCCCH",
        "HCDCHDHCDCH",
        "HCCCHDHCCCH",
        "HCCCCHCCCCH",
        ".DDDD.DDDD.",
        "...........",
    ]
    g.draw_pattern(pat, {"D": CREAM_D, "C": CREAM_M, "H": CREAM_H})
    g.save_png(os.path.join(UI_DIR, "icon_book.png"), scale=2)


def gen_icon_tree():
    """22x18 (11x9 -> 2x) bahce cam agaci / cesme ikonu."""
    g = PixelGrid(11, 9)
    pat = [
        ".....H.....",
        "....HCH....",
        "...HCCCH...",
        "....HCH....",
        "..HCCCCCH..",
        ".HCCCCCCCH.",
        "....DCD....",
        "...DDDDD...",
        "...........",
    ]
    g.draw_pattern(pat, {"D": CREAM_D, "C": CREAM_M, "H": CREAM_H})
    g.save_png(os.path.join(UI_DIR, "icon_tree.png"), scale=2)


def gen_icon_desk():
    """22x18 (11x9 -> 2x) calisma odasi masa + tuy kalem/lamba ikonu."""
    g = PixelGrid(11, 9)
    pat = [
        "........H..",
        ".......HC..",
        "..HH..HC...",
        ".HHHHHHHHH.",
        ".DCCCCCCCD.",
        ".DCHDDDHCD.",
        ".DCC...CCD.",
        ".DD.....DD.",
        "...........",
    ]
    g.draw_pattern(pat, {"D": CREAM_D, "C": CREAM_M, "H": CREAM_H})
    g.save_png(os.path.join(UI_DIR, "icon_desk.png"), scale=2)


def main():
    gen_icon_snowflake()
    gen_icon_moon()
    gen_icon_mansion_crest()
    gen_icon_magnifier()
    gen_icon_pin()
    gen_icon_sofa()
    gen_icon_desk()
    gen_icon_book()
    gen_icon_tree()
    print("All 9 UI pixel-art icons generated successfully.")


if __name__ == "__main__":
    main()
