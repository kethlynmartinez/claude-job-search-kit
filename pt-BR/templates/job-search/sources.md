# Onde buscar (edite para o seu país)

Lista inicial. Os sites mudam e muitos bloqueiam leitura automática, então trate como um mapa, não como promessa. Acrescente as fontes que funcionam para você.

## Genéricas
- Buscadores com filtro `site:` nos hosts de ATS abaixo.
- LinkedIn Jobs (páginas públicas; devagar, elas devolvem "429" rápido).
- Indeed, Glassdoor (depois de cerca de 40 páginas o Indeed pode pedir login; pare aí e leia só as promissoras).
- Páginas de carreira de empresas (melhor fonte para vagas que nunca chegam aos agregadores).

## Hosts de ATS para buscar com `site:`
`portal.gupy.io`, `*.vagas.solides.com.br`, `*.inhire.app`, Kenoby, Abler, Pandapé, Vagas.com, Catho, InfoJobs, Trampos.co, Coodesh, Revelo, 99jobs; globais: `boards.greenhouse.io`, `jobs.lever.co`, `jobs.ashbyhq.com`, `apply.workable.com`, `*.myworkdayjobs.com`, `jobs.smartrecruiters.com`, `*.teamtailor.com`, `*.bamboohr.com`.

## Vagas remotas
We Work Remotely, Remote OK, Himalayas, Wellfound, Working Nomads, Remotive, Remotar.

## Comunidades
Repositórios de vagas no GitHub da sua área, posts do LinkedIn com "vaga" + seu cargo, grupos de Slack/Discord/Telegram/WhatsApp.

## Setor público e terceiro setor
Processos seletivos simplificados, fundações, universidades, organismos internacionais.

## Lições técnicas (verificadas quando escritas; podem quebrar)
- **Gupy:** com um navegador real em `portal.gupy.io`, o endpoint de mesma origem `/api/job-search/jobs?jobName=<termo>&limit=40&offset=0&sortBy=publishedDate&sortOrder=desc` devolveu data, cidade, modelo, prazo e link. Ferramentas de fetch simples costumam receber 404 ou vazio da Gupy, então busque nela pela sessão principal com navegador.
- **Sólides:** `/api/vacancies?page=N&take=20&title=<termo+com+mais>&locations=` funcionou. Rode os termos em paralelo e guarde os resultados em `window`, porque um laço sequencial passa do tempo limite de 45 s da ferramenta. Filtre por `createdAt`.
- **LinkedIn:** espere 3 a 4 segundos entre pedidos e 8 segundos depois de um 429. Um marcador de "vaga fechada" no HTML às vezes aparece em vagas abertas: não confie só nele.
- **Indeed:** as páginas de resultado expõem os cartões em `window.mosaic.providerData["mosaic-provider-jobcards"]`. As descrições exigem `/viewjob?jk=<id>`.
- **VagasUX:** clique em "Ver mais vagas" em laço; os cartões trazem a data de captura.
- Se uma ferramenta for negada pelo sistema de permissões, **não contorne a negativa**. Relate.
- Um subagente scout pode levar uns 17 minutos. Não presuma que terminou; confira e, enquanto isso, grave o que já leu.
- Extraia o bloco JSON do subagente por programa, em vez de redigitar mais de 20 registros.
- Limites de tempo das ferramentas: inicie laços longos sem aguardar, guarde em `window` e leia numa chamada seguinte.
