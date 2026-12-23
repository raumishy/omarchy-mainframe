#!/usr/bin/env python3
"""make-sounds.py: rebuilds Mainframe's sounds from scratch (no recordings, no samples).
Writes sounds/modem.wav (a 56k dial-up handshake that dials 867-5309) and sounds/logoff.wav.
By Raum & Wren, MIT. Run: python3 tools/make-sounds.py"""
import math, os, struct, wave
SR = 44100
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sounds")
# --- Mainframe mode: a 56k dial-up handshake, squeals and all (2026-12-21) ---
def _modem():
    import random; rnd = random.Random(56); o = []
    def tones(fs, d, a=.22):
        n = int(SR * d)
        for i in range(n):
            t = i / SR; e = min(1, i / 200, (n - i) / 200)
            o.append(a * e * sum(math.sin(2 * math.pi * f * t) for f in fs) / len(fs))
    def gap(d): o.extend([0.0] * int(SR * d))
    tones([350, 440], .7, .16); gap(.15)                                  # dial tone
    ROW = {"1": 697, "2": 697, "3": 697, "4": 770, "5": 770, "6": 770, "7": 852, "8": 852, "9": 852, "*": 941, "0": 941, "#": 941}
    COL = {"1": 1209, "4": 1209, "7": 1209, "*": 1209, "2": 1336, "5": 1336, "8": 1336, "0": 1336, "3": 1477, "6": 1477, "9": 1477, "#": 1477}
    for d in "8675309":                                                  # Jenny. Obviously.
        tones([ROW[d], COL[d]], .09, .22); gap(.06)
    gap(.35); tones([440, 480], .9, .14); gap(.5)                       # ring...
    tones([2100], .9, .2)                                                # answer tone
    for k in range(3):                                                   # the famous squeals
        n = int(SR * .32); f0 = 1200 + 600 * k
        for i in range(n):
            t = i / SR; f = f0 + 900 * math.sin(2 * math.pi * 7 * t)
            o.append(.2 * math.sin(2 * math.pi * f * t) * (1 if (i // 220) % 2 else .5))
        gap(.04)
    n = int(SR * 1.4)                                                    # the hiss of data
    for i in range(n):
        e = min(1, i / 2000, (n - i) / 4000)
        o.append(.13 * e * ((rnd.random() * 2 - 1) * .7 + .3 * math.sin(2 * math.pi * 1800 * i / SR)))
    return o

SOUNDS = {
    "modem": [{"raw": _modem()}],
    "logoff": [(3600, 3300, .06, .30), .03, (3000, 2800, .06, .30), .03, (2300, 2250, .16, .30)],
}
def render(recipe):
    out = []
    for note in recipe:
        if isinstance(note, dict) and "raw" in note:  # ready-made samples (e.g. the modem)
            out += note["raw"]; continue
        if isinstance(note, dict):               # {"slide": [(hz, seconds), ...], "amp": x}: one long curvy line
            pts, amp, ph = note["slide"], note["amp"], 0.0
            total = sum(d for _, d in pts); n = int(SR * total)
            starts = [sum(d for _, d in pts[:i]) for i in range(len(pts))]
            for i in range(n):
                t = i / SR
                j = max(k for k in range(len(pts)) if starts[k] <= t)
                f, d = pts[j]; x = (t - starts[j]) / d
                if j + 1 < len(pts) and x > .35:   # rest on the note a moment, then curve to the next
                    y = (x - .35) / .65; y = y * y * (3 - 2 * y)
                    f = f * (pts[j + 1][0] / f) ** y
                f *= 1 + .006 * math.sin(2 * math.pi * 5 * t)      # a little wobble
                ph += 2 * math.pi * f / SR
                env = min(1, t / .08, (total - t) / .25)
                out.append(amp * env * (math.sin(ph) + .2 * math.sin(2 * ph)))
            continue
        if isinstance(note, (int, float)):
            out += [0.0] * int(SR * note); continue
        f0, f1, dur, amp = note
        n = int(SR * dur)
        for i in range(n):
            t = i / SR
            ph = 2 * math.pi * (f0 * t + (f1 - f0) * t * t / (2 * dur))
            out.append(amp * math.sin(math.pi * i / n) ** 2 * (math.sin(ph) + .25 * math.sin(2 * ph)))
    return out

os.makedirs(OUT, exist_ok=True)
for name, recipe in SOUNDS.items():
    s = render(recipe)
    with wave.open(os.path.join(OUT, name + ".wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x)) * 32767)) for x in s))
    print(f"{name:7s} {len(s)/SR:.2f}s")
