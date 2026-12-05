# PFG Daily Workout data (published copy)

The Daily Workout page on physioforegolf.com reads these files:

| File | What |
|---|---|
| `months/YYYY-MM.json` | Calendar, one file per month (what the page normally loads) |
| `workouts.json` | Full calendar (backup if a month file is missing) |
| `coaching.json` | Purpose / Feel / Avoid per exercise, from the master exercise library |

Served from raw.githubusercontent.com, with the GitHub API as backup.

**Do not edit, rename, or move these by hand.** The source of truth is the private
`pfg-platform-` repo; publish with `python3 tools/publish_workouts.py` there, then commit + push.
`check/check_site_data.py` runs daily (`.github/workflows/daily-workout-check.yml`) and fails
loudly if today's workout or the next 30 days are missing. Nothing here triggers the auto-poster.
