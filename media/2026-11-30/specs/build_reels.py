#!/usr/bin/env python3
"""Week of 2026-11-30: Reel specs for tools/overlay_reel.py (run from repo root)."""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WEEK = "2026-11-30"
SPECS = Path(__file__).resolve().parent

CSS = """
.hook{left:60px;right:60px;top:250px;text-align:center;font-size:104px}
.hook2{left:60px;right:60px;text-align:center;font-size:96px}
.kick{left:0;right:0;text-align:center;font-family:CB;font-size:44px;letter-spacing:8px;color:var(--acc)}
.pill{left:0;right:0;text-align:center}
.pill span{display:inline-block;font-family:XB;text-transform:uppercase;font-size:64px;padding:10px 26px;background:#fff;color:#000;line-height:1.05}
.pill.acc span{background:var(--acc)}
.pill.dark span{background:rgba(0,0,0,.72);color:#fff}
.count{left:60px;top:250px;font-family:XB;font-size:120px;color:#000;background:var(--acc);padding:0 22px;line-height:1.05}
.shade{inset:0;background:rgba(10,12,10,.62)}
.bar{left:0;top:0;height:12px;background:var(--acc)}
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

# MON: self-check, text-on-clip with step pills, no end card (~12 s)
sw = L + "bw-squat-windmill.mp4"
built["mon-squat-turn-test"] = reel("mon-squat-turn-test", "mobility", [
    {"clip": sw, "start": 1.5, "dur": 3.0, "zoom": 1920, "cx": 0.5},
    {"clip": sw, "start": 4.5, "dur": 3.0, "zoom": 2250, "cx": 0.52},
    {"clip": sw, "start": 7.5, "dur": 3.0, "zoom": 1920, "cx": 0.5},
    {"clip": sw, "start": 10.5, "dur": 3.0, "zoom": 2250, "cx": 0.52},
], "".join([
    a("xb hook shadow", 0, 12, "Can you turn from<br><span class='hl'>a deep squat?</span>", "none", out="none"),
    pill(1.4, 4.0, "Sink into a deep squat"),
    pill(4.0, 6.6, "Heels flat, chest up"),
    pill(6.6, 9.2, "Reach one arm to the ceiling"),
    pill(9.2, 12.0, "Harder side: L or R?", kind="acc"),
]))

# TUE: 3-clip fix montage, 1/3 from frame 1, short end card
built["tue-squat-turn-fixes"] = reel("tue-squat-turn-fixes", "mobility", [
    {"clip": L + "bw-frogger-stretch.mp4", "start": 1.0, "dur": 4.5, "zoom": 1920, "cx": 0.5},
    {"clip": L + "fr-thread-the-needle.mp4", "start": 4.0, "dur": 4.5, "zoom": 1920, "cx": 0.52},
    {"clip": L + "bw-squat-hamstring-flow.mp4", "start": 1.5, "dur": 4.5, "zoom": 1920, "cx": 0.5},
], "".join([
    a("xb hook shadow", 0, 13.5, "Failed the<br><span class='hl'>squat-turn test?</span>", "none", out="none"),
    a("count", 0, 4.5, "1/3", "none", "top:1080px"), a("count", 4.5, 9.0, "2/3", "pop", "top:1080px"),
    a("count", 9.0, 13.5, "3/3", "pop", "top:1080px"),
    pill(0, 4.5, "Frog rock", 1230, anim="none"), pill(1.8, 4.5, "Knees wide, rock back slow", 1330, "dark"),
    pill(4.5, 9.0, "Thread the needle", 1230), pill(6.3, 9.0, "Reach under, then open up", 1330, "dark"),
    pill(9.0, 13.5, "Squat to hamstring flow", 1230), pill(10.8, 13.5, "Hold toes, sit, then straighten", 1330, "dark"),
]), end={"dur": 1.2, "cta": "Save this for later"})

# THU: power drill, clean clip, one line, no end card, loops (~9 s)
sl = L + "lateral-flow-med-ball-slams.mp4"
built["thu-lateral-slam"] = reel("thu-lateral-slam", "power", [
    {"clip": sl, "start": 0.6, "dur": 9.0, "zoom": 1920, "cx": 0.5},
], "".join([
    a("xb hook shadow", 0, 9.0, "Golf buddy swings<br>all arms? <span class='hl'>Send him this</span>", "none", "font-size:96px", out="none"),
]))

# SAT: strength/rotation, step labels, offer end card (~10.4 s)
rd = L + "kb-sl-rdl-w-rotation.mp4"
built["sat-sl-rdl-rotation"] = reel("sat-sl-rdl-rotation", "rotation", [
    {"clip": rd, "start": 0.8, "dur": 4.5, "zoom": 1920, "cx": 0.36},
    {"clip": rd, "start": 5.5, "dur": 4.5, "zoom": 2200, "cx": 0.38},
], "".join([
    a("xb hook shadow", 0, 9.0, "Your backswing,<br><span class='hl'>on one leg</span>", "none", out="none"),
    pill(0.9, 3.0, "Hinge, hips stay square"),
    pill(3.0, 5.0, "Turn ribs over the stance foot"),
    pill(5.0, 7.0, "Foot planted, no wobble"),
    pill(7.0, 9.0, "3 x 6 each side", kind="acc"),
]), end={"dur": 1.4, "cta": "PFG On Demand"})

if __name__ == "__main__":
    only = sys.argv[1:] or list(built)
    for k in only:
        r = subprocess.run([sys.executable, str(ROOT / "tools/overlay_reel.py"), str(built[k])], cwd=ROOT,
                           capture_output=True, text=True)
        print(k, r.stdout.strip(), r.stderr.strip()[-500:])
