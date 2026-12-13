#!/usr/bin/env python3
"""Week of 2026-12-14: Reel specs for tools/overlay_reel.py (run from repo root).
Theme of the week: single-leg balance (Mon test -> Tue fixes -> Wed tip), plus power (Thu) and strength/rotation (Sat)."""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WEEK = "2026-12-14"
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

# MON: self-check with a live rep counter (new format: counter bubble), no end card (~12.4 s)
w = L + "bw-sl-windmill.mp4"
reps = [1.4, 3.9, 6.9, 9.4, 11.9]  # arm-to-ceiling peaks, relative to start 1.6
counter = "".join(a("rep", t, reps[i + 1] if i < 4 else 12.4, str(i + 1), "pop", out="none" if i == 4 else "fade")
                  for i, t in enumerate(reps))
built["mon-balance-test"] = reel("mon-balance-test", "mobility", [
    {"clip": w, "start": 1.6, "dur": 4.0, "zoom": 1920, "cx": 0.5},
    {"clip": w, "start": 5.6, "dur": 4.0, "zoom": 2080, "cx": 0.52},
    {"clip": w, "start": 9.6, "dur": 4.4, "zoom": 1920, "cx": 0.5},
], "".join([
    a("xb hook shadow", 0, 12.4, "Can you do 5<br><span class='hl'>without touching down?</span>", "none", "font-size:96px", out="none"),
    a("repl shadow", 1.4, 12.4, "REPS", "fade", out="none"),
    counter,
    pill(0.3, 3.6, "Stand on one leg", 1440, anim="none"),
    pill(3.6, 6.6, "Hinge, touch the floor", 1440),
    pill(6.6, 9.4, "Turn, reach to the ceiling", 1440),
    pill(9.4, 12.4, "Shakier leg: L or R?", 1440, kind="acc"),
]))

# TUE: 3-clip fix montage, 1/3 from frame 1, short end card
built["tue-balance-fixes"] = reel("tue-balance-fixes", "mobility", [
    {"clip": L + "runner-box-step-up-bw.mp4", "start": 0.8, "dur": 4.5, "zoom": 1920, "cx": 0.5},
    {"clip": L + "db-single-arm-rdl.mp4", "start": 0.8, "dur": 4.5, "zoom": 1920, "cx": 0.45},
    {"clip": L + "bw-bosu-sprinter-lunges.mp4", "start": 3.0, "dur": 4.5, "zoom": 1920, "cx": 0.5},
], "".join([
    a("xb hook shadow", 0, 13.5, "Wobbly on<br><span class='hl'>one leg?</span>", "none", out="none"),
    a("count", 0, 4.5, "1/3", "none", "top:1080px"), a("count", 4.5, 9.0, "2/3", "pop", "top:1080px"),
    a("count", 9.0, 13.5, "3/3", "pop", "top:1080px"),
    pill(0, 4.5, "Step-up + knee drive", 1230, anim="none"), pill(1.8, 4.5, "Drive up, hold the top", 1330, "dark"),
    pill(4.5, 9.0, "Single-leg RDL", 1230), pill(6.3, 9.0, "Hips level, slow down", 1330, "dark"),
    pill(9.0, 13.5, "Sprinter lunge", 1230), pill(10.8, 13.5, "Floor first, then a BOSU", 1330, "dark"),
]), end={"dur": 1.2, "cta": "Save this for later"})

# THU: power drill, big one-word beat labels (new format), real speed then slow-mo, no end card (~11.6 s)
s = L + "mb-split-stance-slam.mp4"
built["thu-split-slam"] = reel("thu-split-slam", "power", [
    {"clip": s, "start": 1.9, "dur": 6.2, "zoom": 1920, "cx": 0.48},
    {"clip": s, "start": 2.2, "dur": 5.0, "speed": 0.4, "zoom": 2100, "cx": 0.5},
], "".join([
    a("xb hook shadow", 0, 11.2, "Rip it from<br><span class='hl'>the ground up</span>", "none", out="none"),
    a("word shadow", 0.6, 1.9, "Load", "pop", "top:1250px"),
    a("word shadow", 1.9, 3.2, "Rip", "pop", "top:1250px;color:var(--acc)"),
    a("word shadow", 3.2, 6.2, "Slam", "pop", "top:1250px"),
    pill(6.2, 11.2, "Slow-mo: legs start it, arms finish", 1250, "dark"),
    a("count", 7.4, 11.2, "3 x 4 each side", "pop", "top:1080px;font-size:90px;left:auto;right:60px"),
]))

# SAT: strength/rotation, clean clip, one line, offer end card (~10 s)
g = L + "kb-rotational-goblet-split-squat.mp4"
built["sat-rotational-split-squat"] = reel("sat-rotational-split-squat", "rotation", [
    {"clip": g, "start": 2.2, "dur": 8.6, "zoom": 2000, "cx": 0.5},
], "".join([
    a("xb hook shadow", 0, 8.6, "Strong legs.<br><span class='hl'>Controlled turn.</span>", "none", out="none"),
]), end={"dur": 1.4, "cta": "PFG On Demand"})

if __name__ == "__main__":
    only = sys.argv[1:] or list(built)
    for k in only:
        r = subprocess.run([sys.executable, str(ROOT / "tools/overlay_reel.py"), str(built[k])], cwd=ROOT,
                           capture_output=True, text=True)
        print(k, r.stdout.strip(), r.stderr.strip()[-500:])
