#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Christmas Mystery: The Last Midnight — 16-bit Pixel Art Asset Generator
Saf Python (yalnizca standart kutuphane: math, os, random, struct, zlib).
Harici kutuphane (PIL/Pillow vb.) gerektirmez.

Uretilen dosyalar:
  - 6 arka plan (320x180 -> 4x nearest -> 1280x720 PNG)
  - 1 dedektif portresi: char_devin.png (96x144 -> 4x nearest -> 384x576 gotik cerceveli PNG)
    (5 gercek supheli portresi char_edward/eleanor/victor/samuel/margaret extract_real_portraits.ps1 ile yonetilir, dokunulmaz)
  - 5 ipucu ikonu (32x32 -> 8x nearest -> 256x256 seffaf RGBA PNG)
"""

import math
import os
import random
import struct
import sys
import zlib

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG_DIR = os.path.join(ROOT_DIR, "game", "images", "bg")
CHARS_DIR = os.path.join(ROOT_DIR, "game", "images", "chars")
CLUES_DIR = os.path.join(ROOT_DIR, "game", "images", "clues")

# 2x2 and 4x4 Bayer dithering matrices
BAYER4 = [
    [0, 8, 2, 10],
    [12, 4, 14, 6],
    [3, 11, 1, 9],
    [15, 7, 13, 5],
]


def hex_rgba(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def lerp_color(c1, c2, t):
    t = max(0.0, min(1.0, t))
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
        int(c1[3] + (c2[3] - c1[3]) * t),
    )


def blend_rgba(dst, src):
    sa = src[3] / 255.0
    if sa <= 0.0:
        return dst
    if sa >= 1.0:
        return src
    da = dst[3] / 255.0
    out_a = sa + da * (1.0 - sa)
    if out_a <= 0.0:
        return (0, 0, 0, 0)
    r = int((src[0] * sa + dst[0] * da * (1.0 - sa)) / out_a)
    g = int((src[1] * sa + dst[1] * da * (1.0 - sa)) / out_a)
    b = int((src[2] * sa + dst[2] * da * (1.0 - sa)) / out_a)
    return (min(255, r), min(255, g), min(255, b), min(255, int(out_a * 255)))


class Canvas:
    def __init__(self, w, h, bg=(0, 0, 0, 0)):
        self.w = w
        self.h = h
        self.pixels = [list(bg) for _ in range(w * h)]

    def in_bounds(self, x, y):
        return 0 <= x < self.w and 0 <= y < self.h

    def get(self, x, y):
        if not self.in_bounds(x, y):
            return (0, 0, 0, 0)
        return tuple(self.pixels[y * self.w + x])

    def put(self, x, y, col, blend=True):
        ix, iy = int(x), int(y)
        if not self.in_bounds(ix, iy):
            return
        idx = iy * self.w + ix
        if blend and col[3] < 255:
            res = blend_rgba(tuple(self.pixels[idx]), col)
            self.pixels[idx] = [res[0], res[1], res[2], res[3]]
        else:
            self.pixels[idx] = [col[0], col[1], col[2], col[3]]

    def rect(self, x0, y0, x1, y1, col, blend=True):
        x0, x1 = max(0, int(x0)), min(self.w - 1, int(x1))
        y0, y1 = max(0, int(y0)), min(self.h - 1, int(y1))
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.put(x, y, col, blend=blend)

    def rect_outline(self, x0, y0, x1, y1, col, t=1):
        for i in range(t):
            self.rect(x0 + i, y0 + i, x1 - i, y0 + i, col)
            self.rect(x0 + i, y1 - i, x1 - i, y1 - i, col)
            self.rect(x0 + i, y0 + i, x0 + i, y1 - i, col)
            self.rect(x1 - i, y0 + i, x1 - i, y1 - i, col)

    def grad_v(self, x0, y0, x1, y1, c_top, c_bot, dither=True):
        x0, x1 = max(0, int(x0)), min(self.w - 1, int(x1))
        y0, y1 = max(0, int(y0)), min(self.h - 1, int(y1))
        span = max(1, y1 - y0)
        for y in range(y0, y1 + 1):
            t = (y - y0) / span
            for x in range(x0, x1 + 1):
                if dither:
                    steps = 6
                    st = t * steps
                    i = int(st)
                    frac = st - i
                    thresh = (BAYER4[y & 3][x & 3] + 0.5) / 16.0
                    idx = min(steps, i + (1 if frac > thresh else 0))
                    col = lerp_color(c_top, c_bot, idx / steps)
                else:
                    col = lerp_color(c_top, c_bot, t)
                self.put(x, y, col)

    def ellipse(self, cx, cy, rx, ry, col, blend=True):
        if rx <= 0 or ry <= 0:
            return
        x0 = max(0, int(cx - rx - 1))
        x1 = min(self.w - 1, int(cx + rx + 1))
        y0 = max(0, int(cy - ry - 1))
        y1 = min(self.h - 1, int(cy + ry + 1))
        for y in range(y0, y1 + 1):
            dy = (y - cy) / ry
            for x in range(x0, x1 + 1):
                dx = (x - cx) / rx
                if dx * dx + dy * dy <= 1.0:
                    self.put(x, y, col, blend=blend)

    def circle(self, cx, cy, r, col, blend=True):
        self.ellipse(cx, cy, r, r, col, blend=blend)

    def ring(self, cx, cy, r_out, r_in, col):
        x0 = max(0, int(cx - r_out - 1))
        x1 = min(self.w - 1, int(cx + r_out + 1))
        y0 = max(0, int(cy - r_out - 1))
        y1 = min(self.h - 1, int(cy + r_out + 1))
        ro2 = r_out * r_out
        ri2 = r_in * r_in
        for y in range(y0, y1 + 1):
            dy = y - cy
            for x in range(x0, x1 + 1):
                dx = x - cx
                d2 = dx * dx + dy * dy
                if ri2 <= d2 <= ro2:
                    self.put(x, y, col)

    def line(self, x0, y0, x1, y1, col, thickness=1):
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        r = max(0, thickness // 2)
        while True:
            if thickness <= 1:
                self.put(x0, y0, col)
            else:
                self.rect(x0 - r, y0 - r, x0 + r, y0 + r, col)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def polygon(self, pts, col):
        if len(pts) < 3:
            return
        ys = [p[1] for p in pts]
        ymin = max(0, int(min(ys)))
        ymax = min(self.h - 1, int(max(ys)))
        n = len(pts)
        for y in range(ymin, ymax + 1):
            xs = []
            for i in range(n):
                x1, y1 = pts[i]
                x2, y2 = pts[(i + 1) % n]
                if (y1 <= y < y2) or (y2 <= y < y1):
                    t = (y - y1) / float(y2 - y1)
                    xs.append(x1 + t * (x2 - x1))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                xa = max(0, int(round(xs[i])))
                xb = min(self.w - 1, int(round(xs[i + 1])))
                for x in range(xa, xb + 1):
                    self.put(x, y, col)

    def radial_glow(self, cx, cy, radius, col, max_alpha=120, dither=True):
        x0 = max(0, int(cx - radius))
        x1 = min(self.w - 1, int(cx + radius))
        y0 = max(0, int(cy - radius))
        y1 = min(self.h - 1, int(cy + radius))
        r2 = float(radius * radius)
        for y in range(y0, y1 + 1):
            dy = y - cy
            for x in range(x0, x1 + 1):
                dx = x - cx
                d2 = dx * dx + dy * dy
                if d2 < r2:
                    f = 1.0 - math.sqrt(d2) / radius
                    f = f * f
                    if dither:
                        band = f * 4.0
                        bi = int(band)
                        bf = band - bi
                        th = (BAYER4[y & 3][x & 3] + 0.5) / 16.0
                        lvl = min(4, bi + (1 if bf > th else 0)) / 4.0
                    else:
                        lvl = f
                    a = int(max_alpha * lvl)
                    if a > 0:
                        self.put(x, y, (col[0], col[1], col[2], a), blend=True)

    def add_outline(self, outline_col=(14, 10, 18, 255)):
        """1px crisp dark pixel-art outline around non-transparent silhouette."""
        to_mark = []
        for y in range(self.h):
            for x in range(self.w):
                if self.pixels[y * self.w + x][3] == 0:
                    has_neighbor = False
                    for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                        if 0 <= nx < self.w and 0 <= ny < self.h:
                            if self.pixels[ny * self.w + nx][3] > 180:
                                has_neighbor = True
                                break
                    if has_neighbor:
                        to_mark.append((x, y))
        for x, y in to_mark:
            self.put(x, y, outline_col, blend=False)

    def save_png(self, path, scale=1):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        out_w = self.w * scale
        out_h = self.h * scale
        raw = bytearray()
        for y in range(self.h):
            row = bytearray(1 + out_w * 4)
            row[0] = 0  # PNG filter type None
            pos = 1
            base = y * self.w
            for x in range(self.w):
                r, g, b, a = self.pixels[base + x]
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


# =============================================================================
# ORTAK RENK PALETI
# =============================================================================
NAVY_DEEP = hex_rgba("#090D18")
NAVY_DARK = hex_rgba("#0D1321")
NAVY_MID = hex_rgba("#162138")
NAVY_LIGHT = hex_rgba("#233454")
BLUE_COLD = hex_rgba("#385178")
BLUE_ICE = hex_rgba("#6E8EB8")

SNOW_DARK = hex_rgba("#8DA4C2")
SNOW_MID = hex_rgba("#C2D2E6")
SNOW_BRIGHT = hex_rgba("#E8EEF5")
SNOW_PURE = hex_rgba("#F7FAFF")

WOOD_BLACK = hex_rgba("#1A100E")
WOOD_DARK = hex_rgba("#2A1A16")
WOOD_MID = hex_rgba("#3B2621")
WOOD_LIGHT = hex_rgba("#573930")
WOOD_HI = hex_rgba("#754E3E")

BORDO_DARK = hex_rgba("#3E0E1A")
BORDO_MID = hex_rgba("#6B1D2F")
BORDO_LIGHT = hex_rgba("#922940")
BORDO_HI = hex_rgba("#B83B54")

GOLD_DARK = hex_rgba("#8C5E26")
GOLD_MID = hex_rgba("#C99242")
GOLD_LIGHT = hex_rgba("#E8B86D")
GOLD_BRIGHT = hex_rgba("#F5D08A")
FLAME_CORE = hex_rgba("#FFF2C2")
FLAME_MID = hex_rgba("#F5A642")
FLAME_OUT = hex_rgba("#D15426")

PINE_DARK = hex_rgba("#0E201C")
PINE_MID = hex_rgba("#17362C")
PINE_LIGHT = hex_rgba("#265242")

STONE_DARK = hex_rgba("#1E222B")
STONE_MID = hex_rgba("#323846")
STONE_LIGHT = hex_rgba("#4C5466")

OUTLINE = hex_rgba("#0E0A12")


# =============================================================================
# ARKA PLAN YARDIMCILARI
# =============================================================================
def draw_snowflakes(c, seed, count=90, wind=0, max_y=180):
    rng = random.Random(seed)
    for _ in range(count):
        x = rng.randint(0, c.w - 1)
        y = rng.randint(0, max_y - 1)
        size = rng.choice([1, 1, 1, 2])
        col = rng.choice([SNOW_BRIGHT, SNOW_MID, SNOW_PURE])
        if size == 1:
            c.put(x, y, col)
            if wind:
                c.put(x + wind, y + 1, (col[0], col[1], col[2], 120))
        else:
            c.rect(x, y, x + 1, y + 1, col)


def draw_pine_tree(c, cx, base_y, h, w, snow=True):
    c.rect(cx - 2, base_y - 5, cx + 2, base_y, WOOD_DARK)
    tiers = 4
    for i in range(tiers):
        ty = base_y - 4 - int((h - 4) * (i + 1) / tiers)
        by = base_y - 4 - int((h - 4) * i / tiers) + 4
        tw = int(w * (1.0 - i * 0.20))
        pts = [(cx, ty), (cx - tw, by), (cx + tw, by)]
        c.polygon(pts, PINE_DARK)
        pts_l = [(cx, ty + 1), (cx - tw + 2, by - 1), (cx + 1, by - 1)]
        c.polygon(pts_l, PINE_MID)
        if snow:
            pts_s = [(cx, ty), (cx - max(2, tw // 2), ty + (by - ty) // 2), (cx + max(2, tw // 2), ty + (by - ty) // 2)]
            c.polygon(pts_s, SNOW_MID)
            c.line(cx, ty, cx - max(2, tw // 2), ty + (by - ty) // 2, SNOW_BRIGHT)


def draw_gothic_window(c, x0, y0, x1, y1, night_sky=True, snow_sill=True, warm_tint=False):
    # Frame outer
    c.rect(x0 - 3, y0 - 3, x1 + 3, y1 + 3, WOOD_DARK)
    c.rect_outline(x0 - 3, y0 - 3, x1 + 3, y1 + 3, WOOD_LIGHT)
    # Glass
    if night_sky:
        c.grad_v(x0, y0, x1, y1, NAVY_DEEP, BLUE_COLD if not warm_tint else hex_rgba("#52425C"))
    else:
        c.grad_v(x0, y0, x1, y1, hex_rgba("#2B3D60"), hex_rgba("#E0A86E"))
    # Snow outside window
    rng = random.Random(x0 * 31 + y0)
    for _ in range(28):
        sx = rng.randint(x0 + 1, x1 - 1)
        sy = rng.randint(y0 + 1, y1 - 1)
        c.put(sx, sy, SNOW_BRIGHT)
    # Distant pine silhouette inside window
    mid_x = (x0 + x1) // 2
    for px in range(x0 + 4, x1 - 4, 12):
        ph = rng.randint(10, 20)
        c.polygon([(px, y1 - ph), (px - 6, y1), (px + 6, y1)], NAVY_DEEP)
    # Mullions
    c.rect(mid_x - 1, y0, mid_x + 1, y1, WOOD_DARK)
    for my in range(y0 + (y1 - y0) // 3, y1, (y1 - y0) // 3):
        c.rect(x0, my - 1, x1, my + 1, WOOD_DARK)
    # Snow on sill
    if snow_sill:
        c.rect(x0, y1 - 3, x1, y1, SNOW_MID)
        c.rect(x0 + 1, y1 - 3, x1 - 1, y1 - 2, SNOW_BRIGHT)


def draw_wainscoting(c, y_top, y_bot):
    c.rect(0, y_top, c.w - 1, y_bot, WOOD_MID)
    c.rect(0, y_top, c.w - 1, y_top + 2, WOOD_HI)
    c.rect(0, y_top + 3, c.w - 1, y_top + 3, WOOD_BLACK)
    for px in range(6, c.w - 6, 26):
        c.rect(px, y_top + 6, px + 20, y_bot - 4, WOOD_DARK)
        c.rect_outline(px + 1, y_top + 7, px + 19, y_bot - 5, WOOD_LIGHT)


def draw_wood_floor(c, y_start):
    c.grad_v(0, y_start, c.w - 1, c.h - 1, WOOD_MID, WOOD_BLACK)
    # Horizontal plank seams
    y = y_start
    step = 4
    while y < c.h:
        c.line(0, y, c.w - 1, y, WOOD_BLACK)
        if y + 1 < c.h:
            c.line(0, y + 1, c.w - 1, y + 1, (WOOD_LIGHT[0], WOOD_LIGHT[1], WOOD_LIGHT[2], 70))
        y += step
        step = min(10, step + 1)
    # Perspective plank joints
    for px in range(-40, c.w + 40, 36):
        c.line(px, y_start, int((px - 160) * 1.6 + 160), c.h - 1, (18, 10, 8, 130))


# =============================================================================
# 1. BG_MENU (320x180 -> 1280x720) — Karli Gotik Malikane Dis Gorunum
# =============================================================================
def gen_bg_menu():
    c = Canvas(320, 180, NAVY_DEEP)
    # Night sky gradient
    c.grad_v(0, 0, 319, 125, NAVY_DEEP, NAVY_LIGHT)

    # Stars
    rng = random.Random(1998)
    for _ in range(45):
        sx = rng.randint(5, 314)
        sy = rng.randint(4, 70)
        c.put(sx, sy, SNOW_MID if rng.random() > 0.3 else GOLD_BRIGHT)

    # Full moon with cold halo
    c.radial_glow(248, 34, 34, BLUE_ICE, max_alpha=90)
    c.circle(248, 34, 14, SNOW_BRIGHT)
    c.circle(244, 31, 4, SNOW_MID)
    c.circle(253, 38, 3, SNOW_MID)
    c.circle(248, 34, 13, (255, 255, 255, 40))

    # Distant snow hills
    for x in range(320):
        hy = int(118 + 8 * math.sin(x * 0.022) + 4 * math.cos(x * 0.05))
        c.line(x, hy, x, 179, NAVY_MID)
        c.line(x, hy, x, hy + 2, BLUE_COLD)

    # Gothic Manor silhouette (right-center so left side is clean for main menu buttons)
    mx = 195
    # Main body
    c.rect(mx - 65, 68, mx + 72, 130, STONE_DARK)
    c.rect(mx - 63, 70, mx + 70, 129, hex_rgba("#181D2B"))
    # Stone brick texture
    for by in range(74, 128, 6):
        for bx in range(mx - 62, mx + 68, 12):
            off = 6 if (by // 6) % 2 else 0
            c.rect(bx + off, by, bx + off + 8, by + 3, (35, 42, 58, 110))

    # Central gable & roof
    c.polygon([(mx - 72, 68), (mx + 4, 36), (mx + 80, 68)], NAVY_DEEP)
    c.line(mx - 72, 68, mx + 4, 36, SNOW_BRIGHT, thickness=2)
    c.line(mx + 4, 36, mx + 80, 68, SNOW_MID, thickness=2)

    # Left & right gothic turrets
    for tx in (mx - 62, mx + 54):
        c.rect(tx - 10, 48, tx + 10, 130, STONE_DARK)
        c.rect(tx - 8, 50, tx + 8, 128, STONE_MID)
        c.polygon([(tx - 13, 48), (tx, 22), (tx + 13, 48)], NAVY_DEEP)
        c.line(tx - 12, 48, tx, 22, SNOW_BRIGHT)
        c.line(tx, 22, tx + 12, 48, SNOW_MID)
        # Spire finial
        c.line(tx, 16, tx, 22, GOLD_MID)

    # Chimneys with subtle smoke
    c.rect(mx - 28, 34, mx - 20, 56, STONE_MID)
    c.rect(mx + 26, 36, mx + 34, 56, STONE_MID)
    for i in range(6):
        c.circle(mx - 24 - i * 3, 30 - i * 4, 3 + i // 2, (160, 175, 200, max(15, 70 - i * 10)))

    # Warm lit gothic windows
    win_coords = [
        (mx - 42, 76, mx - 30, 94),
        (mx - 18, 76, mx - 6, 94),
        (mx + 14, 76, mx + 26, 94),
        (mx + 36, 76, mx + 48, 94),
        (mx - 42, 102, mx - 30, 120),
        (mx + 36, 102, mx + 48, 120),
        (mx - 66, 62, mx - 58, 76),
        (mx + 50, 62, mx + 58, 76),
        (mx - 4, 52, mx + 12, 68),  # Attic rose/arch window
    ]
    for wx0, wy0, wx1, wy1 in win_coords:
        c.radial_glow((wx0 + wx1) // 2, (wy0 + wy1) // 2, 16, GOLD_MID, max_alpha=65)
        c.rect(wx0 - 1, wy0 - 1, wx1 + 1, wy1 + 1, WOOD_BLACK)
        c.grad_v(wx0, wy0, wx1, wy1, GOLD_BRIGHT, FLAME_MID)
        c.line((wx0 + wx1) // 2, wy0, (wx0 + wx1) // 2, wy1, WOOD_BLACK)
        c.line(wx0, (wy0 + wy1) // 2, wx1, (wy0 + wy1) // 2, WOOD_BLACK)

    # Grand entrance porch + warm lantern
    c.rect(mx - 12, 100, mx + 18, 130, WOOD_DARK)
    c.rect(mx - 6, 106, mx + 12, 130, BORDO_DARK)
    c.radial_glow(mx + 3, 106, 18, GOLD_BRIGHT, max_alpha=95)
    c.rect(mx + 1, 102, mx + 5, 107, FLAME_CORE)

    # Snowy foreground ground & winding stone path
    c.grad_v(0, 128, 319, 179, SNOW_MID, BLUE_COLD)
    # Stone path leading to door
    c.polygon([(mx - 8, 130), (mx + 14, 130), (mx + 36, 179), (mx - 46, 179)], STONE_DARK)
    for py in range(134, 178, 7):
        t = (py - 130) / 50.0
        half = int(10 + t * 28)
        c.line(mx + 3 - half, py, mx + 3 + half, py, STONE_MID)
        c.put(mx + 3 - half + 4, py + 2, GOLD_LIGHT)

    # Pine forest (especially framing left side nicely behind menu)
    for px, py, ph, pw in [
        (16, 152, 54, 18), (44, 148, 46, 16), (72, 144, 38, 13),
        (98, 140, 32, 11), (122, 136, 26, 9),
        (286, 146, 48, 16), (308, 156, 56, 19),
    ]:
        draw_pine_tree(c, px, py, ph, pw, snow=True)

    # Wrought-iron fence & snow-capped pillars in foreground
    c.rect(0, 162, 132, 164, NAVY_DEEP)
    c.rect(246, 162, 319, 164, NAVY_DEEP)
    for fx in list(range(4, 130, 8)) + list(range(250, 318, 8)):
        c.line(fx, 150, fx, 179, NAVY_DEEP)
        c.put(fx, 149, GOLD_DARK)
    for px in (132, 244):
        c.rect(px - 5, 142, px + 5, 179, STONE_DARK)
        c.rect(px - 6, 140, px + 6, 143, SNOW_BRIGHT)
        c.radial_glow(px, 138, 12, GOLD_BRIGHT, max_alpha=100)
        c.rect(px - 2, 136, px + 2, 140, FLAME_CORE)

    # Snow drift highlights
    for sx in range(0, 320, 3):
        sy = int(174 + 3 * math.sin(sx * 0.04))
        c.rect(sx, sy, sx + 2, 179, SNOW_BRIGHT)

    draw_snowflakes(c, seed=42, count=110, wind=-1)

    # Subtle dark vignette on left for menu readability
    for x in range(125):
        a = int(95 * (1.0 - x / 125.0))
        c.rect(x, 0, x, 179, (9, 13, 24, a))

    c.save_png(os.path.join(BG_DIR, "bg_menu.png"), scale=4)


# =============================================================================
# 2. BG_SALON (320x180 -> 1280x720) — Somineli Calisma Salonu
# Hotspots: saat ~(82, 110), iplik ~(230, 102)
# =============================================================================
def gen_bg_salon():
    c = Canvas(320, 180, WOOD_DARK)
    # Upper burgundy gothic wallpaper with vertical stripes
    c.grad_v(0, 0, 319, 86, BORDO_DARK, hex_rgba("#4E1524"))
    for x in range(0, 320, 8):
        c.line(x, 0, x, 86, (40, 8, 16, 110))
        c.line(x + 1, 0, x + 1, 86, (130, 38, 58, 45))

    # Crown molding
    c.rect(0, 0, 319, 6, WOOD_DARK)
    c.rect(0, 7, 319, 8, GOLD_DARK)

    # Lower wood wainscoting
    draw_wainscoting(c, 86, 126)

    # Wooden floor
    draw_wood_floor(c, 126)

    # Rich burgundy & gold Persian rug in center
    c.polygon([(68, 136), (252, 136), (288, 177), (32, 177)], BORDO_MID)
    c.polygon([(78, 140), (242, 140), (272, 173), (48, 173)], BORDO_DARK)
    c.line(74, 138, 246, 138, GOLD_MID)
    c.line(42, 175, 278, 175, GOLD_MID)
    c.polygon([(130, 148), (190, 148), (204, 164), (116, 164)], BORDO_LIGHT)
    c.polygon([(145, 152), (175, 152), (182, 160), (138, 160)], GOLD_DARK)

    # Left gothic snowy window (background left)
    draw_gothic_window(c, 16, 18, 62, 82, night_sky=True)
    # Burgundy drapes on left window
    c.rect(10, 14, 22, 92, BORDO_MID)
    c.rect(12, 14, 15, 92, BORDO_LIGHT)
    c.rect(56, 14, 68, 92, BORDO_MID)
    c.rect(62, 14, 65, 92, BORDO_LIGHT)
    c.rect(8, 12, 70, 16, GOLD_MID)

    # Grand Stone Fireplace (center: x=116..204)
    c.rect(116, 46, 204, 126, STONE_DARK)
    c.rect(120, 50, 200, 126, STONE_MID)
    for by in range(54, 124, 8):
        for bx in range(122, 198, 14):
            off = 7 if (by // 8) % 2 else 0
            c.rect_outline(bx + off, by, min(198, bx + off + 12), by + 7, STONE_DARK)
    # Mantle shelf
    c.rect(108, 68, 212, 74, WOOD_DARK)
    c.rect(110, 69, 210, 71, WOOD_HI)
    # Christmas garland & wreath above fireplace
    c.circle(160, 40, 13, PINE_DARK)
    c.ring(160, 40, 13, 8, PINE_MID)
    c.ring(160, 40, 11, 9, PINE_LIGHT)
    for angle in range(0, 360, 45):
        rx = int(160 + 10 * math.cos(math.radians(angle)))
        ry = int(40 + 10 * math.sin(math.radians(angle)))
        c.put(rx, ry, BORDO_HI)
    c.rect(157, 48, 163, 53, BORDO_HI)  # Bow
    # Candles on mantle
    for cx in (122, 130, 190, 198):
        c.rect(cx - 1, 61, cx + 1, 68, SNOW_BRIGHT)
        c.put(cx, 59, FLAME_CORE)
        c.put(cx, 60, FLAME_MID)
        c.radial_glow(cx, 59, 10, GOLD_BRIGHT, max_alpha=65)
    # Antique gold-framed portrait over fireplace left/right
    c.rect(76, 26, 104, 58, GOLD_DARK)
    c.rect(78, 28, 102, 56, NAVY_DARK)
    c.circle(90, 39, 5, hex_rgba("#A88672"))
    c.rect(84, 45, 96, 55, WOOD_BLACK)

    # Firebox & blazing fire
    c.rect(134, 86, 186, 126, WOOD_BLACK)
    c.rect(136, 88, 184, 126, hex_rgba("#12090A"))
    # Logs
    c.rect(144, 118, 176, 123, WOOD_MID)
    c.rect(148, 115, 172, 119, WOOD_LIGHT)
    # Flames
    c.polygon([(146, 118), (154, 96), (162, 118)], FLAME_OUT)
    c.polygon([(156, 118), (164, 92), (174, 118)], FLAME_OUT)
    c.polygon([(150, 118), (159, 98), (168, 118)], FLAME_MID)
    c.polygon([(155, 118), (160, 104), (165, 118)], FLAME_CORE)
    # Warm fireplace glow over entire center floor & room!
    c.radial_glow(160, 110, 75, FLAME_MID, max_alpha=85)
    c.radial_glow(160, 112, 42, GOLD_BRIGHT, max_alpha=95)

    # LEFT STUDY DESK (aligned with hotspot 'saat' at 330,440 -> 82,110)
    c.rect(42, 108, 112, 115, WOOD_LIGHT)
    c.rect(42, 108, 112, 110, WOOD_HI)
    c.rect(46, 115, 108, 138, WOOD_DARK)
    c.rect(48, 117, 68, 136, WOOD_MID)
    c.rect(86, 117, 106, 136, WOOD_MID)
    c.rect(56, 124, 60, 125, GOLD_MID)
    c.rect(94, 124, 98, 125, GOLD_MID)
    # Objects on desk: papers, candlestick, and GLINTING BROKEN POCKET WATCH near (82, 108)
    c.rect(52, 106, 68, 109, SNOW_MID)
    c.rect(96, 98, 100, 108, GOLD_DARK)
    c.rect(97, 94, 99, 98, SNOW_BRIGHT)
    c.put(98, 92, FLAME_CORE)
    c.radial_glow(98, 92, 16, GOLD_BRIGHT, max_alpha=80)
    # Broken gold pocket watch glint at ~(80, 107)
    c.circle(80, 106, 3, GOLD_BRIGHT)
    c.circle(80, 106, 2, SNOW_PURE)
    c.put(80, 106, WOOD_BLACK)
    c.line(83, 107, 89, 108, GOLD_MID)

    # RIGHT CHRISTMAS TREE & VELVET ARMCHAIR (aligned with hotspot 'iplik' at 920,410 -> 230,102)
    # Tall decorated Christmas tree on far right (x=255..305)
    draw_pine_tree(c, 282, 134, 102, 34, snow=False)
    # Tree ornaments & warm fairy lights
    ornaments = [
        (282, 32, GOLD_BRIGHT), (274, 52, BORDO_HI), (290, 56, GOLD_BRIGHT),
        (268, 74, GOLD_BRIGHT), (284, 70, BORDO_HI), (296, 78, SNOW_BRIGHT),
        (262, 96, BORDO_HI), (278, 92, GOLD_BRIGHT), (292, 98, BORDO_HI),
        (258, 116, GOLD_BRIGHT), (274, 112, SNOW_BRIGHT), (298, 116, GOLD_BRIGHT),
    ]
    for ox, oy, ocol in ornaments:
        c.rect(ox - 1, oy - 1, ox + 1, oy + 1, ocol)
        if ocol == GOLD_BRIGHT:
            c.radial_glow(ox, oy, 7, GOLD_BRIGHT, max_alpha=55)

    # Plush velvet armchair at x=212..252, y=88..134 (hotspot 'iplik' at ~230, 102!)
    c.rect(216, 86, 246, 114, BORDO_MID)
    c.rect(218, 88, 244, 112, BORDO_LIGHT)
    c.rect(212, 106, 250, 124, BORDO_DARK)
    c.rect(214, 108, 248, 120, BORDO_MID)
    c.rect(216, 124, 220, 134, WOOD_DARK)
    c.rect(242, 124, 246, 134, WOOD_DARK)
    # Snagged bright red wool thread right on the chair arm / tree branch near (232, 103)
    c.line(228, 102, 234, 105, hex_rgba("#FF3B4E"))
    c.line(234, 105, 239, 101, hex_rgba("#D92338"))
    c.radial_glow(233, 103, 9, hex_rgba("#FF4D5E"), max_alpha=50)

    c.save_png(os.path.join(BG_DIR, "bg_salon.png"), scale=4)


# =============================================================================
# 3. BG_KUTUPHANE (320x180 -> 1280x720) — Kutuphane & Gizli Gecit
# Hotspots: mektup ~(80, 115), gecit ~(227, 77)
# =============================================================================
def gen_bg_kutuphane():
    c = Canvas(320, 180, WOOD_BLACK)
    # Dark wood ceiling & upper shadow
    c.grad_v(0, 0, 319, 128, hex_rgba("#120D14"), WOOD_DARK)
    draw_wood_floor(c, 128)

    # Floor runner carpet
    c.polygon([(40, 142), (280, 142), (306, 178), (14, 178)], hex_rgba("#1B2D3E"))
    c.polygon([(48, 145), (272, 145), (294, 175), (26, 175)], hex_rgba("#273E54"))
    c.line(44, 143, 276, 143, GOLD_DARK)
    c.line(22, 176, 298, 176, GOLD_DARK)

    # Helper to draw tall bookshelf bay
    rng = random.Random(2024)
    book_cols = [BORDO_MID, BORDO_DARK, NAVY_LIGHT, PINE_MID, GOLD_DARK, WOOD_HI, hex_rgba("#4D3554")]

    def draw_bookshelf(x0, x1, y0=12, y1=128):
        c.rect(x0, y0, x1, y1, WOOD_DARK)
        c.rect_outline(x0, y0, x1, y1, WOOD_LIGHT)
        c.rect(x0 + 2, y0 + 2, x1 - 2, y1 - 2, WOOD_BLACK)
        for sy in range(y0 + 18, y1 - 4, 18):
            c.rect(x0 + 2, sy, x1 - 2, sy + 2, WOOD_MID)
            c.line(x0 + 2, sy, x1 - 2, sy, WOOD_HI)
            bx = x0 + 4
            while bx < x1 - 5:
                bw = rng.randint(3, 6)
                bh = rng.randint(10, 15)
                col = rng.choice(book_cols)
                c.rect(bx, sy - bh, min(x1 - 4, bx + bw - 1), sy - 1, col)
                c.put(bx + 1, sy - bh + 2, GOLD_MID)
                bx += bw + 1

    # Left bookshelves
    draw_bookshelf(6, 74)
    draw_bookshelf(78, 134)

    # Center Gothic Window & Grandfather Clock (23:47!)
    draw_gothic_window(c, 140, 14, 184, 86, night_sky=True)
    # Grandfather clock beside window (x=188..208)
    c.rect(188, 36, 208, 128, WOOD_MID)
    c.rect_outline(188, 36, 208, 128, WOOD_HI)
    c.circle(198, 50, 7, SNOW_BRIGHT)
    c.ring(198, 50, 8, 7, GOLD_MID)
    c.line(198, 50, 195, 45, WOOD_BLACK)  # 11:47 hands
    c.line(198, 50, 193, 49, WOOD_BLACK)
    # Pendulum window
    c.rect(193, 66, 203, 108, WOOD_BLACK)
    c.line(198, 68, 198, 96, GOLD_DARK)
    c.circle(198, 98, 3, GOLD_BRIGHT)

    # RIGHT BOOKSHELF WITH SECRET PASSAGE AJAR (aligned with hotspot 'gecit' at 910,310 -> 227,77)
    # Dark mysterious recessed secret doorway behind slightly shifted bookcase!
    c.rect(214, 24, 244, 128, hex_rgba("#05060A"))
    # Deep stone steps / dark passage hint inside gap
    c.rect(216, 28, 236, 126, NAVY_DEEP)
    for step_y in range(96, 126, 6):
        c.line(217, step_y, 234, step_y, STONE_DARK)
    # Oiled brass hinge glinting at (227, 77)
    c.rect(235, 58, 240, 62, GOLD_MID)
    c.rect(235, 84, 240, 88, GOLD_MID)
    c.radial_glow(228, 77, 16, BLUE_ICE, max_alpha=55)
    # Swung bookcase edge
    draw_bookshelf(239, 314)
    # Brass sliding ladder on far right
    c.line(266, 18, 256, 132, GOLD_DARK, thickness=2)
    c.line(280, 18, 270, 132, GOLD_DARK, thickness=2)
    for ry in range(28, 126, 12):
        dx = int((ry - 18) * 10 / 114)
        c.line(266 - dx, ry, 280 - dx, ry, GOLD_MID)

    # LEFT READING TABLE WITH GREEN BANKER LAMP & HALF-WRITTEN LETTER (hotspot 'mektup' at 320,460 -> 80,115)
    c.rect(32, 110, 124, 118, WOOD_LIGHT)
    c.rect(32, 110, 124, 112, WOOD_HI)
    c.rect(38, 118, 45, 146, WOOD_DARK)
    c.rect(111, 118, 118, 146, WOOD_DARK)
    c.rect(45, 118, 111, 124, WOOD_MID)

    # Green banker's lamp on left of table
    c.rect(48, 106, 60, 110, GOLD_MID)
    c.rect(53, 94, 55, 106, GOLD_DARK)
    c.polygon([(46, 95), (50, 87), (58, 87), (62, 95)], hex_rgba("#1E6B47"))
    c.line(48, 94, 60, 94, hex_rgba("#3CA370"))
    c.radial_glow(56, 104, 48, GOLD_BRIGHT, max_alpha=75)
    c.radial_glow(54, 96, 22, hex_rgba("#72E0A8"), max_alpha=60)

    # Half-written parchment letter & wax seal right at ~(80, 112)
    c.polygon([(68, 108), (94, 107), (98, 114), (70, 115)], hex_rgba("#EFE2C4"))
    c.line(74, 110, 88, 110, WOOD_MID)
    c.line(75, 112, 85, 112, WOOD_MID)
    c.circle(92, 113, 2, BORDO_HI)  # Wax seal
    # Feather quill in inkwell
    c.rect(104, 105, 108, 110, NAVY_DEEP)
    c.line(106, 105, 114, 95, SNOW_BRIGHT)

    # Soft moonlight beam from center window
    c.polygon([(144, 86), (180, 86), (206, 152), (122, 152)], (140, 175, 220, 26))

    c.save_png(os.path.join(BG_DIR, "bg_kutuphane.png"), scale=4)


# =============================================================================
# 4. BG_BAHCE (320x180 -> 1280x720) — Kar Firtinali Bahce, Sera & Jenerator
# Hotspot: salter ~(160, 105)
# =============================================================================
def gen_bg_bahce():
    c = Canvas(320, 180, NAVY_DEEP)
    # Stormy winter night sky
    c.grad_v(0, 0, 319, 105, NAVY_DEEP, NAVY_LIGHT)
    # Moon obscured by storm clouds
    c.radial_glow(74, 28, 30, BLUE_ICE, max_alpha=75)
    c.circle(74, 28, 11, SNOW_MID)
    c.ellipse(84, 31, 18, 5, NAVY_MID)
    c.ellipse(60, 24, 14, 4, NAVY_MID)

    # Distant Manor silhouette on far right (warm glow in storm)
    c.rect(246, 56, 316, 106, NAVY_DARK)
    c.polygon([(242, 56), (280, 34), (319, 56)], NAVY_DEEP)
    for wx in (256, 274, 294):
        c.rect(wx, 68, wx + 8, 82, GOLD_MID)
        c.radial_glow(wx + 4, 75, 12, GOLD_BRIGHT, max_alpha=45)

    # Snow-covered ground
    c.grad_v(0, 104, 319, 179, SNOW_MID, BLUE_COLD)
    for x in range(320):
        dy = int(104 + 4 * math.sin(x * 0.03))
        c.line(x, dy, x, dy + 4, SNOW_BRIGHT)

    # Left: Gothic Glass Conservatory / Greenhouse (x=6..102)
    c.rect(10, 56, 98, 116, hex_rgba("#1A2D3E"))
    c.polygon([(8, 56), (54, 34), (100, 56)], hex_rgba("#223B52"))
    # Glass panes & iron ribs
    for gx in range(18, 98, 14):
        c.line(gx, 56, gx, 116, STONE_DARK)
        c.line(gx, 56, 54, 34, STONE_DARK)
    c.line(10, 78, 98, 78, STONE_DARK)
    c.line(10, 98, 98, 98, STONE_DARK)
    c.line(8, 56, 54, 34, SNOW_BRIGHT, thickness=2)
    c.line(54, 34, 100, 56, SNOW_MID, thickness=2)
    # Dark foliage silhouettes inside greenhouse
    for fx in (26, 46, 68, 84):
        c.circle(fx, 104, 9, PINE_DARK)
        c.circle(fx, 96, 6, PINE_MID)

    # Pine trees behind generator shed
    for px, py, ph, pw in [(112, 114, 48, 14), (218, 114, 52, 16), (240, 118, 40, 12)]:
        draw_pine_tree(c, px, py, ph, pw, snow=True)

    # CENTER: STONE GENERATOR SHED & ELECTRICAL BREAKER BOX (hotspot 'salter' at 640,420 -> 160,105!)
    c.rect(122, 62, 198, 126, STONE_DARK)
    c.rect(125, 65, 195, 124, STONE_MID)
    for by in range(70, 122, 8):
        for bx in range(126, 194, 14):
            off = 6 if (by // 8) % 2 else 0
            c.rect_outline(bx + off, by, min(194, bx + off + 12), by + 7, STONE_DARK)
    # Snowy slanted roof
    c.polygon([(116, 64), (160, 48), (204, 64)], NAVY_DEEP)
    c.line(116, 64, 160, 48, SNOW_BRIGHT, thickness=2)
    c.line(160, 48, 204, 64, SNOW_MID, thickness=2)
    # Warm caged industrial light above breaker box
    c.rect(156, 68, 164, 73, GOLD_DARK)
    c.rect(158, 70, 162, 72, FLAME_CORE)
    c.radial_glow(160, 74, 36, GOLD_BRIGHT, max_alpha=85)

    # Open metal electrical breaker box right at (160, 100)
    c.rect(146, 84, 174, 116, STONE_DARK)
    c.rect(148, 86, 172, 114, hex_rgba("#232933"))
    c.rect_outline(146, 84, 174, 116, SNOW_DARK)
    # Swung-open metal door on left
    c.polygon([(136, 86), (146, 84), (146, 116), (136, 114)], STONE_LIGHT)
    # Yellow/black hazard stripe
    for sx in range(149, 171, 4):
        c.rect(sx, 87, sx + 1, 89, GOLD_BRIGHT)
    # Heavy lever pulled DOWN (OFF!)
    c.rect(156, 94, 164, 110, STONE_DARK)
    c.rect(159, 103, 161, 111, SNOW_DARK)
    c.rect(154, 109, 166, 113, BORDO_HI)  # Bright red lever handle down
    # Cables running down into generator box
    c.line(152, 116, 152, 126, WOOD_BLACK, thickness=2)
    c.line(168, 116, 168, 126, WOOD_BLACK, thickness=2)

    # MUDDY FOOTPRINTS IN SNOW leading from generator box toward manor/foreground!
    footprints = [
        (158, 132), (165, 137), (156, 143), (166, 149),
        (178, 154), (192, 158), (208, 162), (224, 166),
    ]
    for fx, fy in footprints:
        c.ellipse(fx, fy, 4, 2, WOOD_DARK)
        c.ellipse(fx, fy, 2, 1, WOOD_MID)

    # Blizzard blowing diagonally
    draw_snowflakes(c, seed=77, count=155, wind=-2)

    c.save_png(os.path.join(BG_DIR, "bg_bahce.png"), scale=4)


# =============================================================================
# 5. BG_FINAL_DOGRU (320x180 -> 1280x720) — Safak Vakti Cozulme
# =============================================================================
def gen_bg_final_dogru():
    c = Canvas(320, 180, NAVY_DARK)
    # Dawn sky visible through huge central arched window
    c.grad_v(0, 0, 319, 126, hex_rgba("#1A1F33"), hex_rgba("#2B2430"))
    draw_wainscoting(c, 106, 128)
    draw_wood_floor(c, 128)

    # Large arched gothic bay window in center (x=88..232, y=14..118)
    c.rect(84, 10, 236, 122, WOOD_DARK)
    c.rect_outline(84, 10, 236, 122, GOLD_DARK)
    # Dawn sky gradient outside: cold slate blue -> rose -> warm golden horizon
    c.grad_v(88, 14, 232, 68, hex_rgba("#263A63"), hex_rgba("#7B5D7A"))
    c.grad_v(88, 68, 232, 102, hex_rgba("#7B5D7A"), hex_rgba("#F2B872"))
    # Rising dawn sun glow on horizon
    c.radial_glow(160, 96, 48, FLAME_CORE, max_alpha=125)
    c.circle(160, 98, 12, FLAME_CORE)
    # Peaceful snowy hills & pines outside
    c.rect(88, 100, 232, 118, SNOW_MID)
    for px, ph in [(104, 22), (124, 18), (198, 20), (218, 24)]:
        draw_pine_tree(c, px, 112, ph, 8, snow=True)
    # Window mullions
    for mx in (136, 184):
        c.rect(mx - 1, 14, mx + 1, 118, WOOD_DARK)
    c.rect(88, 64, 232, 66, WOOD_DARK)

    # Golden dawn light beams slanting onto floor!
    c.polygon([(96, 118), (134, 118), (104, 179), (42, 179)], (245, 208, 138, 42))
    c.polygon([(140, 118), (182, 118), (168, 179), (118, 179)], (245, 208, 138, 52))
    c.polygon([(188, 118), (226, 118), (236, 179), (184, 179)], (245, 208, 138, 42))

    # Foreground detective's oak desk edge with notebook, magnifying glass & brass key
    c.rect(58, 136, 262, 179, WOOD_DARK)
    c.rect(60, 138, 260, 142, WOOD_HI)
    # Open notebook
    c.rect(128, 146, 186, 168, SNOW_BRIGHT)
    c.line(157, 146, 157, 168, WOOD_MID)
    for ly in range(150, 166, 4):
        c.line(133, ly, 153, ly, STONE_MID)
        c.line(161, ly, 181, ly, STONE_MID)
    # Gold pocket watch & brass key resting calmly
    c.circle(206, 156, 6, GOLD_MID)
    c.circle(206, 156, 4, SNOW_PURE)
    c.line(206, 156, 204, 153, WOOD_BLACK)
    c.circle(106, 156, 4, GOLD_BRIGHT)
    c.line(110, 156, 120, 156, GOLD_MID)

    # Gentle warm dawn glow
    c.radial_glow(160, 88, 100, GOLD_BRIGHT, max_alpha=45)

    c.save_png(os.path.join(BG_DIR, "bg_final_dogru.png"), scale=4)


# =============================================================================
# 6. BG_FINAL_YANLIS (320x180 -> 1280x720) — Karanlik Firtina & Kacan Golge
# =============================================================================
def gen_bg_final_yanlis():
    c = Canvas(320, 180, NAVY_DEEP)
    # Cold gloomy dark interior with burgundy shadow tint
    c.grad_v(0, 0, 319, 126, NAVY_DEEP, hex_rgba("#1C1018"))
    draw_wainscoting(c, 102, 126)
    draw_wood_floor(c, 126)

    # Tall gothic window facing raging blizzard (center-right)
    draw_gothic_window(c, 174, 16, 276, 114, night_sky=True)
    # Distant shadowy figure escaping into blizzard outside window!
    sx, sy = 224, 98
    c.ellipse(sx, sy - 16, 3, 4, NAVY_DEEP)  # Head/hat
    c.polygon([(sx - 6, sy - 12), (sx + 6, sy - 12), (sx + 9, sy + 6), (sx - 9, sy + 6)], NAVY_DEEP)
    # Fading footprints in snow outside
    for fx, fy in [(220, 108), (214, 111), (206, 113)]:
        c.put(fx, fy, STONE_DARK)

    # Cold blue moonlight cast into room
    c.polygon([(176, 114), (274, 114), (242, 179), (112, 179)], (70, 100, 150, 36))

    # Left: Extinguished fireplace with faint dying red embers & smoke
    c.rect(26, 54, 120, 126, STONE_DARK)
    c.rect(22, 66, 124, 72, WOOD_DARK)
    c.rect(42, 86, 104, 126, hex_rgba("#09070A"))
    # Faint red embers
    for ex, ey in [(64, 121), (72, 122), (80, 120), (68, 123)]:
        c.put(ex, ey, BORDO_HI)
    c.radial_glow(72, 120, 18, BORDO_MID, max_alpha=55)
    # Thin smoke curling up from knocked-over candle on floor
    c.rect(126, 148, 142, 152, SNOW_MID)  # Fallen candle
    c.rect(116, 146, 126, 154, GOLD_DARK)  # Toppled holder
    for i in range(12):
        c.circle(144 + int(3 * math.sin(i * 0.6)), 145 - i * 4, 2, (150, 160, 180, max(12, 65 - i * 5)))

    # Blowing blizzard strictly inside window panes & dark moody vignette
    rng_f = random.Random(99)
    for _ in range(55):
        fx = rng_f.randint(176, 274)
        fy = rng_f.randint(18, 111)
        c.put(fx, fy, SNOW_BRIGHT)
        if fx - 2 >= 176 and fy + 1 <= 111:
            c.put(fx - 2, fy + 1, (SNOW_MID[0], SNOW_MID[1], SNOW_MID[2], 140))
    for y in range(180):
        for x in range(320):
            dx = (x - 160) / 160.0
            dy = (y - 90) / 90.0
            d = math.sqrt(dx * dx + dy * dy)
            if d > 0.72:
                a = min(155, int((d - 0.72) * 230))
                c.put(x, y, (8, 5, 12, a))

    c.save_png(os.path.join(BG_DIR, "bg_final_yanlis.png"), scale=4)


# =============================================================================
# KARAKTER PORTRELERI (64x96 -> 6x nearest -> 384x576 seffaf RGBA PNG)
# =============================================================================
SKIN_LIGHT = hex_rgba("#E4BEA6")
SKIN_MID = hex_rgba("#C99E85")
SKIN_SHAD = hex_rgba("#9E745E")
SKIN_DEEP = hex_rgba("#6E4B3C")


def draw_pixel_eye(c, x, y, iris_col, looking_left=False):
    c.rect(x - 2, y, x + 2, y + 1, hex_rgba("#E8E4DF"))
    ix = x - 1 if looking_left else x
    c.rect(ix, y, ix + 1, y + 1, iris_col)
    c.put(ix + 1, y, hex_rgba("#FFFFFF"))  # specular glint
    c.line(x - 2, y - 1, x + 2, y - 1, OUTLINE)  # upper lash


def gen_char_eleanor():
    """Eleanor Northcutt: kestane dalgali sac, belirgin kirmizi orgu atki, bordo/siyah kadife palto."""
    c = Canvas(64, 96, (0, 0, 0, 0))
    HAIR_DARK = hex_rgba("#241312")
    HAIR_MID = hex_rgba("#45231D")
    HAIR_HI = hex_rgba("#6B392C")
    COAT_DARK = hex_rgba("#18151E")
    COAT_MID = hex_rgba("#282230")
    COAT_HI = hex_rgba("#3D3448")
    SCARF_DARK = hex_rgba("#6B1222")
    SCARF_MID = hex_rgba("#A81D34")
    SCARF_HI = hex_rgba("#D6364F")

    # Back flowing wavy hair behind neck & shoulders
    c.ellipse(32, 34, 17, 22, HAIR_DARK)
    c.ellipse(32, 32, 15, 19, HAIR_MID)
    c.ellipse(20, 48, 7, 10, HAIR_DARK)
    c.ellipse(44, 48, 7, 10, HAIR_DARK)

    # Shoulders & winter velvet coat (y=52..94)
    c.polygon([(12, 94), (14, 62), (24, 54), (40, 54), (50, 62), (52, 94)], COAT_DARK)
    c.polygon([(15, 94), (17, 64), (26, 56), (38, 56), (47, 64), (49, 94)], COAT_MID)
    # Coat lapels & highlights
    c.polygon([(22, 58), (30, 82), (25, 84), (17, 64)], COAT_HI)
    c.polygon([(42, 58), (34, 82), (39, 84), (47, 64)], COAT_HI)
    # Gold coat buttons
    c.rect(28, 76, 29, 77, GOLD_MID)
    c.rect(28, 85, 29, 86, GOLD_MID)
    c.rect(35, 76, 36, 77, GOLD_MID)
    c.rect(35, 85, 36, 86, GOLD_MID)

    # Neck
    c.rect(28, 44, 36, 56, SKIN_SHAD)
    c.rect(29, 44, 35, 54, SKIN_MID)

    # Iconic RED KNITTED SCARF wrapped around neck & draped down chest!
    c.ellipse(32, 54, 12, 6, SCARF_DARK)
    c.ellipse(32, 53, 11, 5, SCARF_MID)
    # Scarf hanging tail on front-left
    c.polygon([(23, 56), (33, 57), (31, 88), (21, 86)], SCARF_DARK)
    c.polygon([(24, 57), (32, 58), (30, 86), (22, 85)], SCARF_MID)
    # Knitted texture highlights on scarf
    for sy in range(51, 85, 3):
        for sx in range(23, 42, 3):
            if c.get(sx, sy)[:3] == SCARF_MID[:3]:
                c.put(sx, sy, SCARF_HI)
    # Fringe at bottom of scarf
    for fx in range(22, 31, 2):
        c.line(fx, 86, fx, 90, SCARF_HI)

    # Face (elegant oval)
    c.ellipse(32, 31, 11, 14, SKIN_MID)
    c.ellipse(31, 30, 10, 13, SKIN_LIGHT)
    # Subtle soft jaw & cheek shading on right edge only
    c.line(41, 29, 41, 36, SKIN_SHAD)
    c.line(40, 35, 38, 41, SKIN_SHAD)
    c.line(26, 42, 32, 44, SKIN_SHAD)
    c.line(32, 44, 38, 42, SKIN_SHAD)

    # Pearl earrings
    c.rect(20, 35, 21, 36, SNOW_PURE)
    c.rect(42, 35, 43, 36, SNOW_PURE)

    # Eyes & anxious eyebrows
    draw_pixel_eye(c, 27, 30, hex_rgba("#384B5C"))
    draw_pixel_eye(c, 36, 30, hex_rgba("#384B5C"))
    c.line(24, 27, 29, 26, HAIR_DARK)
    c.line(34, 26, 39, 27, HAIR_DARK)

    # Nose & worried burgundy lips
    c.line(32, 31, 31, 35, SKIN_SHAD)
    c.put(32, 35, SKIN_DEEP)
    c.line(29, 39, 35, 39, BORDO_LIGHT)
    c.line(30, 40, 34, 40, BORDO_MID)

    # Front hair bangs & curls framing face
    c.polygon([(19, 24), (24, 15), (34, 14), (43, 18), (45, 27), (41, 22), (31, 20), (23, 25)], HAIR_DARK)
    c.polygon([(21, 23), (26, 16), (35, 16), (42, 20), (39, 22), (30, 19), (24, 23)], HAIR_MID)
    # Hair highlight strands
    c.line(26, 17, 33, 17, HAIR_HI)
    c.line(20, 26, 19, 38, HAIR_MID)
    c.line(43, 26, 44, 38, HAIR_MID)
    c.line(21, 28, 20, 36, HAIR_HI)

    c.add_outline(OUTLINE)
    c.save_png(os.path.join(CHARS_DIR, "char_eleanor.png"), scale=6)


def gen_char_victor():
    """Victor: koyu fotr sapka, kalkik yakali kalin koyu palto, hafif kirli sakal, keskin bakis."""
    c = Canvas(64, 96, (0, 0, 0, 0))
    HAT_DARK = hex_rgba("#121722")
    HAT_MID = hex_rgba("#222C40")
    HAT_HI = hex_rgba("#34435E")
    COAT_DARK = hex_rgba("#141923")
    COAT_MID = hex_rgba("#232B3A")
    COAT_HI = hex_rgba("#354154")
    STUBBLE = hex_rgba("#5A4A44")

    # Broad shoulders & heavy dark overcoat
    c.polygon([(6, 94), (9, 58), (22, 51), (42, 51), (55, 58), (58, 94)], COAT_DARK)
    c.polygon([(10, 94), (12, 60), (24, 53), (40, 53), (52, 60), (54, 94)], COAT_MID)
    # High upturned coat collar
    c.polygon([(18, 56), (22, 43), (28, 49), (26, 62)], COAT_HI)
    c.polygon([(46, 56), (42, 43), (36, 49), (38, 62)], COAT_HI)
    c.line(22, 43, 18, 56, OUTLINE)
    c.line(42, 43, 46, 56, OUTLINE)

    # White shirt V & dark burgundy tie/cravat
    c.polygon([(27, 50), (37, 50), (32, 74)], hex_rgba("#CFD6E0"))
    c.polygon([(30, 53), (34, 53), (35, 72), (32, 76), (29, 72)], BORDO_DARK)
    c.line(31, 55, 31, 71, BORDO_MID)
    # Coat lapel folds
    c.polygon([(21, 58), (30, 84), (24, 88), (15, 64)], COAT_HI)
    c.polygon([(43, 58), (34, 84), (40, 88), (49, 64)], COAT_HI)

    # Neck
    c.rect(27, 45, 37, 53, SKIN_SHAD)

    # Strong angular jaw & face
    c.polygon([(22, 26), (42, 26), (42, 39), (37, 46), (27, 46), (22, 39)], SKIN_MID)
    c.polygon([(23, 27), (39, 27), (39, 38), (35, 44), (27, 44), (23, 38)], SKIN_LIGHT)
    # Ears
    c.rect(20, 31, 22, 36, SKIN_SHAD)
    c.rect(42, 31, 44, 36, SKIN_SHAD)
    # Shadow cast by hat brim on forehead
    c.rect(22, 25, 42, 29, SKIN_SHAD)
    # Light stubble on lower jaw/chin
    for sy in range(39, 46):
        for sx in range(25, 40):
            if (sx + sy) % 2 == 0 and c.get(sx, sy)[3] > 0:
                c.put(sx, sy, (STUBBLE[0], STUBBLE[1], STUBBLE[2], 120))

    # Sharp suspicious eyes & heavy eyebrows
    draw_pixel_eye(c, 27, 32, hex_rgba("#2B3832"))
    draw_pixel_eye(c, 36, 32, hex_rgba("#2B3832"))
    c.line(24, 29, 30, 30, OUTLINE, thickness=2)
    c.line(34, 30, 40, 29, OUTLINE, thickness=2)

    # Nose & stern thin mouth
    c.line(32, 31, 32, 37, SKIN_SHAD)
    c.line(31, 37, 33, 37, SKIN_DEEP)
    c.line(28, 41, 36, 41, SKIN_DEEP)

    # Dark hair peeking under hat sides
    c.rect(21, 26, 23, 32, hex_rgba("#1A171C"))
    c.rect(41, 26, 43, 32, hex_rgba("#1A171C"))

    # Classic Noir Fedora Hat!
    # Crown
    c.polygon([(20, 23), (23, 11), (32, 13), (41, 11), (44, 23)], HAT_DARK)
    c.polygon([(22, 22), (24, 13), (32, 15), (40, 13), (41, 22)], HAT_MID)
    c.line(25, 13, 31, 15, HAT_HI)
    # Burgundy hat band
    c.rect(20, 20, 44, 22, BORDO_MID)
    # Brim (slightly tilted for noir silhouette)
    c.ellipse(32, 24, 20, 4, HAT_DARK)
    c.line(14, 24, 48, 23, HAT_HI)
    c.line(15, 25, 49, 25, OUTLINE)

    c.add_outline(OUTLINE)
    c.save_png(os.path.join(CHARS_DIR, "char_victor.png"), scale=6)


def gen_char_samuel():
    """Dr. Samuel: kirlashmis sac ve duzenli sakal, altin yuvarlak gozluk, tuvit ceket, papyon, saat zinciri."""
    c = Canvas(64, 96, (0, 0, 0, 0))
    HAIR_DARK = hex_rgba("#525866")
    HAIR_MID = hex_rgba("#8A92A3")
    HAIR_HI = hex_rgba("#C2C9D6")
    TWEED_DARK = hex_rgba("#2E2119")
    TWEED_MID = hex_rgba("#4A3528")
    TWEED_HI = hex_rgba("#664A38")
    VEST_DARK = hex_rgba("#381520")
    VEST_MID = hex_rgba("#592233")

    # Warm tweed jacket & shoulders
    c.polygon([(9, 94), (11, 58), (23, 52), (41, 52), (53, 58), (55, 94)], TWEED_DARK)
    c.polygon([(12, 94), (14, 60), (24, 54), (40, 54), (50, 60), (52, 94)], TWEED_MID)
    # Subtle tweed pixel texture
    for ty in range(60, 93, 2):
        for tx in range(14, 50, 3):
            if (tx + ty) % 2 == 0:
                c.put(tx, ty, TWEED_HI)

    # Vest & shirt
    c.polygon([(24, 54), (40, 54), (38, 94), (26, 94)], VEST_MID)
    c.polygon([(27, 52), (37, 52), (32, 65)], SNOW_BRIGHT)
    # Classic bow tie
    c.polygon([(28, 56), (32, 58), (28, 60)], BORDO_MID)
    c.polygon([(36, 56), (32, 58), (36, 60)], BORDO_MID)
    c.rect(31, 57, 33, 59, BORDO_HI)
    # Jacket lapels
    c.polygon([(22, 55), (28, 78), (23, 80), (17, 60)], TWEED_HI)
    c.polygon([(42, 55), (36, 78), (41, 80), (47, 60)], TWEED_HI)
    # Vest buttons & gold pocket watch chain
    for by in (68, 76, 84):
        c.rect(31, by, 32, by + 1, GOLD_MID)
    # Draped watch chain across vest
    for cx in range(32, 41):
        cy = int(79 + 3 * math.sin((cx - 32) * math.pi / 8.0))
        c.put(cx, cy, GOLD_BRIGHT)

    # Neck
    c.rect(28, 45, 36, 54, SKIN_SHAD)

    # Hair back/sides (distinguished graying hair)
    c.ellipse(32, 27, 14, 14, HAIR_DARK)
    c.ellipse(32, 25, 13, 12, HAIR_MID)
    c.line(23, 17, 38, 17, HAIR_HI)

    # Face (older gentle doctor)
    c.ellipse(32, 31, 11, 13, SKIN_MID)
    c.ellipse(31, 30, 10, 12, SKIN_LIGHT)
    # Forehead wrinkles
    c.line(27, 23, 37, 23, SKIN_SHAD)
    c.line(28, 25, 36, 25, SKIN_SHAD)
    # Ears
    c.rect(20, 30, 21, 35, SKIN_SHAD)
    c.rect(42, 30, 43, 35, SKIN_SHAD)

    # Neat trimmed gray beard & mustache
    c.polygon([(22, 35), (25, 45), (32, 50), (39, 45), (42, 35), (39, 39), (32, 41), (25, 39)], HAIR_DARK)
    c.polygon([(24, 37), (27, 45), (32, 48), (37, 45), (40, 37), (37, 40), (32, 42), (27, 40)], HAIR_MID)
    # Mustache
    c.polygon([(26, 39), (32, 37), (38, 39), (37, 41), (27, 41)], HAIR_HI)
    c.line(29, 41, 35, 41, SKIN_DEEP)  # Mouth line under mustache

    # Eyes & bushy gray eyebrows
    draw_pixel_eye(c, 27, 30, hex_rgba("#38495E"))
    draw_pixel_eye(c, 37, 30, hex_rgba("#38495E"))
    c.line(24, 27, 29, 27, HAIR_HI)
    c.line(35, 27, 40, 27, HAIR_HI)

    # Round Gold-Rimmed Spectacles (iconic Dr. Samuel detail!)
    c.ring(27, 31, 4, 3, GOLD_BRIGHT)
    c.ring(37, 31, 4, 3, GOLD_BRIGHT)
    c.line(31, 30, 33, 30, GOLD_BRIGHT)  # Bridge
    # Subtle glass glint
    c.put(25, 29, SNOW_PURE)
    c.put(35, 29, SNOW_PURE)

    # Nose
    c.line(32, 30, 32, 36, SKIN_SHAD)
    c.put(31, 36, SKIN_DEEP)

    # Hair front wave
    c.polygon([(20, 24), (24, 15), (34, 14), (43, 18), (44, 25), (38, 19), (26, 19)], HAIR_MID)
    c.line(25, 16, 36, 16, HAIR_HI)

    c.add_outline(OUTLINE)
    c.save_png(os.path.join(CHARS_DIR, "char_samuel.png"), scale=6)


# =============================================================================
# IPUCU IKONLARI (32x32 -> 8x nearest -> 256x256 seffaf RGBA PNG)
# =============================================================================
def gen_clue_saat():
    """Kirik Cep Saati (23:47'de durmus, catlak camli altin cep saati)."""
    c = Canvas(32, 32, (0, 0, 0, 0))
    # Broken chain links trailing bottom-right
    for cx, cy in [(24, 24), (26, 26), (28, 25), (29, 27)]:
        c.rect(cx, cy, cx + 1, cy + 1, GOLD_MID)
    # Top crown & bail ring
    c.ring(15, 5, 3, 2, GOLD_MID)
    c.rect(14, 7, 16, 9, GOLD_DARK)
    # Gold watch body
    c.circle(15, 18, 10, GOLD_DARK)
    c.circle(15, 18, 9, GOLD_MID)
    c.circle(15, 18, 8, GOLD_BRIGHT)
    # Clock dial (cream white)
    c.circle(15, 18, 7, hex_rgba("#EFE7D6"))
    # Hour ticks
    for ang in range(0, 360, 30):
        tx = int(round(15 + 5.5 * math.cos(math.radians(ang))))
        ty = int(round(18 + 5.5 * math.sin(math.radians(ang))))
        c.put(tx, ty, WOOD_DARK)
    # Hands stopped at 23:47
    c.line(15, 18, 13, 14, OUTLINE)  # Hour hand (~11:45)
    c.line(15, 18, 10, 17, OUTLINE)  # Minute hand (~47 min)
    c.put(15, 18, BORDO_HI)
    # Cracked glass zig-zag!
    c.line(11, 13, 15, 17, BLUE_ICE)
    c.line(15, 17, 19, 15, BLUE_ICE)
    c.line(15, 17, 18, 23, BLUE_ICE)
    c.put(12, 13, SNOW_PURE)
    c.add_outline(OUTLINE)
    c.save_png(os.path.join(CLUES_DIR, "clue_saat.png"), scale=8)


def gen_clue_iplik():
    """Kirmizi Iplik (atki lifi — S kivrimli kirmizi yun iplik)."""
    c = Canvas(32, 32, (0, 0, 0, 0))
    RED_D = hex_rgba("#6E1020")
    RED_M = hex_rgba("#B51F38")
    RED_B = hex_rgba("#EB445A")
    # Smooth S-curve thick yarn strand
    pts = []
    for i in range(44):
        t = i / 43.0
        x = int(round(5 + t * 22))
        y = int(round(16 + 7.5 * math.sin(t * math.pi * 2.1 - 0.4)))
        pts.append((x, y))
    for i, (x, y) in enumerate(pts):
        c.circle(x, y, 2, RED_D)
    for i, (x, y) in enumerate(pts):
        c.put(x, y, RED_M)
        c.put(x, y - 1, RED_B if i % 3 == 0 else RED_M)
    # Frayed fiber ends on both tips
    c.line(4, 14, 2, 12, RED_B)
    c.line(4, 15, 2, 17, RED_M)
    c.line(27, 14, 29, 12, RED_B)
    c.line(27, 15, 29, 18, RED_M)
    # Little stray wool fiber loops
    c.put(11, 8, RED_B)
    c.put(20, 24, RED_B)
    c.add_outline(OUTLINE)
    c.save_png(os.path.join(CLUES_DIR, "clue_iplik.png"), scale=8)


def gen_clue_mektup():
    """Yarim Kalmis Mektup (sararmis parsomen, el yazisi ve kirik kirmizi balmumu muhur)."""
    c = Canvas(32, 32, (0, 0, 0, 0))
    PARCH_D = hex_rgba("#B89F74")
    PARCH_M = hex_rgba("#DEC89B")
    PARCH_L = hex_rgba("#F2E5C6")
    # Slightly tilted parchment sheet
    c.polygon([(6, 5), (25, 4), (27, 26), (7, 28)], PARCH_D)
    c.polygon([(7, 6), (24, 5), (26, 25), (8, 27)], PARCH_M)
    c.polygon([(8, 7), (23, 6), (24, 18), (9, 19)], PARCH_L)
    # Handwritten ink lines (stops half-way!)
    for ly, lx2 in [(10, 21), (13, 22), (16, 19), (19, 15)]:
        c.line(10, ly, lx2, ly, WOOD_DARK)
    # Ink blot where writer stopped suddenly
    c.circle(17, 19, 1, NAVY_DEEP)
    # Cracked red wax seal at bottom-right
    c.circle(21, 23, 4, BORDO_DARK)
    c.circle(21, 23, 3, BORDO_HI)
    c.put(20, 22, hex_rgba("#FF7A8A"))
    c.line(19, 25, 23, 21, OUTLINE)  # crack across wax
    c.add_outline(OUTLINE)
    c.save_png(os.path.join(CLUES_DIR, "clue_mektup.png"), scale=8)


def gen_clue_gecit():
    """Yaglanmis Gizli Gecit Anahtari (antik pirinc iskelet anahtar + yag damlalari)."""
    c = Canvas(32, 32, (0, 0, 0, 0))
    # Ornate bow (handle) top-left
    c.ring(10, 10, 6, 3, GOLD_DARK)
    c.ring(10, 10, 5, 4, GOLD_BRIGHT)
    c.put(10, 4, GOLD_BRIGHT)
    c.put(4, 10, GOLD_BRIGHT)
    # Diagonal shaft down to bottom-right
    c.line(14, 14, 26, 26, GOLD_DARK, thickness=3)
    c.line(14, 14, 26, 26, GOLD_BRIGHT, thickness=1)
    # Key teeth
    c.line(21, 21, 18, 24, GOLD_MID, thickness=2)
    c.line(24, 24, 21, 27, GOLD_MID, thickness=2)
    c.put(19, 24, GOLD_BRIGHT)
    # Dark fresh oil droplets glistening on shaft/teeth!
    c.circle(25, 19, 2, hex_rgba("#1E2836"))
    c.put(25, 18, BLUE_ICE)
    c.circle(17, 27, 2, hex_rgba("#1E2836"))
    c.put(17, 26, BLUE_ICE)
    c.add_outline(OUTLINE)
    c.save_png(os.path.join(CLUES_DIR, "clue_gecit.png"), scale=8)


def gen_clue_salter():
    """Elle Indirilmis Salter (metal elektrik kutusu, kirmizi kol asagida, camur lekesi)."""
    c = Canvas(32, 32, (0, 0, 0, 0))
    # Heavy industrial metal box
    c.rect(5, 4, 26, 28, STONE_DARK)
    c.rect(6, 5, 25, 27, STONE_MID)
    c.rect(7, 6, 24, 26, STONE_LIGHT)
    # Yellow/black hazard stripe at top
    for sx in range(7, 24, 4):
        c.rect(sx, 6, sx + 1, 8, GOLD_BRIGHT)
        c.rect(sx + 2, 6, min(24, sx + 3), 8, WOOD_BLACK)
    # Inner switch slot
    c.rect(12, 11, 19, 23, WOOD_BLACK)
    # Lever arm pulled DOWN
    c.rect(14, 17, 17, 23, SNOW_DARK)
    c.rect(10, 21, 21, 25, BORDO_DARK)
    c.rect(11, 21, 20, 24, BORDO_HI)
    c.line(11, 21, 20, 21, hex_rgba("#FF7A8A"))
    # Mud smear on handle & bottom corner
    c.circle(20, 25, 2, WOOD_MID)
    c.circle(23, 26, 2, WOOD_DARK)
    c.put(18, 23, WOOD_MID)
    c.add_outline(OUTLINE)
    c.save_png(os.path.join(CLUES_DIR, "clue_salter.png"), scale=8)


def gen_char_devin():
    """Dedektif Devin Vance: koyu fotr sapka, koyu kahve trenckot, koyu kirmizi atki, ince gotik cerceveli 16-bit portre (96x144 -> 4x -> 384x576)."""
    c = Canvas(96, 144, hex_rgba("#090B12"))

    # --- Gotik malikane arka plani (diger 5 gercek portreyle birebir uyumlu atmosfer) ---
    c.grad_v(2, 2, 93, 141, hex_rgba("#0B0E17"), hex_rgba("#11131D"))
    # Sol arka plan: karli gotik pencere
    c.rect(5, 8, 25, 76, hex_rgba("#0C0F18"))
    c.grad_v(7, 10, 23, 74, hex_rgba("#16233B"), hex_rgba("#24395C"))
    for wy in (26, 44, 62):
        c.rect(7, wy, 23, wy + 1, hex_rgba("#0D1018"))
    c.rect(14, 10, 15, 74, hex_rgba("#0D1018"))
    # Sol pencere onunde 3 mumlu samdan
    c.radial_glow(14, 54, 16, GOLD_MID, max_alpha=65)
    c.rect(13, 62, 15, 74, hex_rgba("#4A3426"))
    c.rect(9, 64, 19, 65, hex_rgba("#5C412F"))
    for mx, mh in ((10, 56), (14, 53), (18, 57)):
        c.rect(mx, mh, mx + 1, 63, SNOW_MID)
        c.put(mx, mh - 2, FLAME_CORE)
        c.put(mx, mh - 1, FLAME_MID)
    # Sag arka plan: bulanik altin cerceveli eski tablo
    c.rect(75, 24, 92, 56, hex_rgba("#3B2B1E"))
    c.rect(77, 26, 91, 54, hex_rgba("#13121A"))
    c.rect_outline(76, 25, 92, 55, hex_rgba("#6E5138"))
    c.circle(85, 38, 4, hex_rgba("#4E3C32"))
    c.rect(80, 43, 90, 52, hex_rgba("#1E181B"))

    # --- Renk Paleti (Devin Vance) ---
    TRENCH_BLACK = hex_rgba("#170E0B")
    TRENCH_DARK = hex_rgba("#2A1A13")
    TRENCH_MID = hex_rgba("#422A1F")
    TRENCH_LIGHT = hex_rgba("#5E3D2D")
    TRENCH_HI = hex_rgba("#7A533E")

    SCARF_DARK = hex_rgba("#4A0D18")
    SCARF_MID = hex_rgba("#7A192B")
    SCARF_LIGHT = hex_rgba("#A3263D")
    SCARF_HI = hex_rgba("#C43B52")

    HAT_DARK = hex_rgba("#14151D")
    HAT_MID = hex_rgba("#242736")
    HAT_LIGHT = hex_rgba("#383E54")
    HAT_BAND = hex_rgba("#631826")

    HAIR_DARK = hex_rgba("#1B1412")
    HAIR_MID = hex_rgba("#362620")

    SK_DEEP = hex_rgba("#5C3D31")
    SK_SHAD = hex_rgba("#8C6553")
    SK_MID = hex_rgba("#BC937D")
    SK_LIGHT = hex_rgba("#D8B19A")
    SK_HI = hex_rgba("#E8C8B4")

    # --- Koyu Kahve Trenckot (omuzlar & govde: y=76..142) ---
    c.polygon([(3, 142), (7, 94), (24, 80), (70, 80), (88, 94), (92, 142)], OUTLINE)
    c.polygon([(5, 142), (9, 95), (25, 82), (69, 82), (86, 95), (90, 142)], TRENCH_DARK)
    # Sol/sag omuz isik ve golge bloklari
    c.polygon([(8, 142), (11, 96), (27, 84), (42, 86), (34, 142)], TRENCH_MID)
    c.polygon([(64, 84), (84, 96), (88, 142), (68, 142)], TRENCH_BLACK)
    # Trenckot omuz apoletleri & dikis cizgileri
    c.line(12, 95, 28, 84, TRENCH_HI, thickness=2)
    c.line(14, 98, 28, 88, TRENCH_LIGHT)
    c.line(68, 84, 84, 95, TRENCH_MID)

    # Ic koyu yelek & kravat ucgeni
    c.polygon([(38, 86), (62, 86), (57, 142), (40, 142)], hex_rgba("#181A22"))
    c.polygon([(41, 88), (59, 88), (55, 142), (43, 142)], hex_rgba("#232733"))

    # Genis kalkik trenckot yakalari (noir siluet!)
    # Sol kalkik yaka
    c.polygon([(24, 84), (31, 68), (42, 76), (45, 114), (29, 108), (19, 92)], OUTLINE)
    c.polygon([(26, 84), (32, 71), (40, 77), (43, 111), (30, 106), (21, 92)], TRENCH_LIGHT)
    c.polygon([(27, 85), (32, 74), (38, 79), (40, 106), (30, 102)], TRENCH_MID)
    c.line(31, 71, 21, 92, TRENCH_HI)
    # Sag kalkik yaka
    c.polygon([(70, 84), (65, 69), (55, 76), (53, 112), (66, 106), (75, 92)], OUTLINE)
    c.polygon([(68, 84), (64, 71), (56, 77), (55, 109), (65, 104), (73, 92)], TRENCH_MID)
    c.polygon([(67, 85), (63, 75), (57, 79), (56, 104), (64, 100)], TRENCH_DARK)
    # Kruvaze trenckot pirinc dugmeleri
    for bx, by in ((34, 116), (34, 129), (62, 116), (62, 129)):
        c.circle(bx, by, 2, OUTLINE)
        c.rect(bx - 1, by - 1, bx + 1, by + 1, GOLD_DARK)
        c.put(bx - 1, by - 1, GOLD_BRIGHT)
    # Yaka alti dikey kat golgeleri
    c.line(47, 102, 47, 141, OUTLINE, thickness=2)
    c.line(23, 108, 19, 141, TRENCH_BLACK, thickness=2)
    c.line(74, 108, 78, 141, TRENCH_BLACK, thickness=2)

    # --- Koyu Kirmizi Orgu Atki (boynun etrafi ve gogusten asagi sarkan uc) ---
    c.ellipse(49, 79, 17, 9, OUTLINE)
    c.ellipse(49, 79, 16, 8, SCARF_DARK)
    c.ellipse(48, 77, 15, 7, SCARF_MID)
    # Atki katman kıvrimlari
    c.line(35, 76, 61, 74, SCARF_LIGHT, thickness=2)
    c.line(37, 81, 61, 79, SCARF_DARK, thickness=2)
    c.line(38, 79, 59, 77, SCARF_HI)
    # Gogusten asagi sarkan koyu kirmizi atki ucu
    c.polygon([(40, 84), (55, 84), (53, 118), (41, 116)], OUTLINE)
    c.polygon([(41, 85), (54, 85), (52, 116), (42, 114)], SCARF_MID)
    c.polygon([(42, 86), (48, 86), (47, 114), (42, 113)], SCARF_LIGHT)
    # Atki orgu dokusu
    for sy in range(88, 114, 4):
        c.line(42, sy, 52, sy + 1, SCARF_DARK)
        c.put(45, sy - 1, SCARF_HI)

    # --- Boyun ---
    c.rect(39, 64, 57, 74, SK_SHAD)
    c.rect(41, 65, 53, 73, SK_MID)
    c.line(40, 66, 56, 69, SK_DEEP, thickness=2)  # cene alti golgesi

    # --- Bas & Yuz (3/4 hafif saga bakan guclu dedektif portresi: y=34..69) ---
    # Kulak (sol)
    c.ellipse(32, 51, 4, 6, OUTLINE)
    c.ellipse(33, 51, 3, 5, SK_SHAD)
    c.line(32, 49, 34, 53, SK_DEEP)

    # Yuz ana silueti (keskin ceneli noir yuz)
    face_pts = [
        (34, 38), (64, 38), (66, 49), (64, 60),
        (56, 68), (47, 69), (38, 63), (34, 53),
    ]
    c.polygon(face_pts, OUTLINE)
    face_in = [
        (35, 39), (63, 39), (65, 49), (63, 59),
        (55, 67), (47, 68), (39, 62), (35, 53),
    ]
    c.polygon(face_in, SK_MID)
    # Sol yanak/alin sicak isik
    c.polygon([(37, 41), (56, 41), (57, 56), (49, 65), (41, 61), (37, 52)], SK_LIGHT)
    c.polygon([(40, 44), (50, 44), (48, 54), (41, 53)], SK_HI)
    # Sag yanak & sapka siperligi golgesi
    c.rect(35, 38, 64, 43, SK_SHAD)
    c.polygon([(58, 43), (64, 43), (63, 59), (56, 66), (55, 55)], SK_SHAD)

    # Hafif noir kirli sakal / cene dokusu
    for sy in range(58, 68):
        for sx in range(40, 62):
            if (sx + sy) % 2 == 0 and c.get(sx, sy)[3] > 0:
                if sx > 42 and sy > 59:
                    c.put(sx, sy, (SK_DEEP[0], SK_DEEP[1], SK_DEEP[2], 95))

    # Gozler & catik kararli kaslar (y=46..50)
    # Sol goz
    c.rect(42, 47, 49, 49, hex_rgba("#ECE8E2"))
    c.rect(45, 47, 47, 49, hex_rgba("#2B3B4A"))
    c.put(46, 47, hex_rgba("#FFFFFF"))
    c.line(41, 46, 50, 46, OUTLINE, thickness=2)
    c.line(40, 44, 50, 45, HAIR_DARK, thickness=2)  # sol kas
    # Sag goz (3/4 acida hafif daha dar)
    c.rect(56, 47, 62, 49, hex_rgba("#DFDAD3"))
    c.rect(58, 47, 60, 49, hex_rgba("#24313E"))
    c.put(59, 47, hex_rgba("#FFFFFF"))
    c.line(55, 46, 63, 46, OUTLINE, thickness=2)
    c.line(55, 45, 64, 44, HAIR_DARK, thickness=2)  # sag kas
    # Goz alti ince golge (yorgun dedektif)
    c.line(43, 50, 48, 50, SK_SHAD)
    c.line(57, 50, 61, 50, SK_SHAD)

    # Burun (keskin hat)
    c.line(53, 46, 55, 55, SK_SHAD, thickness=2)
    c.line(52, 47, 53, 54, SK_HI)
    c.line(51, 56, 56, 56, SK_DEEP)

    # Agiz (ciddi, kararli ince ifade)
    c.line(47, 61, 56, 61, SK_DEEP, thickness=1)
    c.line(48, 62, 55, 62, hex_rgba("#8A5B4E"))
    c.line(49, 64, 53, 64, SK_SHAD)

    # Sapka altindan gorunen koyu kahve saclar
    c.polygon([(31, 38), (37, 38), (36, 48), (32, 47)], HAIR_DARK)
    c.line(33, 39, 34, 46, HAIR_MID)
    c.polygon([(62, 38), (66, 38), (66, 44), (63, 44)], HAIR_DARK)

    # --- Koyu Noir Fotr Sapka (y=12..40) ---
    # Sapka taci (crown)
    c.polygon([(26, 35), (32, 15), (48, 17), (64, 14), (70, 35)], OUTLINE)
    c.polygon([(28, 34), (33, 17), (48, 19), (63, 16), (68, 34)], HAT_MID)
    # Tac sag golge & sol isik
    c.polygon([(50, 19), (63, 16), (68, 34), (52, 34)], HAT_DARK)
    c.line(34, 18, 47, 20, HAT_LIGHT, thickness=2)
    c.line(31, 24, 45, 25, HAT_LIGHT)
    # Koyu bordo sapka seridi (siperligin hemen ustunde gorunur!)
    c.polygon([(28, 27), (68, 26), (69, 30), (27, 31)], HAT_BAND)
    c.line(29, 28, 52, 27, SCARF_LIGHT)
    # Genis siperlik (brim — hafif asagi egimli noir stil)
    c.ellipse(49, 36, 32, 7, OUTLINE)
    c.ellipse(49, 36, 30, 6, HAT_DARK)
    c.line(21, 36, 62, 34, HAT_LIGHT, thickness=2)
    c.line(23, 38, 74, 37, OUTLINE)
    c.line(25, 39, 70, 39, HAT_MID)

    # --- Ince Gotik Antik Bronz/Altin Cerceve (diger 5 gercek portreyle birebir uyumlu!) ---
    FRAME_OUT = hex_rgba("#09080C")
    FRAME_MID = hex_rgba("#8A684D")
    FRAME_HI = hex_rgba("#AD8767")
    # Dis 2px koyu kenar
    c.rect_outline(0, 0, 95, 143, FRAME_OUT, t=2)
    # Ince antik bronz cizgi
    c.rect_outline(2, 2, 93, 141, FRAME_MID, t=1)
    c.line(3, 2, 92, 2, FRAME_HI)
    c.line(2, 3, 2, 140, FRAME_HI)
    # 4 kose piksel suslemesi
    for cx, cy, dx, dy in ((3, 3, 1, 1), (92, 3, -1, 1), (3, 140, 1, -1), (92, 140, -1, -1)):
        c.rect(cx, cy, cx + dx * 3, cy + dy * 3, FRAME_OUT)
        c.put(cx + dx * 1, cy + dy * 1, FRAME_HI)
        c.put(cx + dx * 3, cy + dy * 1, FRAME_MID)
        c.put(cx + dx * 1, cy + dy * 3, FRAME_MID)
        c.put(cx + dx * 2, cy + dy * 2, FRAME_MID)

    c.save_png(os.path.join(CHARS_DIR, "char_devin.png"), scale=4)


def main():
    overwrite_all = "--overwrite-all" in sys.argv
    include_chars = "--include-placeholder-chars" in sys.argv

    # 19/19 gorselin tamami artik %100 gercek pixel-art!
    # Varsayilan calismada HICBIR gercek gorsel ezilmez (yalnizca --overwrite-all ile).
    if overwrite_all:
        gen_bg_menu()
        gen_bg_salon()
        gen_bg_kutuphane()
        gen_bg_bahce()
        gen_bg_final_dogru()
        gen_bg_final_yanlis()
    else:
        print("Skipping all real bg_*.png (8/8 real backgrounds are managed by import_real_assets.ps1).")

    if overwrite_all or include_chars:
        gen_char_devin()
        if include_chars:
            gen_char_eleanor()
            gen_char_victor()
            gen_char_samuel()
    else:
        print("Skipping all real char_*.png (6/6 real portraits — Devin + 5 transparent suspects — are protected).")

    if overwrite_all:
        gen_clue_saat()
        gen_clue_iplik()
        gen_clue_mektup()
        gen_clue_gecit()
        gen_clue_salter()
    else:
        print("Skipping real clue_*.png (5/5 real transparent clues are managed by import_real_assets.ps1).")
    print("Asset generator finished safely (19/19 real assets protected).")


if __name__ == "__main__":
    main()
