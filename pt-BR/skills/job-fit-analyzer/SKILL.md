---
name: job-fit-analyzer
description: Avalia a aderência da pessoa candidata a uma vaga, dá nota, veredito "candidatar ou pular" e mostra como cobrir cada lacuna com fatos reais. Use quando a pessoa colar uma vaga (texto ou link) e perguntar se vale se candidatar, ou pedir para avaliar uma vaga.
---

# Job Fit Analyzer

**Antes de tudo, leia `job-search/RULES.md`.** As regras da pessoa prevalecem sobre este texto. Não peça o currículo: use `job-search/profile/PROFILE.md` (fatos confirmados) e os currículos de `job-search/cv/`. A análise sai no idioma da pessoa, mesmo que a vaga seja em outro.

## 1. Extrair os requisitos
Separe cada requisito em:
- Hard skills (ferramentas, plataformas, linguagens, certificações)
- Soft skills
- Nível de experiência (anos, senioridade, escopo)
- Conhecimento do setor (domínio, mercado)
- Formação
- **Itens eliminatórios** (local, visto ou autorização de trabalho, idioma, data de formatura, modelo presencial)

## 2. Nota de aderência
Dê de 0 a 100 para cada grupo, só com o que os fatos sustentam. Nota geral ponderada:
- Hard skills 35%
- Nível de experiência 25%
- Conhecimento do setor 20%
- Soft skills 10%
- Formação 10%

Requisito eliminatório que a pessoa não cumpre aparece em destaque, separado da nota.

## 3. Veredito
- 75 a 100: **CANDIDATAR COM CONFIANÇA.**
- 55 a 74: **VALE TENTAR.** Nomeie as lacunas de frente.
- Abaixo de 55: **PULAR**, a menos que o `RULES.md` diga que "a tentada é livre" e a área e o local encaixem. Nesse caso diga "nível acima, tentativa" e dê a chance (baixa ou média) com franqueza em vez de mandar pular.

## 4. Lacunas
Para cada requisito abaixo de 70: qual é a lacuna, se é eliminatória ou desejável, e como tratar: reenquadrar experiência real, apontar habilidade transferível, ou assumir e mostrar plano de aprendizado. **Nunca cubra lacuna com fato inventado.**

## 5. Pontos fortes
Os 3 fatos do histórico que fariam um recrutador parar e prestar atenção. Viram os ganchos da carta e da entrevista.

## 6. Próximos passos
- Qual versão de currículo usar e se precisa de versão nova.
- Pretensão sugerida (de `job-search/SALARIES.md`; se estiver vazio, use a faixa da vaga, diga que o arquivo está vazio e peça à pessoa que preencha).
- Registrar ou atualizar a vaga no painel (`job-search/board/BOARD.md`), com a nota de fit no começo do campo `note`.

## Formato e regras
- Títulos claros, notas em tabela simples.
- Franqueza. Nunca suba nota para agradar. Só pontue o que os fatos sustentam; se algo não estiver claro, pergunte.
- Se a pessoa quiser se candidatar a uma vaga de nota baixa, respeite e avise uma vez, com o motivo.

## Convenções comuns (todas as skills)
- **Arquivos:** `job-search/RULES.md`, `job-search/profile/PROFILE.md`, `job-search/SALARIES.md`, `job-search/cv/`, `job-search/board/`. Os caminhos são relativos à pasta de trabalho em que o Claude Code foi aberto.
- **`{{campos em branco}}`:** só as seções 1 a 3 do `PROFILE.md` bloqueiam o trabalho. Nos outros arquivos, ignore o item em branco, diga o que falta e pergunte uma vez se isso muda o resultado. Um `SALARIES.md` que ainda tem `{{...}}` conta como vazio. Se o idioma da pessoa não estiver definido, responda no idioma da mensagem dela.
- **O `PROFILE.md` vale mais** que qualquer currículo, texto de LinkedIn ou rascunho. Aponte toda afirmação deles que o `PROFILE.md` contradiga e nunca copie essa afirmação para texto novo.
- **Anos de experiência:** conte só os anos na função da vaga. Faltar pouco (por exemplo 2,5 de 3+ anos) é limite, não eliminatório: diga isso, use datas exatas, nunca arredonde para cima e cite a experiência vizinha à parte.
- **Sem permissão de escrita?** Se a execução for só leitura, devolva o texto da linha do painel ou do arquivo em vez de gravar.
