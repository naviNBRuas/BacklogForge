# BacklogForge

🇺🇸 [Read in English](README.md)

O BacklogForge é um sistema web de **gestão ágil de requisitos**: projetos, product backlogs, sprint backlogs, épicos, histórias de usuário com critérios de aceitação, story points, MoSCoW e RICE. É o trabalho prático da disciplina Engenharia de Software (CIC0105) da Universidade de Brasília.

- **Modalidade**: individual. Autor: Navinchandry Bittencourt Ruas (241034353).
- **Plataforma**: web (interface gráfica no navegador).
- **Stack**: Python + Flask + Jinja2 (renderizado no servidor) + SQLite. A justificativa está em [`docs/pt-BR/tech-stack.md`](docs/pt-BR/tech-stack.md).
- **Gerenciamento do projeto**: Kanban. Ver [`docs/pt-BR/kanban-board.md`](docs/pt-BR/kanban-board.md).

## Funcionalidades

- Cadastro, login e logout; todas as páginas exigem autenticação.
- CRUD de projetos, product backlog (um por projeto, criado automaticamente), sprint backlogs, histórias de usuário, épicos e critérios de aceitação.
- Histórias no formato **Como / Eu quero / Para**; critérios de aceitação no formato **Dado / Quando / Então**.
- Movimentação de histórias entre o product backlog e as sprints; vínculo de histórias a épicos.
- Story points (0, 1, 2, 3, 5, 8, 13, 21, 34, 55), etiquetas MoSCoW e critérios RICE, com a pontuação `(R × I × C) / E` calculada automaticamente.
- Ordenação de um backlog pela pontuação RICE ou pela prioridade MoSCoW.
- Controle de acesso por papéis (Usuário/Administrador), painel do administrador e log de auditoria.
- Hash de senhas com Argon2, proteção contra CSRF, Content Security Policy restritiva, cookies seguros e criptografia em repouso para campos sensíveis.

## Situação

Os nove artefatos exigidos estão concluídos, o protótipo está implementado (38 histórias de usuário, 9 épicos) e testado (20 testes automatizados), e o relatório está escrito. Falta apenas gravar o vídeo de demonstração ([`docs/pt-BR/video-script.md`](docs/pt-BR/video-script.md)).

## Execução Local

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp env.sample .env   # depois defina SECRET_KEY, ENCRYPTION_KEY, ADMIN_EMAIL, ADMIN_PASSWORD
pytest               # 20 testes: autenticação, RBAC, CRUD, RICE, ordenação, criptografia
flask --app run.py run
```

Para gerar uma `ENCRYPTION_KEY`:

```bash
python3 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

A primeira execução cria uma conta de administrador a partir de `ADMIN_EMAIL`/`ADMIN_PASSWORD` (ver [`docs/pt-BR/infrastructure.md`](docs/pt-BR/infrastructure.md)).

## Documentação

Todos os entregáveis existem em português (idioma da disciplina, usado na avaliação) e em inglês:

- [`docs/pt-BR/`](docs/pt-BR): português (versão de entrega).
- [`docs/en/`](docs/en): inglês.
- [`docs/spec/`](docs/spec): o enunciado original do trabalho.
- [`report/`](report): o relatório final no formato IEEE ([`main-pt-BR.tex`](report/main-pt-BR.tex) em português, [`main.tex`](report/main.tex) em inglês).

| # | Artefato | Português | English |
|---|---|---|---|
| 1 | Processo de gerenciamento (quadro e cartões Kanban) | [`kanban-board.md`](docs/pt-BR/kanban-board.md) | [`kanban-board.md`](docs/en/kanban-board.md) |
| 2 | Visão e escopo | [`vision-and-scope.md`](docs/pt-BR/vision-and-scope.md) | [`vision-and-scope.md`](docs/en/vision-and-scope.md) |
| 3 | Requisitos não funcionais | [`non-functional-requirements.md`](docs/pt-BR/non-functional-requirements.md) | [`non-functional-requirements.md`](docs/en/non-functional-requirements.md) |
| 4 | Histórias de usuário | [`user-stories.md`](docs/pt-BR/user-stories.md) | [`user-stories.md`](docs/en/user-stories.md) |
| 5 | Architecture notebook | [`architecture-notebook.md`](docs/pt-BR/architecture-notebook.md) | [`architecture-notebook.md`](docs/en/architecture-notebook.md) |
| 6 | Projeto de interface (storyboards + wireframes) | [`ui-design.md`](docs/pt-BR/ui-design.md) | [`ui-design.md`](docs/en/ui-design.md) |
| 7 | Projeto físico de banco de dados | [`database-design.md`](docs/pt-BR/database-design.md) | [`database-design.md`](docs/en/database-design.md) |
| 8 | Protótipo + roteiro do vídeo | [`app/`](app), [`video-script.md`](docs/pt-BR/video-script.md) | [`app/`](app), [`video-script.md`](docs/en/video-script.md) |
| 9 | Infraestrutura de implantação | [`infrastructure.md`](docs/pt-BR/infrastructure.md) | [`infrastructure.md`](docs/en/infrastructure.md) |
| — | Autoria | [`autoria.md`](docs/pt-BR/autoria.md) | [`authorship.md`](docs/en/authorship.md) |
| — | Stack tecnológica | [`tech-stack.md`](docs/pt-BR/tech-stack.md) | [`tech-stack.md`](docs/en/tech-stack.md) |

## Gerando os PDFs e o Relatório

O enunciado exige os documentos textuais em PDF (Instrução 7). Os PDFs são gerados e não são versionados:

```bash
sudo apt-get install -y pandoc latexmk texlive-xetex texlive-latex-extra texlive-fonts-recommended texlive-lang-portuguese
python3 scripts/build_pdfs.py            # dist/pdf/pt-BR/*.pdf e dist/pdf/en/*.pdf
cd report && latexmk -pdf main.tex main-pt-BR.tex
```

## Estrutura do Repositório

- `app/`: a aplicação Flask (um Blueprint por área: `auth`, `projects`, `backlogs`, `stories`, `epics`, `criteria`, `admin`), modelos, templates e arquivos estáticos.
- `tests/`: a suíte `pytest`.
- `docs/`: os entregáveis em português e inglês, além do enunciado.
- `report/`: o relatório final (LaTeX, formato IEEE) e suas figuras.
- `scripts/`: o script de geração dos PDFs.

## Licença

[MIT](LICENSE)
