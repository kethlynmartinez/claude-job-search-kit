---
name: resume-rewriter
description: Tailors the candidate's CV to one specific job, using the job's keywords only where they are true, tests it for ATS, gets a senior-recruiter review, and lists every change. Use when the user asks to adjust, adapt or create a CV for a job.
---

# Resume Rewriter

**First read `job-search/RULES.md` and `job-search/profile/PROFILE.md`.** The candidate's rules win over this text. Never invent: facts come from PROFILE.md and the existing CVs in `job-search/cv/`.

## 1. Pick the base
Choose the closest existing CV version for the job's area (see the table in `job-search/cv/README.md`). If none fits, create a new version by copying the closest one. Name files `Firstname-Lastname-<Role>[-lang].pdf` (or the pattern the candidate already uses).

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
- Layout (default, change in `RULES.md`): 1 page, reverse-chronological, dates next to the role, single column, no text in images. Fill the page so it reads comfortably: do not squeeze the font; cut text instead.

## 5. Build and check
1. Produce the file in the format the candidate uses (HTML to PDF, DOCX, or LaTeX). If there is a build script in `job-search/cv/`, run it.
2. Check the page count.
3. Run the ATS test: `python scripts/ats_check.py <file.pdf> --keywords "kw1,kw2,..."`. It reads the PDF with three libraries and shows which keywords are found and whether the text order is sane.
4. Ask the **senior-recruiter** agent to review the CV against the job (it does not edit files). For an international job, ask for experience of recruiting in that country.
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
