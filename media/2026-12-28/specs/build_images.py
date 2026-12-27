#!/usr/bin/env python3
"""Week of 2026-12-28: Wed New Year tip image + Fri soreness myth carousel + Sun desk-reset carousel cover.
1080x1350 JPGs rendered from HTML with Playwright. Run from repo root."""
import base64, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[3]
FONTS = ROOT / "tools/fonts"
OUT = ROOT / "media/2026-12-28"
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
.hl{{display:inline-block;background:{ACC};color:#000;line-height:.92;padding:.08em .14em .04em;margin-top:.1em}}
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




# ---------- WED: tip of the week (text-only "note" style this week, with a 7-day strip) ----------
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def tip():
    strip = "".join(
        f"<div style='flex:1;height:150px;display:flex;flex-direction:column;align-items:center;justify-content:center;"
        f"background:{ACC if d in ('Tue', 'Fri') else 'rgba(255,255,255,.06)'};color:{'#000' if d in ('Tue', 'Fri') else 'rgba(255,255,255,.55)'}'>"
        f"<div style='font-family:CB;font-size:34px;letter-spacing:3px;text-transform:uppercase'>{d}</div>"
        f"<div style='font-family:XB;font-size:52px;line-height:1'>{'✓' if d in ('Tue', 'Fri') else '·'}</div></div>"
        for d in DAYS)
    yield page(
        "<div class='rule'></div>"
        "<div class='wrap' style='top:130px'><div class='k'>Tip of the week · New year</div>"
        "<h1 style='font-size:170px;margin-top:26px;line-height:.95'>Twice a week.<br><span class='hl'>All year.</span></h1>"
        f"<div style='display:flex;gap:10px;margin-top:70px'>{strip}</div>"
        "<p style='margin-top:56px'>Two strength sessions a week is enough for most adults to get stronger. "
        "The golfers who keep it going <b>all year</b>, not just in January, are the ones who hold on to their speed "
        "and feel better on the course.</p>"
        "<div class='src' style='margin-top:26px'>WHO 2020 physical activity guidelines: muscle-strengthening work on 2+ days a week.</div></div>"
        f"<div class='foot'><span>Physio Fore Golf · physioforegolf.com</span><span class='r'>Save + share</span></div>")


# ---------- FRI: myth vs fact, soreness (6 slides; photo-led cover this week) ----------
def myth():
    n = 6
    def foot(i):
        return f"<div class='foot'><span>Physio Fore Golf</span><span class='r'>{'Swipe →' if i == 1 else f'{i}/{n}'}</span></div>"
    img = still("kb-front-rack-lunge.mp4", 2.1)
    yield page(
        f"<img class='ph' style='height:820px;object-position:50% 45%' src='{img}'>"
        "<div class='fade' style='top:560px;height:260px;background:linear-gradient(rgba(17,19,17,0),#111311)'></div>"
        "<div class='wrap' style='top:690px'>"
        f"<div class='tag' style='background:{RED}'>Myth</div>"
        "<h1 style='font-size:128px;margin-top:26px;line-height:.95'>Not sore?<br>It didn't work.</h1>"
        "<p style='margin-top:30px;font-size:30px;color:rgba(255,255,255,.6)'>New year, new workouts. A physical therapist's take →</p></div>"
        + foot(1))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:280px'>"
        f"<div class='tag' style='background:{ACC};color:#000'>Fact</div>"
        "<h1 style='font-size:112px;margin-top:36px'>Soreness is a poor<br>sign of a <span class='hl'>good workout</span></h1>"
        "<p style='margin-top:40px'>That stiff, sore feeling a day or two later mostly shows up after work that's <b>new</b> "
        "to you, or heavy on the lowering part of a move. It doesn't tell you how much stronger you're getting.</p>"
        "<div class='src' style='margin-top:30px'>Schoenfeld &amp; Contreras, Strength Cond J 2013: Is postexercise muscle soreness a valid indicator of muscular adaptations?</div></div>"
        + foot(2))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:250px'>"
        "<div class='k'>Why you stop getting sore</div>"
        "<h1 style='font-size:108px;margin-top:14px'>Your body<br><span class='hl'>adapts fast</span></h1>"
        "<p style='margin-top:40px'>Do the same session again and you'll usually be <b>far less sore</b>, "
        "even though it's just as much work. Researchers call it the repeated bout effect.</p>"
        "<p style='margin-top:24px'>Less soreness in week 3 doesn't mean it stopped working. It means you're adapting.</p>"
        "<div class='src' style='margin-top:30px'>McHugh, Scand J Med Sci Sports 2003: the repeated bout effect</div></div>"
        + foot(3))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:250px'>"
        "<div class='k'>Why it matters for your golf</div>"
        "<h1 style='font-size:108px;margin-top:14px'>Chasing soreness<br><span class='hl'>costs you swings</span></h1>"
        "<p style='margin-top:40px'>Very sore muscles can be <b>weaker and stiffer</b> for a few days. "
        "That's a rough range session, and a good reason to skip your next workout.</p>"
        "<p style='margin-top:24px'>The big January blitz that wipes you out for a week usually loses to steady, repeatable sessions.</p>"
        "<div class='src' style='margin-top:30px'>Cheung, Hume &amp; Maxwell, Sports Med 2003: delayed onset muscle soreness and performance</div></div>"
        + foot(4))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:200px'>"
        "<div class='k'>Track this instead</div>"
        "<h1 style='font-size:96px;margin-top:14px'>Signs it's <span class='hl'>working</span></h1>"
        "<ul style='margin-top:30px'>"
        "<li>You showed up <b>twice this week</b></li>"
        "<li>A rep more, or a little more weight, than a few weeks ago</li>"
        "<li>You finish sets with <b>2-3 reps</b> still in the tank</li>"
        "<li>Your turn feels freer and you're less stiff after a round</li>"
        "<li class='x'>Sharp or joint pain, swelling, or soreness that's no better after a few days? Get it checked by a PT or doctor</li></ul></div>"
        + foot(5))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:280px'>"
        "<div class='k'>The bottom line</div>"
        "<h1 style='font-size:116px;margin-top:14px'>Sore isn't the goal.<br><span class='hl'>Consistent is.</span></h1>"
        "<div style='margin-top:60px;padding-top:34px;border-top:2px solid rgba(255,255,255,.15)'>"
        "<h1 style='font-size:68px'>Save this for <span class='hl'>your next workout</span></h1>"
        f"<p style='margin-top:18px;color:{ACC}'>More free golf fitness: physioforegolf.com</p>"
        "<div class='src' style='margin-top:8px'>General education, not medical advice.</div></div></div>"
        + foot(6))


# ---------- SUN: back-to-the-desk reset (full-bleed photo cover JPG; exercise slides are video, see build_video.py) ----------
MOVES = [
    ("bw-supine-bridge.mp4", "Glute Bridge", "2 x 10, 2 s squeeze",
     "On your back, knees bent. Drive through your heels and squeeze your glutes to lift. Ribs stay down, no arching."),
    ("bw-quadruped-heel-kick.mp4", "Quadruped Heel Kick", "2 x 10 each leg",
     "On hands and knees, knee bent. Press the heel toward the ceiling with your glute. Small range, low back stays flat."),
    ("bw-seated-good-morning.mp4", "Seated Good Morning", "2 x 10",
     "Sit tall on a chair, stick or towel across your shoulders. Hinge forward with a long, flat back, then sit tall again."),
    ("bw-static-hamstring-stretch.mp4", "Seated Hamstring Stretch", "2 x 30 s each leg",
     "One leg straight, the other foot at your inner thigh. Hinge from the hips toward your toes. Breathe, don't bounce."),
]


def reset():
    img = still("bw-seated-good-morning.mp4", 4.6)
    yield page(
        f"<img class='ph' style='height:760px;object-position:92% 75%' src='{img}'>"
        "<div class='fade' style='top:540px;height:220px;background:linear-gradient(rgba(17,19,17,0),#111311)'></div>"
        "<div class='wrap' style='top:70px'><div class='k' style='background:#111311;display:inline-block;padding:6px 16px'>Save this · 8 minutes</div></div>"
        "<div class='wrap' style='top:690px'>"
        "<h1 style='font-size:116px'>Back at the desk?<br><span class='hl'>Undo the sitting</span></h1>"
        "<div style='margin-top:30px;font-family:CB;font-size:36px;letter-spacing:1px;line-height:1.5;text-transform:uppercase'>"
        + "".join(f"<div><span style='color:{ACC}'>0{i} </span>{m[1]}</div>" for i, m in enumerate(MOVES, 1)) +
        "</div></div>"
        "<div class='foot'><span>Physio Fore Golf</span><span class='r'>Swipe →</span></div>")


SETS = {"wed-tip-twice": tip, "fri-soreness-myth": myth, "sun-desk-reset": reset}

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
