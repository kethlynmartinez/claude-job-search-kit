# Setup (English)

## What you need
- [Claude Code](https://claude.com/claude-code) (desktop app or CLI), signed in.
- A working folder for your job search, for example `~/job-search-workspace`. Open Claude Code **in that folder**.
- Python 3 (only for `scripts/ats_check.py`; optional).
- Optional: a browser tool (the app's built-in browser or Claude in Chrome) for sites that block plain fetch, and for LinkedIn.

## 1. Install
Clone this repository, then run the installer from the repo folder.

Windows (PowerShell):
```powershell
./install.ps1 -Lang en -Workspace "C:\path\to\job-search-workspace"
```
macOS / Linux:
```bash
./install.sh en ~/job-search-workspace
```

The installer:
1. copies `en/agents/*.md` to `~/.claude/agents/` (agents available in every project);
2. copies `en/skills/*` to `~/.claude/skills/`;
3. copies `en/templates/job-search/` into your workspace **only if it does not exist yet** (it never overwrites your data);
4. copies `scripts/ats_check.py` to `<workspace>/scripts/`.

You can also copy the folders by hand. Agents are single `.md` files; skills are folders with a `SKILL.md`. To scope them to one project instead of all projects, copy into `<workspace>/.claude/agents` and `<workspace>/.claude/skills`.

## 2. Fill in your data (the important step)
In `job-search/`:
1. `profile/PROFILE.md`: your confirmed facts. Everything else depends on this. Be precise and honest, including what you do **not** know.
   Shortcut: tell Claude "read my CV and LinkedIn PDF and fill `job-search/profile/PROFILE.md`; ask me about anything you are unsure of", then correct it.
2. `RULES.md`: keep, edit or delete the examples. This is where your writing style and limits live.
3. `SALARIES.md`: ask Claude to research your market and fill the table.
4. `cv/`: put your CV PDFs there and list them in `cv/README.md`.
5. `board/BOARD.md`: leave `mode: file` to start, or follow `docs/board-artifact.md` to get the visual board.

## 3. Check that it works
Ask Claude:
- "Use the senior-recruiter agent to score my CV for my target role."
- "Use the job-scout agent to evaluate this job: <link>."
- "Use the job-fit-analyzer skill on this job: <paste>."

If an agent says a file is missing or has `{{placeholders}}`, fill it.

## 4. Optional: daily search at your preferred time
See `scheduling.md`.

## Privacy
- `job-search/` holds your personal data. If your workspace is a git repository, keep `job-search/` in `.gitignore`.
- Agents are told never to send your name, e-mail or phone to sites or searches, and never to type ID numbers or passwords. Still, review before you let any tool submit a form.
