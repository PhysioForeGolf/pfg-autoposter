#!/usr/bin/env python3
"""Example: the Sunday winter-workout carousel with VIDEO slides (tools/carousel_video.py).
Cover stays a JPG; each exercise slide is a 4-5 s loop with the same text layout as the photo slides.
usage: build_winter_video.py OUTDIR   (run from repo root)"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "tools"), str(Path(__file__).resolve().parent)]
from carousel_video import render_slide
from build_images import CSS, MOVES, ACC

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "media/2026-11-30"
# (start, dur, cx, cy) of one clean rep per clip
LOOPS = [(13.6, 4.4, .5, .35), (2.6, 4.6, .5, .35), (2.8, 3.6, .5, .30), (1.6, 5.0, .5, .55)]
VH = 900
n = len(MOVES) + 1
for i, ((clip, _, name, dose, cue), (st, du, cx, cy)) in enumerate(zip(MOVES, LOOPS), 1):
    last = i == len(MOVES)
    top = 780 if not last else 680
    extra = ("<div style='margin-top:26px;padding-top:22px;border-top:2px solid rgba(255,255,255,.15)'>"
             "<p style='font-size:30px'>Rest 60-90 s between sets.</p>"
             "<h1 style='font-size:60px;margin-top:8px'>Save this for <span class='hl'>your next session</span></h1>"
             f"<p style='margin-top:10px;color:{ACC}'>physioforegolf.com</p></div>") if last else ""
    html = (f"<html><head><meta charset='utf-8'><style>{CSS} body{{background:transparent}}"
            f".panel{{position:absolute;left:0;right:0;top:{top - 160}px;bottom:0;"
            f"background:linear-gradient(rgba(17,19,17,0),#111311 200px)}}</style></head><body>"
            f"<div class='panel'></div><div class='num'>0{i}</div>"
            f"<div class='wrap' style='left:64px;right:64px;top:{top}px'><h1 style='font-size:88px'>{name}</h1>"
            f"<div class='dose' style='margin-top:16px'>{dose}</div><p style='margin-top:22px'>{cue}</p>{extra}</div>"
            f"<div class='foot'><span>Winter golf workout</span><span class='r'>{i + 1}/{n}</span></div></body></html>")
    print(*render_slide(OUT / f"sun-winter-workout-{i + 1}.mp4", ROOT / "library" / clip, st, du, html,
                        cx=cx, cy=cy, zoom=1080, vh=min(VH, top + 40)))
