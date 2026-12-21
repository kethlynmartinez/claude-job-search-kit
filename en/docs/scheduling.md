# Daily job search at the time you choose

The scout can run on a schedule. You only pick the time (and days).

## Option A: ask Claude Code to schedule it (recommended)
In the Claude Code desktop app, in your workspace, say:

> Create a scheduled task named `daily-job-search`, every weekday at **{{HH:MM}}**, with the prompt from `job-search/daily-job-search.prompt.md`.

Claude creates the task with its scheduler tool. You can later say "move it to 08:30", "run it now", or "pause it". The task runs only while the app is open and the computer is awake; if you miss a run, say "run daily-job-search now".

## Option B: operating-system scheduler with the CLI
Run the prompt in non-interactive mode from your workspace.

macOS / Linux (`crontab -e`, weekdays 09:00):
```bash
0 9 * * 1-5 cd ~/job-search-workspace && claude -p "$(cat job-search/daily-job-search.prompt.md)" >> job-search/board/daily.log 2>&1
```
Windows (Task Scheduler, daily trigger, action "Start a program"):
```
Program: powershell.exe
Arguments: -NoProfile -Command "cd C:\path\to\job-search-workspace; claude -p (Get-Content job-search\daily-job-search.prompt.md -Raw)"
```
Non-interactive runs need permissions pre-approved for the tools the scout uses; check the Claude Code docs for permission settings and test once by hand first.

## Option C: cloud scheduled task
If your plan has cloud scheduled tasks (`/schedule`), the same prompt works, but the cloud session cannot read local files; then use `mode: artifact` and put the profile and rules in the task prompt or a repo.

## Rules of the daily run
- It only **reads and researches**. It never applies, fills forms, creates accounts or sends messages.
- It writes only **new** jobs to the board (never edits `applied` rows), then runs `board-reviewer`.
- Quiet days are fine: "no new jobs today" plus the counts and the review is a valid report.
- Check a few links yourself now and then; sources break.
