# Busca diária no horário que você escolher

O scout pode rodar agendado. Você só escolhe o horário (e os dias).

## Opção A: peça ao Claude Code para agendar (recomendada)
No app desktop do Claude Code, na sua pasta de trabalho, diga:

> Crie uma tarefa agendada chamada `busca-diaria-de-vagas`, todo dia útil às **{{HH:MM}}**, com o prompt de `job-search/daily-job-search.prompt.md`.

O Claude cria a tarefa com a ferramenta de agendamento. Depois você pode dizer "mude para 08:30", "rode agora" ou "pause". A tarefa roda só com o app aberto e o computador ligado; se perder uma rodada, diga "rode a busca-diaria-de-vagas agora".

## Opção B: agendador do sistema operacional com a CLI
Rode o prompt em modo não interativo a partir da sua pasta de trabalho.

macOS / Linux (`crontab -e`, dias úteis às 09:00):
```bash
0 9 * * 1-5 cd ~/busca-de-vagas && claude -p "$(cat job-search/daily-job-search.prompt.md)" >> job-search/board/daily.log 2>&1
```
Windows (Agendador de Tarefas, gatilho diário, ação "Iniciar um programa"):
```
Programa: powershell.exe
Argumentos: -NoProfile -Command "cd C:\caminho\para\busca-de-vagas; claude -p (Get-Content job-search\daily-job-search.prompt.md -Raw)"
```
Execuções não interativas precisam das permissões pré-aprovadas para as ferramentas que o scout usa; veja a documentação do Claude Code sobre permissões e teste uma vez à mão antes.

## Opção C: tarefa agendada na nuvem
Se o seu plano tem tarefas agendadas na nuvem (`/schedule`), o mesmo prompt serve, mas uma sessão na nuvem não lê arquivos locais; então use `mode: artifact` e ponha o perfil e as regras no prompt da tarefa ou em um repositório.

## Regras da rodada diária
- Ela só **lê e pesquisa**. Nunca se inscreve, preenche formulário, cria conta ou envia mensagem.
- Grava só vagas **novas** no painel (nunca edita linhas `applied`) e depois roda o `board-reviewer`.
- Dia sem novidade vale: "nenhuma vaga nova hoje" mais as contagens e a revisão é um relatório válido.
- Confira alguns links você mesmo de vez em quando; as fontes quebram.
