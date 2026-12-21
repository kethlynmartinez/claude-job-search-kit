---
name: cover-letter-writer
description: Writes a short, specific cover letter, "tell us about yourself" text, recruiter e-mail or LinkedIn DM for one job, linking the candidate's real facts to what the job needs, with no filler. Use when the user asks for a letter, cover letter, application message or an open form answer.
---

# Cover Letter Writer

**First read `job-search/RULES.md` and `job-search/profile/PROFILE.md`.** Facts only from these files and from what the user says in the conversation. Never invent.

## 0. Check the must-haves first
Compare the job's must-haves with `PROFILE.md` before writing. If the candidate is short of a requirement (for example years of experience), do not hide it and do not stretch it: state exact dates, flag it in the Warning, and mark the application a stretch.

## 1. Pick three hooks
Choose 3 points where a concrete result of the candidate solves a concrete problem of the job. Not generic strengths: real matches.

## 2. Write
- **Opening (up to 2 sentences):** something specific about the company or the job that shows you know what they do. Use only facts the candidate gave or that you confirmed on their site or recent news. If you cannot confirm, ask for a detail instead of guessing. Then one line on who the candidate is and why they fit.
- **Body (3 short paragraphs):** each links one requirement to one result, with a real number. Pattern: what they need, what the candidate did, the result.
- **Closing (2 sentences):** what the candidate would focus on in the first 90 days, from what the job stresses, and a simple goodbye.

## 3. Rules
- Under 300 words, or the form field's limit if smaller.
- No filler ("I believe I would be a great fit", "I am passionate", "I'm excited to bring my skills").
- Every sentence talks about the company, the job or the candidate's experience.
- Confident peer-to-peer tone. Not stiff, not desperate.
- Apply the style rules in `RULES.md` (punctuation, banned words, how to name past employers).
- Never stretch a result beyond what the facts support.

## 3b. E-mail and DM to a recruiter
- **E-mail:** subject with role and candidate name. Up to 150 words for one job (200 when citing two). Say which job it is, the 2 strongest facts tied to what the post asks, the links (portfolio, GitHub where relevant, LinkedIn optional), that the CV is attached, and one line about visa or location when it matters.
- **LinkedIn DM:** up to 300 characters (the limit of an invitation note). State the job, one fact and the portfolio link, and offer to send the CV.
- If the same recruiter has two jobs, mention both and say which fits better.
- Tone of a colleague, no flattering the post.
- If the recruiter's name is unknown, keep `[Name]` and say so. Do not invent the company's details: if you cannot confirm them (offline), use only what the job text says. Credit shared work honestly (for example "an A/B test run by the data team").

## 4. Deliver
- The full text, ready to paste. For e-mail: **draft only; the candidate sends.**
- **STRATEGY NOTES**: why these hooks, which angle, and a different approach for a second version.
- A "Warning" when a rule of the candidate may hurt (example: international recruiters compare the letter with the CV, which names employers; if a generic description such as "an edtech" makes the link unclear, say so).

## Shared conventions (all skills)
- **Files:** `job-search/RULES.md`, `job-search/profile/PROFILE.md`, `job-search/SALARIES.md`, `job-search/cv/`, `job-search/board/`. Paths are relative to the workspace folder where Claude Code was opened.
- **Unfilled `{{placeholders}}`:** only sections 1 to 3 of `PROFILE.md` block the work. Anywhere else, ignore the unfilled item, say what is missing, and ask once if it changes the result. A `SALARIES.md` that still has `{{...}}` counts as empty. If the candidate's language is not set, answer in the language of the user's message.
- **`PROFILE.md` wins** over any CV, LinkedIn text or draft. Flag every claim in them that `PROFILE.md` contradicts, and never copy such a claim into new text.
- **Years of experience:** count only years in the job's function. A near miss (for example 2.5 of 3+ years) is borderline, not eliminatory: say so, use exact dates, never round up, and mention adjacent experience separately.
- **No write access?** If the run is read-only, output the board row or file text instead of writing it.
- **Optional writing pass.** For Portuguese text, if the `sem-cara-de-ia` skill is installed, run it on the final text in light or standard mode. It must not change any fact, number, date or title, and `RULES.md` and `PROFILE.md` beat it. See `docs/writing-skill.md`.
