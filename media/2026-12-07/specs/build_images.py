#!/usr/bin/env python3
"""Week of 2026-12-07: Wed tip image + Fri myth carousel + Sun warm-up carousel cover.
1080x1350 JPGs rendered from HTML with Playwright. Run from repo root."""
import base64, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[3]
FONTS = ROOT / "tools/fonts"
OUT = ROOT / "media/2026-12-07"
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


# ---------- WED: tip of the week (single image, "big numbers" layout) ----------
def tip():
    img = still("kb-split-stance-swing.mp4", 10.6)
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:150px'>"
        "<div class='k'>Tip of the week</div>"
        "<h1 style='font-size:120px;margin-top:14px'>Speed work:<br><span class='hl'>fewer reps,</span><br>full rest</h1></div>"
        "<div class='wrap' style='top:590px;display:flex;gap:28px'>"
        "<div style='flex:1;border-top:8px solid " + ACC + ";padding-top:14px'><h1 style='font-size:96px'>3-5</h1>"
        "<p style='font-size:30px'>fast reps per set</p></div>"
        "<div style='flex:1;border-top:8px solid #fff;padding-top:14px'><h1 style='font-size:96px'>1-2 min</h1>"
        "<p style='font-size:30px'>rest between sets</p></div></div>"
        f"<img class='ph' style='top:900px;height:450px;object-position:50% 30%' src='{img}'>"
        "<div class='fade' style='top:900px;height:450px;background:linear-gradient(#111311 0%,rgba(17,19,17,.15) 30%,rgba(17,19,17,.2) 60%,#111311 100%)'></div>"
        "<div class='wrap' style='top:800px'><p style='font-size:32px'>Speed drills only train speed if <b>every rep is fast.</b> "
        "Once you're tired, the reps slow down.</p></div>"
        f"<div class='foot'><span>Physio Fore Golf · physioforegolf.com</span><span class='r'>Save + share</span></div>")


# ---------- FRI: myth vs fact (6 slides, photo-led cover) ----------
def myth():
    n = 6
    def foot(i):
        return f"<div class='foot'><span>Physio Fore Golf</span><span class='r'>{'Swipe →' if i == 1 else f'{i}/{n}'}</span></div>"
    img = still("landmine-rotational-push-press.mp4", 9.2)
    yield page(
        f"<img class='ph' style='height:1350px;object-position:50% 50%' src='{img}'>"
        "<div class='fade' style='top:0;height:1350px;background:linear-gradient(rgba(17,19,17,.2) 20%,rgba(17,19,17,.92) 55%,#111311)'></div>"
        "<div class='wrap' style='top:640px'>"
        f"<div class='tag' style='background:{RED}'>Myth</div>"
        "<h1 style='font-size:140px;margin-top:30px'>Too old to<br>gain swing speed.</h1>"
        "<p style='margin-top:30px'>Heard this after 50? Here's what the research actually says.</p></div>"
        + foot(1))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:330px'>"
        "<div class='tag' style='background:" + ACC + ";color:#000'>Fact</div>"
        "<h1 style='font-size:124px;margin-top:36px'>Speed is<br><span class='hl'>trainable</span><br>at any age.</h1>"
        "<p style='margin-top:40px'>In one study, golfers averaging about <b>70 years old</b> did 8 weeks of functional strength "
        "and flexibility training and gained roughly <b>5% clubhead speed.</b></p>"
        "<p style='margin-top:20px;font-size:30px'>A small study, but it fits the wider research: older adults build strength and power with training.</p>"
        "<div class='src' style='margin-top:24px'>Thompson et al., J Strength Cond Res 2007 · ACSM position stand, older adults, 2009</div></div>"
        + foot(2))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:300px'>"
        "<div class='k'>Why speed fades</div>"
        "<h1 style='font-size:110px;margin-top:14px'>It fades when<br>we <span class='hl'>stop training it</span></h1>"
        "<ul style='margin-top:50px'>"
        "<li style='font-size:42px'>Power drops faster with age than strength does</li>"
        "<li style='font-size:42px'>Hips and mid-back get stiffer, so the turn gets shorter</li>"
        "<li style='font-size:42px'>Most golfers never train moving fast, only moving</li></ul></div>"
        + foot(3))
    img = still("mb-alt-rotational-throw.mp4", 2.8)
    yield page(
        f"<img class='ph' style='height:560px;object-position:50% 45%' src='{img}'>"
        "<div class='fade' style='top:400px;height:180px;background:linear-gradient(rgba(17,19,17,0),#111311)'></div>"
        "<div class='wrap' style='top:560px'>"
        "<div class='k'>What helps</div>"
        "<ul style='margin-top:14px'>"
        "<li><b>Strength</b> 2x a week: legs, hips, core</li>"
        "<li><b>Speed work:</b> throws, jumps, swings, few fast reps</li>"
        "<li><b>Mobility</b> for hips and mid-back</li>"
        "<li>Some practice swings at full speed, not all at 80%</li></ul></div>"
        + foot(4))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:220px'>"
        "<div class='k'>Start smart</div>"
        "<h1 style='font-size:110px;margin-top:14px'>Build it<br><span class='hl'>over weeks</span></h1>"
        "<ul style='margin-top:40px'>"
        "<li>Start light and learn the move before adding speed</li>"
        "<li>Add load or speed a little at a time</li>"
        "<li>Soreness that settles by the next day is usually OK</li>"
        "<li class='x'>Joint replacement, heart or bone-density concerns? Check with your doctor or PT first</li></ul></div>"
        + foot(5))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:300px'>"
        "<div class='k'>The bottom line</div>"
        "<h1 style='font-size:120px;margin-top:14px'>Age changes<br>the plan,<br><span class='hl'>not the goal.</span></h1>"
        "<div style='margin-top:60px;padding-top:34px;border-top:2px solid rgba(255,255,255,.15)'>"
        "<h1 style='font-size:68px'>Save this and send it to <span class='hl'>a golfer who says he's \"too old\"</span></h1>"
        f"<p style='margin-top:18px;color:{ACC}'>physioforegolf.com</p>"
        "<div class='src' style='margin-top:8px'>General education, not medical advice.</div></div></div>"
        + foot(6))


# ---------- SUN: 5-minute simulator warm-up (cover JPG; exercise slides are video, see build_video.py) ----------
MOVES = [
    ("bw-lateral-lunge-w-club.mp4", "Lateral Lunge w/ Club", "5 each side",
     "Club out front, sit into one hip, then push back to tall. Opens your hips for the pressure shift."),
    ("bw-alt-rdl-w-torso-rotation.mp4", "Single-Leg Hinge + Turn", "4 each side",
     "Hinge on one leg, club in hand, and turn your chest toward the stance leg. Hips level, slow and balanced."),
    ("bw-dynamic-windmill.mp4", "Dynamic Windmill", "6 each side",
     "Feet wide, reach one hand to the opposite foot, other arm to the ceiling. Turn from your mid-back."),
    ("bw-switch-stance-torso-rotations.mp4", "Switch-Stance Turns", "5 each side",
     "Club out front, split stance. Turn your chest over the front leg, switch stance, repeat."),
]


def warmup():
    n = len(MOVES) + 1
    yield page(
        "<div class='wrap' style='top:120px'>"
        "<div class='k'>Save this · Indoor golf</div>"
        "<h1 style='font-size:330px;line-height:.9;margin-top:10px;color:" + ACC + "'>5 MIN</h1>"
        "<h1 style='font-size:118px;margin-top:6px'>Simulator<br><span class='hl'>warm-up</span></h1>"
        "<p style='margin-top:26px'>Cold body, first swing at full speed? Do these 4 first. Just you and a club.</p>"
        "<div style='margin-top:34px;font-family:CB;font-size:40px;letter-spacing:2px;line-height:1.55;text-transform:uppercase'>"
        + "".join(f"<div><span style='color:{ACC}'>0{i} </span>{m[1]} · <span style='color:rgba(255,255,255,.6)'>{m[2]}</span></div>"
                  for i, m in enumerate(MOVES, 1)) +
        "</div></div>"
        "<div class='foot'><span>Physio Fore Golf</span><span class='r'>Swipe →</span></div>")


SETS = {"wed-tip-speed": tip, "fri-speed-age-myth": myth, "sun-sim-warmup": warmup}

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
