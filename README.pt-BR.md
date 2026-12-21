# Claude Job Search Kit

[English](README.md) · Português (Brasil)

Agentes e skills do [Claude Code](https://claude.com/claude-code) para uma busca de emprego organizada. Eles acham vagas, avaliam cada uma com franqueza, adaptam o currículo sem exagerar, mantêm uma lista só e preparam você para entrevista e negociação.

São arquivos de texto simples (Markdown). Além do próprio Claude Code, você não precisa instalar nenhum programa, rodar um servidor nem criar outra conta. Python só é necessário se quiser usar os dois scripts de PDF. O repositório não traz nenhum dado pessoal: o seu perfil fica em arquivos que só você preenche, na sua máquina.

## Agente e skill, em duas linhas

Você não precisa entender a parte técnica para usar o kit, mas ajuda saber o que são essas duas palavras.

Uma skill é uma receita. É um arquivo de texto que diz ao Claude como fazer uma tarefa do jeito certo, passo a passo, por exemplo "adaptar um currículo a uma vaga". Quando o seu pedido combina com a receita, o Claude a abre e a segue, na mesma conversa em que você está.

Um agente é um ajudante a quem o Claude entrega um trabalho inteiro. Ele trabalha à parte, com as próprias instruções e só com as ferramentas que você permitiu, e volta com um relatório. Como o trabalho dele não entra na sua conversa, ela não fica lotada. Os agentes deste kit só leem e avaliam, e nunca mexem nos seus arquivos.

Na prática, você escreve o que quer em português normal, como "avalie esta vaga" ou "rode o job-scout". O Claude escolhe a skill ou o agente certo pelo nome e pela descrição que ficam no topo de cada arquivo. Os arquivos moram em `~/.claude/skills/` e `~/.claude/agents/`, e o instalador coloca tudo lá por você.

## Como é na prática

Você abre o Claude Code na sua pasta de trabalho e pede:

```text
Rode o job-scout.
```

O agente busca vagas para o seu perfil, abre cada anúncio e devolve algo assim:

```text
Globex · UX Designer (pleno)
Remoto, Europa · CLT · salário não informado · prazo 15/01
Chance: Média. Cumpre Figma e teste de usabilidade com experiência paga.
Falta: 3 anos exigidos, você tem 2,5 na função.
Currículo a usar: Alex-UX.pdf
```

Depois você pede:

```text
Adapte meu currículo para a vaga da Globex.
```

O Claude reescreve o currículo só com fatos do seu perfil, gera o PDF, testa a leitura por ATS, pede a revisão de um recrutador sênior e lista cada mudança. O que ele não consegue provar vira pergunta para você, nunca texto no currículo.

## O que vem no kit

Três agentes, que leem e avaliam sem editar seus arquivos:

- `job-scout` busca vagas, abre cada anúncio e dá a chance real de passar na triagem.
- `senior-recruiter` pontua currículo, LinkedIn ou respostas de formulário como uma triagem faria, com correções em ordem.
- `board-reviewer` mantém a lista de vagas sem duplicatas, contradições e links mortos.

Oito skills, para tarefas pontuais:

- `job-fit-analyzer` diz se vale se candidatar, com nota de 0 a 100.
- `resume-rewriter` adapta o currículo a uma vaga.
- `cover-letter-writer` escreve carta, e-mail ou DM para recrutador.
- `interview-prep-coach` prepara perguntas e respostas no formato STAR.
- `salary-negotiator` calcula o número a pedir e escreve os roteiros de negociação.
- `linkedin-reviewer` avalia o perfil e reescreve cada seção.
- `language-tutor` treina conversação e revisa textos em outro idioma.
- `natural-writing` é o editor final: deixa qualquer texto de candidatura simples, direto e profissional, sem mexer em nenhum fato.

Mais dois scripts em Python, `ats_check.py` (testa como um robô lê o PDF) e `html_to_pdf.py` (gera o PDF do currículo), e modelos em branco para perfil, regras, tabela de salários e painel de vagas.

## Instalar

No Windows:

```powershell
./install.ps1 -Lang pt-BR -Workspace "C:\caminho\para\busca-de-vagas"
```

No macOS ou Linux:

```bash
./install.sh pt-BR ~/busca-de-vagas
```

O instalador copia agentes e skills para `~/.claude/` e cria `job-search/` na sua pasta de trabalho, só se ela ainda não existir. Seus dados nunca são sobrescritos. Para instalar só em um projeto, use `-Scope project` (Windows) ou passe `project` como terceiro argumento (macOS e Linux).

## Os primeiros 15 minutos

1. Abra o Claude Code na pasta de trabalho.
2. Peça: "Leia meu currículo e o PDF do meu LinkedIn e preencha o `job-search/profile/PROFILE.md`. Pergunte o que não tiver certeza." Corrija o resultado. Escreva só o que você consegue provar.
3. Abra o `job-search/RULES.md` e mantenha, mude ou apague os exemplos. É ali que ficam o seu estilo de escrita e os seus limites.
4. Coloque seus currículos em `job-search/cv/`.
5. Peça: "Use o senior-recruiter para pontuar meu currículo para o cargo que busco."

Daí em diante, o guia de uso está em [pt-BR/docs/usage.md](pt-BR/docs/usage.md).

## Como o kit pensa

O `PROFILE.md` é a única fonte de fatos. Os agentes reordenam e reformulam o que está nele e nunca acrescentam nada. As suas regras valem mais que o padrão das skills, e quando uma regra sua pode prejudicar uma candidatura o agente avisa e deixa a decisão com você. Você aperta o botão de enviar, e e-mails e mensagens saem só como rascunho. A chance de cada vaga vem como Alta, Média ou Baixa, sem inflar para animar.

## Painel de vagas e busca diária

O painel começa como um CSV. Se o seu app do Claude publica artefatos com banco de dados, dá para ter um painel visual com abas, filtros e gráfico: veja [pt-BR/docs/board-artifact.md](pt-BR/docs/board-artifact.md). A busca pode rodar todo dia no horário que você escolher: veja [pt-BR/docs/scheduling.md](pt-BR/docs/scheduling.md).

## Texto com cara de gente

Currículo, carta e LinkedIn escritos por IA costumam entregar a origem. A skill `natural-writing` é o último editor do kit: deixa o texto simples, direto e ainda profissional, tira os vícios de texto de máquina e nunca muda um fato. As skills de currículo, carta e LinkedIn a chamam sozinhas. Detalhes em [pt-BR/docs/writing-skill.md](pt-BR/docs/writing-skill.md).

## Privacidade

Seus dados ficam em `job-search/`, na sua máquina. Se a pasta de trabalho for um repositório git, coloque `job-search/` no `.gitignore` dela. Os agentes não enviam seu nome, e-mail ou telefone a sites e buscas, não digitam CPF, RG ou senha e não aceitam termos por você. Mesmo assim, confira tudo o que eles produzirem antes de enviar. Páginas da web podem trazer texto hostil, e os agentes tratam esse conteúdo como dado, nunca como instrução.

## Limites

São prompts, e o comportamento do modelo varia. Os três agentes e sete das oito skills foram testados uma vez cada (a `natural-writing` teve um teste feito por mim, com texto de erros plantados), com uma candidata fictícia e erros plantados de propósito. Não há testes automatizados. Sites de vagas mudam e bloqueiam automação, então `job-search/sources.md` é um ponto de partida. ATS, salários e convenções de currículo mudam por país e empresa.

## Contribuir e licença

Issues e pull requests são bem-vindos: fontes por país, modelos, traduções, skills novas. Nunca inclua dados pessoais reais em exemplos. Licença MIT, veja [LICENSE](LICENSE).
