#!/usr/bin/env python3
"""Week of 2026-12-21: Reel specs for tools/overlay_reel.py (run from repo root).
Theme of the week: neck rotation / eyes on the ball (Mon test -> Tue fixes -> Wed tip), plus power (Thu) and strength/rotation (Sat)."""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WEEK = "2026-12-21"
SPECS = Path(__file__).resolve().parent

CSS = """
.hook{left:60px;right:60px;top:250px;text-align:center;font-size:104px}
.pill{left:0;right:0;text-align:center}
.pill span{display:inline-block;font-family:XB;text-transform:uppercase;font-size:64px;padding:10px 26px;background:#fff;color:#000;line-height:1.05}
.pill.acc span{background:var(--acc)}
.pill.dark span{background:rgba(0,0,0,.72);color:#fff}
.count{left:60px;top:250px;font-family:XB;font-size:120px;color:#000;background:var(--acc);padding:0 22px;line-height:1.05}
.rep{right:70px;top:1000px;width:220px;height:220px;border-radius:50%;background:var(--acc);color:#000;font-family:XB;
     font-size:150px;line-height:220px;text-align:center}
.repl{right:70px;top:1235px;width:220px;text-align:center;font-family:CB;font-size:38px;letter-spacing:4px}
.word{left:0;right:0;text-align:center;font-family:XB;font-size:200px;line-height:1;text-transform:uppercase}
"""


def reel(name, theme, segments, html, end=None, extra_css=""):
    spec = {"out": f"media/{WEEK}/{name}-silent.mp4", "theme": theme, "segments": segments, "html": html,
            "css": CSS + extra_css}
    if end:
        spec["end"] = end
    p = SPECS / f"{name}.json"
    p.write_text(json.dumps(spec, indent=1))
    return p


def a(cls, t0, t1, inner, anim="pop", style="", out="fade"):
    return f"<div class='a {cls}' data-t0='{t0}' data-t1='{t1}' data-in='{anim}' data-out='{out}' style='{style}'>{inner}</div>"


def pill(t0, t1, text, y=1230, kind="", anim="pop"):
    return a(f"pill {kind}", t0, t1, f"<span>{text}</span>", anim, f"top:{y}px")


L = "library/"
built = {}

# MON: self-check, text-on-clip (POV style), new cue every ~2 s, no end card (~8.6 s loop)
c = L + "bw-seated-cervical-rotations.mp4"
built["mon-neck-test"] = reel("mon-neck-test", "mobility", [
    {"clip": c, "start": 0.3, "dur": 4.0, "zoom": 1400, "cx": 0.52},
    {"clip": c, "start": 4.6, "dur": 4.6, "zoom": 1520, "cx": 0.53},
], "".join([
    a("xb hook shadow", 0, 8.6, "Can you keep your<br><span class='hl'>eyes on the ball?</span>", "none", "font-size:92px;top:110px", out="none"),
    pill(0.0, 2.0, "Sit tall, shoulders still", 1440, anim="none"),
    pill(2.0, 4.0, "Turn: chin toward shoulder", 1440),
    pill(4.0, 6.3, "Now the other side", 1440),
    pill(6.3, 8.6, "Tighter side: L or R?", 1440, kind="acc"),
    a("cb shadow tagline", 2.0, 6.3, "Goal: chin close to in line<br>with your shoulder", "fade", "left:0;right:0;top:1560px;text-align:center;font-size:44px;letter-spacing:1px"),
]))

# TUE: 3-clip fix montage, 1/3 from frame 1, short end card
built["tue-neck-fixes"] = reel("tue-neck-fixes", "mobility", [
    {"clip": L + "fr-t-spine.mp4", "start": 4.0, "dur": 4.5, "zoom": 1920, "cx": 0.5},
    {"clip": L + "bw-seated-upper-trap-stretch.mp4", "start": 2.0, "dur": 4.5, "zoom": 1400, "cx": 0.52},
    {"clip": L + "bw-seated-levator-stretch.mp4", "start": 1.6, "dur": 4.5, "zoom": 1400, "cx": 0.52},
], "".join([
    a("xb hook shadow", 0, 13.5, "Tight neck?<br><span class='hl'>Do these 3</span>", "none", "top:110px", out="none"),
    a("count", 0, 4.5, "1/3", "none", "top:1080px"), a("count", 4.5, 9.0, "2/3", "pop", "top:1080px"),
    a("count", 9.0, 13.5, "3/3", "pop", "top:1080px"),
    pill(0, 4.5, "Mid-back on a foam roller", 1230, anim="none"), pill(1.8, 4.5, "Arch back over it, ribs down", 1330, "dark"),
    pill(4.5, 9.0, "Upper trap stretch", 1230), pill(6.3, 9.0, "Ear to shoulder, gentle pull", 1330, "dark"),
    pill(9.0, 13.5, "Levator stretch", 1230), pill(10.8, 13.5, "Nose to armpit, breathe", 1330, "dark"),
]), end={"dur": 1.2, "cta": "Save this for later"})

# THU: power drill, real speed -> slow-mo of the throw -> real speed, share CTA on screen, no end card (~10.6 s)
m = L + "mb-oh-slam-w-rotational-throw.mp4"
built["thu-slam-throw"] = reel("thu-slam-throw", "power", [
    {"clip": m, "start": 0.2, "dur": 3.0, "zoom": 1920, "cx": 0.5},
    {"clip": m, "start": 1.9, "dur": 3.0, "speed": 0.45, "zoom": 2160, "cx": 0.48},
    {"clip": m, "start": 4.6, "dur": 4.6, "zoom": 1920, "cx": 0.5},
], "".join([
    a("xb hook shadow", 0, 10.6, "Add speed<br><span class='hl'>without a club</span>", "none", out="none"),
    pill(0.0, 1.3, "Slam it hard", 1250, anim="none"),
    pill(1.3, 3.0, "Scoop, turn, throw", 1250),
    pill(3.0, 6.0, "Slow-mo: hips turn first", 1250, "dark"),
    pill(6.0, 8.4, "Arms just finish it", 1250),
    a("count", 6.0, 10.6, "3 x 5 each side", "pop", "top:1080px;font-size:90px;left:auto;right:60px"),
    pill(8.4, 10.6, "Send this to your golf buddy", 1250, "acc"),
]))

# SAT: strength/rotation, step labels (big), offer end card (~9.8 s)
b = L + "banded-step-&-punch.mp4"
built["sat-step-punch"] = reel("sat-step-punch", "rotation", [
    {"clip": b, "start": 0.6, "dur": 4.2, "zoom": 1920, "cx": 0.5},
    {"clip": b, "start": 4.8, "dur": 4.2, "zoom": 2100, "cx": 0.5},
], "".join([
    a("xb hook shadow", 0, 8.4, "Turn your shift<br><span class='hl'>into speed</span>", "none", out="none"),
    a("step", 0.0, 1.4, "<b>1</b>Load the back hip", "none"),
    a("step", 1.4, 2.8, "<b>2</b>Step + shift", "pop"),
    a("step", 2.8, 4.2, "<b>3</b>Turn, punch through", "pop"),
    a("step", 4.2, 6.3, "<b>✓</b>Hips lead, arm follows", "pop"),
    a("step", 6.3, 8.4, "<b>✓</b>3 x 8 each side", "pop"),
]), end={"dur": 1.4, "cta": "PFG On Demand"},
extra_css=".step{left:60px;right:60px;top:1300px;font-family:XB;font-size:84px;text-transform:uppercase;line-height:1}"
          ".step b{display:inline-block;background:var(--acc);color:#000;width:110px;text-align:center;margin-right:24px}")

if __name__ == "__main__":
    only = sys.argv[1:] or list(built)
    for k in only:
        r = subprocess.run([sys.executable, str(ROOT / "tools/overlay_reel.py"), str(built[k])], cwd=ROOT,
                           capture_output=True, text=True)
        print(k, r.stdout.strip(), r.stderr.strip()[-500:])
