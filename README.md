# raid-bot

Bot de Discord para o jogo ROBRUN com um painel de emergência: ao clicar em **RAID**, quem está nas salas de voz da categoria é movido para a sala de RAID, e o cargo do time é marcado no chat.

## Estrutura

```
raidbot/
├── __main__.py      ponto de entrada
├── bot.py           cliente e registro dos componentes
├── config.py        variáveis de ambiente
├── commands/        comando /painel
├── services/        regra de movimentação e alerta
└── ui/              embed e botão
deploy/              unidade do systemd
```

## Permissões do bot

Escopos `bot` e `applications.commands`, com Ver canais, Enviar mensagens, Inserir links, Conectar, Mover membros e Mencionar todos.

## Executar

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env
set -a; . ./.env; set +a
.venv/bin/python -m raidbot
```

## Deploy

Com o projeto em `/opt/raidbot` e o usuário `raidbot` criado:

```bash
cp deploy/raidbot.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable --now raidbot
```

Depois, use `/painel` no canal de emergência.
