---
name: resume-rewriter
description: Tailors the candidate's CV to one specific job, using the job's keywords only where they are true, tests it for ATS, gets a senior-recruiter review, and lists every change. Use when the user asks to adjust, adapt or create a CV for a job.
---

# Resume Rewriter

**First read `job-search/RULES.md` and `job-search/profile/PROFILE.md`.** The candidate's rules win over this text. Never invent: facts come from PROFILE.md and the existing CVs in `job-search/cv/`.

## 1. Pick the base
If `cv/README.md` is still a blank table, use the CV file the candidate gives you, or build one from `PROFILE.md`. Otherwise choose the closest existing CV version for the job's area (see the table in `job-search/cv/README.md`). If none fits, create a new version by copying the closest one. Name files `Firstname-Lastname-<Role>[-lang].pdf` (or the pattern the candidate already uses).

## 2. Keywords
From the job, list:
- Hard skills, tools and platforms
- Sector terms
- Action verbs and competency language
- The 5 keywords most likely to be in the ATS filter

## 3. Compare with the base
List:
- Keywords missing that the candidate **has** a fact for
- Keywords missing that the candidate **does not** have (these become questions, never text)
- Keywords present but in the wrong place
- Bullets too vague to match anything

## 4. Rewrite
- Use the job's wording where it is true.
- Put the job's keywords in a **Skills** section rather than stuffing them into experience bullets (unless `RULES.md` says otherwise).
- Each bullet starts with a past-tense action verb and, if it exists, a real result. No real number: write `[ADD NUMBER]` and ask.
- Reorder the bullets inside each role so the most relevant comes first.
- Summary: up to 3 lines aimed at the job. Do not open with years of experience; avoid empty phrases ("results-oriented professional").
- Keep dates, employers and titles as in the sources. Exception only if `RULES.md` allows a title framed by area.
- Layout (default, change in `RULES.md`): 1 page, reverse-chronological, dates next to the role, single column, no text in images, one ATS-safe font (Arial by default; Calibri, Times New Roman, Helvetica, Georgia, Verdana, Cambria, Garamond or Tahoma also read well; follow the font in `RULES.md` if set). Fill the page so it reads comfortably: do not squeeze the font; cut text instead.

## 5. Build and check
1. Produce the file in the format the candidate uses (HTML to PDF, DOCX, or LaTeX). If there is a build script in `job-search/cv/`, run it. If not, write a simple one-column HTML file and render it with `python -I scripts/html_to_pdf.py cv.html cv.pdf` (needs `pip install pymupdf`).
2. Check the page count.
3. Run the ATS test (needs `pip install pymupdf pypdf pdfminer.six` to use all three readers; with fewer, say so): `python -I scripts/ats_check.py <file.pdf> --keywords "kw1,kw2,..."`. It reads the PDF with three libraries and shows which keywords are found and whether the text order is sane.
4. Ask the **senior-recruiter** agent (if subagents are unavailable, read `senior-recruiter.md` and review it yourself in that role) to review the CV against the job (it does not edit files). For an international job, ask for experience of recruiting in that country.
5. Apply only the fixes that rest on confirmed facts. Re-run the ATS test.

## 6. Deliver
1. Path of the generated file.
2. **CHANGES**: Original → New (reason).
3. List of `[ADD NUMBER]` items and pending questions.
4. ATS result and what the recruiter flagged.
5. A "Warning" if a rule of the candidate hurts this job (what the rule says, what you recommend, why). The candidate decides.

## Country conventions (adjust in RULES.md)
- Brazil: some employers expect a photo-free CV too; availability line optional.
- UK: call it a "CV"; no photo, birth date, marital status or national ID; state the right to work or sponsorship need in the header; 2 pages are normal.
- US/Canada: "resume"; no photo or personal data; 1 page for early career.
- Other countries: check the local convention before adding personal data.

## Shared conventions (all skills)
- **Files:** `job-search/RULES.md`, `job-search/profile/PROFILE.md`, `job-search/SALARIES.md`, `job-search/cv/`, `job-search/board/`. Paths are relative to the workspace folder where Claude Code was opened.
- **Unfilled `{{placeholders}}`:** only sections 1 to 3 of `PROFILE.md` block the work. Anywhere else, ignore the unfilled item, say what is missing, and ask once if it changes the result. A `SALARIES.md` that still has `{{...}}` counts as empty. If the candidate's language is not set, answer in the language of the user's message.
- **`PROFILE.md` wins** over any CV, LinkedIn text or draft. Flag every claim in them that `PROFILE.md` contradicts, and never copy such a claim into new text.
- **Years of experience:** count only years in the job's function. A near miss (for example 2.5 of 3+ years) is borderline, not eliminatory: say so, use exact dates, never round up, and mention adjacent experience separately.
- **No write access?** If the run is read-only, output the board row or file text instead of writing it.
- **Optional writing pass.** For a Portuguese CV, if the `sem-cara-de-ia` skill is installed, run it on the summary and final bullets in light mode before building the PDF. It must not change any fact, number, date or title, and `RULES.md` and `PROFILE.md` beat it. See `docs/writing-skill.md`.
