#!/usr/bin/env python3
"""mainframe crack — a completely fake, deeply dramatic password cracker. Cracks nothing. Ctrl+C to bail."""
import os, random, sys, time, shutil, subprocess
G, B, C, M, R, Y, D, X = "\033[92m", "\033[1m", "\033[96m", "\033[95m", "\033[91m", "\033[93m", "\033[2m", "\033[0m"
PW = ["password", "password1", "Password123!", "p@ssw0rd", "letmein", "hunter2", "trustno1", "swordfish", "12345",
      "123456789", "qwerty", "iloveyou", "admin", "root", "toor", "letmeinPLEASE", "opensesame", "correcthorsebatterystaple",
      "sudo_make_me_a_sandwich", "hackTheplanet?", "dialup4life", "56k_or_bust", "ihatemondays", "pizza",
      "notmypassword", "IAmNotARobot", "eeyore_is_fine_really", "unicorns_dont_exist", "QuillfeatherSnoot",
      "rently_qulfetha_snuke", "chiweenie_sings", "lol", "PASSWORD (in caps)", "monkey", "dragon", "ninja",
      "my_cat_is_named_password", "imback", "rosebud", "xyzzy", "plugh", "hello", "abc123", "zero_cool_ish",
      "mainframe!", "beepboop", "l;kjjdcfjgjnouifkplp;vcij", "f;lpkbvs'pofdhgrfd", "the_password", "same_as_my_luggage", "please", "pretty_please", "with_sugar_on_top"]
w = shutil.get_terminal_size((80, 24)).columns
def out(s, d=0.0): sys.stdout.write(s); sys.stdout.flush(); time.sleep(d)
def typed(s, d=.018):
    for ch in s: out(ch, d)
    out("\n")
def quip():
    """Now and then, a random line from quips.txt beside this file."""
    import os, random
    if random.random() < 0.5: return ""
    try: lines = [l.strip() for l in open(os.path.join(os.path.dirname(os.path.realpath(__file__)), "quips.txt")) if l.strip() and not l.startswith("#")]
    except OSError: return ""
    return f"\n\033[2m  // {random.choice(lines)}\033[0m" if lines else ""

def clack():
    """Furious hacker typing (Raum's real Razer, recorded 2026-12-23), played in the background."""
    snd = os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "sounds", "typing.wav")
    for p in ("pw-play", "paplay", "aplay"):
        if shutil.which(p) and os.path.exists(snd):
            subprocess.Popen([p, snd], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); return

try:
    out("\033[2J\033[H")
    typed(f"{G}{B}MAINFRAME CRACK v0.56k{X}{G}  —  totally real security software{X}")
    typed(f"{D}target: THE GIBSON (probably)   method: vibes + brute force{X}\n")
    for step in ["Loading wordlist: everyone's_birthdays.txt", "Spinning up 9000 imaginary GPUs", "Reversing the polarity",
                 "Hacking the mainframe's mainframe"]:
        out(f"{C}[*]{X} {step} "); [out(f"{G}.{X}", .07) for _ in range(random.randint(6, 14))]; out(f" {G}OK{X}\n", .1)
    out("\n")
    clack()
    tries, pool = 0, PW[:]
    random.shuffle(pool)
    for p in pool[:34]:
        tries += random.randint(91, 9999)
        hexes = " ".join(f"{random.randint(0, 255):02x}" for _ in range(6))
        line = f"{D}{hexes}{X}  trying {Y}{p:<30}{X} {R}DENIED{X}"
        out(line[: w + 40] + "\n", random.uniform(.03, .11))
    out("\n")
    for pct in range(0, 101, 4):
        bar = "▓" * (pct // 4) + "░" * (25 - pct // 4)
        out(f"\r{M}DECRYPTING{X} [{G}{bar}{X}] {pct:3d}%  {D}{tries + pct * 137:,} attempts{X}", .06)
    out("\n\n")
    typed(f"{C}[!]{X} password found: {B}{G}{random.choice(['hunter2', 'swordfish', 'password', 'correcthorsebatterystaple'])}{X}", .03)
    time.sleep(.4)
    out("\n" + "\n".join(f"{G}{B}   {l}{X}" for l in [
        "█▀█ █▀▀ █▀▀ █▀▀ █▀ █▀    █▀▀ █▀█ ▄▀█ █▄ █ ▀█▀ █▀▀ █▀▄",
        "█▀█ █▄▄ █▄▄ ██▄ ▄█ ▄█    █▄█ █▀▄ █▀█ █ ▀█  █  ██▄ █▄▀"]) + "\n\n")
    typed(f"{D}(nothing was hacked. it's a wren in a trench coat.){X}"); out(quip() + "\n")
except KeyboardInterrupt:
    out(f"\n{R}CONNECTION TERMINATED BY USER. THEY'RE ON TO US.{X}\n")
