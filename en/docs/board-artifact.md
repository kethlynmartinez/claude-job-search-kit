# The visual job board (optional)

The default board is a CSV (`job-search/board/jobs.csv`). It works, but it is not pleasant. In the Claude apps that support **artifacts with a database**, you can have a real board: tabs by status, filters, a chart, and a page that you and the agents both edit. This is how to recreate it.

## 1. Ask Claude to build it
Paste this prompt in Claude (an app that can publish artifacts) and answer its questions:

```text
Build me an artifact called "Job Board" with a database collection named `jobs`
(one document per job) and a collection `meta` (document `review`).

Fields of a job: company, title, area, type, status, progress, place, level, chance,
effort, cv, next_action, note, reason, link, language, applied_date, pending, key,
last_checked, updated_at, updated_by, contract, asking_salary, fit, fit_verdict, abroad, country.
Statuses: to_apply, needs_you, applied (progress: submitted | in_process), closed (reason required),
no_fit (reason required). Read the rules in job-search/board/BOARD.md and follow them.

Design:
- Top: a summary strip with counts per status and a small chart of applications per week.
- Tabs: To apply · Needs you · Applied · Closed / No fit · Abroad (only if I use it).
- Each job is a card or row with company, title, chance badge, effort, place, deadline in the note,
  and one primary action ("Open job", "Copy asking salary", "Mark as applied").
- Filters: area, type, chance, language. Search box by company or title.
- Inline edit of status, progress and next_action. "Mark as applied" sets status=applied,
  progress=submitted, applied_date=today, pending=false.
- Highlight jobs with a deadline in the next 7 days.
- Empty states that say what to do next.
- Works on mobile. Accessible contrast and keyboard navigation.
```

Claude will publish the artifact and give you the link. (The first version can be refined with more prompts: "make the chart show the last 8 weeks", "add a tab for abroad".)

## 2. Point the kit at it
Edit `job-search/board/BOARD.md`:
```
mode: artifact
artifact_url: <the link Claude gave you>
artifact_slug: <the slug, the long id in the link>
```
Agents read and write the artifact's database through the artifact data tools (the `db_*` tools of the artifacts connector, or the `ArtifactData` tool when your app offers it). Rules for writing (ids, versions, who updates what) are in `BOARD.md`.

## 3. Migrate from CSV
"Read `job-search/board/jobs.csv` and write every row to the artifact database, following BOARD.md."

## 4. If you do not have artifacts
Keep `mode: file`. Ask Claude "show me the board" and it can render the CSV as a table, or open it in a spreadsheet app. Everything else in the kit works the same.

## Why one single list
The kit started with several lists (a doc, a text log, chat notes) and they drifted apart: duplicates, contradictory statuses, stale links. One list that everybody writes to, plus a reviewer agent, fixed that. If you change where the list lives, update `BOARD.md` and nothing else.
