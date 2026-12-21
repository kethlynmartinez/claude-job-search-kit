# Claude Job Search Kit

**EN** Agents and skills for [Claude Code](https://claude.com/claude-code) that turn a job search into a repeatable workflow: a job scout, a senior recruiter that scores your CV, a single job board with a reviewer, CV tailoring with ATS tests, cover letters, interview prep, salary negotiation, LinkedIn review and a language tutor. Everything is plain Markdown. **No personal data is included**: you fill in your own profile and rules.

**PT-BR** Agentes e skills para o [Claude Code](https://claude.com/claude-code) que transformam a busca de emprego em um fluxo repetível: scout de vagas, recrutador sênior que pontua seu currículo, painel único de vagas com revisor, adaptação de currículo com teste de ATS, cartas, preparação de entrevista, negociação salarial, revisão de LinkedIn e tutor de idiomas. Tudo é Markdown simples. **Nenhum dado pessoal incluído**: você preenche o seu perfil e as suas regras.

## What is inside / O que tem aqui

| | Agents / Agentes | Skills |
|---|---|---|
| Find jobs / Achar vagas | `job-scout` | `job-fit-analyzer` |
| Judge you like a recruiter / Julgar como recrutador | `senior-recruiter` | `linkedin-reviewer` |
| Keep one clean list / Manter uma lista limpa | `board-reviewer` | |
| Apply / Candidatar | | `resume-rewriter`, `cover-letter-writer` |
| Interview and pay / Entrevista e salário | | `interview-prep-coach`, `salary-negotiator`, `language-tutor` |
| Automation / Automação | daily scheduled search prompt | `scripts/ats_check.py` |

```
en/        agents/  skills/  templates/job-search/  docs/
pt-BR/     agents/  skills/  templates/job-search/  docs/
scripts/   ats_check.py (3-reader ATS test)
install.ps1 · install.sh
```

## Quick start / Começo rápido

```powershell
# Windows
./install.ps1 -Lang en -Workspace "C:\path\to\job-search-workspace"      # or -Lang pt-BR
```
```bash
# macOS / Linux
./install.sh en ~/job-search-workspace                                    # or pt-BR
```

Then open Claude Code in that folder and fill `job-search/profile/PROFILE.md` and `job-search/RULES.md`.
Depois abra o Claude Code nessa pasta e preencha `job-search/profile/PROFILE.md` e `job-search/RULES.md`.

- Setup / Instalação: [en](en/docs/setup.md) · [pt-BR](pt-BR/docs/setup.md)
- Usage / Uso: [en](en/docs/usage.md) · [pt-BR](pt-BR/docs/usage.md)
- Visual job board (artifact) / Painel visual: [en](en/docs/board-artifact.md) · [pt-BR](pt-BR/docs/board-artifact.md)
- Daily search at your time / Busca diária no seu horário: [en](en/docs/scheduling.md) · [pt-BR](pt-BR/docs/scheduling.md)

## Design principles / Princípios

1. **One source of truth.** `PROFILE.md` holds the confirmed facts. Agents may reorder and rephrase them, never add to them. What is missing becomes a question to you.
2. **Your rules win.** `RULES.md` holds your style and limits. When a rule backfires, the agent adds a short "Warning" and you decide.
3. **Read-only reviewers.** The scout and the senior recruiter do not edit files or apply anywhere. You (or the main session, with your approval) do.
4. **You press send.** Agents fill forms and stop before the final button; e-mails and DMs are drafts.
5. **One list.** All jobs live in one board; a reviewer agent keeps it free of duplicates and contradictions.
6. **Frank scoring.** Chances are High / Medium / Low with the reason. No inflated scores.

## Privacy / Privacidade

Your data lives only in your workspace's `job-search/` folder; this repository has blank templates. Do not commit that folder (this repo's `.gitignore` already ignores it at the root). Agents are told never to send your name, e-mail or phone to sites or searches, and never to type ID numbers or passwords.

## Limits / Limites

- These are prompts, not guarantees. Always review what the agents produce, especially facts, numbers and anything you send.
- Job sites change and block automation; `sources.md` is a starting map.
- Salary tables and ATS behavior vary by country and company.

## Contributing / Contribuir

Issues and pull requests are welcome: new sources by country, more templates, translations. Never include real personal data in examples.

## License

MIT, see [LICENSE](LICENSE).
