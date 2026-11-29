#!/usr/bin/env python3
"""Week of 2026-11-30: Wed tip image + Fri myth carousel + Sun winter-workout carousel.
1080x1350 JPGs rendered from HTML with Playwright. Run from repo root."""
import base64, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[3]
FONTS = ROOT / "tools/fonts"
OUT = ROOT / "media/2026-11-30"
ACC = "#3FBF63"
RED = "#E5484D"


def still(clip, t):
    out = Path(tempfile.mkdtemp()) / "s.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(ROOT / "library" / clip), "-frames:v", "1",
                    "-q:v", "2", str(out)], check=True)
    return "data:image/jpeg;base64," + base64.b64encode(out.read_bytes()).decode()


CSS = f"""
@font-face{{font-family:XB;src:url('file://{FONTS}/BarlowCondensed-ExtraBold.ttf')}}
@font-face{{font-family:CB;src:url('file://{FONTS}/BarlowCondensed-Bold.ttf')}}
@font-face{{font-family:SB;src:url('file://{FONTS}/Barlow-SemiBold.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#111311;color:#fff;position:relative;overflow:hidden}}
.ph{{position:absolute;left:0;top:0;width:1080px;object-fit:cover}}
.fade{{position:absolute;left:0;right:0}}
.k{{font-family:CB;font-size:34px;letter-spacing:8px;color:{ACC};text-transform:uppercase}}
h1{{font-family:XB;text-transform:uppercase;line-height:1.0}}
.hl{{background:{ACC};color:#000;padding:0 14px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
p{{font-family:SB;font-size:34px;line-height:1.4;color:rgba(255,255,255,.88)}}
b{{color:#fff}}
.src{{font-family:SB;font-size:24px;color:rgba(255,255,255,.5)}}
.foot{{position:absolute;left:64px;right:64px;bottom:48px;display:flex;justify-content:space-between;font-family:CB;
      font-size:28px;letter-spacing:4px;color:rgba(255,255,255,.6);text-transform:uppercase}}
.foot .r{{color:{ACC}}}
.tag{{display:inline-block;font-family:XB;font-size:54px;padding:4px 22px;text-transform:uppercase}}
.wrap{{position:absolute;left:72px;right:72px}}
ul{{list-style:none}}
li{{font-family:SB;font-size:38px;line-height:1.3;padding:20px 0 20px 64px;position:relative;border-bottom:2px solid rgba(255,255,255,.1)}}
li:before{{content:'✓';position:absolute;left:0;top:16px;font-family:XB;font-size:46px;color:{ACC}}}
li.x:before{{content:'!';color:#F2C230}}
.box li:before{{content:'';left:0;top:24px;width:36px;height:36px;border:4px solid {ACC}}}
.num{{position:absolute;left:52px;top:40px;font-family:XB;font-size:200px;line-height:1;color:transparent;
      -webkit-text-stroke:4px {ACC};text-shadow:0 6px 30px rgba(0,0,0,.4)}}
.dose{{display:inline-block;font-family:XB;font-size:46px;background:#fff;color:#000;padding:4px 18px;text-transform:uppercase}}
.rule{{position:absolute;left:72px;top:72px;width:120px;height:10px;background:{ACC}}}
"""


def page(body):
    return f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>"


# ---------- WED: tip of the week (single image, photo-led) ----------
def tip():
    img = still("kb-deadlift.mp4", 3.0)
    yield page(
        f"<img class='ph' style='height:760px;object-position:50% 0%' src='{img}'>"
        "<div class='fade' style='top:520px;height:260px;background:linear-gradient(rgba(17,19,17,0),#111311)'></div>"
        "<div class='wrap' style='top:690px'>"
        "<div class='k'>Tip of the week</div>"
        "<h1 style='font-size:118px;margin-top:14px'>Lift twice a week<br><span class='hl'>this winter</span></h1>"
        "<p style='margin-top:28px'>Holding on to strength takes far less work than building it. "
        "<b>Two short sessions a week</b> is a solid off-season target, so you start spring stronger, not starting over.</p>"
        "<div class='src' style='margin-top:20px'>Bickel et al., Med Sci Sports Exerc, 2011</div></div>"
        f"<div class='foot'><span>Physio Fore Golf · physioforegolf.com</span><span class='r'>Save + share</span></div>")


# ---------- FRI: myth vs fact (6 slides, text-note style) ----------
def myth():
    n = 6
    def foot(i):
        return f"<div class='foot'><span>Physio Fore Golf</span><span class='r'>{'Swipe →' if i == 1 else f'{i}/{n}'}</span></div>"
    yield page(
        "<div class='rule' style='background:" + RED + "'></div>"
        "<div class='wrap' style='top:300px'>"
        f"<div class='tag' style='background:{RED}'>Myth</div>"
        "<h1 style='font-size:150px;margin-top:36px'>Sore back?<br>Stay in bed<br>and rest it.</h1>"
        "<p style='margin-top:40px'>One of the most common things golfers hear after a back flare-up. Here's what the research says.</p></div>"
        + foot(1))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:300px'>"
        "<div class='tag' style='background:" + ACC + ";color:#000'>Fact</div>"
        "<h1 style='font-size:120px;margin-top:36px'>For most back pain,<br><span class='hl'>staying active</span><br>beats bed rest.</h1>"
        "<p style='margin-top:40px'>Reviews and clinical guidelines agree: bed rest doesn't speed recovery, and "
        "<b>gentle activity</b> is the recommended approach for everyday low back pain.</p>"
        "<div class='src' style='margin-top:24px'>Dahm et al., Cochrane Review 2010 · NICE guideline NG59 · ACP guideline 2017</div></div>"
        + foot(2))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:220px'>"
        "<div class='k'>Why it matters</div>"
        "<h1 style='font-size:110px;margin-top:14px'>Sore doesn't<br>mean <span class='hl'>damaged</span></h1>"
        "<ul style='margin-top:40px'>"
        "<li>Most everyday back flare-ups ease within a few weeks</li>"
        "<li>Gentle movement helps keep stiffness and guarding down</li>"
        "<li>Days in bed tend to leave you stiffer and less confident to move</li></ul></div>"
        + foot(3))
    img = still("cat-cow.mp4", 5.0)
    yield page(
        f"<img class='ph' style='height:560px;object-position:50% 55%' src='{img}'>"
        "<div class='fade' style='top:400px;height:180px;background:linear-gradient(rgba(17,19,17,0),#111311)'></div>"
        "<div class='wrap' style='top:560px'>"
        "<div class='k'>What \"active\" looks like</div>"
        "<ul style='margin-top:14px'>"
        "<li>Short walks, a few times a day</li>"
        "<li>Easy movement like cat-cow, slow and pain-free</li>"
        "<li>Change position often: sit, stand, walk</li>"
        "<li>Ease off what spikes pain, keep what you tolerate</li></ul></div>"
        + foot(4))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:220px'>"
        "<div class='k'>Getting back to golf</div>"
        "<h1 style='font-size:110px;margin-top:14px'>Build back<br><span class='hl'>step by step</span></h1>"
        "<ul style='margin-top:40px'>"
        "<li>Putting and chipping first</li>"
        "<li>Half swings, then build to full speed</li>"
        "<li>Warm up every time, even at the range</li>"
        "<li>Mild soreness that settles by the next day is usually OK</li></ul></div>"
        + foot(5))
    yield page(
        "<div class='rule' style='background:#F2C230'></div><div class='wrap' style='top:190px'>"
        "<div class='k' style='color:#F2C230'>Get it checked if</div>"
        "<ul style='margin-top:10px'>"
        "<li class='x'>Pain travels down the leg with numbness or weakness</li>"
        "<li class='x'>Bladder or bowel changes or numbness in the groin: get urgent care</li>"
        "<li class='x'>Fever, unexplained weight loss, or pain after a fall</li>"
        "<li class='x'>It isn't improving after a few weeks</li></ul>"
        "<div style='margin-top:44px;padding-top:30px;border-top:2px solid rgba(255,255,255,.15)'>"
        "<h1 style='font-size:72px'>Save this for <span class='hl'>your next flare-up</span></h1>"
        f"<p style='margin-top:14px;color:{ACC}'>physioforegolf.com</p>"
        "<div class='src' style='margin-top:8px'>General education, not a diagnosis.</div></div></div>"
        + foot(6))


# ---------- SUN: winter workout checklist (5 slides) ----------
MOVES = [
    ("golf-posture-resisted-thoracic-rotation.mp4", 15.0, "Band Golf-Posture Turn", "3 x 8 each side",
     "Golf posture, hips quiet. Turn your ribs against the band, then return slowly. Keep your spine angle."),
    ("kb-lateral-lunge.mp4", 4.0, "KB Lateral Lunge", "3 x 6 each side",
     "Sit into the hip, trail leg long, chest tall. Push the floor away to stand. Trains your pressure shift."),
    ("kb-swings.mp4", 5.0, "KB Swing", "3 x 10",
     "Snap from the hips and let the bell float to chest height. Hinge, don't squat. Arms just hold on."),
    ("kb-bear-plank-pull-through.mp4", 4.0, "Bear Plank Pull-Through", "3 x 6 each side",
     "Knees hover, hips square. Drag the bell across without rocking. Builds the core that stops sway."),
]


def winter():
    n = len(MOVES) + 1
    items = "".join(f"<li><b>{m[2]}</b><br><span style='font-size:30px;color:rgba(255,255,255,.65)'>{m[3]}</span></li>"
                    for m in MOVES)
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:170px'>"
        "<div class='k'>Save this · Off-season</div>"
        "<h1 style='font-size:132px;margin-top:14px'>Winter golf<br><span class='hl'>workout</span></h1>"
        "<p style='margin-top:22px'>4 moves, about 20 minutes, <b>twice a week.</b> One kettlebell and a band.</p>"
        f"<ul class='box' style='margin-top:30px'>{items}</ul></div>"
        "<div class='foot'><span>Physio Fore Golf</span><span class='r'>Swipe →</span></div>")
    for i, (clip, t, name, dose, cue) in enumerate(MOVES, 1):
        img = still(clip, t)
        last = i == len(MOVES)
        extra = ("<div style='margin-top:26px;padding-top:22px;border-top:2px solid rgba(255,255,255,.15)'>"
                 "<p style='font-size:30px'>Rest 60-90 s between sets.</p>"
                 "<h1 style='font-size:60px;margin-top:8px'>Save this for <span class='hl'>your next session</span></h1>"
                 f"<p style='margin-top:10px;color:{ACC}'>physioforegolf.com</p></div>") if last else ""
        top = 640 if not last else 560
        yield page(
            f"<img class='ph' style='height:{top + 40}px' src='{img}'>"
            f"<div class='fade' style='top:{top - 160}px;height:200px;background:linear-gradient(rgba(17,19,17,0),#111311)'></div>"
            f"<div class='num'>0{i}</div>"
            f"<div class='wrap' style='left:64px;right:64px;top:{top}px'>"
            f"<h1 style='font-size:88px'>{name}</h1>"
            f"<div class='dose' style='margin-top:16px'>{dose}</div>"
            f"<p style='margin-top:22px'>{cue}</p>{extra}</div>"
            f"<div class='foot'><span>Winter golf workout</span><span class='r'>{i + 1}/{n}</span></div>")


SETS = {"wed-tip-strength": tip, "fri-back-rest-myth": myth, "sun-winter-workout": winter}

if __name__ == "__main__":
    tmp = Path(tempfile.mkdtemp())
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for name in (sys.argv[1:] or SETS):
            for i, html in enumerate(SETS[name](), 1):
                f = tmp / f"{name}-{i}.html"
                f.write_text(html)
                pg.goto(f"file://{f}")
                pg.wait_for_timeout(300)
                out = OUT / (f"{name}.jpg" if name.startswith("wed") else f"{name}-{i}.jpg")
                pg.screenshot(path=str(out), type="jpeg", quality=90)
                print(out)
        b.close()
