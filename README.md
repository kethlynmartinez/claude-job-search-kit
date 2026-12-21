# Claude Job Search Kit

English · [Português (Brasil)](README.pt-BR.md)

Agents and skills for [Claude Code](https://claude.com/claude-code) that keep a job search organized. They find postings, judge each one frankly, tailor your CV without stretching the truth, keep a single job list, and prepare you for interviews and salary talks.

Everything is plain text (Markdown). Besides Claude Code itself, you do not need to install any program, run a server or create another account. Python is only needed if you want the two PDF scripts. The repository holds no personal data: your profile lives in files that only you fill in, on your own machine.

## Agents and skills in plain words

You do not need to understand the technical side to use the kit, but it helps to know what these two words mean.

A skill is a recipe. It is a text file that tells Claude how to do one kind of task the right way, step by step, for example "tailor a CV to a job". When your request matches the recipe, Claude opens it and follows it, in the same conversation you are already in.

An agent is a helper that Claude hands a whole job to. It works on the side, with its own instructions and only the tools you allowed, and comes back with a report. Because its work does not pile up in your conversation, the conversation stays light. The agents in this kit only read and judge, and never touch your files.

In practice, you write what you want in plain language, like "evaluate this job" or "run the job-scout". Claude picks the right skill or agent from the name and the description at the top of each file. The files live in `~/.claude/skills/` and `~/.claude/agents/`, and the installer puts everything there for you.

## What it looks like

Open Claude Code in your workspace and ask:

```text
Run the job-scout.
```

The agent searches for jobs that fit your profile, opens each posting and answers with something like this:

```text
Globex · UX Designer (mid)
Remote, Europe · employee contract · salary not informed · deadline Jan 15
Chance: Medium. Meets Figma and usability testing with paid experience.
Missing: 3 years asked, you have 2.5 in the role.
CV to use: Alex-UX.pdf
```

Then you ask:

```text
Tailor my CV for the Globex job.
```

Claude rewrites the CV using only facts from your profile, builds the PDF, tests how an ATS reads it, asks a senior recruiter to review it, and lists every change. Anything it cannot prove becomes a question for you, never a line in the CV.

## What is in the kit

Three agents, which read and judge without editing your files:

- `job-scout` searches job sites, opens each posting and gives your real chance of passing the screen.
- `senior-recruiter` scores a CV, a LinkedIn profile or form answers the way a screener would, with ranked fixes.
- `board-reviewer` keeps the job list free of duplicates, contradictions and dead links.

Eight skills, for specific tasks:

- `job-fit-analyzer` tells you whether a job is worth applying to, with a 0 to 100 score.
- `resume-rewriter` tailors the CV to one job.
- `cover-letter-writer` writes a letter, a recruiter e-mail or a LinkedIn DM.
- `interview-prep-coach` prepares likely questions and STAR answers.
- `salary-negotiator` works out the number to ask and writes the negotiation scripts.
- `linkedin-reviewer` evaluates the profile and rewrites each section.
- `language-tutor` practices conversation and edits texts in a second language.
- `natural-writing` is the final editor: it makes any application text plain, direct and professional without touching a fact.

Two Python scripts, `ats_check.py` (tests how a robot reads the PDF) and `html_to_pdf.py` (builds the CV PDF), plus blank templates for your profile, your rules, a salary table and the job board.

## Install

On Windows:

```powershell
./install.ps1 -Lang en -Workspace "C:\path\to\job-search-workspace"
```

On macOS or Linux:

```bash
./install.sh en ~/job-search-workspace
```

The installer copies agents and skills to `~/.claude/` and creates `job-search/` in your workspace, only if it does not exist yet. Your data is never overwritten. To install for one project only, use `-Scope project` (Windows) or pass `project` as the third argument (macOS and Linux).

## Your first 15 minutes

1. Open Claude Code in the workspace folder.
2. Ask: "Read my CV and my LinkedIn PDF and fill `job-search/profile/PROFILE.md`. Ask me about anything you are unsure of." Correct the result. Write only what you can prove.
3. Open `job-search/RULES.md` and keep, change or delete the examples. This is where your writing style and limits live.
4. Put your CVs in `job-search/cv/`.
5. Ask: "Use the senior-recruiter agent to score my CV for my target role."

After that, the usage guide is [en/docs/usage.md](en/docs/usage.md).

## How the kit thinks

`PROFILE.md` is the only source of facts. The agents reorder and rephrase what is in it and never add to it. Your rules beat the skills' defaults, and when one of your rules could hurt an application the agent warns you and leaves the decision to you. You press send, and e-mails and messages come out as drafts only. Each job gets a High, Medium or Low chance, with no inflating to cheer you up.

## Job board and daily search

The board starts as a CSV. If your Claude app publishes artifacts with a database, you can have a visual board with tabs, filters and a chart: see [en/docs/board-artifact.md](en/docs/board-artifact.md). The search can run every day at the hour you choose: see [en/docs/scheduling.md](en/docs/scheduling.md).

## Text that sounds like a person

CVs, letters and LinkedIn texts written by AI tend to give themselves away. The `natural-writing` skill is the kit's last editor: it keeps the text simple, direct and still professional, removes the machine-written habits, and never changes a fact. The CV, letter and LinkedIn skills call it automatically. Details in [en/docs/writing-skill.md](en/docs/writing-skill.md).

## Privacy

Your data stays in `job-search/`, on your machine. If your workspace is a git repository, put `job-search/` in its `.gitignore`. The agents do not send your name, e-mail or phone to sites or searches, do not type ID numbers or passwords, and do not accept terms for you. Still, check everything they produce before you send it. Web pages can carry hostile text, and the agents treat that content as data, never as instructions.

## Limits

These are prompts, and model behavior varies. The three agents and seven of the eight skills were tested once each (`natural-writing` had one self-run test with a planted-error text), on a fictional candidate with planted errors. There are no automated tests. Job sites change and block automation, so `job-search/sources.md` is a starting point. ATS behavior, salaries and CV conventions differ by country and company.

## Contributing and license

Issues and pull requests are welcome: sources by country, templates, translations, new skills. Never put real personal data in examples. MIT license, see [LICENSE](LICENSE).
