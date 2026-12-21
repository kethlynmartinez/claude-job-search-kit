# A skill de escrita: natural-writing

Texto escrito por IA costuma entregar a origem: "não é X, é Y", frases do mesmo tamanho, listas de três itens, "no mundo atual", gerúndio de enfeite, palavras como "apaixonada" e "alavancar". Recrutadores percebem, e um currículo com cara de chatbot perde a confiança rápido.

A `natural-writing` é o último editor do kit. Ela roda depois que o rascunho está pronto e deixa o texto simples, direto e profissional, sem mudar nenhum fato.

## O que ela faz

- Corrige primeiro a estrutura (a fórmula "não é X, é Y", ritmo uniforme, trios, fechos vazios), depois as frases, as palavras e a tipografia.
- Mantém o registro de cada texto: formal e compacto nos tópicos do currículo, profissional e cordial na carta, breve e educado no e-mail para recrutador, cordial e profissional na DM.
- Nunca acrescenta elogio, motivação ou opinião que o original não tinha.
- No fim, confirma quais números, datas e cargos conferiu.

## Onde ela roda

`resume-rewriter`, `cover-letter-writer` e `linkedin-reviewer` a chamam como último passo. Você também pode usá-la sozinha: "rode a natural-writing neste parágrafo", ou "isto parece IA? só diagnóstico".

## Modos

- Leve: só os padrões fortes e os restos de chatbot.
- Padrão (o normal): estrutura, ritmo e palavras.
- Só diagnóstico: não reescreve, lista os problemas com o trecho e a sugestão.

## Quem manda

1. `profile/PROFILE.md` (os fatos).
2. `RULES.md` (o seu estilo: pontuação, palavras proibidas, como nomear empregadores).
3. `natural-writing`.

Se a skill sugerir algo que as suas regras proíbem, valem as suas regras. Se você usa travessão ou pergunta retórica de propósito, escreva isso no `RULES.md` e eles ficam.

## Deixe com o seu jeito

A lista de padrões no `SKILL.md` é um arquivo de texto comum. Acrescente os vícios que você pega nos seus rascunhos ou tire um que não te incomoda. Para outro idioma, copie a pasta e traduza os padrões, principalmente a parte dos calques.

## Créditos

A ideia de corrigir a estrutura antes do vocabulário, e vários dos padrões, vêm de trabalhos públicos sobre texto escrito por IA, entre eles o projeto [linguagem-simples](https://github.com/brolesi/linguagem-simples), de Fabio Brolesi (MIT), e os projetos que ele cita. O texto desta skill foi escrito para este kit.
