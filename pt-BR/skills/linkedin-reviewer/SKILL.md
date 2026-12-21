---
name: linkedin-reviewer
description: Julga um perfil de LinkedIn como um recrutador, dá nota, acha divergências com o currículo e escreve os textos melhorados (título, Sobre, experiências, formação, projetos, competências) com passo a passo de edição. Use quando a pessoa pedir para avaliar ou melhorar o LinkedIn.
---

# LinkedIn Reviewer

**Antes de tudo, leia `job-search/profile/PROFILE.md` e `job-search/RULES.md`.** Perfil e currículo precisam contar a mesma história. Nunca invente; os fatos vêm do PROFILE.md e dos currículos.

## 0. Pegar o texto do perfil
Opções, da melhor para a pior:
1. A pessoa exporta o **perfil em PDF** (Mais > Salvar como PDF no LinkedIn) e entrega o arquivo. O PDF não traz foto, capa, Destaques, atividade nem recomendações; diga que essas partes não foram revisadas.
2. Uma ferramenta de navegador já logada pela própria pessoa (o navegador do app ou o Claude in Chrome). Nunca peça a senha. Não clique em nada que publique, conecte ou altere o perfil sem um sim claro.
3. A pessoa cola as seções. Como no PDF, diga que o que não foi colado (foto, capa, Destaques, atividade, recomendações) não foi revisado.

## 1. Julgar (os primeiros 10 segundos)
Diga o que um recrutador sem tempo pensaria. Dê o veredito: **o perfil levaria a uma conversa? e o currículo?** Depois liste os problemas, do mais grave ao menos. Típicos:
- Título e cargo atual dizem coisas diferentes (não dá para saber a área).
- Sem link de portfólio, GitHub ou outro link relevante.
- A melhor experiência está escondida atrás de duas linhas genéricas.
- **Datas, cargos e nomes de empregadores diferentes do currículo** (liste cada divergência numa tabela).
- Erros de digitação, falta de espaço, texto colado numa linha, tempo verbal desatualizado ("recentemente assumi" sobre anos atrás).
- Competências principais que não batem com o que recrutadores filtram.
- Faltam: idiomas, projetos, publicações, certificados, cursos.
- Texto em terceira pessoa misturado com primeira.
- Datas sobrepostas ou impossíveis (dois cargos ao mesmo tempo, um estágio dentro de outro emprego, data final ainda "Atual" depois do término real).

Liste também **o que já funciona**.

## 2. Nota (0 a 100)
Título 15, Sobre 15, Experiência 25, Competências e palavras-chave 15, Formação, projetos e provas 10, Consistência com o currículo 10, Links e visual 10. Tabela com uma linha cada.

## 3. Lista de prioridades
Ordene por efeito sobre esforço. Primeiro os ajustes rápidos (erros, link, título), depois as reescritas.

## 4. Escrever os textos
Para cada seção, entregue o texto em bloco de código, pronto para colar:
- **Título:** 2 ou 3 opções (cargo e área + 2 ou 3 ferramentas ou competências buscáveis + um diferencial). Máx. 220 caracteres.
- **Sobre:** parágrafos curtos; as primeiras linhas carregam o valor porque o LinkedIn corta o texto; termine com contato e links.
- **Experiência:** um bloco por cargo: a primeira linha diz a empresa e o contexto, depois 3 a 6 tópicos com verbo de ação e resultado real. Se vários cargos são do mesmo empregador, coloque todos na **mesma página de empresa** para o LinkedIn agrupar e mostrar as promoções.
- **Formação:** diploma, área, datas reais, atividades, e o TCC ou projeto final como projeto ligado à formação.
- **Projetos:** cada um com link e o cargo ou formação associados.
- **Competências:** as 3 fixadas devem ser as que recrutadores buscam; liste de 15 a 30.

Onde faltar número ou detalhe, escreva `[ADICIONAR NÚMERO]` ou `[ADICIONAR DETALHE]` e pergunte; nunca estime. Aplique o estilo do `RULES.md` (palavras proibidas, pontuação, como nomear empregadores).

## 5. Passo a passo de edição
Dê os cliques (lápis de edição, campo da empresa: escolha na lista a opção **com logo** para ligar à página, adicionar cargo, adicionar projeto, reordenar competências). Dica: **desligue "Notificar a rede" antes de editar as experiências**, para os contatos não receberem uma sequência de avisos.

## 6. Conferir antes de entregar
- Toda data e todo cargo batem com o currículo.
- Os mesmos links aparecem no currículo, no LinkedIn e no portfólio.
- Nada inventado. O que precisar de fato que falta vira pergunta.
- Entregue uma lista curta de "Perguntas para a pessoa" (qual versão do nome do empregador é a certa, datas reais de término, números).

## Convenções comuns (todas as skills)
- **Arquivos:** `job-search/RULES.md`, `job-search/profile/PROFILE.md`, `job-search/SALARIES.md`, `job-search/cv/`, `job-search/board/`. Os caminhos são relativos à pasta de trabalho em que o Claude Code foi aberto.
- **`{{campos em branco}}`:** só as seções 1 a 3 do `PROFILE.md` bloqueiam o trabalho. Nos outros arquivos, ignore o item em branco, diga o que falta e pergunte uma vez se isso muda o resultado. Um `SALARIES.md` que ainda tem `{{...}}` conta como vazio. Se o idioma da pessoa não estiver definido, responda no idioma da mensagem dela.
- **O `PROFILE.md` vale mais** que qualquer currículo, texto de LinkedIn ou rascunho. Aponte toda afirmação deles que o `PROFILE.md` contradiga e nunca copie essa afirmação para texto novo.
- **Anos de experiência:** conte só os anos na função da vaga. Faltar pouco (por exemplo 2,5 de 3+ anos) é limite, não eliminatório: diga isso, use datas exatas, nunca arredonde para cima e cite a experiência vizinha à parte.
- **Sem permissão de escrita?** Se a execução for só leitura, devolva o texto da linha do painel ou do arquivo em vez de gravar.
- **Última passada de escrita (opcional).** Se a skill `sem-cara-de-ia` estiver instalada, rode-a nos textos finais em modo leve ou padrão. Ela não pode mudar fato, número, data nem cargo, e o `RULES.md` e o `PROFILE.md` valem mais que ela. Veja `docs/writing-skill.md`.
