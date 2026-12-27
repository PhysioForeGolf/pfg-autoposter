#!/usr/bin/env python3
"""Week of 2026-12-28: Reel specs for tools/overlay_reel.py (run from repo root).
Theme: turning from golf posture (Mon windmill self-check -> Tue 3 fixes), New Year consistency (Wed tip, Fri myth, Sat offer, Sun desk reset), power (Thu)."""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WEEK = "2026-12-28"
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

# MON: self-check, text-on-clip, new cue every ~2 s, no end card (~8 s loop)
c = L + "bw-static-windmill.mp4"
built["mon-posture-turn-test"] = reel("mon-posture-turn-test", "mobility", [
    {"clip": c, "start": 5.0, "dur": 4.0, "zoom": 1800, "cx": 0.5},
    {"clip": c, "start": 11.4, "dur": 4.0, "zoom": 1800, "cx": 0.5},
], "".join([
    a("xb hook shadow", 0, 8.0, "Can you turn<br><span class='hl'>from golf posture?</span>", "none", "font-size:96px;top:110px", out="none"),
    pill(0.0, 1.2, "Wide stance, hinge, hands down", 1440, anim="none"),
    pill(1.2, 4.0, "Turn: one arm to the sky", 1440),
    pill(4.0, 6.2, "Now the other side", 1440),
    pill(6.2, 8.0, "Harder side: L or R?", 1440, kind="acc"),
    a("cb shadow tagline", 1.2, 6.2, "Pass: arm points straight up,<br>hips stay still", "fade", "left:0;right:0;top:1560px;text-align:center;font-size:44px;letter-spacing:1px"),
]))

# TUE: 3-clip fix montage, 1/3 from frame 1, short end card
built["tue-posture-turn-fixes"] = reel("tue-posture-turn-fixes", "mobility", [
    {"clip": L + "bw-t-spine-extension-w-fr.mp4", "start": 3.6, "dur": 4.5, "zoom": 1500, "cx": 0.5},
    {"clip": L + "fr-reach-roll-lift.mp4", "start": 1.2, "dur": 4.5, "zoom": 1600, "cx": 0.45},
    {"clip": L + "bw-kneeling-lat-stretch.mp4", "start": 1.0, "dur": 4.5, "zoom": 1600, "cx": 0.45},
], "".join([
    a("xb hook shadow", 0, 13.5, "Failed the turn test?<br><span class='hl'>Do these 3</span>", "none", "top:110px;font-size:96px", out="none"),
    a("count", 0, 4.5, "1/3", "none", "top:1080px"), a("count", 4.5, 9.0, "2/3", "pop", "top:1080px"),
    a("count", 9.0, 13.5, "3/3", "pop", "top:1080px"),
    pill(0, 4.5, "Mid-back on a foam roller", 1230, anim="none"), pill(1.8, 4.5, "Reach overhead, ribs down", 1330, "dark"),
    pill(4.5, 9.0, "Reach, roll, lift", 1230), pill(6.3, 9.0, "Sit back, reach long", 1330, "dark"),
    pill(9.0, 13.5, "Kneeling lat stretch", 1230), pill(10.8, 13.5, "Hips back, breathe out", 1330, "dark"),
]), end={"dur": 1.2, "cta": "Save this for later"})

# THU: power drill, rep counter, real speed -> slow-mo landing -> real speed, share CTA on screen, no end card (~8 s)
j = L + "bw-standing-rotational-box-jump.mp4"
built["thu-rotational-box-jump"] = reel("thu-rotational-box-jump", "power", [
    {"clip": j, "start": 0.9, "dur": 1.8, "zoom": 1920, "cx": 0.55},
    {"clip": j, "start": 4.9, "dur": 3.4, "speed": 0.5, "zoom": 2100, "cx": 0.6},
    {"clip": j, "start": 9.3, "dur": 2.6, "zoom": 1920, "cx": 0.6},
], "".join([
    a("xb hook shadow", 0, 7.8, "Jump and turn<br><span class='hl'>for more speed</span>", "none", out="none"),
    a("rep", 0, 1.8, "1", "none"), a("rep", 1.8, 5.2, "2", "pop"), a("rep", 5.2, 7.8, "3", "pop"),
    a("repl shadow", 0, 7.8, "REP", "none", out="none"),
    pill(0.0, 0.8, "Load the hips", 1500, anim="none"),
    pill(0.8, 1.8, "Jump + turn 90°", 1500),
    pill(1.8, 5.2, "Slow-mo: hips turn first", 1500, "dark"),
    pill(5.2, 6.4, "Land soft, step down", 1500),
    pill(6.4, 7.8, "Send this to your golf buddy", 1500, "acc"),
]))

# SAT: strength/rotation, step labels, slow-mo of the turn, offer end card (~9.6 s + 1.4)
r = L + "db-rdl-w-rotation.mp4"
built["sat-rdl-rotation"] = reel("sat-rdl-rotation", "rotation", [
    {"clip": r, "start": 0.9, "dur": 3.6, "zoom": 1920, "cx": 0.56},
    {"clip": r, "start": 6.9, "dur": 3.0, "speed": 0.5, "zoom": 2160, "cx": 0.56},
    {"clip": r, "start": 10.8, "dur": 3.4, "zoom": 1920, "cx": 0.56},
], "".join([
    a("xb hook shadow", 0, 10.0, "Hinge + turn:<br><span class='hl'>your backswing</span>", "none", out="none"),
    a("step", 0.0, 1.6, "<b>1</b>Hinge on one leg", "none"),
    a("step", 1.6, 3.6, "<b>2</b>Turn the ribs", "pop"),
    a("step", 3.6, 6.6, "<b>3</b>Slow-mo: hips square", "pop"),
    a("step", 6.6, 8.3, "<b>✓</b>Stand tall, reset", "pop"),
    a("step", 8.3, 10.0, "<b>✓</b>3 x 6 each side", "pop"),
]), end={"dur": 1.4, "cta": "PFG On Demand"},
extra_css=".step{left:60px;right:60px;top:1300px;font-family:XB;font-size:84px;text-transform:uppercase;line-height:1}"
          ".step b{display:inline-block;background:var(--acc);color:#000;width:110px;text-align:center;margin-right:24px}")

if __name__ == "__main__":
    only = sys.argv[1:] or list(built)
    for k in only:
        r = subprocess.run([sys.executable, str(ROOT / "tools/overlay_reel.py"), str(built[k])], cwd=ROOT,
                           capture_output=True, text=True)
        print(k, r.stdout.strip(), r.stderr.strip()[-500:])
