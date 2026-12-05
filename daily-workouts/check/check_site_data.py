"""Daily check that the website's Daily Workout data is reachable and complete.

Fails (red X + GitHub email to the repo owner) if:
  - today's month file or coaching.json can't be downloaded from the live URL
  - today's workout is missing
  - any of the next 30 days is missing (calendar about to run out)
"""
import json, sys, urllib.request
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

BASE = "https://raw.githubusercontent.com/PhysioForeGolf/pfg-autoposter/main/daily-workouts/"
problems = []

def get(path):
    with urllib.request.urlopen(BASE + path + "?t=" + str(datetime.now().timestamp()), timeout=30) as r:
        return json.loads(r.read())

today = datetime.now(ZoneInfo("America/Detroit")).date()
days = [today + timedelta(d) for d in range(0, 31)]
cal = {}
for m in sorted({d.strftime("%Y-%m") for d in days}):
    try:
        cal.update(get(f"months/{m}.json"))
    except Exception as e:
        problems.append(f"Could not load months/{m}.json ({e})")
if today.isoformat() not in cal:
    problems.append(f"TODAY ({today}) has no workout - the website shows 'No workout found'.")
missing = [d.isoformat() for d in days[1:] if d.isoformat() not in cal]
if missing:
    problems.append(f"Calendar runs out soon: {len(missing)} of the next 30 days missing (first: {missing[0]}).")
try:
    c = get("coaching.json")
    if len(c.get("by_video", {})) < 50:
        problems.append("coaching.json looks empty.")
except Exception as e:
    problems.append(f"Could not load coaching.json ({e})")

if problems:
    print("PFG Daily Workout check FAILED:\n- " + "\n- ".join(problems))
    sys.exit(1)
print(f"OK: today ({today}) and the next 30 days are published; coaching loads.")
