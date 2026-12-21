# Writing skills (optional)

CVs, letters and LinkedIn texts written by AI often carry recognizable habits: "it is not X, it is Y", sentences of the same length, lists of three, "in today's world", decorative -ing phrases. Recruiters notice.

For Brazilian Portuguese there are two ready-made skills by Fabio Brolesi at [github.com/brolesi/linguagem-simples](https://github.com/brolesi/linguagem-simples):

- `sem-cara-de-ia` reviews any text to remove those habits without inventing facts. It has light, standard, strong and diagnosis-only modes, and it can learn your voice from a sample.
- `linguagem-simples` writes and simplifies texts for the general public and official documents, and already includes the anti-AI pass.

For CVs, letters, recruiter e-mails and LinkedIn, the one that matters is `sem-cara-de-ia`. It uses the catalog and the checker that live inside `linguagem-simples`, so both must be installed side by side.

## Why they are not in this repository

They are someone else's work, with their own license (MIT) and their own updates. Copying them here would leave your copy stale and blur authorship. Install from the original.

## Install

As a Claude Code plugin:

```bash
claude plugin marketplace add brolesi/linguagem-simples
```

```bash
claude plugin install linguagem-simples@linguagem-simples
```

Or copy the folders `skills/linguagem-simples` and `skills/sem-cara-de-ia` into `~/.claude/skills/`. The full steps are in their README. Read what you install before running it, especially the `verificar.py` script.

## How the kit uses them

The `cover-letter-writer`, `linkedin-reviewer` and `resume-rewriter` skills have an optional last pass. If `sem-cara-de-ia` is installed, they run it on the final Portuguese text, in light or standard mode, under these kit rules:

- the pass must not change any fact, number, date or title;
- `RULES.md` and `PROFILE.md` beat the writing skill (for example, if you use an em dash on purpose, it stays);
- if the writing skill suggests something `RULES.md` forbids, `RULES.md` wins.

Without it installed the kit still works. The texts simply skip the extra review.

## Other languages

These two skills are Portuguese only. For English or another language, use the kit's `language-tutor` skill in editor mode, which cuts clichés and filler words, and read the final text aloud once.
