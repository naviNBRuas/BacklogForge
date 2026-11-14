# Roteiro do Vídeo de Demonstração

Duração alvo: **12–15 min**, uma gravação contínua. O enunciado exige (instruções 23–24): teste de sistema com **um cenário de sucesso para cada serviço**. A ordem abaixo segue os Épicos 1–9.

## 0. Preparação (antes de gravar)

**Ferramentas:** gravador de tela (OBS ou SimpleScreenRecorder), navegador com zoom em 125%, terminal com fonte grande. Feche notificações. Use duas janelas anônimas do navegador (uma para o usuário comum, outra para o admin), assim as sessões não se misturam.

**Ambiente limpo** (este é o diretório do repositório; o mesmo código vai para `ZIP/03-prototipo/`). Bash:

```bash
cd /caminho/para/BacklogForge
python3 -m venv .venv && source .venv/bin/activate      # fish: source .venv/bin/activate.fish
pip install -r requirements-dev.txt
rm -f instance/backlogforge.sqlite3                     # banco zerado para a demo
export SECRET_KEY="$(python3 -c 'import secrets; print(secrets.token_hex(32))')"
export ENCRYPTION_KEY="$(python3 -c 'from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())')"
export ADMIN_EMAIL="admin@example.com"
export ADMIN_PASSWORD="Admin#Demo2026"
```

Fish (seu shell de login) — equivalente:

```fish
cd /caminho/para/BacklogForge
python3 -m venv .venv; source .venv/bin/activate.fish
pip install -r requirements-dev.txt
rm -f instance/backlogforge.sqlite3
set -x SECRET_KEY (python3 -c 'import secrets; print(secrets.token_hex(32))')
set -x ENCRYPTION_KEY (python3 -c 'from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())')
set -x ADMIN_EMAIL admin@example.com
set -x ADMIN_PASSWORD 'Admin#Demo2026'
```

**Rodar os testes antes (mostrar no vídeo, ~30 s):**

```bash
pytest -q          # esperado: 25 passed
```

**Subir o sistema:**

```bash
flask --app run.py run        # http://127.0.0.1:5000
```

**Preparar uma aba/terminal extra** para a prova de criptografia (cena 9):

```bash
sqlite3 instance/backlogforge.sqlite3 "SELECT id, name, private_notes FROM projects;"
```

**Contas da demo:** usuário `ana@example.com` / `Senha#Demo2026` (criada ao vivo); admin `admin@example.com` / `Admin#Demo2026` (já criada pelo seed).

**Checklist:** barra de endereço visível; zoom legível; microfone testado; roteiro impresso ou em segundo monitor; `LEIA-ME.txt` com o link do vídeo depois de enviar.

## 1. Abertura (0:00–1:00) — falar

> "Olá, sou Navinchandry Bittencourt Ruas, matrícula 241034353. Este é o BacklogForge, trabalho prático de Engenharia de Software. É um sistema web para gestão de requisitos com histórias de usuário: projetos, product backlog, sprint backlogs, épicos, critérios de aceitação, story points, MoSCoW e RICE. Feito em Flask com SQLite. Vou demonstrar um cenário de sucesso para cada serviço, começando pelos testes automatizados."

Mostrar: terminal com `pytest -q` → 25 passed. Dizer: "25 testes cobrem autenticação, RBAC, CRUD, RICE, ordenação, criptografia e auditoria."

## 2. Cenários (cada um = um serviço)

| # | Serviço (US) | Ações no navegador | Falar |
|---|---|---|---|
| 1 | **Autenticação** (US-01–04) | Abrir `/projects/` sem login → redireciona ao login. Cadastrar-se (`ana@example.com`). Tentar cadastrar o mesmo e-mail (erro "Já existe uma conta com este e-mail."). Entrar. Mostrar e-mail no topo. Sair e entrar de novo. | "Senha armazenada com Argon2; rotas exigem login; CSRF em todo formulário." |
| 2 | **Projetos** (US-05–08) | Novo Projeto: nome "Loja Online", descrição, **Notas privadas** "senha do servidor: 1234". Ver na lista, abrir, editar nome. | "Ao criar o projeto, o Product Backlog é criado automaticamente — um por projeto." |
| 3 | **Product Backlog** (US-09–10) | Abrir o Product Backlog, escrever e salvar as Notas. | "Backlog único, garantido por UNIQUE no banco." |
| 4 | **Sprint Backlogs** (US-11–14) | Nova Sprint "Sprint 1" com datas; ver na lista do projeto; editar o nome. | "Vários sprints por projeto." |
| 5 | **Histórias** (US-15–19) | Nova História: Como `cliente`, eu quero `pagar com Pix`, para `finalizar a compra rápido`. Ver detalhe, editar, repetir para criar 3 histórias. Mover uma para "Sprint 1" (seção *Mover História*, campo *Mover para*) e voltar ao Product Backlog para mostrar que saiu. | "Formato Como/Eu quero/Para; uma história pertence a um backlog por vez." |
| 6 | **Épicos** (US-20–23) | Novo Épico "Pagamentos"; ver lista; na história, escolher o épico em *Estimativa e Prioridade* e salvar; abrir o épico e ver a história vinculada. | "Excluir épico só desvincula as histórias." |
| 7 | **Critérios de Aceitação** (US-24–27) | Na história: Novo Critério — Dado `um carrinho com itens`, Quando `escolho Pix`, Então `vejo o QR Code`. Listar, editar. | "Formato Dado/Quando/Então." |
| 8 | **Estimativa e Priorização** (US-28–32) | Story points 5, MoSCoW M (Must), Impact 3, RICE: Reach 1000, Confidence 80%, Effort 5 → mostrar **480.0** (1000×3×0,8/5). Repetir com valores diferentes em outra história. No Product Backlog clicar **RICE** e **MoSCoW**. | "Valores restritos ao enunciado, validados no servidor." |
| 9 | **RBAC, Auditoria, Segurança** (US-33–38) | (a) No terminal: `sqlite3 ...` → `private_notes` aparece como texto cifrado (`gAAAA...`), enquanto no site aparece legível. (b) Janela 2: logar como admin → **Admin** → Usuários, Projetos. (c) Log de Auditoria: filtrar por usuário, por ação e por **período** (De/Até). (d) Janela 1 (Ana): abrir `/admin/` → **403**. | "Criptografia Fernet em repouso; papéis user/admin verificados no servidor; log de quem fez o quê e quando." |
| 10 | **Exclusões** (opcional) | Excluir critério, história, épico, sprint (histórias voltam ao Product Backlog) e o projeto (cascata). | "Toda exclusão pede confirmação." |

## 3. Encerramento (último 1 min) — falar

> "Foram demonstrados autenticação, projetos, product backlog, sprints, histórias, épicos, critérios, estimativa e priorização, RBAC, auditoria e criptografia, mais os 25 testes automatizados. Todos os artefatos, o relatório IEEE e o código-fonte estão no repositório github.com/naviNBRuas/BacklogForge. Obrigado."

## 4. Dicas e armadilhas

- URLs úteis para mostrar na barra de endereço: `/projects/`, `/projects/1/backlogs/product`, `/projects/1/stories/1`, `/admin/audit-logs`.
- Os horários do log de auditoria estão em **UTC** (3 h à frente de Brasília); o filtro De/Até também usa a data UTC. Use o intervalo do dia de hoje e ele funciona.
- Na exclusão do projeto (cena 10) as histórias e critérios também são apagados (cascata verificada por teste automatizado).
- Rode a demo **uma vez antes** de gravar, depois apague o banco (`rm instance/backlogforge.sqlite3`) e reinicie o servidor.
- Se o `flask run` reclamar de `ENCRYPTION_KEY`/`SECRET_KEY`, as variáveis não foram exportadas no mesmo terminal.
- Se esquecer de mostrar algo, não regrave tudo: edite/corte, ou grave só o trecho.
- Mostre a barra de endereço em cada troca de tela, para provar que são páginas reais.
- Após gravar: envie (YouTube não listado ou Drive), teste o link em janela anônima e cole em `LEIA-ME.txt`.
