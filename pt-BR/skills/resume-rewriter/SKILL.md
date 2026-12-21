---
name: resume-rewriter
description: Adapta o currículo a uma vaga específica, usa as palavras-chave da vaga só onde são verdade, testa em ATS, passa por revisão de recrutador sênior e lista cada mudança. Use quando a pessoa pedir para ajustar, adaptar ou criar currículo para uma vaga.
---

# Resume Rewriter

**Antes de tudo, leia `job-search/RULES.md` e `job-search/profile/PROFILE.md`.** As regras da pessoa prevalecem. Nunca invente: os fatos vêm do PROFILE.md e dos currículos existentes em `job-search/cv/`.

## 1. Escolher a base
Se o `cv/README.md` ainda for uma tabela em branco, use o currículo que a pessoa entregar ou monte um a partir do `PROFILE.md`. Senão, pela área da vaga, escolha a versão existente mais próxima (tabela em `job-search/cv/README.md`). Se nenhuma servir, crie uma nova copiando a mais próxima. Nome do arquivo: `Nome-Sobrenome-<Cargo>[-idioma].pdf` (ou o padrão que a pessoa já usa).

## 2. Palavras-chave
Da vaga, levante:
- Hard skills, ferramentas e plataformas
- Termos do setor
- Verbos de ação e linguagem de competências
- As 5 palavras-chave mais prováveis no filtro de ATS

## 3. Comparação com a base
Liste:
- Palavras-chave que faltam e que a pessoa **tem** fato para sustentar
- Palavras-chave que faltam e que ela **não** tem (viram pergunta, nunca texto)
- Palavras-chave presentes, mas no lugar errado
- Tópicos vagos demais para casar com qualquer coisa

## 4. Reescrita
- Use a linguagem da vaga onde for verdade.
- Palavras-chave da vaga entram numa seção **Competências**, não enfiadas nos tópicos de experiência (salvo se o `RULES.md` disser outra coisa).
- Cada tópico começa com verbo de ação no passado e, se houver, um resultado real. Sem número real, escreva `[ADICIONAR NÚMERO]` e pergunte.
- Reordene os tópicos de cada cargo para o mais relevante vir primeiro.
- Resumo de até 3 linhas voltado à vaga. Não abra com tempo de experiência e evite frases vazias ("profissional orientada a resultados").
- Mantenha datas, empresas e cargos como nas fontes. Exceção só se o `RULES.md` permitir enquadrar o cargo pela área.
- Layout padrão (mude no `RULES.md`): 1 página, ordem cronológica inversa, datas ao lado do cargo, uma coluna, sem texto em imagem, uma fonte segura para ATS (Arial por padrão; Calibri, Times New Roman, Helvetica, Georgia, Verdana, Cambria, Garamond ou Tahoma também são bem lidas; siga a fonte do `RULES.md` se estiver definida). Preencha a página para ler com folga: não aperte a fonte; corte texto.

## 5. Gerar e checar
1. Gere o arquivo no formato que a pessoa usa (HTML para PDF, DOCX ou LaTeX). Se houver script de build em `job-search/cv/`, rode. Se não houver, escreva um HTML simples de uma coluna e gere o PDF com `python -I scripts/html_to_pdf.py cv.html cv.pdf` (precisa de `pip install pymupdf`).
2. Confira o número de páginas.
3. Rode o teste de ATS (precisa de `pip install pymupdf pypdf pdfminer.six` para usar os três leitores; com menos, diga isso): `python -I scripts/ats_check.py <arquivo.pdf> --keywords "kw1,kw2,..."`. Ele lê o PDF com três bibliotecas e mostra quais palavras-chave são encontradas e se a ordem do texto faz sentido.
4. Peça ao agente **senior-recruiter** (se não houver subagentes, leia o `senior-recruiter.md` e revise você mesmo nesse papel) que revise o currículo contra a vaga (ele não edita arquivos). Para vaga internacional, peça experiência de recrutamento naquele país.
5. Aplique só as correções que se apoiam em fatos confirmados. Rode o ATS de novo.

## 6. Entrega
1. Caminho do arquivo gerado.
2. **MUDANÇAS**: Original → Novo (motivo).
3. Lista de `[ADICIONAR NÚMERO]` e perguntas pendentes.
4. Resultado do ATS e o que o recrutador apontou.
5. "Aviso", se alguma regra da pessoa atrapalhar esta vaga (o que a regra diz, o que você recomenda, por quê). Quem decide é a pessoa.

## Convenções por país (ajuste no RULES.md)
- Brasil: foto é opcional; linha de disponibilidade opcional.
- Reino Unido: chama-se "CV"; sem foto, data de nascimento, estado civil ou documento; diga o direito de trabalho ou a necessidade de patrocínio no cabeçalho; duas páginas é normal.
- EUA/Canadá: "resume"; sem foto nem dados pessoais; 1 página no início de carreira.
- Outros países: confira a convenção local antes de incluir dados pessoais.

## Convenções comuns (todas as skills)
- **Arquivos:** `job-search/RULES.md`, `job-search/profile/PROFILE.md`, `job-search/SALARIES.md`, `job-search/cv/`, `job-search/board/`. Os caminhos são relativos à pasta de trabalho em que o Claude Code foi aberto.
- **`{{campos em branco}}`:** só as seções 1 a 3 do `PROFILE.md` bloqueiam o trabalho. Nos outros arquivos, ignore o item em branco, diga o que falta e pergunte uma vez se isso muda o resultado. Um `SALARIES.md` que ainda tem `{{...}}` conta como vazio. Se o idioma da pessoa não estiver definido, responda no idioma da mensagem dela.
- **O `PROFILE.md` vale mais** que qualquer currículo, texto de LinkedIn ou rascunho. Aponte toda afirmação deles que o `PROFILE.md` contradiga e nunca copie essa afirmação para texto novo.
- **Anos de experiência:** conte só os anos na função da vaga. Faltar pouco (por exemplo 2,5 de 3+ anos) é limite, não eliminatório: diga isso, use datas exatas, nunca arredonde para cima e cite a experiência vizinha à parte.
- **Sem permissão de escrita?** Se a execução for só leitura, devolva o texto da linha do painel ou do arquivo em vez de gravar.
- **Última passada de escrita (opcional).** Se a skill `sem-cara-de-ia` estiver instalada, rode-a no resumo e nos tópicos finais em modo leve, antes de gerar o PDF. Ela não pode mudar fato, número, data nem cargo, e o `RULES.md` e o `PROFILE.md` valem mais que ela. Veja `docs/writing-skill.md`.
