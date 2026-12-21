# The writing skill: natural-writing

Texts written by AI tend to give themselves away: "it is not X, it is Y", sentences of the same length, lists of three, "in today's fast-paced world", decorative -ing phrases, words like "passionate" and "leverage". Recruiters notice, and a CV that sounds like a chatbot loses trust fast.

`natural-writing` is the kit's last editor. It runs after a draft is done and makes the text simple, direct and professional, without changing a single fact.

## What it does

- Fixes structure first (the "not X but Y" formula, uniform rhythm, lists of three, empty closing lines), then sentences, then words, then typography.
- Keeps the register of each text: formal and compact for CV bullets, professional and warm for letters, brief and polite for recruiter e-mails, friendly-professional for DMs.
- Never adds an adjective of praise, a motive or an opinion that the original did not have.
- Confirms at the end which numbers, dates and titles it checked.

## Where it runs

`resume-rewriter`, `cover-letter-writer` and `linkedin-reviewer` call it as their final step. You can also use it alone: "Run natural-writing on this paragraph", or "Does this sound like AI? Diagnosis only."

## Modes

- Light: only the strong patterns and chatbot leftovers.
- Standard (default): structure, rhythm and words.
- Diagnosis only: no rewriting, just the problems with the line and a suggestion.

## Order of authority

1. `profile/PROFILE.md` (facts).
2. `RULES.md` (your style: punctuation, banned words, how to name employers).
3. `natural-writing`.

If the skill suggests something your rules forbid, your rules win. If you use an em dash or a rhetorical question on purpose, say so in `RULES.md` and it stays.

## Make it yours

The pattern list in `SKILL.md` is a plain text file. Add the habits you catch in your own drafts, or remove one that does not bother you. For a language other than English or Portuguese, copy the folder and translate the patterns, especially the calques section.

## Credits

The idea of fixing structure before vocabulary, and several of the patterns, come from public work on AI-written text, including the [linguagem-simples](https://github.com/brolesi/linguagem-simples) project by Fabio Brolesi (MIT) and the projects it cites. The text of this skill was written for this kit.
