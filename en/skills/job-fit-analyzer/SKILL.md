---
name: job-fit-analyzer
description: Scores how well the candidate fits a specific job, gives an "apply or skip" verdict, and shows how to cover each gap with real facts. Use when the user pastes a job (text or link) and asks if it is worth applying, or asks to evaluate a job.
---

# Job Fit Analyzer

**First read `job-search/RULES.md`.** The candidate's own rules win over this text. Do not ask for the CV: use `job-search/profile/PROFILE.md` (confirmed facts) and the CVs in `job-search/cv/`. Write the analysis in the candidate's language, even when the job is in another one.

## 1. Extract the requirements
Split every requirement into:
- Hard skills (tools, platforms, languages, certifications)
- Soft skills
- Experience level (years, seniority, scope)
- Domain knowledge (sector, market)
- Education
- **Eliminatory items** (location, visa or work authorization, required language, graduation date, on-site model)

## 2. Fit score
Give 0 to 100 for each group, only from what the facts support. Weighted total:
- Hard skills 35%
- Experience level 25%
- Domain knowledge 20%
- Soft skills 10%
- Education 10%

An eliminatory item the candidate does not meet appears highlighted, separate from the score.

## 3. Verdict
- 75 to 100: **APPLY WITH CONFIDENCE.**
- 55 to 74: **WORTH A TRY.** Name the gaps up front.
- Below 55: **SKIP**, unless `RULES.md` says stretch applications are welcome and the area and place fit. Then say "stretch" and give the chance (low or medium) frankly instead of saying skip.

## 4. Gaps
For each requirement under 70: what the gap is, whether it is eliminatory or nice-to-have, and how to handle it: reframe real experience, point to a transferable skill, or own it with a learning plan. **Never cover a gap with an invented fact.**

## 5. Strengths
The 3 facts from the candidate's history that would make a recruiter stop. They become the hooks for the cover letter and the interview.

## 6. Next steps
- Which CV version to use, and whether a new one is needed.
- Suggested asking salary (from `job-search/SALARIES.md`; if it is empty, use the posted range, say the file is empty and ask the candidate to fill it).
- Record or update the job on the board (`job-search/board/BOARD.md`), with the fit score at the start of the note.

## Format and rules
- Clear headings, scores in a simple table.
- Be frank. Never raise a score to please. Only score what the facts support; if something is unclear, ask.
- If the candidate wants to apply to a low-score job, respect it and warn once, with the reason.

## Shared conventions (all skills)
- **Files:** `job-search/RULES.md`, `job-search/profile/PROFILE.md`, `job-search/SALARIES.md`, `job-search/cv/`, `job-search/board/`. Paths are relative to the workspace folder where Claude Code was opened.
- **Unfilled `{{placeholders}}`:** only sections 1 to 3 of `PROFILE.md` block the work. Anywhere else, ignore the unfilled item, say what is missing, and ask once if it changes the result. A `SALARIES.md` that still has `{{...}}` counts as empty. If the candidate's language is not set, answer in the language of the user's message.
- **`PROFILE.md` wins** over any CV, LinkedIn text or draft. Flag every claim in them that `PROFILE.md` contradicts, and never copy such a claim into new text.
- **Years of experience:** count only years in the job's function. A near miss (for example 2.5 of 3+ years) is borderline, not eliminatory: say so, use exact dates, never round up, and mention adjacent experience separately.
- **No write access?** If the run is read-only, output the board row or file text instead of writing it.
