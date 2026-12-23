#!/usr/bin/env python3
"""mainframe enhance [image] [--deeper] — Hollywood-grade image enhancement. Returns the exact same blob.\nEnhance far enough (--deeper, or 1 time in 20 by chance) and you find cake. Ctrl+C to abort the operation."""
import os, random, sys, time
G, C, M, Y, B, D, X = "\033[92m", "\033[96m", "\033[95m", "\033[93m", "\033[1m", "\033[2m", "\033[0m"
target = os.path.basename(sys.argv[1]) if len(sys.argv) > 1 else "suspect_doorknob_reflection.jpg"
def out(s, d=0.0): sys.stdout.write(s); sys.stdout.flush(); time.sleep(d)
BLOB = ["        ░░▒▒░░        ", "     ░▒▒▓▓▓▓▓▒▒░      ", "    ░▒▓▓██████▓▓▒░    ", "    ░▒▓▓██████▓▓▒░    ",
        "     ░▒▒▓▓▓▓▓▒▒░      ", "        ░░▒▒░░        "]
def quip():
    """Now and then, a random line from quips.txt beside this file."""
    import os, random
    if random.random() < 0.5: return ""
    try: lines = [l.strip() for l in open(os.path.join(os.path.dirname(os.path.realpath(__file__)), "quips.txt")) if l.strip() and not l.startswith("#")]
    except OSError: return ""
    return f"\n\033[2m  // {random.choice(lines)}\033[0m" if lines else ""

try:
    out("\033[2J\033[H")
    out(f"{G}{B}MAINFRAME ENHANCE v9001{X}   {D}target: {target}{X}\n\n")
    for l in BLOB: out(f"   {D}{l}{X}\n", .05)
    out("\n")
    for step in ["Inverting Gaussian quantum blur", "Rerouting etheric pixels through the deflector dish",
                 "Consulting the reflection in a cat's eye", "Interpolating pixels that were never there",
                 "Asking the pixels nicely", "Tapping the vacuum (we were told not to)"]:
        out(f"{C}[*]{X} {step} ")
        for _ in range(random.randint(5, 12)): out(f"{G}.{X}", .06)
        out(f" {G}OK{X}\n", .1)
    out("\n")
    deeper = any(a in ("--deeper", "--further", "harder", "more") for a in sys.argv[1:]) or random.random() < 0.05
    zooms = ["2x", "4x", "16x", "256x", "9001x"] + (["90,010x", "1,000,000x", "PLANCK LENGTH", "PAST THE PIXELS"] if deeper else [])
    for zoom in zooms:
        out(f"{M}ZOOM {zoom:>14}{X}  {Y}ENHANCE.{X}\n", .45)
    if deeper:   # easter egg (Raum's idea): enhance far enough and you find cake
        out(f"\n{C}[!]{X} anomaly detected at the bottom of reality...\n\n", 1.0)
        for l in ["            (  )  (  )", "             )(    )(", "          ___||____||___",
                  "         {~~~~~~~~~~~~~~}", "         |  ~ CAKE ~ 🎂  |", "         |______________|"]:
            out(f"   {Y}{l}{X}\n", .12)
        out(f"\n   {B}{G}YOU FOUND THE CAKE.{X}  {D}(no one can say for sure that it isn't a lie.){X}\n")
        sys.exit(0)
    out("\n")
    for pct in range(0, 101, 5):
        out(f"\r{G}RECONSTRUCTING ETHERIC PIXELS{X} [{'▓' * (pct // 5)}{'░' * (20 - pct // 5)}] {pct:3d}%", .07)
    out("\n\n")
    for l in BLOB: out(f"   {G}{l}{X}\n", .05)
    out(f"\n   {B}{G}ENHANCED.{X}  {D}(it is the same blob. it was always the same blob.){X}\n" + quip() + "\n")
except KeyboardInterrupt:
    out(f"\n{Y}ENHANCEMENT ABORTED. THE PIXELS REMAIN UNENHANCED.{X}\n")
