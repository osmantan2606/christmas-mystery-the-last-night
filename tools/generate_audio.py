#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Christmas Mystery: The Last Midnight — Sound Design Pack Audio Generator
Saf Python (array, math, os, random, struct, wave). Harici kutuphane gerektirmez.

22050 Hz 16-bit PCM .wav olarak Sound Design Pack'teki 23 ses dosyasinin tamamini uretir:
  - game/audio/bgm/      : 5 ana muzik (puruzsuz crossfade loop, 16-20 sn)
  - game/audio/ambience/ : 4 ortam sesi (puruzsuz crossfade loop, 8-10 sn)
  - game/audio/sfx/      : 14 ses efekti
"""

import array
import math
import os
import random
import wave

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BGM_DIR = os.path.join(ROOT_DIR, "game", "audio", "bgm")
AMB_DIR = os.path.join(ROOT_DIR, "game", "audio", "ambience")
SFX_DIR = os.path.join(ROOT_DIR, "game", "audio", "sfx")

SR = 22050
TWO_PI = 2.0 * math.pi


def note_freq(midi):
    return 440.0 * (2.0 ** ((midi - 69) / 12.0))


def make_buf(seconds):
    return [0.0] * int(round(seconds * SR))


def mix_add(dst, src, start_sec, gain=1.0):
    s0 = int(round(start_sec * SR))
    n_dst = len(dst)
    for i, v in enumerate(src):
        idx = s0 + i
        if 0 <= idx < n_dst:
            dst[idx] += v * gain


def one_pole_lp(buf, cutoff_hz):
    if cutoff_hz <= 0:
        return list(buf)
    rc = 1.0 / (TWO_PI * cutoff_hz)
    dt = 1.0 / SR
    a = dt / (rc + dt)
    out = [0.0] * len(buf)
    y = 0.0
    for i, x in enumerate(buf):
        y += a * (x - y)
        out[i] = y
    return out


def one_pole_hp(buf, cutoff_hz):
    lp = one_pole_lp(buf, cutoff_hz)
    return [buf[i] - lp[i] for i in range(len(buf))]


def add_reverb(buf, taps_ms=(47, 89, 143, 211), gains=(0.24, 0.18, 0.13, 0.08)):
    n = len(buf)
    out = list(buf)
    for ms, g in zip(taps_ms, gains):
        d = int(SR * ms / 1000.0)
        if d <= 0 or d >= n:
            continue
        for i in range(d, n):
            out[i] += buf[i - d] * g
    return out


def make_seamless_loop(buf, xfade_sec=1.5):
    """Son xfade_sec bolumu basa esit-guclu crossfade ile katlayarak citirtisiz loop olusturur."""
    xf = int(round(xfade_sec * SR))
    n = len(buf)
    if xf <= 0 or xf * 2 >= n:
        return buf
    body_len = n - xf
    out = buf[:body_len]
    for i in range(xf):
        t = i / float(xf)
        # Smooth cosine crossfade
        w_in = 0.5 - 0.5 * math.cos(math.pi * t)
        w_out = 1.0 - w_in
        out[i] = out[i] * w_in + buf[body_len + i] * w_out
    return out


def write_wav(path, buf, peak=0.82):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Remove DC offset
    mean = sum(buf) / max(1, len(buf))
    shifted = [x - mean for x in buf]
    max_abs = max((abs(x) for x in shifted), default=0.0)
    scale = (peak / max_abs) if max_abs > 1e-6 else 1.0

    pcm = array.array("h")
    for x in shifted:
        v = math.tanh(x * scale * 1.15) / math.tanh(1.15)
        iv = int(max(-32767, min(32767, round(v * 32767.0))))
        pcm.append(iv)

    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())
    dur = len(pcm) / float(SR)
    size_kb = os.path.getsize(path) / 1024.0
    print(f"Generated {os.path.relpath(path, ROOT_DIR):<42} {dur:5.2f}s  ({size_kb:6.1f} KB)")


# =============================================================================
# ENSTRUMAN SENTEZLEYICILERI
# =============================================================================
def synth_piano(midi, dur, amp=0.35, warm=True):
    f0 = note_freq(midi)
    n = int(round(dur * SR))
    out = [0.0] * n
    att = max(1, int(0.008 * SR))
    rel = max(1, int(min(0.18, dur * 0.25) * SR))
    w1 = TWO_PI * f0 / SR
    w2 = w1 * 2.0
    w3 = w1 * 3.0
    w4 = w1 * 4.0
    d1 = 2.1 / max(0.5, dur)
    d2 = 4.5 / max(0.5, dur)
    d3 = 7.2 / max(0.5, dur)
    d4 = 10.5 / max(0.5, dur)
    h2 = 0.28 if warm else 0.36
    h3 = 0.11 if warm else 0.18
    h4 = 0.04 if warm else 0.08
    for i in range(n):
        t = i / float(SR)
        env = 1.0
        if i < att:
            env = i / float(att)
        elif i > n - rel:
            env = (n - i) / float(rel)
        s = (
            math.sin(w1 * i) * math.exp(-d1 * t)
            + h2 * math.sin(w2 * i + 0.2) * math.exp(-d2 * t)
            + h3 * math.sin(w3 * i + 0.5) * math.exp(-d3 * t)
            + h4 * math.sin(w4 * i) * math.exp(-d4 * t)
        )
        out[i] = s * env * amp
    return out


def synth_pad(midis, dur, amp=0.16, attack=1.2, release=1.4):
    n = int(round(dur * SR))
    out = [0.0] * n
    att = max(1, int(attack * SR))
    rel = max(1, int(release * SR))
    freqs = []
    for m in midis:
        f = note_freq(m)
        freqs.append((f * 0.9985, 0.55))
        freqs.append((f * 1.0015, 0.55))
        freqs.append((f * 2.0, 0.14))
    w_list = [(TWO_PI * f / SR, g) for f, g in freqs]
    norm = amp / max(1.0, len(midis))
    for i in range(n):
        if i < att:
            env = 0.5 - 0.5 * math.cos(math.pi * i / float(att))
        elif i > n - rel:
            env = 0.5 - 0.5 * math.cos(math.pi * (n - i) / float(rel))
        else:
            env = 1.0
        s = 0.0
        for w, g in w_list:
            s += math.sin(w * i) * g
        out[i] = s * env * norm
    return out


def synth_bass(midi, dur, amp=0.32):
    f0 = note_freq(midi)
    n = int(round(dur * SR))
    out = [0.0] * n
    att = max(1, int(0.015 * SR))
    rel = max(1, int(min(0.12, dur * 0.25) * SR))
    w1 = TWO_PI * f0 / SR
    w2 = w1 * 2.0
    w3 = w1 * 3.0
    for i in range(n):
        t = i / float(SR)
        env = 1.0
        if i < att:
            env = i / float(att)
        elif i > n - rel:
            env = (n - i) / float(rel)
        dec = math.exp(-2.4 * t)
        s = (
            math.sin(w1 * i) * dec
            + 0.35 * math.sin(w2 * i) * math.exp(-4.5 * t)
            + 0.12 * math.sin(w3 * i) * math.exp(-7.0 * t)
        )
        out[i] = s * env * amp
    return out


def synth_bell(midi, dur, amp=0.28):
    f0 = note_freq(midi)
    n = int(round(dur * SR))
    out = [0.0] * n
    att = max(1, int(0.004 * SR))
    partials = [(1.0, 1.0, 1.5), (2.0, 0.45, 2.8), (2.756, 0.22, 4.2), (4.07, 0.10, 6.0)]
    w_p = [(TWO_PI * f0 * r / SR, g, d) for r, g, d in partials]
    for i in range(n):
        t = i / float(SR)
        env = (i / float(att)) if i < att else 1.0
        if i > n - int(0.08 * SR):
            env *= max(0.0, (n - i) / float(0.08 * SR))
        s = 0.0
        for w, g, d in w_p:
            s += g * math.sin(w * i) * math.exp(-d * t)
        out[i] = s * env * amp
    return out


def synth_wind_bed(dur, seed=10, cutoff=380.0, amp=0.14):
    rng = random.Random(seed)
    n = int(round(dur * SR))
    noise = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    low = one_pole_lp(one_pole_lp(noise, cutoff), cutoff * 1.15)
    out = [0.0] * n
    for i in range(n):
        t = i / float(SR)
        swell = 0.65 + 0.35 * math.sin(TWO_PI * 0.13 * t + 0.4) * math.sin(TWO_PI * 0.07 * t)
        out[i] = low[i] * swell * amp * 3.5
    return out


# =============================================================================
# 1. BGM (5 ANA MUZIK — PURUZSUZ LOOP)
# =============================================================================
def gen_m1_winter_wind():
    """Karanlik kis ruzgari + derin C minor ambient pad + seyrek soguk piyano/can."""
    total = 20.0
    xf = 2.0
    buf = make_buf(total)
    wind = synth_wind_bed(total, seed=101, cutoff=340.0, amp=0.18)
    mix_add(buf, wind, 0.0, 1.0)

    # C minor / Ab / Fm / Gsus4 slow atmospheric pads
    chords = [
        (0.0, 5.5, [48, 55, 60, 63]),
        (4.5, 5.5, [44, 51, 56, 60]),
        (9.0, 5.5, [41, 48, 53, 56]),
        (13.5, 6.2, [43, 50, 55, 58]),
    ]
    for st, d, ns in chords:
        mix_add(buf, synth_pad(ns, d, amp=0.22, attack=1.4, release=1.6), st)

    # Sparse crystalline cold piano & bell motifs
    melody = [
        (1.0, 72, 2.8, True), (3.2, 75, 2.6, False), (5.5, 79, 3.0, True),
        (8.0, 74, 2.5, False), (10.5, 72, 2.8, True), (12.8, 68, 2.6, False),
        (15.2, 67, 3.0, True), (17.2, 70, 2.4, False),
    ]
    for st, m, d, is_bell in melody:
        sig = synth_bell(m, d, amp=0.14) if is_bell else synth_piano(m, d, amp=0.20, warm=False)
        mix_add(buf, sig, st)

    buf = add_reverb(buf, (61, 113, 179, 257), (0.28, 0.20, 0.14, 0.09))
    buf = make_seamless_loop(buf, xf)
    write_wav(os.path.join(BGM_DIR, "m1_winter_wind.wav"), buf, peak=0.76)


def gen_m2_gothic_piano():
    """Sakin, gizemli D minor gotik piyano arpejleri + yumusak bas."""
    total = 20.0
    xf = 2.0
    buf = make_buf(total)

    # 4-bar gothic progression x2 (each chord 2.25s = 18s loop body)
    prog = [
        (38, [50, 57, 62, 65, 69, 65, 62, 57]),  # Dm
        (34, [46, 53, 58, 62, 65, 62, 58, 53]),  # Bb
        (43, [55, 58, 62, 67, 70, 67, 62, 58]),  # Gm
        (45, [57, 61, 64, 69, 73, 69, 64, 61]),  # A
    ]
    step = 0.28125  # 8 notes = 2.25s
    t = 0.0
    for rep in range(2):
        for bass_m, arp in prog:
            if t + 2.25 > total:
                break
            mix_add(buf, synth_bass(bass_m, 2.2, amp=0.26), t)
            mix_add(buf, synth_pad([bass_m + 12, arp[1], arp[2]], 2.5, amp=0.10, attack=0.6, release=0.8), t)
            for idx, nm in enumerate(arp):
                vel = 0.24 if idx in (0, 4) else 0.17
                mix_add(buf, synth_piano(nm, 1.35, amp=vel, warm=True), t + idx * step)
            # Subtle upper melody counter-note on second repeat
            if rep == 1:
                mix_add(buf, synth_piano(arp[4] + 12, 1.8, amp=0.13, warm=True), t + step * 2)
            t += 2.25
    # Fill tail for seamless wrap
    mix_add(buf, synth_bass(38, 2.0, amp=0.25), 18.0)
    for idx, nm in enumerate(prog[0][1][:7]):
        mix_add(buf, synth_piano(nm, 1.2, amp=0.20, warm=True), 18.0 + idx * step)

    buf = add_reverb(buf, (53, 101, 163, 229), (0.26, 0.19, 0.13, 0.08))
    buf = make_seamless_loop(buf, xf)
    write_wav(os.path.join(BGM_DIR, "m2_gothic_piano.wav"), buf, peak=0.78)


def gen_m3_noir_crime():
    """Noir dedektif yuruyen kontrbas + gerilimli minor 7'li piyano akorlari."""
    total = 18.0
    xf = 2.0
    buf = make_buf(total)

    # Walking noir bass line (0.5s per beat -> 32 beats = 16s loop + 2s tail)
    walk = [
        36, 39, 41, 42, 43, 42, 41, 39,  # Cm noir walk
        41, 44, 46, 47, 48, 46, 44, 43,  # Fm noir walk
        36, 39, 43, 46, 44, 43, 41, 39,  # Cm7 -> Ab
        43, 46, 47, 50, 43, 41, 39, 38,  # G7 tension
        36, 39, 41, 42,                  # wrap tail
    ]
    for i, bm in enumerate(walk):
        st = i * 0.5
        if st >= total:
            break
        mix_add(buf, synth_bass(bm, 0.48, amp=0.34), st)

    # Sparse moody noir minor-7 / dim chords
    chords = [
        (0.0, [60, 63, 67, 70]), (2.5, [60, 63, 67, 70]),
        (4.0, [60, 65, 68, 72]), (6.5, [60, 65, 68, 72]),
        (8.0, [58, 63, 67, 70]), (10.5, [56, 60, 63, 68]),
        (12.0, [59, 62, 65, 68]), (14.5, [59, 62, 67, 71]),
        (16.0, [60, 63, 67, 70]),
    ]
    for st, ns in chords:
        for k, nm in enumerate(ns):
            mix_add(buf, synth_piano(nm, 1.9, amp=0.14, warm=True), st + k * 0.03)

    # Soft brushed jazz pulse (very gentle filtered noise on off-beats)
    rng = random.Random(303)
    for b in range(36):
        st = b * 0.5 + 0.25
        if st >= total - 0.1:
            break
        n_br = int(0.07 * SR)
        br = [rng.uniform(-1, 1) * math.exp(-i / (0.02 * SR)) for i in range(n_br)]
        br = one_pole_hp(one_pole_lp(br, 4800.0), 1800.0)
        mix_add(buf, br, st, gain=0.06)

    buf = add_reverb(buf, (43, 83, 137), (0.20, 0.14, 0.09))
    buf = make_seamless_loop(buf, xf)
    write_wav(os.path.join(BGM_DIR, "m3_noir_crime.wav"), buf, peak=0.78)


def gen_m4_haunted_past():
    """Karanlik, melankolik, agir tempolu yayli/piyano agiti (1986 yangini & yanlis finaller)."""
    total = 20.0
    xf = 2.0
    buf = make_buf(total)

    # Heavy dark pads: Am - Fmaj7 - Dm - E7
    pads = [
        (0.0, 5.2, [33, 45, 52, 57, 60]),
        (4.5, 5.2, [29, 41, 48, 53, 57]),
        (9.0, 5.2, [38, 45, 50, 53, 57]),
        (13.5, 6.2, [40, 44, 52, 56, 59]),
    ]
    for st, d, ns in pads:
        mix_add(buf, synth_pad(ns, d, amp=0.25, attack=1.3, release=1.5), st)

    # Slow mournful low piano lament
    notes = [
        (0.4, 64, 2.2), (2.2, 60, 2.0), (3.6, 59, 1.8),
        (5.0, 57, 2.6), (7.4, 60, 2.0),
        (9.5, 62, 2.4), (11.6, 65, 2.0), (13.0, 64, 1.8),
        (14.5, 56, 2.8), (16.8, 59, 2.4), (18.4, 64, 1.5),
    ]
    for st, m, d in notes:
        mix_add(buf, synth_piano(m, d, amp=0.23, warm=True), st)
        mix_add(buf, synth_piano(m - 12, d, amp=0.14, warm=True), st + 0.02)

    buf = add_reverb(buf, (71, 131, 211, 293), (0.30, 0.22, 0.16, 0.10))
    buf = make_seamless_loop(buf, xf)
    write_wav(os.path.join(BGM_DIR, "m4_haunted_past.wav"), buf, peak=0.78)


def gen_m5_hope_despair():
    """Duygusal, huzunlu ama duru piyano melodisi (Dogru final)."""
    total = 20.0
    xf = 2.0
    buf = make_buf(total)

    # Bittersweet dawn progression: Am9 -> Fmaj7 -> Cmaj7 -> G6
    pads = [
        (0.0, 5.0, [45, 52, 57, 60, 64]),
        (4.5, 5.0, [41, 48, 53, 57, 64]),
        (9.0, 5.0, [48, 55, 60, 64, 67]),
        (13.5, 6.2, [43, 50, 55, 59, 64]),
    ]
    for st, d, ns in pads:
        mix_add(buf, synth_pad(ns, d, amp=0.17, attack=1.2, release=1.4), st)

    # Tender, clear piano melody
    melody = [
        (0.0, 69, 1.6), (1.1, 72, 1.6), (2.2, 76, 2.2), (3.8, 74, 1.4),
        (4.6, 72, 2.0), (6.2, 69, 1.8), (7.6, 64, 2.0),
        (9.1, 67, 1.6), (10.2, 72, 1.8), (11.6, 74, 2.0), (13.0, 72, 1.6),
        (14.0, 71, 2.2), (15.8, 67, 1.8), (17.2, 69, 2.5),
    ]
    for st, m, d in melody:
        mix_add(buf, synth_piano(m, d, amp=0.26, warm=True), st)

    # Soft broken accompaniment
    accomp = [
        (0.0, 45), (0.75, 52), (1.5, 57), (2.25, 60), (3.0, 57), (3.75, 52),
        (4.5, 41), (5.25, 48), (6.0, 53), (6.75, 57), (7.5, 53), (8.25, 48),
        (9.0, 48), (9.75, 55), (10.5, 60), (11.25, 64), (12.0, 60), (12.75, 55),
        (13.5, 43), (14.25, 50), (15.0, 55), (15.75, 59), (16.5, 55), (17.25, 50),
        (18.0, 45), (18.75, 52), (19.5, 57),
    ]
    for st, m in accomp:
        mix_add(buf, synth_piano(m, 1.4, amp=0.14, warm=True), st)

    buf = add_reverb(buf, (59, 113, 181, 251), (0.28, 0.20, 0.14, 0.09))
    buf = make_seamless_loop(buf, xf)
    write_wav(os.path.join(BGM_DIR, "m5_hope_despair.wav"), buf, peak=0.78)


# =============================================================================
# 2. AMBIENCE (4 ORTAM SESI — PURUZSUZ LOOP)
# =============================================================================
def gen_blizzard_muffled():
    """Iceriden duyulan boguk kis firtinasi ve ruzgar ugultusu."""
    total = 11.5
    xf = 1.5
    rng = random.Random(201)
    n = int(round(total * SR))
    raw = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    low = one_pole_lp(one_pole_lp(raw, 260.0), 310.0)
    mid = one_pole_hp(one_pole_lp(raw, 720.0), 280.0)
    buf = [0.0] * n
    for i in range(n):
        t = i / float(SR)
        gust1 = 0.65 + 0.35 * math.sin(TWO_PI * 0.20 * t)
        gust2 = 0.50 + 0.50 * math.sin(TWO_PI * 0.30 * t + 1.2)
        whistle = 0.015 * gust2 * math.sin(TWO_PI * (340.0 + 35.0 * math.sin(TWO_PI * 0.20 * t)) * t)
        buf[i] = low[i] * gust1 * 2.2 + mid[i] * gust2 * 0.55 + whistle
    buf = make_seamless_loop(buf, xf)
    write_wav(os.path.join(AMB_DIR, "blizzard_muffled.wav"), buf, peak=0.68)


def gen_fireplace():
    """Sicak somine alev ugultusu + yumusak rastgele odun citirtilari."""
    total = 11.0
    xf = 1.0
    rng = random.Random(202)
    n = int(round(total * SR))
    raw = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    rumble = one_pole_lp(one_pole_lp(raw, 160.0), 190.0)
    hiss = one_pole_hp(one_pole_lp(raw, 1200.0), 300.0)
    buf = [rumble[i] * 2.4 + hiss[i] * 0.22 for i in range(n)]

    # Gentle random wood crackles
    for _ in range(75):
        st = rng.uniform(0.05, total - 0.15)
        dur = rng.uniform(0.012, 0.045)
        amp = rng.uniform(0.18, 0.65)
        cn = int(dur * SR)
        cr = [rng.uniform(-1.0, 1.0) * math.exp(-i / max(1.0, cn * 0.28)) for i in range(cn)]
        cr = one_pole_hp(one_pole_lp(cr, 4200.0), 1100.0)
        mix_add(buf, cr, st, gain=amp)

    buf = make_seamless_loop(buf, xf)
    write_wav(os.path.join(AMB_DIR, "fireplace.wav"), buf, peak=0.72)


def gen_clock_ticking():
    """Eski sarkacli duvar saati tok mekanik tik... tak... (1 Hz, 10 sn tam dongu)."""
    total = 10.0
    buf = make_buf(total)
    rng = random.Random(203)

    def make_tick(freq_wood, freq_metal, gain):
        n = int(0.09 * SR)
        out = [0.0] * n
        for i in range(n):
            t = i / float(SR)
            imp = rng.uniform(-1.0, 1.0) * math.exp(-t * 140.0)
            wood = math.sin(TWO_PI * freq_wood * t) * math.exp(-t * 58.0)
            metal = 0.45 * math.sin(TWO_PI * freq_metal * t) * math.exp(-t * 85.0)
            out[i] = (wood + metal + 0.35 * imp) * gain
        return one_pole_lp(out, 3600.0)

    tick = make_tick(880.0, 2150.0, 0.72)
    tock = make_tick(710.0, 1780.0, 0.64)
    for sec in range(10):
        mix_add(buf, tick if sec % 2 == 0 else tock, sec + 0.08)

    # Very subtle room tone
    room = one_pole_lp([rng.uniform(-1.0, 1.0) for _ in range(len(buf))], 220.0)
    for i in range(len(buf)):
        buf[i] += room[i] * 0.05
    buf = add_reverb(buf, (29, 67), (0.16, 0.09))
    write_wav(os.path.join(AMB_DIR, "clock_ticking.wav"), buf, peak=0.70)


def gen_generator_hum():
    """Dusuk frekansli eski jenerator ugultusu (50 Hz + harmonikler + hafif mekanik titreme)."""
    total = 8.0
    n = int(round(total * SR))
    rng = random.Random(204)
    noise = one_pole_lp([rng.uniform(-1.0, 1.0) for _ in range(n)], 320.0)
    buf = [0.0] * n
    # Exact integer cycles in 8.0 seconds -> naturally seamless loop!
    for i in range(n):
        t = i / float(SR)
        wobble = 0.92 + 0.08 * math.sin(TWO_PI * 1.5 * t)
        s = (
            0.55 * math.sin(TWO_PI * 50.0 * t)
            + 0.30 * math.sin(TWO_PI * 100.0 * t + 0.3)
            + 0.14 * math.sin(TWO_PI * 150.0 * t + 0.8)
            + 0.07 * math.sin(TWO_PI * 200.0 * t)
            + 0.25 * noise[i]
        )
        buf[i] = s * wobble
    write_wav(os.path.join(AMB_DIR, "generator_hum.wav"), buf, peak=0.62)


# =============================================================================
# 3. SFX (14 SES EFEKTI)
# =============================================================================
def gen_ui_click():
    """Kisa tok ahsap/altin UI tiki."""
    dur = 0.075
    n = int(dur * SR)
    out = [0.0] * n
    for i in range(n):
        t = i / float(SR)
        env = math.exp(-t * 85.0)
        f = 1350.0 * math.exp(-t * 14.0) + 420.0
        out[i] = (0.7 * math.sin(TWO_PI * f * t) + 0.3 * math.sin(TWO_PI * 2400.0 * t) * math.exp(-t * 130.0)) * env
    write_wav(os.path.join(SFX_DIR, "ui_click.wav"), out, peak=0.72)


def gen_clue_important():
    """Gizemli 3 notali kristal/piyano ipucu bulma tinisi."""
    buf = make_buf(1.15)
    for st, m in ((0.0, 74), (0.14, 77), (0.28, 81)):
        mix_add(buf, synth_bell(m, 0.85, amp=0.35), st)
        mix_add(buf, synth_piano(m - 12, 0.85, amp=0.22, warm=False), st)
    buf = add_reverb(buf, (41, 89, 149), (0.24, 0.16, 0.10))
    write_wav(os.path.join(SFX_DIR, "clue_important.wav"), buf, peak=0.80)


def gen_paper_rustle():
    """Yumusak filtrelenmis mektup/kagit hisirtisi."""
    rng = random.Random(301)
    dur = 0.48
    n = int(dur * SR)
    raw = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    filt = one_pole_hp(one_pole_lp(raw, 4200.0), 1100.0)
    out = [0.0] * n
    for i in range(n):
        t = i / float(SR)
        e1 = math.exp(-((t - 0.11) / 0.07) ** 2)
        e2 = 0.8 * math.exp(-((t - 0.29) / 0.09) ** 2)
        out[i] = filt[i] * (e1 + e2)
    write_wav(os.path.join(SFX_DIR, "paper_rustle.wav"), out, peak=0.74)


def gen_keys_jingle():
    """Gumus halkada birbirine carpan kucuk metal anahtarlar."""
    rng = random.Random(302)
    buf = make_buf(0.75)
    hits = [(0.02, 3400), (0.07, 4650), (0.13, 3920), (0.21, 5200), (0.28, 4180), (0.37, 4880)]
    for st, f0 in hits:
        n = int(0.32 * SR)
        sig = [0.0] * n
        for i in range(n):
            t = i / float(SR)
            s = (
                math.sin(TWO_PI * f0 * t) * math.exp(-t * 16.0)
                + 0.6 * math.sin(TWO_PI * f0 * 1.47 * t) * math.exp(-t * 22.0)
                + 0.35 * math.sin(TWO_PI * f0 * 2.13 * t) * math.exp(-t * 30.0)
                + 0.15 * rng.uniform(-1.0, 1.0) * math.exp(-t * 180.0)
            )
            sig[i] = s * 0.35
        mix_add(buf, sig, st)
    buf = add_reverb(buf, (23, 53), (0.18, 0.10))
    write_wav(os.path.join(SFX_DIR, "keys_jingle.wav"), buf, peak=0.76)


def gen_light_switch():
    """Mekanik salter klak sesi."""
    rng = random.Random(304)
    buf = make_buf(0.28)
    for st, f0, g in ((0.02, 1650.0, 0.75), (0.095, 920.0, 0.95)):
        n = int(0.08 * SR)
        sig = [
            (rng.uniform(-1.0, 1.0) * math.exp(-(i / float(SR)) * 120.0) + 0.6 * math.sin(TWO_PI * f0 * i / SR) * math.exp(-(i / float(SR)) * 90.0)) * g
            for i in range(n)
        ]
        sig = one_pole_lp(sig, 3800.0)
        mix_add(buf, sig, st)
    write_wav(os.path.join(SFX_DIR, "light_switch.wav"), buf, peak=0.80)


def gen_door_creak():
    """Eski agir ahsap kapi gicirtisi + yumusak kapanisi."""
    dur = 1.15
    n = int(dur * SR)
    buf = [0.0] * n
    phase = 0.0
    for i in range(n):
        t = i / float(SR)
        if t < 0.85:
            # Sweeping wooden hinge creak harmonics
            f = 220.0 + 185.0 * math.sin(math.pi * (t / 0.85)) + 32.0 * math.sin(TWO_PI * 11.0 * t)
            phase += TWO_PI * f / SR
            env = math.sin(math.pi * (t / 0.85)) ** 0.7
            # Sawtooth-like harmonic warmth
            s = 0.55 * math.sin(phase) + 0.32 * math.sin(2.0 * phase) + 0.18 * math.sin(3.0 * phase) + 0.10 * math.sin(5.0 * phase)
            buf[i] = s * env * 0.45
    buf = one_pole_lp(buf, 1900.0)
    # Soft wood latch thump at 0.90s
    rng = random.Random(305)
    thump = one_pole_lp([rng.uniform(-1, 1) * math.exp(-(i / float(SR)) * 32.0) + math.sin(TWO_PI * 95.0 * i / SR) * math.exp(-(i / float(SR)) * 22.0) for i in range(int(0.22 * SR))], 450.0)
    mix_add(buf, thump, 0.88, gain=0.65)
    buf = add_reverb(buf, (37, 83), (0.20, 0.12))
    write_wav(os.path.join(SFX_DIR, "door_creak.wav"), buf, peak=0.78)


def gen_door_heavy():
    """Agir kapi tok kapanma sesi."""
    rng = random.Random(306)
    dur = 0.65
    n = int(dur * SR)
    buf = [0.0] * n
    for i in range(n):
        t = i / float(SR)
        boom = math.sin(TWO_PI * (78.0 * math.exp(-t * 5.0) + 38.0) * t) * math.exp(-t * 11.0)
        slap = rng.uniform(-1.0, 1.0) * math.exp(-t * 45.0)
        buf[i] = boom * 0.9 + slap * 0.55
    buf = one_pole_lp(buf, 750.0)
    buf = add_reverb(buf, (41, 97, 157), (0.24, 0.15, 0.08))
    write_wav(os.path.join(SFX_DIR, "door_heavy.wav"), buf, peak=0.84)


def gen_footsteps(filename, seed, f_res, lp_hz, reverb_gain=0.14):
    rng = random.Random(seed)
    buf = make_buf(0.66)
    for st, mult in ((0.04, 1.0), (0.34, 0.88)):
        n = int(0.18 * SR)
        step_sig = [0.0] * n
        for i in range(n):
            t = i / float(SR)
            thud = math.sin(TWO_PI * (f_res * mult) * t) * math.exp(-t * 36.0)
            grit = rng.uniform(-1.0, 1.0) * math.exp(-t * 52.0)
            step_sig[i] = thud * 0.75 + grit * 0.55
        step_sig = one_pole_lp(step_sig, lp_hz)
        mix_add(buf, step_sig, st, gain=mult)
    if reverb_gain > 0:
        buf = add_reverb(buf, (31, 67), (reverb_gain, reverb_gain * 0.55))
    write_wav(os.path.join(SFX_DIR, filename), buf, peak=0.76)


def gen_heartbeat_suspense():
    """Derin gerilimli gum-gum... gum-gum kalp atisi."""
    buf = make_buf(1.85)

    def beat(f_start, dur, gain):
        n = int(dur * SR)
        out = [0.0] * n
        for i in range(n):
            t = i / float(SR)
            env = math.sin(min(1.0, t / 0.025) * math.pi * 0.5) * math.exp(-t * 14.0)
            f = f_start * math.exp(-t * 4.5) + 28.0
            out[i] = (math.sin(TWO_PI * f * t) + 0.35 * math.sin(TWO_PI * f * 2.0 * t) * math.exp(-t * 22.0)) * env * gain
        return one_pole_lp(out, 190.0)

    for cycle in (0.08, 0.96):
        mix_add(buf, beat(68.0, 0.28, 0.95), cycle)
        mix_add(buf, beat(54.0, 0.24, 0.70), cycle + 0.24)
    write_wav(os.path.join(SFX_DIR, "heartbeat_suspense.wav"), buf, peak=0.84)


def gen_suspense_sting():
    """Dramatik minor gerilim akoru/vurusu."""
    buf = make_buf(1.55)
    # Dark diminished / minor clash: D2 + D3 + F3 + Ab3 + C#4
    for m, g in ((38, 0.42), (50, 0.30), (53, 0.26), (56, 0.26), (61, 0.22)):
        mix_add(buf, synth_piano(m, 1.45, amp=g, warm=False), 0.02)
    mix_add(buf, synth_pad([38, 53, 56, 61], 1.45, amp=0.30, attack=0.05, release=0.9), 0.02)
    buf = add_reverb(buf, (47, 103, 173), (0.28, 0.19, 0.12))
    write_wav(os.path.join(SFX_DIR, "suspense_sting.wav"), buf, peak=0.84)


def gen_clock_twelve():
    """Gece yarisi agir malikane cani vurusu ve uzun yankisi."""
    buf = make_buf(2.60)
    # Deep cathedral/manor chime (A2 + E3 + A3 + C#4 partials)
    mix_add(buf, synth_bell(45, 2.50, amp=0.55), 0.03)
    mix_add(buf, synth_bell(57, 2.20, amp=0.30), 0.03)
    mix_add(buf, synth_bass(33, 2.10, amp=0.28), 0.03)
    buf = add_reverb(buf, (67, 137, 223, 317), (0.30, 0.22, 0.15, 0.10))
    write_wav(os.path.join(SFX_DIR, "clock_twelve.wav"), buf, peak=0.82)


def gen_fire_crackling():
    """Sominede harlayan kagit/alev citirtisi."""
    rng = random.Random(309)
    dur = 1.55
    n = int(dur * SR)
    raw = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    whoosh = one_pole_lp(raw, 420.0)
    buf = [0.0] * n
    for i in range(n):
        t = i / float(SR)
        env = math.sin(min(1.0, t / 0.22) * math.pi * 0.5) * math.exp(-max(0.0, t - 0.3) * 1.4)
        buf[i] = whoosh[i] * env * 1.8
    for _ in range(36):
        st = rng.uniform(0.08, 1.35)
        cn = int(rng.uniform(0.015, 0.045) * SR)
        cr = [rng.uniform(-1.0, 1.0) * math.exp(-i / max(1.0, cn * 0.3)) for i in range(cn)]
        cr = one_pole_hp(one_pole_lp(cr, 4800.0), 1200.0)
        mix_add(buf, cr, st, gain=rng.uniform(0.25, 0.75))
    write_wav(os.path.join(SFX_DIR, "fire_crackling.wav"), buf, peak=0.78)


def main():
    print("=== Generating 5 BGM tracks ===")
    gen_m1_winter_wind()
    gen_m2_gothic_piano()
    gen_m3_noir_crime()
    gen_m4_haunted_past()
    gen_m5_hope_despair()

    print("=== Generating 4 Ambience loops ===")
    gen_blizzard_muffled()
    gen_fireplace()
    gen_clock_ticking()
    gen_generator_hum()

    print("=== Generating 14 SFX ===")
    gen_ui_click()
    gen_clue_important()
    gen_paper_rustle()
    gen_keys_jingle()
    gen_light_switch()
    gen_door_creak()
    gen_door_heavy()
    gen_footsteps("footstep_wood.wav", seed=310, f_res=210.0, lp_hz=950.0, reverb_gain=0.14)
    gen_footsteps("footstep_carpet.wav", seed=311, f_res=125.0, lp_hz=360.0, reverb_gain=0.06)
    gen_footsteps("footstep_metal.wav", seed=312, f_res=680.0, lp_hz=2800.0, reverb_gain=0.22)
    gen_heartbeat_suspense()
    gen_suspense_sting()
    gen_clock_twelve()
    gen_fire_crackling()
    print("All 23 Sound Design Pack .wav audio files generated successfully.")


if __name__ == "__main__":
    main()
