#!/usr/bin/env python3
"""Carousel slides that MOVE: a short looping exercise clip with the slide text laid over it.

Instagram carousels accept video slides (MP4, 3-60 s, 4:5). For workout carousels, use a 3-5 s loop
of one clean rep per exercise instead of a still frame, so people see the movement (and nothing is
blurry). Facebook's API only takes photos in a multi-photo post, so every video slide also gets a
sharp poster JPG (the clearest frame in the loop); the publisher posts those to Facebook.

usage:
  carousel_video.py slide OUT.mp4 --clip library/x.mp4 --start 4.2 --dur 4 --html SLIDE.html [--cx .5 --cy .4 --zoom 1080 --vh 700]
  carousel_video.py sharpest library/x.mp4 --start 3 --dur 4         -> prints the sharpest time (seconds)

From Python:  from carousel_video import render_slide, sharpest_time
  render_slide(out, clip, start, dur, overlay_html, cx=.5, cy=.4, zoom=1080, vh=700)
  -> writes OUT.mp4 (1080x1350, H.264, 30 fps, silent AAC) and OUT-poster.jpg (1080x1350, sharp frame)

overlay_html is a full 1080x1350 page with a TRANSPARENT top area (where the clip shows) and the
dark panel + text below. Use the same fonts/colours as the image slides (see media/<week>/specs).
"""
import argparse, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from playwright.sync_api import sync_playwright

W, H, FPS = 1080, 1350, 30
BG = "0x111311"


def _frames(clip, start, dur, fps=10, size=240):
    """Grey frames (size x size) sampled across the segment."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", str(clip),
                          "-vf", f"fps={fps},scale={size}:{size},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    n = len(raw) // (size * size)
    return np.frombuffer(raw[:n * size * size], np.uint8).reshape(n, size, size).astype(np.float32)


def sharpest_time(clip, start, dur, fps=10):
    """Time of the least blurry frame (highest Laplacian variance) in [start, start+dur]."""
    fr = _frames(clip, start, dur, fps)
    lap = lambda a: (-4 * a[1:-1, 1:-1] + a[:-2, 1:-1] + a[2:, 1:-1] + a[1:-1, :-2] + a[1:-1, 2:]).var()
    scores = [lap(f) for f in fr]
    return start + int(np.argmax(scores)) / fps


def _overlay_png(html, out):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        f = Path(tempfile.mkdtemp()) / "o.html"
        f.write_text(html)
        pg.goto(f"file://{f}")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(out), omit_background=True)
        b.close()


def _vf(cx, cy, zoom, vh):
    x = f"({zoom}-{W})*{cx}"
    y = f"({zoom}-{vh})*{cy}"
    return f"scale={zoom}:{zoom},crop={W}:{vh}:{x}:{y}"


def render_slide(out, clip, start, dur, overlay_html, cx=0.5, cy=0.4, zoom=1080, vh=700):
    if not 3 <= dur <= 60:
        raise ValueError('Instagram carousel videos must be 3-60 s long')
    out = Path(out)
    tmp = Path(tempfile.mkdtemp())
    png = tmp / "overlay.png"
    _overlay_png(overlay_html, png)
    fc = (f"color=c={BG}:s={W}x{H}:r={FPS}:d={dur}[bg];"
          f"[0:v]{_vf(cx, cy, zoom, vh)},fps={FPS},setpts=PTS-STARTPTS[v];"
          f"[bg][v]overlay=0:0:shortest=1[b];[b][1:v]overlay=0:0,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(dur), "-i", str(clip),
                    "-i", str(png), "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=44100:cl=stereo",
                    "-filter_complex", fc, "-map", "[o]", "-map", "2:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-profile:v", "high",
                    "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", "-t", str(dur), str(out)], check=True)
    # sharp poster frame (Facebook + grid fallback)
    t = sharpest_time(clip, start, dur) - start
    poster = out.with_name(out.stem + "-poster.jpg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(out), "-frames:v", "1",
                    "-q:v", "2", str(poster)], check=True)
    return out, poster


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("slide")
    s.add_argument("out"); s.add_argument("--clip", required=True); s.add_argument("--start", type=float, required=True)
    s.add_argument("--dur", type=float, default=4.0); s.add_argument("--html", required=True)
    s.add_argument("--cx", type=float, default=0.5); s.add_argument("--cy", type=float, default=0.4)
    s.add_argument("--zoom", type=int, default=1080); s.add_argument("--vh", type=int, default=700)
    q = sub.add_parser("sharpest")
    q.add_argument("clip"); q.add_argument("--start", type=float, default=0); q.add_argument("--dur", type=float, default=5)
    a = ap.parse_args()
    if a.cmd == "slide":
        print(*render_slide(a.out, a.clip, a.start, a.dur, Path(a.html).read_text(), a.cx, a.cy, a.zoom, a.vh))
    else:
        print(f"{sharpest_time(a.clip, a.start, a.dur):.2f}")
