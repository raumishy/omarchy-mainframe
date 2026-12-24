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

ALBUM = os.path.join(os.path.dirname(os.path.realpath(__file__)), "album")
def picture(name):
    """Show one album picture (pre-rendered colored blocks), or the classic blob."""
    if name == "blob":
        for l in BLOB: out(f"   {G}{l}{X}\n", .03)
        return
    with open(os.path.join(ALBUM, name + ".ans")) as f:
        for l in f: out("   " + l, .004)
NICE = {"llama": "a llama", "sweet-potatoes": "delightful carbohydrates, hiding their surely diabolical intent", "rubber-duck": "a rubber duck",
        "capybara": "a capybara (unbothered)", "pineapple": "a pineapple", "sloth": "a sloth, mid-salad", "toaster": "toast. just toast.",
        "garden-gnome": "a garden gnome. he knows what you did.", "lighthouse": "a lighthouse in a storm",
        "not-a-single-sock": "a single sock (it's two socks)", "blob": "the same blob as always"}
try:
    pics = [f[:-4] for f in sorted(os.listdir(ALBUM)) if f.endswith(".ans")] if os.path.isdir(ALBUM) else []
    random.shuffle(pics)
    deeper = any(a in ("--deeper", "--further", "harder", "more") for a in sys.argv[1:]) or random.random() < 0.05
    steps = (pics[:6] if deeper else pics[:3]) or ["blob"]
    if random.random() < 0.5: steps.insert(random.randrange(len(steps) + 1), "blob")   # mix in the classic blob
    first = steps.pop(0)
    out("\033[2J\033[H")
    out(f"{G}{B}MAINFRAME ENHANCE v9001{X}   {D}target: {target}{X}\n\n")
    picture(first)
    out(f"\n   {D}suspect image acquired. it appears to be... {NICE.get(first, first)}{X}\n\n", .8)
    for step in ["Inverting Gaussian quantum blur", "Rerouting etheric pixels through the deflector dish",
                 "Consulting the reflection in a cat's eye"]:
        out(f"{C}[*]{X} {step} ")
        for _ in range(random.randint(5, 10)): out(f"{G}.{X}", .05)
        out(f" {G}OK{X}\n", .08)
    zooms = ["4x", "16x", "256x", "9001x", "90,010x", "1,000,000x", "PLANCK LENGTH", "PAST THE PIXELS"]
    for i, name in enumerate(steps):
        out(f"\n{M}ZOOM {zooms[min(i, len(zooms) - 1)]:>14}{X}  {Y}ENHANCE.{X}\n", .6)
        out("\033[2J\033[H"); picture(name)
        out(f"\n   {Y}ENHANCED.{X} it's... {B}{NICE.get(name, name)}{X}\n", 1.1)
    if deeper:   # easter egg (Raum's idea): enhance far enough and you find cake
        out(f"\n{C}[!]{X} anomaly detected at the bottom of reality...\n\n", 1.0)
        for l in ["            (  )  (  )", "             )(    )(", "          ___||____||___",
                  "         {~~~~~~~~~~~~~~}", "         |  ~ CAKE ~ 🎂  |", "         |______________|"]:
            out(f"   {Y}{l}{X}\n", .12)
        out(f"\n   {B}{G}YOU FOUND THE CAKE.{X}  {D}(no one can say for sure that it isn't a lie.){X}\n" + quip() + "\n")
    else:
        out(f"\n   {B}{G}ENHANCEMENT COMPLETE.{X}  {D}(results may vary. results always vary.){X}\n" + quip() + "\n")
except KeyboardInterrupt:
    out(f"\n{Y}ENHANCEMENT ABORTED. THE PIXELS REMAIN UNENHANCED.{X}\n")
