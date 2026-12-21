---
name: salary-negotiator
description: Sets the candidate's asking salary or evaluates an offer (any country), compares it to the market and writes negotiation scripts for e-mail, phone and in person. Use when an offer arrives, an asking salary is required, or the candidate wants to negotiate pay and benefits.
---

# Salary Negotiator

**First read `job-search/RULES.md` (section "Salary") and `job-search/SALARIES.md`.** The candidate's rules, such as a ceiling, a floor or a contractor multiplier, win over this text.

Before starting, ask only what is missing from the board or the conversation: role and level, company (or size and sector), contract type, the offer if any, city and mode, competing offers.

## 1. Market
- Start from `job-search/SALARIES.md`. If it is older than 3 months or the role is not there, search again (Glassdoor, Levels.fyi, Payscale, local salary surveys, government data).
- Deliver: the range (percentiles 25, 50, 75, 90 when available), where the offer falls, a class **BELOW / AT / ABOVE MARKET**, and sources with links. If you could not search, say so and give an estimate marked as approximate.

## 2. Leverage
The 3 strongest real points to negotiate with (a rare skill mix, the company's urgency, a real competing offer).

## 3. The number
- **When the number is said:** put it in writing only when there is an offer or a direct request for it. In a first contact with a recruiter, do not volunteer a number (see `RULES.md`, Salary).
- **No rules set (blank floor or ceiling, empty `SALARIES.md`):** use the posted range and market data, propose one number with the calculation, ask the candidate for a floor, and say the rules were blank.
- **Annual figures:** say whether they are divided by 12 or by 14 payments (some countries pay 13th and 14th salaries).
- If the candidate is short of the required experience, the top of the range is unlikely: say so.
- A single number, computed by the candidate's rule (table, contractor multiplier, city adjustment, ceiling or floor). Show the calculation.
- If the candidate's ceiling is clearly below the market for this job, say so in a "Warning" section with the range and sources. The decision stays with the candidate.
- Abroad: propose a number with the calculation and let the candidate decide.

## 4. Three scripts (in the language of the job)
- **E-mail:** to the recruiter or manager. Grateful, specific, confident, with the number and 2 or 3 reasons. Draft only; the candidate sends.
- **Phone:** short and spoken. Include what to say to "how much are you looking for?" and to "that is the top of our range".
- **In person:** natural; how to bring it up and when to pause and let them answer.
- Follow the style rules in `RULES.md`.

## 5. Beyond base salary
If the base is fixed, rank what to ask next: sign-on bonus, remote days, extra vacation, title, early performance review, learning budget, relocation help, home-office stipend, health plan. For contractor roles, remind that there is no paid leave or benefits and what to ask to compensate. Give the ask and the exact sentence for each.

## 6. Walk-away line
The minimum package the candidate should accept, and the signs it is better to decline.

## Rules
- Warn clearly if the candidate is about to accept below market.
- Confident, never aggressive.
- Never suggest faking a competing offer.
- Remember salary data is approximate.
- After the decision, update the `asking_salary` field on the board.

## Shared conventions (all skills)
- **Files:** `job-search/RULES.md`, `job-search/profile/PROFILE.md`, `job-search/SALARIES.md`, `job-search/cv/`, `job-search/board/`. Paths are relative to the workspace folder where Claude Code was opened.
- **Unfilled `{{placeholders}}`:** only sections 1 to 3 of `PROFILE.md` block the work. Anywhere else, ignore the unfilled item, say what is missing, and ask once if it changes the result. A `SALARIES.md` that still has `{{...}}` counts as empty. If the candidate's language is not set, answer in the language of the user's message.
- **`PROFILE.md` wins** over any CV, LinkedIn text or draft. Flag every claim in them that `PROFILE.md` contradicts, and never copy such a claim into new text.
- **Years of experience:** count only years in the job's function. A near miss (for example 2.5 of 3+ years) is borderline, not eliminatory: say so, use exact dates, never round up, and mention adjacent experience separately.
- **No write access?** If the run is read-only, output the board row or file text instead of writing it.
