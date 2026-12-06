#!/usr/bin/env python3
"""Week of 2026-12-07: Reel specs for tools/overlay_reel.py (run from repo root)."""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WEEK = "2026-12-07"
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

# MON: self-check, text-on-clip with step pills + zoom changes, no end card (~10 s)
hf = L + "bw-hip-flexor-stretch.mp4"
built["mon-hip-flexor-test"] = reel("mon-hip-flexor-test", "mobility", [
    {"clip": hf, "start": 0.6, "dur": 2.5, "zoom": 1920, "cx": 0.42},
    {"clip": hf, "start": 3.1, "dur": 2.5, "zoom": 2100, "cx": 0.52},
    {"clip": hf, "start": 5.6, "dur": 2.5, "zoom": 1920, "cx": 0.42},
    {"clip": hf, "start": 1.6, "dur": 2.5, "zoom": 2100, "cx": 0.52},
], "".join([
    a("xb hook shadow", 0, 10, "Sitting all day?<br><span class='hl'>Test your hips</span>", "none", out="none"),
    pill(1.0, 3.2, "Kneel on one knee"),
    pill(3.2, 5.4, "Squeeze the back glute"),
    pill(5.4, 7.6, "Shift forward, stay tall"),
    pill(7.6, 10.0, "Tighter side: L or R?", kind="acc"),
]))

# TUE: 3-clip fix montage, 1/3 from frame 1, short end card
built["tue-hip-flexor-fixes"] = reel("tue-hip-flexor-fixes", "mobility", [
    {"clip": L + "bw-knee-pull-to-rotation.mp4", "start": 0.6, "dur": 4.5, "zoom": 1920, "cx": 0.5},
    {"clip": L + "bw-hamstring-hip-flow.mp4", "start": 2.0, "dur": 4.5, "zoom": 1920, "cx": 0.45},
    {"clip": L + "bw-sl-glute-activation.mp4", "start": 3.0, "dur": 4.5, "zoom": 1920, "cx": 0.5},
], "".join([
    a("xb hook shadow", 0, 13.5, "Tight hips<br><span class='hl'>from sitting?</span>", "none", out="none"),
    a("count", 0, 4.5, "1/3", "none", "top:1080px"), a("count", 4.5, 9.0, "2/3", "pop", "top:1080px"),
    a("count", 9.0, 13.5, "3/3", "pop", "top:1080px"),
    pill(0, 4.5, "Knee hug to windmill", 1230, anim="none"), pill(1.8, 4.5, "Hug, then reach and turn", 1330, "dark"),
    pill(4.5, 9.0, "Lunge to hamstring rock", 1230), pill(6.3, 9.0, "Shift forward, then sit back", 1330, "dark"),
    pill(9.0, 13.5, "Single-leg glute bridge", 1230), pill(10.8, 13.5, "Drive the heel, hips level", 1330, "dark"),
]), end={"dur": 1.2, "cta": "Save this for later"})

# THU: power drill, step labels + slow-mo replay, no end card (~12 s)
j = L + "bw-180-degree-rotational-jump.mp4"
built["thu-180-jump"] = reel("thu-180-jump", "power", [
    {"clip": j, "start": 0.2, "dur": 8.4, "zoom": 1920, "cx": 0.45},
    {"clip": j, "start": 3.7, "dur": 4.0, "speed": 0.5, "zoom": 2050, "cx": 0.5},
], "".join([
    a("xb hook shadow", 0, 12.4, "Rotational power.<br><span class='hl'>No gym needed.</span>", "none", out="none"),
    pill(0.4, 2.6, "Load the hips"),
    pill(2.6, 5.4, "Jump and turn 180°"),
    pill(5.4, 8.4, "Stick it soft, hold 2 s"),
    pill(8.4, 12.4, "Slow-mo: quiet, soft landing", kind="dark"),
    a("count", 9.4, 12.4, "3 x 3 each way", "pop", "top:1060px;font-size:96px;left:auto;right:60px"),
]))

# SAT: strength/rotation, clean clip, one line, offer end card (~10 s)
bb = L + "banded-backswing.mp4"
built["sat-banded-backswing"] = reel("sat-banded-backswing", "rotation", [
    {"clip": bb, "start": 1.5, "dur": 8.6, "zoom": 1920, "cx": 0.5},
], "".join([
    a("xb hook shadow", 0, 8.6, "Load your trail hip,<br><span class='hl'>not your arms</span>", "none", "font-size:96px", out="none"),
]), end={"dur": 1.4, "cta": "PFG On Demand"})

if __name__ == "__main__":
    only = sys.argv[1:] or list(built)
    for k in only:
        r = subprocess.run([sys.executable, str(ROOT / "tools/overlay_reel.py"), str(built[k])], cwd=ROOT,
                           capture_output=True, text=True)
        print(k, r.stdout.strip(), r.stderr.strip()[-500:])
