# O painel visual de vagas (opcional)

O painel padrão é um CSV (`job-search/board/jobs.csv`). Funciona, mas não é agradável. Nos apps do Claude que suportam **artefatos com banco de dados**, você pode ter um painel de verdade: abas por situação, filtros, um gráfico e uma página que você e os agentes editam. Veja como recriar.

## 1. Peça ao Claude para construir
Cole este prompt no Claude (um app que publica artefatos) e responda às perguntas dele:

```text
Construa um artefato chamado "Painel de Vagas" com uma coleção de banco de dados `jobs`
(um documento por vaga) e uma coleção `meta` (documento `review`).

Campos de uma vaga: company, title, area, type, status, progress, place, level, chance,
effort, cv, next_action, note, reason, link, language, applied_date, pending, key,
last_checked, updated_at, updated_by, contract, asking_salary, fit, fit_verdict, abroad, country.
Situações: to_apply, needs_you, applied (progress: submitted | in_process), closed (reason obrigatório),
no_fit (reason obrigatório). Leia as regras em job-search/board/BOARD.md e siga-as.

Design:
- No topo: uma faixa-resumo com a contagem por situação e um gráfico pequeno de candidaturas por semana.
- Abas: A inscrever · Depende de mim · Inscritas · Fechadas / Não encaixa · Exterior (só se eu usar).
- Cada vaga é um cartão ou linha com empresa, cargo, selo de chance, esforço, local, prazo na nota
  e uma ação principal ("Abrir vaga", "Copiar pretensão", "Marcar como inscrita").
- Filtros: área, tipo, chance, idioma. Caixa de busca por empresa ou cargo.
- Edição direta de status, progress e next_action. "Marcar como inscrita" define status=applied,
  progress=submitted, applied_date=hoje, pending=false.
- Destaque vagas com prazo nos próximos 7 dias.
- Estados vazios que dizem o que fazer a seguir.
- Funciona no celular. Contraste acessível e navegação por teclado.
```

O Claude publica o artefato e te dá o link. (A primeira versão pode ser refinada com mais prompts: "faça o gráfico mostrar as últimas 8 semanas", "acrescente uma aba para o exterior".)

## 2. Aponte o kit para ele
Edite `job-search/board/BOARD.md`:
```
mode: artifact
artifact_url: <o link que o Claude deu>
artifact_slug: <o slug, o id longo do link>
```
Os agentes leem e escrevem no banco do artefato pelas ferramentas de dados de artefato (as ferramentas `db_*` do conector de artefatos, ou a ferramenta `ArtifactData` quando o seu app oferecer). As regras de escrita (ids, versões, quem atualiza o quê) estão no `BOARD.md`.

## 3. Migrar do CSV
"Leia `job-search/board/jobs.csv` e grave cada linha no banco do artefato, seguindo o BOARD.md."

## 4. Se você não tem artefatos
Fique em `mode: file`. Peça ao Claude "mostre o painel" e ele renderiza o CSV como tabela, ou abra o arquivo numa planilha. O resto do kit funciona igual.

## Por que uma lista só
O kit nasceu com várias listas (um documento, um registro em texto, notas de chat) e elas se afastaram: duplicatas, status contraditórios, links velhos. Uma lista em que todos escrevem, mais um agente revisor, resolveu. Se mudar onde a lista mora, atualize o `BOARD.md` e mais nada.
