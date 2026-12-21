# Como usar os agentes e as skills

Agentes e skills são chamados em linguagem normal. Você pode citar o nome ou só descrever a tarefa.

## Modelo mental

```
profile/PROFILE.md  ──►  tudo lê isto (fatos)
RULES.md            ──►  tudo obedece isto (seu estilo e limites)
painel (board)      ──►  a lista única de vagas

job-scout         acha vagas, abre cada uma, dá veredito franco          (só leitura)
board-reviewer    limpa a lista: duplicatas, contradições, links          (escreve no painel)
senior-recruiter  pontua currículo / perfil / respostas como a triagem    (só leitura)

job-fit-analyzer      "vale me candidatar?"  nota 0-100 + lacunas
resume-rewriter       adapta o currículo à vaga + teste ATS + revisão
cover-letter-writer   carta, e-mail para recrutador, DM de LinkedIn, respostas abertas
interview-prep-coach  perguntas, histórias STAR, perguntas difíceis
salary-negotiator     número a pedir, avaliação de proposta, roteiros
linkedin-reviewer     julga e reescreve o LinkedIn
language-tutor        conversação e revisão em um segundo idioma
```

## Fluxos típicos

**A. Busca diária (manual ou agendada)**
1. "Rode o agente job-scout. As vagas já conhecidas estão no painel." Ele devolve o relatório.
2. A sessão grava as vagas novas no painel (`to_apply`, `needs_you`, ou `no_fit` com motivo).
3. "Rode o agente board-reviewer." Ele limpa a lista e grava o resumo da revisão.

**B. Achei uma vaga**
1. "job-fit-analyzer: <link>" → nota e veredito.
2. Se valer: "resume-rewriter para esta vaga" → PDF adaptado + resultado do ATS + notas do recrutador + lista de mudanças.
3. "cover-letter-writer" se o formulário pedir texto.
4. "Preencha o formulário e pare antes de enviar." (Você aperta o botão final.)
5. Diga ao Claude que se candidatou; ele marca o painel como `applied`.

**C. Entrevista marcada**
"interview-prep-coach para esta vaga, etapa: triagem com RH." Treine as respostas no chat. Para outro idioma, acrescente "language-tutor, simulação de entrevista".

**D. Proposta ou "qual a sua pretensão?"**
"salary-negotiator: <vaga e proposta>".

**E. Check-up do perfil**
"senior-recruiter: pontue meu currículo e meu LinkedIn para <cargo-alvo>." Depois "linkedin-reviewer" para reescrever.

## Dicas que vieram do uso real
- **Sempre rode o senior-recruiter antes de enviar um currículo adaptado.** Ele pega afirmações que podem te questionar e fatos que divergem entre currículo e LinkedIn.
- Subagentes não editam seus arquivos, de propósito. A sessão principal aplica as correções que você aprovar.
- Perguntas de autoavaliação em formulários ("nível de X") costumam ser eliminatórias. Escolha o nível mais alto que seus fatos sustentam.
- Veja se o formulário pede dados de terceiros (supervisor, referências) antes de começar, e decida uma vez se vai fornecer.
- Não deixe uma skill atropelar as suas regras em silêncio: o kit pede um "Aviso" quando uma regra sua se volta contra você, e a decisão é sua.
- Salve fatos novos confirmados no `PROFILE.md` na hora. É assim que a próxima sessão já sabe.
- Com ferramenta de navegador, use uma aba por tarefa. Reusar uma aba que tem formulário pode perder suas respostas.
- Digitar textos longos em alguns formulários trava a página. Digite em pedaços menores e confira.
- A rodada do scout pode levar muitos minutos. Não presuma que terminou; confira.

## Personalizar
Cada agente e skill é um arquivo Markdown. Edite as descrições para mudar quando o Claude os escolhe, acrescente fontes em `job-search/sources.md`, regras em `RULES.md`, ou faça uma cópia de uma skill para outra área.
