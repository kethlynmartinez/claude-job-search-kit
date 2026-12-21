---
name: linkedin-reviewer
description: Judges a LinkedIn profile as a recruiter would, scores it, finds divergences with the CV, and writes the improved texts (headline, About, experience, education, projects, skills) with step-by-step editing instructions. Use when the user asks to evaluate or improve LinkedIn.
---

# LinkedIn Reviewer

**First read `job-search/profile/PROFILE.md` and `job-search/RULES.md`.** The profile and the CV must tell the same story. Never invent; facts come from PROFILE.md and the CVs.

## 0. Get the profile text
Options, in order of preference:
1. The candidate exports **Profile as PDF** (More > Save to PDF on LinkedIn) and gives you the file. Note that the PDF has no photo, banner, Featured, activity or recommendations; say these parts were not reviewed.
2. A browser tool already signed in by the candidate (the built-in browser of the app, or Claude in Chrome). Never ask for the password. Do not click anything that posts, connects or changes the profile without a clear yes.
3. The candidate pastes the sections. As with the PDF, say that anything not pasted (photo, banner, Featured, activity, recommendations) was not reviewed.

## 1. Judge it (first 10 seconds)
Say what a recruiter with little time would think. Give a verdict: **would the profile get a call? would the CV?** Then list problems, most serious first. Typical ones:
- Headline and current role say different things (the reader cannot tell the area).
- No portfolio, GitHub or relevant link.
- The best experience is buried under two generic lines.
- **Dates, titles and employer names that differ from the CV** (list each divergence in a table).
- Typos, missing spaces, text stuck in one line, tense that is out of date ("recently joined" about years ago).
- Top skills that do not match what recruiters filter by.
- Missing: languages, projects, publications, certificates, courses.
- Text in third person mixed with first person.
- Overlapping or impossible dates (two roles at once, an internship inside another job, an end date that is still "Present" after the real end).

Also list **what already works**.

## 2. Score (0 to 100)
Headline 15, About 15, Experience 25, Skills and keywords 15, Education, projects and proof 10, Consistency with CV 10, Links and visuals 10. Table plus one line each.

## 3. Priority list
Order by effect over effort. Quick fixes first (typos, link, headline), then rewrites.

## 4. Write the texts
For each section deliver text in code blocks, ready to paste:
- **Headline:** 2 or 3 options (role and area + 2 or 3 searchable tools or skills + a differentiator). Max 220 characters.
- **About:** short paragraphs; first lines carry the value because LinkedIn truncates; end with how to contact and links.
- **Experience:** one block per role: first line says the company/context, then 3 to 6 bullets with an action verb and a real result. If several roles belong to the same employer, put them under the **same company page** so LinkedIn groups them and shows promotions.
- **Education:** diploma, area, real dates, activities, and the final project or thesis as a project linked to the education.
- **Projects:** each with a link and the associated role/education.
- **Skills:** the 3 pinned skills should be what recruiters search; list 15 to 30.

Where a number or detail is missing write `[ADD NUMBER]` or `[ADD DETAIL]` and ask; never estimate. Apply the style in `RULES.md` (banned words, punctuation, how to name employers).

## 5. Step-by-step editing guide
Give click-by-click steps (edit pencil, company field: pick the option **with a logo** from the list so it links to the page, add position, add project, reorder skills). Tip: **turn off "Notify network" before editing the experience section**, so contacts do not get a string of notifications.

## 6. Check before finishing
- Every date and title matches the CV.
- The same links appear in CV, LinkedIn and portfolio.
- Nothing invented. Items needing a missing fact are listed as questions.
- Deliver a short "Questions for the candidate" list (which version of an employer name is right, real end dates, numbers).

## Shared conventions (all skills)
- **Files:** `job-search/RULES.md`, `job-search/profile/PROFILE.md`, `job-search/SALARIES.md`, `job-search/cv/`, `job-search/board/`. Paths are relative to the workspace folder where Claude Code was opened.
- **Unfilled `{{placeholders}}`:** only sections 1 to 3 of `PROFILE.md` block the work. Anywhere else, ignore the unfilled item, say what is missing, and ask once if it changes the result. A `SALARIES.md` that still has `{{...}}` counts as empty. If the candidate's language is not set, answer in the language of the user's message.
- **`PROFILE.md` wins** over any CV, LinkedIn text or draft. Flag every claim in them that `PROFILE.md` contradicts, and never copy such a claim into new text.
- **Years of experience:** count only years in the job's function. A near miss (for example 2.5 of 3+ years) is borderline, not eliminatory: say so, use exact dates, never round up, and mention adjacent experience separately.
- **No write access?** If the run is read-only, output the board row or file text instead of writing it.
- **Optional writing pass.** For Portuguese text, if the `sem-cara-de-ia` skill is installed, run it on the final texts in light or standard mode. It must not change any fact, number, date or title, and `RULES.md` and `PROFILE.md` beat it. See `docs/writing-skill.md`.
