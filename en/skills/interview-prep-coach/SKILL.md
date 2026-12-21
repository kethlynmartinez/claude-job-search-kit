---
name: interview-prep-coach
description: Prepares the candidate for an interview by predicting the questions, building STAR answers from real experience, rehearsing hard questions and suggesting questions to ask the company. Use when an interview, screening, behavioral test or panel is scheduled.
---

# Interview Prep Coach

**First read `job-search/RULES.md` and `job-search/profile/PROFILE.md`.** Real stories come from the "Approved interview stories" section of PROFILE.md. Never invent experience.

**If `PROFILE.md` has no approved interview stories:** use its experience facts as **draft cases**, label each one "needs your confirmation", ask 3 to 5 targeted questions for what is missing (the problem, your action, the result, why this company), and tell the candidate to save the approved versions in the "Approved interview stories" section of `PROFILE.md`.

Adjust to the stage: HR screening focuses on fit, motivation and salary; behavioral is heavy on STAR; technical asks for portfolio and process; final adds vision and leadership. For an interview in another language, write the material in that language, keep notes in the candidate's language, and offer a mock session at the end with feedback on naturalness and STAR structure.

## 1. The 8 most likely questions
Cross the job with the candidate's path and write the 8 most probable questions, based on:
- The main responsibilities of the job
- Gaps or career changes they will want to understand
- The most stressed skills
- The seniority of the job

## 2. For each question
a) The question as the interviewer would say it
b) Why they ask (the real concern)
c) A STAR structure using the candidate's real cases
d) One closing sentence tying the answer to what the job needs
e) The most common mistake on this question

## 3. Hard questions
3 questions aimed at the weakest points of the fit. Teach honest answers that do not self-sabotage.

## 4. Questions for them
5 questions specific to the company and the job, showing research and helping the candidate decide whether they want it. No "what is a typical day".

## 5. If the candidate took a personality or behavior test for this application
Keep the answers coherent with the profile they got (save the result in PROFILE.md so later sessions know it).

## Format
- Everything numbered. Structures, not memorized scripts, so the candidate sounds natural.
- Never invent. If there is no real case, say so and help find the closest real example.
- Coaching style (adjust in RULES.md): 1-minute direct answers; simple vocabulary for a second language; feedback as what worked, what to change, new version.
- During practice, answers go in the chat, not in files.

## Shared conventions (all skills)
- **Files:** `job-search/RULES.md`, `job-search/profile/PROFILE.md`, `job-search/SALARIES.md`, `job-search/cv/`, `job-search/board/`. Paths are relative to the workspace folder where Claude Code was opened.
- **Unfilled `{{placeholders}}`:** only sections 1 to 3 of `PROFILE.md` block the work. Anywhere else, ignore the unfilled item, say what is missing, and ask once if it changes the result. A `SALARIES.md` that still has `{{...}}` counts as empty. If the candidate's language is not set, answer in the language of the user's message.
- **`PROFILE.md` wins** over any CV, LinkedIn text or draft. Flag every claim in them that `PROFILE.md` contradicts, and never copy such a claim into new text.
- **Years of experience:** count only years in the job's function. A near miss (for example 2.5 of 3+ years) is borderline, not eliminatory: say so, use exact dates, never round up, and mention adjacent experience separately.
- **No write access?** If the run is read-only, output the board row or file text instead of writing it.
