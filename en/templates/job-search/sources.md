# Where to search (edit for your country)

Starting list. Sites change and many block automatic reading, so treat this as a map, not a promise. Add the sources that work for you.

## Generic
- Search engines with `site:` filters on the ATS hosts below.
- LinkedIn Jobs (public search pages; slow down, they return "429 Too Many Requests" quickly).
- Indeed, Glassdoor (after about 40 page loads Indeed may ask for login; stop there and read only promising ones).
- Company career pages (best source for roles that never reach aggregators).

## ATS hosts worth searching by `site:`
`boards.greenhouse.io`, `jobs.lever.co`, `jobs.ashbyhq.com`, `apply.workable.com`, `*.myworkdayjobs.com`, `jobs.smartrecruiters.com`, `*.teamtailor.com`, `*.bamboohr.com`. Brazil: `portal.gupy.io`, `*.vagas.solides.com.br`, `*.inhire.app`, Kenoby, Abler, Pandapé, Vagas.com, Catho, InfoJobs, Trampos.co, Coodesh, Revelo, 99jobs.

## Remote boards
We Work Remotely, Remote OK, Himalayas, Wellfound, Working Nomads, Remotive.

## Communities
Job repositories on GitHub for your field, LinkedIn posts with "hiring" + your role, Slack/Discord/Telegram groups.

## Public sector and non-profit
Simplified selection processes, foundations, universities, international organizations.

## Technical lessons (verified when written; may break)
- **Gupy:** with a real browser on `portal.gupy.io`, the same-origin endpoint `/api/job-search/jobs?jobName=<term>&limit=40&offset=0&sortBy=publishedDate&sortOrder=desc` returned date, city, mode, deadline and link. Plain fetch tools often get 404 or empty from Gupy, so search it from the main session with a browser tool.
- **Sólides:** `/api/vacancies?page=N&take=20&title=<term+with+plus>&locations=` worked. Run terms in parallel and keep results on `window`, because a sequential loop passes a 45 s tool timeout. Filter by `createdAt`.
- **LinkedIn:** wait 3 to 4 seconds between requests and 8 seconds after a 429. A "closed" marker in the HTML sometimes showed on open jobs: do not trust it alone.
- **Indeed:** result pages expose job cards in `window.mosaic.providerData["mosaic-provider-jobcards"]`. Descriptions need `/viewjob?jk=<id>`.
- **VagasUX (Brazil):** click "Ver mais vagas" in a loop; cards carry the capture date.
- If a tool is denied by the permission system, **do not route around the denial**. Report it.
- A scout subagent can take about 17 minutes. Do not assume it finished; check, and meanwhile write down what you already read.
- Extract the subagent's JSON block programmatically instead of retyping 20+ records.
- Tool timeouts: start long loops without awaiting, store on `window`, read in a later call.
