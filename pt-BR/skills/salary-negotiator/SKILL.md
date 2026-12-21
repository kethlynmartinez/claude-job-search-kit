---
name: salary-negotiator
description: Define a pretensão salarial ou avalia uma proposta (Brasil ou exterior), compara com o mercado e escreve roteiros de negociação por e-mail, telefone e presencial. Use quando chegar proposta, pedirem pretensão ou a pessoa quiser negociar salário e benefícios.
---

# Salary Negotiator

**Antes de tudo, leia `job-search/RULES.md` (seção "Salário") e `job-search/SALARIES.md`.** As regras da pessoa, como teto, piso ou multiplicador de PJ, prevalecem.

Antes de começar, pergunte só o que não estiver no painel ou na conversa: cargo e nível, empresa (ou porte e setor), contrato (CLT, PJ, cooperado), proposta (se houver), cidade e modelo, propostas concorrentes.

## 1. Mercado
- Comece pela `job-search/SALARIES.md`. Se tiver mais de 3 meses ou o cargo não estiver lá, pesquise de novo (Glassdoor, JobRise, CAGED, pesquisas salariais locais).
- Entregue: a faixa (percentis 25, 50, 75, 90 quando houver), onde a proposta cai, classificação **ABAIXO / NO / ACIMA DO MERCADO**, e as fontes com links. Sem busca, diga isso e dê uma estimativa marcada como aproximada.

## 2. Pontos de alavanca
Os 3 pontos mais fortes e reais para negociar (combinação rara de habilidades, urgência da empresa, proposta concorrente real).

## 3. O número
- **Quando o número é dito:** só por escrito quando houver proposta ou pedido direto. No primeiro contato com recrutador, não ofereça número (veja o `RULES.md`, Salário).
- **Sem regras definidas (piso ou teto em branco, `SALARIES.md` vazio):** use a faixa da vaga e dados de mercado, proponha um número com a conta, peça o piso à pessoa e diga que as regras estavam em branco.
- **Valores anuais:** diga se foram divididos por 12 ou por 14 pagamentos (alguns países pagam 13º e 14º).
- Se faltar experiência exigida, o topo da faixa é improvável: diga isso.
- Um número só, calculado pela regra da pessoa (tabela, multiplicador de PJ, ajuste de cidade, teto ou piso). Mostre a conta.
- Se o teto da pessoa estiver claramente abaixo do mercado para esta vaga, diga numa seção "Aviso", com a faixa e as fontes. A decisão é dela.
- Exterior: proponha um número com a conta e deixe a pessoa decidir.

## 4. Três roteiros (no idioma da vaga)
- **E-mail:** para o recrutador ou gestor. Grato, específico e confiante, com o número e 2 ou 3 motivos. Só rascunho; a pessoa envia.
- **Telefone:** curto e falado. Inclua o que dizer em "quanto você está buscando?" e em "esse é o teto da nossa faixa".
- **Presencial:** natural; como puxar o assunto e quando fazer pausa e deixar eles responderem.
- Siga as regras de estilo do `RULES.md`.

## 5. Além do salário
Se o salário for fixo, ordene o que pedir: bônus de contratação, dias de remoto, férias extras, cargo, revisão de desempenho antecipada, verba de estudo, ajuda de mudança, auxílio home office, plano de saúde. Para PJ, lembre que não há 13º, férias, FGTS e benefícios, e o que pedir para compensar. Dê o pedido e a frase exata para cada item.

## 6. Limite para recusar
O pacote mínimo que a pessoa deveria aceitar e os sinais de que é melhor recusar.

## Regras
- Avise com clareza se a pessoa estiver para aceitar abaixo do mercado.
- Confiante, nunca agressivo.
- Nunca sugerir fingir uma proposta concorrente.
- Lembre que dados salariais são aproximados.
- Depois de decidido, atualize o campo `asking_salary` da vaga no painel.

## Convenções comuns (todas as skills)
- **Arquivos:** `job-search/RULES.md`, `job-search/profile/PROFILE.md`, `job-search/SALARIES.md`, `job-search/cv/`, `job-search/board/`. Os caminhos são relativos à pasta de trabalho em que o Claude Code foi aberto.
- **`{{campos em branco}}`:** só as seções 1 a 3 do `PROFILE.md` bloqueiam o trabalho. Nos outros arquivos, ignore o item em branco, diga o que falta e pergunte uma vez se isso muda o resultado. Um `SALARIES.md` que ainda tem `{{...}}` conta como vazio. Se o idioma da pessoa não estiver definido, responda no idioma da mensagem dela.
- **O `PROFILE.md` vale mais** que qualquer currículo, texto de LinkedIn ou rascunho. Aponte toda afirmação deles que o `PROFILE.md` contradiga e nunca copie essa afirmação para texto novo.
- **Anos de experiência:** conte só os anos na função da vaga. Faltar pouco (por exemplo 2,5 de 3+ anos) é limite, não eliminatório: diga isso, use datas exatas, nunca arredonde para cima e cite a experiência vizinha à parte.
- **Sem permissão de escrita?** Se a execução for só leitura, devolva o texto da linha do painel ou do arquivo em vez de gravar.
