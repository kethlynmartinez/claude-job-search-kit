# Instalação (português)

## O que você precisa
- [Claude Code](https://claude.com/claude-code) (app desktop ou CLI), com login feito.
- Uma pasta de trabalho para a busca, por exemplo `~/busca-de-vagas`. Abra o Claude Code **nessa pasta**.
- Python 3 (só para `scripts/ats_check.py`; opcional).
- Opcional: uma ferramenta de navegador (o navegador embutido do app ou o Claude in Chrome) para sites que bloqueiam fetch simples e para o LinkedIn.

## 1. Instalar
Clone este repositório e rode o instalador a partir da pasta dele.

Windows (PowerShell):
```powershell
./install.ps1 -Lang pt-BR -Workspace "C:\caminho\para\busca-de-vagas"
```
macOS / Linux:
```bash
./install.sh pt-BR ~/busca-de-vagas
```

O instalador:
1. copia `pt-BR/agents/*.md` para `~/.claude/agents/` (agentes disponíveis em qualquer projeto);
2. copia `pt-BR/skills/*` para `~/.claude/skills/`;
3. copia `pt-BR/templates/job-search/` para a sua pasta de trabalho **só se ela ainda não existir** (nunca sobrescreve os seus dados);
4. copia `scripts/ats_check.py` para `<pasta>/scripts/`.

Dá para copiar as pastas à mão também. Agentes são arquivos `.md` soltos; skills são pastas com um `SKILL.md`. Para valer só em um projeto, copie para `<pasta>/.claude/agents` e `<pasta>/.claude/skills`.

## 2. Preencha os seus dados (o passo mais importante)
Em `job-search/`:
1. `profile/PROFILE.md`: seus fatos confirmados. Tudo depende dele. Seja preciso e honesto, inclusive sobre o que você **não** sabe.
   Atalho: diga ao Claude "leia meu currículo e o PDF do meu LinkedIn e preencha o `job-search/profile/PROFILE.md`; pergunte o que não tiver certeza", e depois corrija.
2. `RULES.md`: mantenha, edite ou apague os exemplos. É onde moram o seu estilo de escrita e os seus limites.
3. `SALARIES.md`: peça ao Claude para pesquisar o seu mercado e preencher a tabela.
4. `cv/`: coloque seus PDFs e liste em `cv/README.md`.
5. `board/BOARD.md`: deixe `mode: file` para começar, ou siga `docs/board-artifact.md` para ter o painel visual.

## 3. Teste
Peça ao Claude:
- "Use o agente senior-recruiter para pontuar meu currículo para o cargo que busco."
- "Use o agente job-scout para avaliar esta vaga: <link>."
- "Use a skill job-fit-analyzer nesta vaga: <cole>."

Se um agente disser que falta um arquivo ou que há `{{campos em branco}}`, preencha.

## 4. Opcional: busca diária no horário que você preferir
Veja `scheduling.md`.

## Privacidade
- `job-search/` guarda seus dados pessoais. Se a sua pasta de trabalho for um repositório git, mantenha `job-search/` no `.gitignore`.
- Os agentes são instruídos a nunca enviar seu nome, e-mail ou telefone a sites e buscas, e a nunca digitar CPF, RG ou senha. Mesmo assim, revise antes de deixar qualquer ferramenta enviar um formulário.
