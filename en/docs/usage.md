# How to use the agents and skills

Agents and skills are invoked in plain language. You can name them or just describe the task.

## Mental model

```
profile/PROFILE.md  ──►  everything reads this (facts)
RULES.md            ──►  everything obeys this (your style and limits)
board               ──►  the single list of jobs

job-scout        finds jobs, opens each, gives a frank verdict          (read-only)
board-reviewer   cleans the list: duplicates, contradictions, links     (writes to the board)
senior-recruiter scores CV / profile / answers like a screener          (read-only)

job-fit-analyzer     "should I apply?"  score 0-100 + gaps
resume-rewriter      tailor CV to one job + ATS test + recruiter review
cover-letter-writer  letter, recruiter e-mail, LinkedIn DM, open answers
interview-prep-coach questions, STAR stories, hard questions
salary-negotiator    asking number, offer evaluation, scripts
linkedin-reviewer    judge and rewrite LinkedIn
language-tutor       conversation practice and editing in a second language
```

## Typical flows

**A. Daily search (manual or scheduled)**
1. "Run the job-scout agent. Already known jobs are on the board." It returns the report.
2. The session writes new jobs to the board (`to_apply`, `needs_you`, or `no_fit` with a reason).
3. "Run the board-reviewer agent." It cleans the list and writes the review summary.

**B. I found a job**
1. "job-fit-analyzer: <link>" → score and verdict.
2. If worth it: "resume-rewriter for this job" → tailored PDF + ATS result + recruiter notes + list of changes.
3. "cover-letter-writer" if the form asks for text.
4. "Fill the application form, stop before sending." (You press the final button.)
5. Tell Claude you applied; it marks the board `applied`.

**C. Interview scheduled**
"interview-prep-coach for this job, stage: HR screening." Practice answers in the chat. For another language, add "language-tutor mock interview".

**D. Offer or "what is your salary expectation?"**
"salary-negotiator: <job and offer>".

**E. Profile health check**
"senior-recruiter: score my CV and LinkedIn for <target role>." Then "linkedin-reviewer" to rewrite.

## Tips that came from real use
- **Always run the senior-recruiter before sending a tailored CV.** It catches claims you could be challenged on and facts that diverge between CV and LinkedIn.
- Subagents do not edit your files by design. The main session applies the fixes you approve.
- Self-rating questions on forms ("rate your level of X") are often eliminatory. Choose the highest level your facts support.
- Check a form for third-party data (supervisor, references) before you start it, and decide once whether you will provide it.
- Do not let a skill silently overrule your rules: the kit asks skills to add a "Warning" when your rule backfires, and you decide.
- Save new confirmed facts to `PROFILE.md` right away. That is how the next session already knows.
- Keep one tab or form per task when using a browser tool. Reusing a tab that holds a form can lose your answers.
- Long typing into some forms can freeze the page. Type in smaller chunks and verify.
- Job scout runs can take many minutes. Do not assume they finished; check.

## Customizing
Every agent and skill is a plain Markdown file. Edit descriptions to change when Claude picks them, add sources to `job-search/sources.md`, add rules to `RULES.md`, or fork a skill for another area.
