# Painel de vagas (fonte da verdade das vagas)

mode: file
# file     = linhas em job-search/board/jobs.csv (sem instalação, funciona em qualquer lugar)
# artifact = um artefato do claude.ai com banco de dados (veja docs/board-artifact.md do kit). Então preencha:
artifact_url:
artifact_slug:

Quem lê e escreve: você (no artefato ou no CSV), o chat de candidatura, o `job-scout` diário (a **sessão que chamou** grava o que o scout relata) e o `board-reviewer`.

Os nomes dos campos e dos status ficam em inglês de propósito, para os agentes funcionarem igual em qualquer idioma. Você pode escrever as notas em português.

## Situações (`status`)
- `applied`: você já se candidatou. `progress`: `submitted` | `in_process`. `applied_date`: dd/mm.
- `to_apply`: vaga encontrada e avaliada que ainda falta enviar.
- `needs_you`: depende de uma ação sua (vídeo, e-mail, formulário em outro idioma, confirmar algo). `pending: true` quando houver passo concreto em `next_action`.
- `closed`: encerrada, removida ou processo terminado sem avanço. `reason` obrigatório.
- `no_fit`: não serve por nível, formação, idioma, stack central ou área. `reason` obrigatório. Cidade, salário abaixo da pretensão e ferramenta que se aprende **não** bastam para `no_fit` se o `RULES.md` disser que você é flexível nisso.

## Campos
`company`, `title`, `area` (defina os seus, por exemplo `main` ou `side`), `type` (defina os seus, por exemplo `research`, `design`, `front-end`, `other`), `status`, `progress`, `place`, `level`, `chance` (`high`, `medium_high`, `medium`, `low_medium`, `low`, `unknown` ou vazio), `effort` (`Low`, `Medium`, `High`), `cv` (currículo a usar), `next_action`, `note` (o que casa e o que falta), `reason`, `link`, `language`, `applied_date`, `pending`, `key` (empresa + cargo normalizados: minúsculas, sem acento), `last_checked` (AAAA-MM-DD), `updated_at` (AAAA-MM-DD), `updated_by`, `contract` (`employee`, `contractor`, `cooperative`, `internship`, `temporary`, `not_informed`), `asking_salary` (texto pronto para colar), `fit` (0 a 100) e `fit_verdict` da skill `job-fit-analyzer`, `abroad` (true/false) e `country`.

A `note` começa com `Fit N/100, veredito (data)... || ` seguido da avaliação anterior. Ao recalcular, troque só o trecho antes de `||`.

## Exterior
Vaga situada em outro país (presencial ou híbrida lá, ou que exige morar lá) em que você tem chance real: `abroad: true` e `country`. Vaga remota aberta à sua região **não** é exterior. Vaga em outro país sem chance real (exige visto, anos demais, outra área) fica `no_fit` sem `abroad`.

## Regras de escrita
1. Antes de criar uma vaga, procure se já existe: consulte por `key` ou `link`. Se existir, atualize (não crie outra).
2. Id da linha: `empresa-cargo` em minúsculas sem acento, com hífens, até 36 caracteres; se já existir, termine com `-2`, `-3`.
3. Toda atualização preenche `updated_at` e `updated_by` ("chat candidatura", "scout diário", "revisor", seu nome).
4. Quando você se candidatar: `status: applied`, `progress: submitted`, `applied_date: dd/mm`, `pending: false`. Nunca marque `applied` sem a sua confirmação ou a do chat que enviou.
5. Nunca apague uma vaga `applied`. O revisor junta duplicatas exatas (mesmo link ou mesma `key`) e apaga a repetida.
6. Só fatos: sem inventar requisito, salário ou prazo ("não confirmado" quando não leu).
7. Vagas só em um idioma que você não usa ficam `needs_you` com `language` preenchido.
8. `board/seen.md` é o registro em texto do que o scout indicou. A lista de verdade é este painel.

## Escritas concorrentes no modo CSV
"Checagem de versão" significa: logo antes de gravar, releia o arquivo (compare data de modificação ou hash com o que você leu). Se mudou, releia e refaça a edição. Faça uma cópia `jobs.csv.bak` antes de uma correção em massa.

## Registro de revisão
O revisor grava uma linha de resumo depois de cada passada (modo CSV: acrescente uma linha na tabela de `board/review-log.md`; modo artefato: documento `meta/review`): data, totais por status, achados, corrigidos, apagados, quantos para você decidir, uma frase.

## Rotina diária
1. Buscar vagas novas. 2. Comparar com o painel (`key` e `link`). 3. Criar só as novas, com chance e nota. 4. Rodar o `board-reviewer`. 5. Entregar o relatório e dizer quantas vagas entraram por status.
