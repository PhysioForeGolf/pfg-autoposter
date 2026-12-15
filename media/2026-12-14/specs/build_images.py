#!/usr/bin/env python3
"""Week of 2026-12-14: Wed tip image + Fri core-myth carousel + Sun hotel-workout carousel cover.
1080x1350 JPGs rendered from HTML with Playwright. Run from repo root."""
import base64, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[3]
FONTS = ROOT / "tools/fonts"
OUT = ROOT / "media/2026-12-14"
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




# ---------- WED: tip of the week ("1-2-3 count" layout, photo-led bottom) ----------
def tip():
    img = still("db-suitcase-march.mp4", 2.8)
    dots = "".join(
        f"<div style='width:150px;height:150px;border-radius:50%;border:6px solid {ACC};display:flex;align-items:center;"
        f"justify-content:center;font-family:XB;font-size:96px;{'background:' + ACC + ';color:#000' if i == 3 else ''}'>{i}</div>"
        for i in (1, 2, 3))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:150px'>"
        "<div class='k'>Tip of the week</div>"
        "<h1 style='font-size:128px;margin-top:14px'>Hold your<br>finish for<br><span class='hl'>a 3-count</span></h1></div>"
        f"<div class='wrap' style='top:640px;display:flex;gap:40px'>{dots}</div>"
        f"<img class='ph' style='top:880px;left:470px;width:610px;height:470px;object-position:50% 52%' src='{img}'>"
        "<div class='fade' style='top:880px;height:470px;left:470px;background:linear-gradient(90deg,#111311 0%,rgba(17,19,17,0) 30%),linear-gradient(#111311 0%,rgba(17,19,17,0) 20%,rgba(17,19,17,0) 75%,#111311 100%)'></div>"
        "<div class='wrap' style='top:830px;right:560px'><p style='font-size:31px'>Can't hold it? Something in the swing was "
        "<b>off balance.</b> It's a free check on every shot, and balance is trainable.</p></div>"
        f"<div class='foot'><span>Physio Fore Golf · physioforegolf.com</span><span class='r'>Save + share</span></div>")


# ---------- FRI: myth vs fact, core (6 slides, text-only "note" cover this week) ----------
def myth():
    n = 6
    def foot(i):
        return f"<div class='foot'><span>Physio Fore Golf</span><span class='r'>{'Swipe →' if i == 1 else f'{i}/{n}'}</span></div>"
    yield page(
        "<div class='wrap' style='top:120px'>"
        f"<div class='tag' style='background:{RED}'>Myth</div>"
        "<h1 style='font-size:168px;margin-top:40px;line-height:.95'>Crunches<br>build a<br>golf core.</h1>"
        "<div style='margin-top:60px;padding:34px 36px;background:#1B1E1B;border-left:10px solid " + ACC + "'>"
        "<p style='font-size:38px'>Crunches aren't bad. They're just <b>a small part</b> of what your core does in a golf swing.</p></div>"
        "<p style='margin-top:40px;font-size:30px;color:rgba(255,255,255,.6)'>A physical therapist's take →</p></div>"
        + foot(1))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:300px'>"
        f"<div class='tag' style='background:{ACC};color:#000'>Fact</div>"
        "<h1 style='font-size:118px;margin-top:36px'>Your core's job:<br><span class='hl'>transfer + control</span></h1>"
        "<p style='margin-top:40px'>In the swing, your trunk passes force from your legs to your arms and keeps the turn "
        "under control at speed. Most of that work is <b>holding, resisting and timing</b>, not curling up.</p>"
        "<div class='src' style='margin-top:30px'>Kibler et al., The role of core stability in athletic function, Sports Med 2006</div></div>"
        + foot(2))
    jobs = [("Hold", "your posture from setup through impact"),
            ("Separate", "let hips and chest turn at different times"),
            ("Brake", "slow the turn down safely after impact")]
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:220px'>"
        "<div class='k'>3 jobs in every swing</div>"
        + "".join(f"<div style='display:flex;gap:36px;align-items:flex-start;margin-top:56px'>"
                  f"<div style='font-family:XB;font-size:150px;line-height:.8;color:transparent;-webkit-text-stroke:4px {ACC}'>{i}</div>"
                  f"<div><h1 style='font-size:84px'>{h}</h1><p style='margin-top:6px'>{t}</p></div></div>"
                  for i, (h, t) in enumerate(jobs, 1)) +
        "</div>" + foot(3))
    img = still("kb-plank-saw.mp4", 1.3)
    yield page(
        f"<img class='ph' style='height:520px;object-position:50% 55%' src='{img}'>"
        "<div class='fade' style='top:360px;height:170px;background:linear-gradient(rgba(17,19,17,0),#111311)'></div>"
        "<div class='wrap' style='top:530px'>"
        "<div class='k'>Train it like this</div>"
        "<ul style='margin-top:14px'>"
        "<li><b>Resist moving:</b> planks, shoulder taps, plank saws</li>"
        "<li><b>Resist leaning:</b> heavy carries, side planks</li>"
        "<li><b>Control the turn:</b> cable or band chops, med ball throws</li></ul></div>"
        + foot(4))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:240px'>"
        "<div class='k'>Start smart</div>"
        "<h1 style='font-size:110px;margin-top:14px'>Quality beats<br><span class='hl'>the burn</span></h1>"
        "<ul style='margin-top:40px'>"
        "<li>2-3 core moves, 2-3 times a week</li>"
        "<li>Slow, controlled reps. Stop when your form breaks</li>"
        "<li>Keep your crunches if you like them, just don't stop there</li>"
        "<li class='x'>A move hurts your back? Swap it, and get persistent pain checked by a PT or doctor</li></ul></div>"
        + foot(5))
    yield page(
        "<div class='rule'></div><div class='wrap' style='top:300px'>"
        "<div class='k'>The bottom line</div>"
        "<h1 style='font-size:120px;margin-top:14px'>Train your core<br>to hold, turn<br><span class='hl'>and brake.</span></h1>"
        "<div style='margin-top:60px;padding-top:34px;border-top:2px solid rgba(255,255,255,.15)'>"
        "<h1 style='font-size:68px'>Save this for <span class='hl'>your next workout</span></h1>"
        f"<p style='margin-top:18px;color:{ACC}'>physioforegolf.com</p>"
        "<div class='src' style='margin-top:8px'>General education, not medical advice.</div></div></div>"
        + foot(6))


# ---------- SUN: hotel-room golf workout (cover JPG; exercise slides are video, see build_video.py) ----------
MOVES = [
    ("bw-hip-thrusts.mp4", "Hip Thrust", "3 x 10",
     "Shoulders on the bed edge or a couch. Drive through your heels, squeeze your glutes at the top."),
    ("bw-push-up-+-windmill.mp4", "Push-Up + Windmill", "3 x 5 each side",
     "One push-up, then turn and reach one arm to the ceiling. Hips stay high, eyes follow the hand."),
    ("bw-prone-swimmer.mp4", "Prone Swimmer", "3 x 6",
     "Face down, arms overhead. Lift them off the floor and sweep them back to your hips, then return."),
    ("side-plank-crunch.mp4", "Side Plank Crunch", "2 x 8 each side",
     "Side plank on your elbow. Bring the top elbow to the top knee, then reach long again. Hips stay up."),
]


def hotel():
    n = len(MOVES) + 1
    yield page(
        "<div class='wrap' style='top:110px'>"
        "<div class='k'>Save this · Holiday travel</div>"
        "<h1 style='font-size:136px;margin-top:18px'>Hotel-room<br><span class='hl'>golf workout</span></h1>"
        "<div style='display:flex;gap:26px;margin-top:44px'>"
        + "".join(f"<div style='flex:1;border-top:8px solid {c};padding-top:12px'><h1 style='font-size:88px'>{a}</h1>"
                  f"<p style='font-size:28px'>{b}</p></div>"
                  for a, b, c in [("4", "moves", ACC), ("~15", "minutes", "#fff"), ("0", "equipment", "#fff")]) +
        "</div>"
        "<div style='margin-top:50px;font-family:CB;font-size:42px;letter-spacing:2px;line-height:1.6;text-transform:uppercase'>"
        + "".join(f"<div><span style='color:{ACC}'>0{i} </span>{m[1]} · <span style='color:rgba(255,255,255,.6)'>{m[2]}</span></div>"
                  for i, m in enumerate(MOVES, 1)) +
        "</div><p style='margin-top:26px;font-size:30px'>Rest 45-60 s between sets. Glutes, upper back and core: "
        "the muscles long drives and flights stiffen up.</p></div>"
        "<div class='foot'><span>Physio Fore Golf</span><span class='r'>Swipe →</span></div>")


SETS = {"wed-tip-finish": tip, "fri-core-myth": myth, "sun-hotel-workout": hotel}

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
