# Application rules (yours)

> Every skill and agent reads this file before it works. Your rules **win** over the generic text of the skills.
> Items marked **(example)** are habits of the kit's author. Keep, edit or delete them.

## 0. Your style wins, but warn me when I am wrong
- Follow these rules by default.
- If a rule hurts a specific application, or there is a clearly better idea, add a short **"Warning"** with: what I asked, what you recommend, and why (source or example).
- Do not apply your version on your own. Deliver my style and, if useful, the alternative beside it.
- Warn only for real risk (ATS, recruiter filter, a fact I could be questioned on, local convention, pay below market).

## 1. Language
- Job in language A: write everything in language A. Job in English: write in {{American / British}} English.
- Analysis, strategy notes and warnings to me: always in {{MY_LANGUAGE}}.

## 2. Never invent
- Facts come only from `profile/PROFILE.md` and the CVs in `cv/`.
- If a job asks for something with no fact behind it, list it as a **question for me**; do not write it.
- A number that does not exist becomes `[ADD NUMBER]` plus the question. Never estimate.
- Credit honestly: what was mine, what was a colleague's, what was done with AI tools.
- **(example)** AI appears as a tool, never "AI for X" or "with AI support".

## 3. Writing style (edit freely)
The `natural-writing` skill reads this section on every final pass. Whatever you write here beats its defaults.
- **(example)** In running text: no em dash, no colons, no hype. Use a new sentence or a comma. The em dash is fine outside running text (CV role line, headings); use an en dash for date ranges.
- **(example)** Banned words: passionate, seamless, leverage, elevate, robust, innovative, results-oriented.
- **(example)** Do not name employers in cover letters or form answers; describe them ("an online course platform of a ministry", "a B2B training edtech"). The CV and mandatory company fields keep the real names.
- **(example)** CV summary does not open with years of experience.
- **(example)** My title is "designer", never "analyst", even when the job title says analyst.

## 4. CV
- Choose the version by job area (table in `cv/README.md`).
- **Font (ATS-safe).** Use one standard font that ATS parsers read reliably: **Arial** (the author's choice), Calibri, Times New Roman, Helvetica, Georgia, Verdana, Cambria, Garamond or Tahoma. Body 10 to 12 pt is the usual range (the author's CVs use about 9.4 to 9.8 pt to fit one page; go below 10 only if the page stays easy to read). Avoid decorative fonts, icon fonts, text inside images, text boxes, tables for layout, multiple columns, headers and footers for key data. Use a PDF with selectable text. Chosen font: {{FONT}}.
- **(example)** 1 page, reverse-chronological, dates beside the role, keywords in the Skills section (not stuffed into bullets), strongest projects first.
- **(example)** Everything the summary claims must be proven in a role or project of the same CV.
- **(example)** Spacing: easy to read, no cramped lines, no big empty space at the end. Text should end near the bottom margin; cut text instead of shrinking the font.
- **(example)** Header for local jobs: "City · open to relocation, remote, hybrid or on-site". For international jobs: city/country plus "open to relocating to X, with visa sponsorship" **only** when the job offers sponsorship.
- Courses that never appear: {{LIST}}.
- Links allowed: {{LIST}}. Links not ready yet: {{LIST}}.
- Before sending (always): ATS test with 3 PDF readers (`scripts/ats_check.py`), then the **senior-recruiter** agent reviews against the job, apply fixes (only confirmed facts), run the ATS test again.

## 5. Salary
- Use `SALARIES.md` and the `asking_salary` field of the board.
- **(example)** Contractor/PJ = employee salary × 1.4; hard ceiling of {{AMOUNT}} on any job; floor of {{AMOUNT}} in big cities.
- International jobs: do not convert by rule; research the local market, propose a number, let me decide.
- Never give a number in the first contact with a recruiter unless asked.

## 6. Who sends
- **(example)** I review and send every application. You fill forms and **stop before the final button**, unless I say "send" for that specific job.
- E-mails and LinkedIn messages: drafts only. I send.
- Never type ID numbers or passwords. Never accept terms for me.
- After I say I applied, update the board (`applied`).
- Refuse forms that ask for third-party contacts (supervisor, references) unless I provide them.

## 7. Stretch and flexibility
- **(example)** "Trying is free": jobs one level above my target are listed if the area, tasks and place fit. Mark them "stretch" and say what is missing.
- I accept relocating / learning new tools / negotiating salary: {{yes/no each}}.
- Eliminatory for real: required degree I do not have, required language I do not speak, active enrollment, leadership or years far above mine, a programming stack I never used as the center of the job, affirmative-action jobs that do not apply to me.

## 8. Interview coaching
- **(example)** 1-minute direct answers. Simple English. Feedback format: what worked, what to change, new version.
- During practice, my answers go in the chat, not in files.
- No invented facts in stories.

## 9. Level questions on application forms
- Self-rating questions ("what is your level of X?") are often eliminatory. Pick the **highest level my facts support**, not the modest one. Never claim a level the facts do not support.

## 10. Diversity and sensitive fields
- I authorize filling: {{FIELDS_AUTHORIZED}}. Nothing else.
