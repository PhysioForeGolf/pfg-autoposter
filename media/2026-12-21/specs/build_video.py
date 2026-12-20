#!/usr/bin/env python3
"""Week of 2026-12-21: Sunday post-holiday strength reset carousel, exercise slides as video loops (tools/carousel_video.py).
Cover (slide 1) is a JPG from build_images.py. usage: build_video.py [OUTDIR]  (run from repo root)"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "tools"), str(Path(__file__).resolve().parent)]
from carousel_video import render_slide
from build_images import CSS, MOVES, ACC

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "media/2026-12-21"
# (start, dur, cx, cy, zoom): one clean rep (or rep pair) per clip
LOOPS = [(3.4, 3.2, .5, .36, 1200), (5.6, 3.6, .5, .5, 1250), (2.0, 4.0, .5, .55, 1350), (2.0, 4.0, .45, .55, 1200)]
VH = 900
n = len(MOVES) + 1
for i, ((clip, name, dose, cue), (st, du, cx, cy, zm)) in enumerate(zip(MOVES, LOOPS), 1):
    last = i == len(MOVES)
    top = 780 if not last else 640
    extra = ("<div style='margin-top:24px;padding-top:20px;border-top:2px solid rgba(255,255,255,.15)'>"
             "<p style='font-size:30px'>Rest about 60 s between sets. Done in about 20 minutes.</p>"
             "<h1 style='font-size:58px;margin-top:8px'>Save this for <span class='hl'>your next round</span></h1>"
             f"<p style='margin-top:8px;color:{ACC}'>physioforegolf.com</p></div>") if last else ""
    html = (f"<html><head><meta charset='utf-8'><style>{CSS} body{{background:transparent}}"
            f".panel{{position:absolute;left:0;right:0;top:{top - 160}px;bottom:0;"
            f"background:linear-gradient(rgba(17,19,17,0),#111311 200px)}}</style></head><body>"
            f"<div class='panel'></div><div class='num'>0{i}</div>"
            f"<div class='wrap' style='left:64px;right:64px;top:{top}px'><h1 style='font-size:84px'>{name}</h1>"
            f"<div class='dose' style='margin-top:14px'>{dose}</div><p style='margin-top:20px'>{cue}</p>{extra}</div>"
            f"<div class='foot'><span>Post-holiday strength reset</span><span class='r'>{i + 1}/{n}</span></div></body></html>")
    print(*render_slide(OUT / f"sun-strength-reset-{i + 1}.mp4", ROOT / "library" / clip, st, du, html,
                        cx=cx, cy=cy, zoom=zm, vh=min(VH, top + 40)))
