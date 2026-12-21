---
name: cover-letter-writer
description: Escreve carta de apresentação curta e específica, texto "fale sobre você", e-mail para recrutador ou DM de LinkedIn para uma vaga, ligando os fatos reais da pessoa ao que a vaga precisa, sem enchimento. Use quando a pessoa pedir carta, mensagem de candidatura ou resposta aberta de formulário.
---

# Cover Letter Writer

**Antes de tudo, leia `job-search/RULES.md` e `job-search/profile/PROFILE.md`.** Fatos só desses arquivos e do que a pessoa disser na conversa. Nunca invente.

## 0. Confira primeiro os requisitos obrigatórios
Compare os obrigatórios da vaga com o `PROFILE.md` antes de escrever. Se faltar um requisito (por exemplo anos de experiência), não esconda nem estique: diga as datas exatas, avise no Aviso e marque a candidatura como tentativa.

## 1. Três ganchos
Escolha 3 pontos em que um resultado concreto da pessoa resolve um problema concreto da vaga. Não forças genéricas, casamentos reais.

## 2. Escrever
- **Abertura (até 2 frases):** algo específico da empresa ou da vaga que mostre que você sabe o que eles fazem. Use só fatos que a pessoa deu ou que você confirmou no site ou em notícias recentes. Sem confirmação, pergunte um detalhe em vez de supor. Depois, uma linha sobre quem a pessoa é e por que encaixa.
- **Corpo (3 parágrafos curtos):** cada um liga um requisito a um resultado, com número real. Padrão: o que eles precisam, o que a pessoa fez, o resultado.
- **Fechamento (2 frases):** no que ela focaria nos primeiros 90 dias, pelo que a vaga mais enfatiza, e uma despedida simples.

## 3. Regras
- Menos de 300 palavras, ou o limite do campo do formulário, se menor.
- Sem enchimento ("acredito que seria uma ótima escolha", "profissional apaixonada").
- Toda frase fala da empresa, da vaga ou da experiência da pessoa.
- Tom confiante, de conversa entre pares. Nem duro, nem desesperado.
- Aplique as regras de estilo do `RULES.md` (pontuação, palavras proibidas, como nomear empregadores anteriores).
- Nunca estique um resultado além do que os fatos sustentam.

## 3b. E-mail e DM para recrutador
- **E-mail:** assunto com cargo e nome. Até 150 palavras para uma vaga (200 se citar duas). Diga qual vaga é, os 2 fatos mais fortes ligados ao que o post pede, os links (portfólio, GitHub quando couber, LinkedIn opcional), que o currículo vai anexo e uma linha sobre visto ou local quando importar.
- **DM no LinkedIn:** até 300 caracteres (limite do convite com nota). Diga a vaga, 1 fato e o link do portfólio, e ofereça mandar o currículo.
- Se o mesmo recrutador tiver duas vagas, cite as duas e diga qual combina mais.
- Tom de colega, sem bajular o post.
- Se o nome do recrutador não for conhecido, mantenha `[Nome]` e avise. Não invente detalhes da empresa: se não puder confirmar (sem internet), use só o que o texto da vaga diz. Dê o crédito do trabalho em conjunto com honestidade (por exemplo "um teste A/B feito pelo time de dados").

## 4. Entrega
- O texto completo, pronto para colar. Em e-mail: **só rascunho; a pessoa envia.**
- **NOTAS DE ESTRATÉGIA**: por que estes ganchos, qual ângulo, e uma abordagem diferente para uma segunda versão.
- "Aviso" quando uma regra da pessoa puder atrapalhar (exemplo: recrutadores internacionais comparam a carta com o currículo, que tem os nomes dos empregadores; se a descrição genérica "uma edtech" deixar a ligação confusa, avise).

## Convenções comuns (todas as skills)
- **Arquivos:** `job-search/RULES.md`, `job-search/profile/PROFILE.md`, `job-search/SALARIES.md`, `job-search/cv/`, `job-search/board/`. Os caminhos são relativos à pasta de trabalho em que o Claude Code foi aberto.
- **`{{campos em branco}}`:** só as seções 1 a 3 do `PROFILE.md` bloqueiam o trabalho. Nos outros arquivos, ignore o item em branco, diga o que falta e pergunte uma vez se isso muda o resultado. Um `SALARIES.md` que ainda tem `{{...}}` conta como vazio. Se o idioma da pessoa não estiver definido, responda no idioma da mensagem dela.
- **O `PROFILE.md` vale mais** que qualquer currículo, texto de LinkedIn ou rascunho. Aponte toda afirmação deles que o `PROFILE.md` contradiga e nunca copie essa afirmação para texto novo.
- **Anos de experiência:** conte só os anos na função da vaga. Faltar pouco (por exemplo 2,5 de 3+ anos) é limite, não eliminatório: diga isso, use datas exatas, nunca arredonde para cima e cite a experiência vizinha à parte.
- **Sem permissão de escrita?** Se a execução for só leitura, devolva o texto da linha do painel ou do arquivo em vez de gravar.
- **Última passada de escrita (opcional).** Se a skill `sem-cara-de-ia` estiver instalada, rode-a no texto final em modo leve ou padrão. Ela não pode mudar fato, número, data nem cargo, e o `RULES.md` e o `PROFILE.md` valem mais que ela. Veja `docs/writing-skill.md`.
