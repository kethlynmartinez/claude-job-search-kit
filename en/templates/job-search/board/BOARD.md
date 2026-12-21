# Job board (single source of truth for jobs)

mode: file
# file     = rows in job-search/board/jobs.csv (no setup, works everywhere)
# artifact = a claude.ai artifact with a database (see docs/board-artifact.md in the kit). Then fill:
artifact_url:
artifact_slug:

Who reads and writes: you (in the artifact or in the CSV), the application chat, the daily `job-scout` run (the **calling session** writes what the scout reports), and the `board-reviewer`.

## Statuses (`status`)
- `applied`: you applied. `progress`: `submitted` | `in_process`. `applied_date`: dd/mm.
- `to_apply`: found and evaluated, still to send.
- `needs_you`: depends on an action of yours (video, e-mail, form in another language, confirm something). `pending: true` when `next_action` has a concrete step.
- `closed`: ended, removed or process finished without progress. `reason` required.
- `no_fit`: does not fit by level, degree, language, central stack or area. `reason` required. City, salary below the ask and a tool you can learn do **not** justify `no_fit` if `RULES.md` says you are flexible on them.

## Fields
`company`, `title`, `area` (set your own, for example `main` or `side`), `type` (set your own, for example `research`, `design`, `front-end`, `other`), `status`, `progress`, `place`, `level`, `chance` (`high`, `medium_high`, `medium`, `low_medium`, `low`, `unknown` or empty), `effort` (`Low`, `Medium`, `High`), `cv` (CV file to use), `next_action`, `note` (what matches and what is missing), `reason`, `link`, `language`, `applied_date`, `pending`, `key` (company + title normalized: lowercase, no accents), `last_checked` (YYYY-MM-DD), `updated_at` (YYYY-MM-DD), `updated_by`, `contract` (`employee`, `contractor`, `cooperative`, `internship`, `temporary`, `not_informed`), `asking_salary` (text ready to paste), `fit` (0 to 100) and `fit_verdict` from the `job-fit-analyzer` skill, `abroad` (true/false) and `country`.

The `note` starts with `Fit N/100, verdict (date)... || ` followed by the earlier evaluation. When you recalculate, replace only the part before `||`.

## Abroad
A job located in another country (on-site or hybrid there, or requiring residence there) where you have a real chance: `abroad: true` and `country`. A remote job open to your region is **not** abroad. A job abroad with no real chance (visa needed, years too high, other field) is `no_fit` without `abroad`.

## Writing rules
1. Before creating a job, look for it: query by `key` or `link`. If it exists, update it (do not create another).
2. Row id: `company-role` lowercase, no accents, hyphens, up to 36 characters; if taken, add `-2`, `-3`.
3. Every update fills `updated_at` and `updated_by` ("application chat", "daily scout", "reviewer", your name).
4. When you apply: `status: applied`, `progress: submitted`, `applied_date: dd/mm`, `pending: false`. Never mark `applied` without your confirmation or the confirmation of the chat that sent it.
5. Never delete an `applied` row. The reviewer merges exact duplicates (same link or same `key`) and deletes the repeated row.
6. Facts only: no invented requirement, salary or deadline ("not confirmed" when not read).
7. Jobs only in a language you do not work in stay `needs_you` with `language` set.
8. `board/seen.md` is a text log of what the scout reported. The list of truth is this board.

## Concurrent writes in CSV mode
"Version check" means: right before writing, re-read the file (compare its modified time or hash with what you read). If it changed, re-read and redo your edit. Keep a copy `jobs.csv.bak` before a bulk fix.

## Review log
The reviewer writes one summary row after each pass (CSV mode: append a row to the table in `board/review-log.md`; artifact mode: document `meta/review`): date, totals by status, findings, fixed, deleted, for-the-candidate count, one sentence.

## Daily routine
1. Search new jobs. 2. Compare with the board (`key` and `link`). 3. Create only the new ones with chance and note. 4. Run `board-reviewer`. 5. Deliver the report and say how many jobs entered per status.
