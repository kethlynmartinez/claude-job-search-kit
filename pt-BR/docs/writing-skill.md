# Skills de escrita (opcional)

Texto de currículo, carta e LinkedIn escrito por IA costuma ter vícios reconhecíveis: "não é X, é Y", frases do mesmo tamanho, listas de três itens, "no mundo atual", gerúndio de enfeite. Recrutadores notam.

Para português do Brasil existem duas skills prontas, de Fabio Brolesi, em [github.com/brolesi/linguagem-simples](https://github.com/brolesi/linguagem-simples):

- `sem-cara-de-ia` revisa qualquer texto para tirar esses vícios, sem inventar fato. Tem os modos leve, padrão, forte e só diagnóstico, e aprende o seu jeito de escrever se você mandar uma amostra.
- `linguagem-simples` escreve e simplifica textos para o público geral e documentos oficiais, e já inclui a revisão anti-IA.

Para currículo, carta, e-mail para recrutador e LinkedIn, a que importa é a `sem-cara-de-ia`. Ela usa o catálogo e o verificador que ficam dentro da `linguagem-simples`, então as duas precisam estar instaladas lado a lado.

## Por que não estão neste repositório

São trabalho de outra pessoa, com licença própria (MIT) e com atualizações. Copiar para cá deixaria a sua cópia velha e misturaria autorias. Instale pelo original.

## Instalar

Como plugin do Claude Code:

```bash
claude plugin marketplace add brolesi/linguagem-simples
```

```bash
claude plugin install linguagem-simples@linguagem-simples
```

Ou copiando as pastas `skills/linguagem-simples` e `skills/sem-cara-de-ia` para `~/.claude/skills/`. O passo a passo completo está no README do repositório deles. Leia o que você instala antes de rodar, principalmente o script `verificar.py`.

## Como o kit usa

As skills `cover-letter-writer`, `linkedin-reviewer` e `resume-rewriter` têm uma última passada opcional. Se `sem-cara-de-ia` estiver instalada, elas a rodam no texto final, em modo leve ou padrão, com estas regras do kit:

- a passada não pode mudar fato, número, data nem cargo;
- o `RULES.md` e o `PROFILE.md` valem mais que a skill de escrita (por exemplo, se você usa travessão de propósito, ele fica);
- se a skill de escrita sugerir algo que o `RULES.md` proíbe, vale o `RULES.md`.

Sem a skill instalada, o kit segue funcionando. Os textos só não passam pela revisão extra.

## Para outros idiomas

Essas duas skills são só em português. Para inglês ou outro idioma, use a skill `language-tutor` do kit no modo redator, que corta clichês e palavras de enchimento, e confira o texto final uma vez em voz alta.
