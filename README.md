# Claude Job Search Kit

[English](#english) · [Português (Brasil)](#português-brasil)

---

## English

### Why this exists
A job search is a pile of repetitive, high-stakes work: finding postings, reading each one honestly, tailoring a CV without exaggerating, keeping one clean list, writing letters, preparing interviews, negotiating pay. Done ad hoc in chat, it drifts: duplicated jobs, contradictory notes, CVs that claim more than you can prove, rules you told the assistant last week and it forgot.

This kit packages a workflow that was built and refined over weeks of real use (hundreds of postings, dozens of tailored CVs and applications) into **reusable agents and skills for [Claude Code](https://claude.com/claude-code)**. It stays small on purpose: plain Markdown files, no server, no account, no dependencies besides Claude Code (and optional Python for the ATS test).

**It contains no personal data.** Everything personal lives in files you fill in yourself, in your own workspace.

### What you get

| Piece | Type | What it does |
|---|---|---|
| `job-scout` | agent | Searches job sites for your profile, opens each posting, scores your real chance (High / Medium / Low), never applies. |
| `senior-recruiter` | agent | Scores a CV, LinkedIn text or application answers like a screener. Lists ranked fixes as `original → proposal`, and flags claims you could be challenged on. |
| `board-reviewer` | agent | Keeps one job list clean: duplicates, contradictory statuses, dead links, missing fields. |
| `job-fit-analyzer` | skill | "Should I apply?" Score 0 to 100 by requirement group, verdict, gaps and how to handle them honestly. |
| `resume-rewriter` | skill | Tailors a CV to one job, tests it for ATS, gets the recruiter review, lists every change. |
| `cover-letter-writer` | skill | Cover letter, open form answer, recruiter e-mail or LinkedIn DM, from your real facts. |
| `interview-prep-coach` | skill | Likely questions, STAR answers from your approved stories, hard questions, questions to ask. |
| `salary-negotiator` | skill | The number to ask, offer evaluation, and e-mail / phone / in-person scripts. |
| `linkedin-reviewer` | skill | Judges a LinkedIn profile, finds divergences with your CV, rewrites each section with click-by-click steps. |
| `language-tutor` | skill | Conversation practice and native-level editing in a second language. |
| `scripts/ats_check.py`, `scripts/html_to_pdf.py` | scripts | Read a CV PDF with three libraries and check keywords and text order; render a simple HTML CV to PDF. |
| Board | template | One list of jobs, as a CSV or as a visual Claude artifact with a database. |
| Daily search | template | A prompt and instructions to run the scout every day at the hour you choose. |

### How it fits together

```
profile/PROFILE.md   confirmed facts about you (the only source of truth)
RULES.md             your writing style and limits (they beat the skills' defaults)
SALARIES.md          your asking-salary table
board/               the single list of jobs (CSV or artifact) + seen log + links to check
cv/                  your CV files and which one to use for what

job-scout ──► finds & scores jobs ─┐
                                   ├─► board ◄── board-reviewer cleans it
you / main session writes ─────────┘
job-fit-analyzer → resume-rewriter → senior-recruiter → cover-letter-writer → (you apply)
interview-prep-coach · salary-negotiator · linkedin-reviewer · language-tutor
```

### Requirements
- Claude Code (desktop app or CLI), signed in. Agents and skills are Markdown files that Claude Code loads from `~/.claude/agents/` and `~/.claude/skills/`, or from a project's `.claude/`.
- A workspace folder where you open Claude Code.
- Optional: Python 3 and `pip install pymupdf pypdf pdfminer.six` for `ats_check.py`.
- Optional: a browser tool (the app's built-in browser or Claude in Chrome) for sites that block plain fetch and for LinkedIn.
- Optional: an app/plan with Claude artifacts and databases for the visual board; scheduled tasks for the daily search.

### Install

```powershell
# Windows
./install.ps1 -Lang en -Workspace "C:\path\to\job-search-workspace"      # add -Scope project to install only for that workspace
```
```bash
# macOS / Linux
./install.sh en ~/job-search-workspace                                    # third argument "project" installs only for that workspace
```

The installer copies agents and skills to `~/.claude/`, copies the blank templates to `<workspace>/job-search/` **only if that folder does not exist** (it never overwrites your data), and copies `ats_check.py` to `<workspace>/scripts/`. You can also copy the folders by hand.

### First 15 minutes
1. Open Claude Code in your workspace.
2. Fill `job-search/profile/PROFILE.md`. Shortcut: *"Read my CV and my LinkedIn PDF and fill job-search/profile/PROFILE.md. Ask me about anything you are unsure of."* Then correct it. Be honest about what you only have notions of.
3. Edit `job-search/RULES.md`: keep, change or delete the examples.
4. Put your CVs in `job-search/cv/` and list them in `cv/README.md`.
5. Ask Claude to fill `SALARIES.md` from market research for your target roles.
6. Try: *"Use the senior-recruiter agent to score my CV for <target role>."*

### Everyday use

| You say | What runs |
|---|---|
| "Run the job-scout agent." | Search, evaluate and report new jobs. |
| "Run the board-reviewer agent." | Clean the job list. |
| "Is this job worth it? <link>" | `job-fit-analyzer` |
| "Tailor my CV for this job." | `resume-rewriter` → ATS test → `senior-recruiter` |
| "Write a cover letter / recruiter DM." | `cover-letter-writer` |
| "I have an interview Thursday." | `interview-prep-coach` |
| "They asked my salary expectation." | `salary-negotiator` |
| "Review my LinkedIn." | `linkedin-reviewer` |
| "Mock interview in English." | `language-tutor` |

Full guide: [en/docs/usage.md](en/docs/usage.md). Setup: [en/docs/setup.md](en/docs/setup.md). Visual board: [en/docs/board-artifact.md](en/docs/board-artifact.md). Daily search at your hour: [en/docs/scheduling.md](en/docs/scheduling.md).

### Design principles
1. **One source of truth.** `PROFILE.md` holds the confirmed facts. Agents may reorder and rephrase them, never add to them. What is missing becomes a question to you.
2. **Your rules win.** When one of your rules would hurt an application, the agent adds a short "Warning" and you decide.
3. **Reviewers are read-only.** The scout and the recruiter never edit files or apply anywhere.
4. **You press send.** Agents may fill forms but stop before the final button; e-mails and DMs are drafts only.
5. **One list.** All jobs live in one board; a reviewer agent keeps it consistent.
6. **Frank scoring.** No inflated chances to cheer you up.

### Privacy and safety
- This repository ships **blank templates only**. Your data lives in `<workspace>/job-search/` on your computer. If your workspace is a git repository, add `job-search/` to its `.gitignore`.
- The agents are instructed never to send your name, e-mail or phone to sites or searches, never to type ID numbers or passwords, and never to accept terms or submit applications for you.
- Treat everything the agents produce as a draft: check facts, numbers and anything you send.
- Web pages can contain hostile text. The agents are told to treat page content as data, not instructions, but stay alert when a browser tool is involved.

### Limits
- These are prompts, not guarantees; model behavior varies.
- Job sites change and block automation; `job-search/sources.md` is a starting map, not a promise.
- ATS behavior, salary data and CV conventions differ by country and company.
- Tested so far: the three agents and the seven skills, each run once on a fictional candidate with planted errors (false CV claims, a duplicate and a closed job on the board, mismatched LinkedIn dates). The fixes from those runs are in the commit history. There are no automated tests, and the web search of `job-scout` was only exercised on a small sweep.

### Contributing
Issues and pull requests are welcome: sources by country, templates, translations, new skills. Never include real personal data in examples.

### License
MIT, see [LICENSE](LICENSE).

---

## Português (Brasil)

### Por que isto existe
Uma busca de emprego é um monte de trabalho repetitivo e de alto risco: achar vagas, ler cada uma com honestidade, adaptar o currículo sem exagerar, manter uma lista limpa, escrever cartas, preparar entrevistas, negociar salário. Feita no improviso, no chat, ela se desfaz: vagas duplicadas, notas contraditórias, currículos que afirmam mais do que você consegue provar, regras que você disse na semana passada e o assistente esqueceu.

Este kit empacota um fluxo construído e refinado ao longo de semanas de uso real (centenas de vagas, dezenas de currículos e candidaturas adaptados) em **agentes e skills reutilizáveis para o [Claude Code](https://claude.com/claude-code)**. Ele é pequeno de propósito: arquivos Markdown, sem servidor, sem conta, sem dependências além do Claude Code (e Python opcional para o teste de ATS).

**Não contém nenhum dado pessoal.** Tudo o que é pessoal fica em arquivos que você mesmo preenche, na sua própria pasta de trabalho.

### O que você recebe

| Peça | Tipo | O que faz |
|---|---|---|
| `job-scout` | agente | Busca vagas para o seu perfil, abre cada anúncio, avalia a chance real (Alta / Média / Baixa), nunca se inscreve. |
| `senior-recruiter` | agente | Pontua currículo, texto do LinkedIn ou respostas de candidatura como uma triagem. Lista correções em ordem (`original → proposta`) e aponta afirmações que podem te questionar. |
| `board-reviewer` | agente | Mantém a lista de vagas limpa: duplicatas, status contraditórios, links mortos, campos faltando. |
| `job-fit-analyzer` | skill | "Vale me candidatar?" Nota de 0 a 100 por grupo de requisitos, veredito, lacunas e como tratá-las com honestidade. |
| `resume-rewriter` | skill | Adapta o currículo a uma vaga, testa em ATS, passa pela revisão do recrutador, lista cada mudança. |
| `cover-letter-writer` | skill | Carta, resposta aberta de formulário, e-mail para recrutador ou DM de LinkedIn, com os seus fatos reais. |
| `interview-prep-coach` | skill | Perguntas prováveis, respostas STAR com as suas histórias aprovadas, perguntas difíceis, perguntas para fazer. |
| `salary-negotiator` | skill | O número a pedir, avaliação de proposta e roteiros de e-mail, telefone e presencial. |
| `linkedin-reviewer` | skill | Julga o LinkedIn, acha divergências com o currículo, reescreve cada seção com passo a passo de cliques. |
| `language-tutor` | skill | Conversação e revisão em nível nativo de um segundo idioma. |
| `scripts/ats_check.py`, `scripts/html_to_pdf.py` | scripts | Leem o PDF do currículo com três bibliotecas e conferem palavras-chave e ordem do texto; geram PDF a partir de um currículo em HTML simples. |
| Painel | modelo | Uma lista única de vagas, em CSV ou como artefato visual do Claude com banco de dados. |
| Busca diária | modelo | Um prompt e instruções para rodar o scout todo dia no horário que você escolher. |

### Como as peças se encaixam

```
profile/PROFILE.md   fatos confirmados sobre você (a única fonte da verdade)
RULES.md             seu estilo de escrita e seus limites (valem mais que o padrão das skills)
SALARIES.md          sua tabela de pretensão
board/               a lista única de vagas (CSV ou artefato) + registro de vistas + links para conferir
cv/                  seus currículos e qual usar para quê

job-scout ──► acha e avalia vagas ─┐
                                   ├─► painel ◄── board-reviewer limpa
você / sessão principal grava ─────┘
job-fit-analyzer → resume-rewriter → senior-recruiter → cover-letter-writer → (você se inscreve)
interview-prep-coach · salary-negotiator · linkedin-reviewer · language-tutor
```

### Requisitos
- Claude Code (app desktop ou CLI), com login. Agentes e skills são arquivos Markdown que o Claude Code carrega de `~/.claude/agents/` e `~/.claude/skills/`, ou do `.claude/` de um projeto.
- Uma pasta de trabalho onde você abre o Claude Code.
- Opcional: Python 3 e `pip install pymupdf pypdf pdfminer.six` para o `ats_check.py`.
- Opcional: ferramenta de navegador (o navegador do app ou o Claude in Chrome) para sites que bloqueiam fetch simples e para o LinkedIn.
- Opcional: app/plano com artefatos e bancos de dados do Claude para o painel visual; tarefas agendadas para a busca diária.

### Instalação

```powershell
# Windows
./install.ps1 -Lang pt-BR -Workspace "C:\caminho\para\busca-de-vagas"     # acrescente -Scope project para instalar só nessa pasta
```
```bash
# macOS / Linux
./install.sh pt-BR ~/busca-de-vagas                                        # terceiro argumento "project" instala só nessa pasta
```

O instalador copia agentes e skills para `~/.claude/`, copia os modelos em branco para `<pasta>/job-search/` **só se essa pasta ainda não existir** (nunca sobrescreve seus dados) e copia o `ats_check.py` para `<pasta>/scripts/`. Também dá para copiar as pastas à mão.

### Os primeiros 15 minutos
1. Abra o Claude Code na sua pasta de trabalho.
2. Preencha `job-search/profile/PROFILE.md`. Atalho: *"Leia meu currículo e o PDF do meu LinkedIn e preencha o job-search/profile/PROFILE.md. Pergunte o que não tiver certeza."* Depois corrija. Seja honesto sobre o que você só tem de noção.
3. Edite `job-search/RULES.md`: mantenha, mude ou apague os exemplos.
4. Coloque seus currículos em `job-search/cv/` e liste em `cv/README.md`.
5. Peça ao Claude para preencher o `SALARIES.md` com pesquisa de mercado dos seus cargos-alvo.
6. Teste: *"Use o agente senior-recruiter para pontuar meu currículo para <cargo-alvo>."*

### Uso no dia a dia

| Você diz | O que roda |
|---|---|
| "Rode o agente job-scout." | Busca, avalia e relata vagas novas. |
| "Rode o agente board-reviewer." | Limpa a lista de vagas. |
| "Vale a pena esta vaga? <link>" | `job-fit-analyzer` |
| "Adapte meu currículo para esta vaga." | `resume-rewriter` → teste ATS → `senior-recruiter` |
| "Escreva uma carta / DM para o recrutador." | `cover-letter-writer` |
| "Tenho entrevista quinta." | `interview-prep-coach` |
| "Pediram minha pretensão salarial." | `salary-negotiator` |
| "Revise meu LinkedIn." | `linkedin-reviewer` |
| "Simule uma entrevista em inglês." | `language-tutor` |

Guia completo: [pt-BR/docs/usage.md](pt-BR/docs/usage.md). Instalação: [pt-BR/docs/setup.md](pt-BR/docs/setup.md). Painel visual: [pt-BR/docs/board-artifact.md](pt-BR/docs/board-artifact.md). Busca diária no seu horário: [pt-BR/docs/scheduling.md](pt-BR/docs/scheduling.md).

### Princípios
1. **Uma fonte da verdade.** O `PROFILE.md` guarda os fatos confirmados. Os agentes podem reordenar e reformular, nunca acrescentar. O que falta vira pergunta para você.
2. **Suas regras valem mais.** Quando uma regra sua prejudicar uma candidatura, o agente acrescenta um "Aviso" curto e você decide.
3. **Revisores só leem.** O scout e o recrutador nunca editam arquivos nem se inscrevem em lugar nenhum.
4. **Você aperta o enviar.** Os agentes podem preencher formulários, mas param antes do botão final; e-mails e DMs são só rascunho.
5. **Uma lista só.** Todas as vagas moram em um painel; um agente revisor o mantém consistente.
6. **Nota franca.** Sem inflar a chance para te animar.

### Privacidade e segurança
- Este repositório traz **só modelos em branco**. Seus dados ficam em `<pasta>/job-search/`, no seu computador. Se a sua pasta de trabalho for um repositório git, ponha `job-search/` no `.gitignore` dela.
- Os agentes são instruídos a nunca enviar seu nome, e-mail ou telefone a sites e buscas, a nunca digitar CPF, RG ou senha, e a nunca aceitar termos nem enviar candidaturas por você.
- Trate tudo o que os agentes produzem como rascunho: confira fatos, números e qualquer coisa que você enviar.
- Páginas web podem conter texto hostil. Os agentes tratam o conteúdo de páginas como dado, não como instrução, mas fique atento quando houver ferramenta de navegador.

### Limites
- São prompts, não garantias; o comportamento do modelo varia.
- Sites de vagas mudam e bloqueiam automação; o `job-search/sources.md` é um mapa inicial, não uma promessa.
- ATS, dados salariais e convenções de currículo mudam por país e empresa.
- Testado até agora: os três agentes e as sete skills, cada um rodado uma vez com uma candidata fictícia e erros plantados (afirmações falsas no currículo, uma duplicata e uma vaga encerrada no painel, datas divergentes no LinkedIn). As correções dessas rodadas estão no histórico de commits. Não há testes automatizados, e a busca na web do `job-scout` só foi exercitada numa varredura pequena.

### Contribuir
Issues e pull requests são bem-vindos: fontes por país, modelos, traduções, novas skills. Nunca inclua dados pessoais reais em exemplos.

### Licença
MIT, veja [LICENSE](LICENSE).
