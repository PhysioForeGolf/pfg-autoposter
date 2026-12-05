# PFG Daily Workout calendar (published copy)

`workouts.json` here is what the Daily Workout page on physioforegolf.com reads.
The page loads it from:

- https://raw.githubusercontent.com/PhysioForeGolf/pfg-autoposter/main/daily-workouts/workouts.json
- backup: GitHub API contents endpoint for the same file

**Do not edit or move this file by hand.** The source of truth is
`data/workouts.json` in the private `pfg-platform-` repo; publish with
`python3 tools/publish_workouts.py` there, then commit + push this repo.
Nothing in this folder triggers the social auto-poster.
