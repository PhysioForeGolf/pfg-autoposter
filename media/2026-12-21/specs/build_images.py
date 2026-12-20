#!/usr/bin/env python3
"""Week of 2026-12-21: Wed tip image + Fri low-back myth carousel + Sun post-holiday strength carousel cover.
1080x1350 JPGs rendered from HTML with Playwright. Run from repo root."""
import base64, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[3]
FONTS = ROOT / "tools/fonts"
OUT = ROOT / "media/2026-12-21"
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




# ---------- WED: tip of the week (photo-led top, tip below; ties to Mon/Tue neck theme) ----------
def tip():
    img = still("bw-standing-good-morning.mp4", 8.3)
    yield page(
        f"<img class='ph' style='height:640px;object-position:50% 40%' src='{img}'>"
        "<div class='fade' style='top:440px;height:200px;background:linear-gradient(rgba(17,19,17,0),#111311)'></div>"
        "<div class='wrap' style='top:70px'><div class='k' style='background:#111311;display:inline-block;padding:6px 16px'>Tip of the week</div></div>"
        "<div class='wrap' style='top:600px'>"
        "<h1 style='font-size:124px'>Chin up.<br><span class='hl'>Let it turn under.</span></h1>"
        "<p style='margin-top:34px'>Bury your chin in your chest at address and your lead shoulder "
        "<b>runs into it</b> on the backswing, so the turn stops short. Leave a little space and let your shoulder "
        "turn under your chin while your eyes stay on the ball.</p></div>"
        f"<div class='foot'><span>Physio Fore Golf · physioforegolf.com</span><span class='r'>Save + share</span></div>")


# ---------- FRI: myth vs fact, low back (6 slides; diagram cover this week) ----------
ZONES = [("Mid-back", "Built to turn", ACC), ("Low back", "Built to stay steady", RED), ("Hips", "Built to turn", ACC)]


def stack(h=120, w=560):
    return "".join(f"<div style='display:flex;align-items:center;gap:26px;margin-top:14px'>"
                   f"<div style='width:{w}px;height:{h}px;background:{c};color:#000;font-family:XB;font-size:{h * .5:.0f}px;"
                   f"display:flex;align-items:center;padding-left:28px;text-transform:uppercase'>{a}</div>"
                   f"<div style='font-family:CB;font-size:40px;text-transform:uppercase;letter-spacing:1px'>{b}</div></div>"
                   for a, b, c in ZONES)


def myth():
    n = 6
    def foot(i):
        return f"<div class='foot'><span>Physio Fore Golf</span><span class='r'>{'Swipe →' if i == 1 else f'{i}/{n}'}</span></div>"
    yield page(
        "<div class='wrap' style='top:110px'>"
        f"<div class='tag' style='background:{RED}'>Myth</div>"
        "<h1 style='font-size:132px;margin-top:34px;line-height:.95'>A bigger turn<br>comes from your<br>lower back.</h1>"
        f"<div style='margin-top:60px'>{stack(110, 520)}</div>"
        "<p style='margin-top:44px;font-size:30px;color:rgba(255,255,255,.6)'>A physical therapist's take →</p></div>"
        + foot(1))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:280px'>"
        f"<div class='tag' style='background:{ACC};color:#000'>Fact</div>"
        "<h1 style='font-size:112px;margin-top:36px'>Your low back is<br>built to <span class='hl'>stay steady</span></h1>"
        "<p style='margin-top:40px'>Each joint in your lower spine only allows <b>a few degrees</b> of twist. "
        "Its job in the swing is mostly to hold your posture and pass force from your legs to your upper body.</p>"
        "<div class='src' style='margin-top:30px'>Bogduk, Clinical and Radiological Anatomy of the Lumbar Spine</div></div>"
        + foot(2))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:220px'>"
        "<div class='k'>Where your turn should come from</div>"
        "<h1 style='font-size:104px;margin-top:14px'>Hips + mid-back<br><span class='hl'>do the turning</span></h1>"
        f"<div style='margin-top:56px'>{stack(130, 560)}</div>"
        "<p style='margin-top:44px'>Your hips and mid-back are built for rotation. The low back sits between them and links the two.</p></div>"
        + foot(3))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:240px'>"
        "<div class='k'>Why it matters</div>"
        "<h1 style='font-size:108px;margin-top:14px'>Stiff hips or<br>mid-back? The low<br>back <span class='hl'>picks up the slack</span></h1>"
        "<p style='margin-top:44px'>When the joints above and below don't turn, the swing still has to get to the top. "
        "The low back often ends up twisting more than it likes.</p>"
        "<p style='margin-top:24px'>Low back pain is one of the <b>most common complaints</b> in amateur golfers.</p>"
        "<div class='src' style='margin-top:30px'>McHardy et al., Golf injuries: a review of the literature, Sports Med 2006</div></div>"
        + foot(4))
    hip = still("bw-pigeon-stretch.mp4", 7.6)
    mid = still("kb-kneeling-rotation.mp4", 1.5)
    ph = lambda src, lab, pos: (f"<div style='flex:1;position:relative;height:440px;overflow:hidden'>"
                                f"<img style='width:100%;height:100%;object-fit:cover;object-position:{pos}' src='{src}'>"
                                f"<div style='position:absolute;left:0;bottom:0;background:{ACC};color:#000;font-family:XB;"
                                f"font-size:44px;padding:4px 18px;text-transform:uppercase'>{lab}</div></div>")
    yield page(
        f"<div style='position:absolute;left:0;right:0;top:0;display:flex;gap:8px'>{ph(hip, 'Hips', '50% 60%')}{ph(mid, 'Mid-back', '50% 45%')}</div>"
        "<div class='wrap' style='top:490px'>"
        "<div class='k'>Train it like this</div>"
        "<ul style='margin-top:10px'>"
        "<li><b>Hips:</b> pigeon, 90/90 switches, hip rotations</li>"
        "<li><b>Mid-back:</b> open books, kneeling rotations</li>"
        "<li><b>Low back:</b> train it to hold steady: planks, carries, dead bugs</li>"
        "<li class='x'>Back pain that lasts, spreads or comes with numbness? Get it checked by a PT or doctor</li></ul></div>"
        + foot(5))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:280px'>"
        "<div class='k'>The bottom line</div>"
        "<h1 style='font-size:116px;margin-top:14px'>Turn from your<br>hips and mid-back.<br><span class='hl'>Keep the low back steady.</span></h1>"
        "<div style='margin-top:60px;padding-top:34px;border-top:2px solid rgba(255,255,255,.15)'>"
        "<h1 style='font-size:68px'>Save this for <span class='hl'>your next workout</span></h1>"
        f"<p style='margin-top:18px;color:{ACC}'>Free low back series: physioforegolf.com</p>"
        "<div class='src' style='margin-top:8px'>General education, not medical advice.</div></div></div>"
        + foot(6))


# ---------- SUN: post-holiday strength reset (photo-led cover JPG; exercise slides are video, see build_video.py) ----------
MOVES = [
    ("kb-kickstand-rdl.mp4", "Kickstand RDL", "3 x 8 each side",
     "Most weight on the front leg, back toe for balance. Hips back, flat back, stand tall. Pelvis stays square."),
    ("bw-bulgarian-split-squat.mp4", "Bulgarian Split Squat", "3 x 8 each leg",
     "Back foot on a bench or couch. Drop the back knee straight down, push through the front heel. Knee tracks over toes."),
    ("kb-gorilla-row.mp4", "Gorilla Row", "3 x 8 each arm",
     "Wide stance, hinge over two kettlebells. Row one to your hip while the other holds the floor. Chest doesn't twist."),
    ("bw-shoulder-taps.mp4", "Plank Shoulder Taps", "3 x 10 each side",
     "High plank, feet wide. Tap the opposite shoulder slowly. Hips stay still, no rocking."),
]


def reset():
    img = still("kb-kickstand-rdl.mp4", 5.1)
    yield page(
        f"<img class='ph' style='left:430px;width:650px;height:1350px;object-position:30% 50%' src='{img}'>"
        "<div class='fade' style='top:0;bottom:0;left:430px;width:650px;background:linear-gradient(90deg,#111311 0%,rgba(17,19,17,.2) 45%,rgba(17,19,17,0) 70%)'></div>"
        "<div class='wrap' style='top:110px;right:420px'>"
        "<div class='k'>Save this · New year</div>"
        "<h1 style='font-size:120px;margin-top:18px'>Post-<br>holiday<br><span class='hl'>golf</span><br><span class='hl'>strength</span><br>reset</h1>"
        "<div style='margin-top:40px;font-family:CB;font-size:36px;letter-spacing:1px;line-height:1.55;text-transform:uppercase'>"
        + "".join(f"<div><span style='color:{ACC}'>0{i} </span>{m[1]}</div>" for i, m in enumerate(MOVES, 1)) +
        "</div><p style='margin-top:26px;font-size:28px'>About 20 minutes. Twice this week to shake off the couch.</p></div>"
        "<div class='foot'><span>Physio Fore Golf</span><span class='r'>Swipe →</span></div>")


SETS = {"wed-tip-chin": tip, "fri-back-myth": myth, "sun-strength-reset": reset}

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
