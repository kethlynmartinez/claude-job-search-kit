# Asking salary by role, level and contract

> Build this table once with Claude ("research market salaries for my target roles in {{COUNTRY}} and fill SALARIES.md, cite sources"), then review it every 3 months. Agents and the salary-negotiator skill read it.

Last updated: {{DATE}} · Sources: {{Glassdoor / local surveys / government data}}

## My rules
- Floor: {{AMOUNT}} · Ceiling: {{AMOUNT or none}}
- Contractor/freelance multiplier over employee salary: {{e.g. 1.4}}
- City adjustment: {{e.g. +10 to 15% in the biggest cities}}
- I accept to negotiate: yes / no

## 1. Market (monthly, employee contract, local currency)

| Role | Junior | Mid | Senior |
|---|---|---|---|
| {{ROLE_1}} | {{range (median)}} | | |
| {{ROLE_2}} | | | |

## 2. What to ask (monthly)

| Area | Junior | Mid | Senior |
|---|---|---|---|
| {{AREA_1}} | {{AMOUNT}} | {{AMOUNT}} | {{AMOUNT}} |

## 3. Notes
- {{e.g. posted range below the ask: write "below ask, negotiable"}}
