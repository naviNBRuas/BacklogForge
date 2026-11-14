# BacklogForge

[English](README.md) | Português

O BacklogForge é um sistema web de gestão ágil de requisitos, desenvolvido como trabalho prático individual da disciplina CIC0105 — Engenharia de Software da Universidade de Brasília. Ele demonstra:

- projetos com product backlog criado automaticamente e quantos sprint backlogs forem necessários
- épicos e histórias de usuário no formato **Como / Eu quero / Para**
- critérios de aceitação no formato **Dado / Quando / Então**
- estimativa com story points, etiquetas MoSCoW e RICE, com a pontuação `(R × I × C) / E` calculada automaticamente
- ordenação do backlog pela pontuação RICE ou pela prioridade MoSCoW
- controle de acesso por papéis (Usuário / Administrador), painel do administrador e log de auditoria
- hash de senhas com Argon2, proteção contra CSRF, Content Security Policy restritiva e criptografia em repouso

## Objetivos do trabalho atendidos

- os nove artefatos exigidos, cada um em português (idioma de entrega) e em inglês
- gerenciamento do projeto com Kanban, do backlog à conclusão
- visão e escopo, requisitos não funcionais e 38 histórias de usuário agrupadas em 9 épicos
- architecture notebook, projeto de interface (storyboards e wireframes) e projeto físico de banco de dados
- protótipo funcional que cobre todas as histórias de usuário, com 25 testes automatizados
- descrição da infraestrutura de implantação e roteiro do vídeo de demonstração
- documentos textuais exportados em PDF (Instrução 7) e relatório final no formato IEEE

## Stack tecnológica

- Python 3 e Flask (um Blueprint por área)
- templates Jinja2 renderizados no servidor, CSS e JavaScript puros
- SQLite via Flask-SQLAlchemy
- Flask-Login, Flask-WTF e Flask-Talisman
- `argon2-cffi` e `cryptography` (Fernet)
- `pytest`
- Pandoc e LaTeX (`IEEEtran`) para os PDFs e o relatório (opcional)

A justificativa de cada escolha está em [`docs/pt-BR/tech-stack.md`](docs/pt-BR/tech-stack.md).

## Início rápido

1. Crie um ambiente virtual e instale as dependências.
1. Copie `env.sample` para `.env` e preencha as chaves.
1. Rode os testes.
1. Inicie o servidor e entre com o administrador criado na primeira execução.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp env.sample .env
pytest
flask --app run.py run    # http://127.0.0.1:5000
```

## Reprodutibilidade (passo a passo)

Pré-requisitos:

- Python 3.9 ou mais recente
- `pip` e `venv`
- Pandoc, `latexmk` e TeX Live com XeLaTeX (apenas para os PDFs e o relatório)

1. Clone o repositório e instale as dependências:

```bash
git clone https://github.com/naviNBRuas/BacklogForge.git
cd BacklogForge
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
```

1. Crie o arquivo de configuração e gere uma chave de criptografia:

```bash
cp env.sample .env
python3 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

Cole a chave em `ENCRYPTION_KEY` e defina `SECRET_KEY`, `ADMIN_EMAIL` e `ADMIN_PASSWORD`.

1. Rode a suíte de testes (25 testes):

```bash
pytest
```

1. Inicie a aplicação:

```bash
flask --app run.py run
```

Acesse <http://127.0.0.1:5000>. Na primeira execução a conta de administrador é criada a partir de `ADMIN_EMAIL` e `ADMIN_PASSWORD`; os demais usuários se cadastram pela tela de login.

1. Gere os PDFs dos entregáveis (nos dois idiomas):

```bash
sudo apt-get install -y pandoc latexmk texlive-xetex texlive-latex-extra texlive-fonts-recommended texlive-lang-portuguese
python3 scripts/build_pdfs.py
# dist/pdf/pt-BR/*.pdf e dist/pdf/en/*.pdf
```

1. Gere o relatório final:

```bash
cd report && latexmk -pdf main.tex main-pt-BR.tex
# report/main.pdf (inglês) e report/main-pt-BR.pdf (português)
```

## Comandos

- `pip install -r requirements-dev.txt`
- `pytest`
- `flask --app run.py run`
- `python3 scripts/build_pdfs.py`
- `cd report && latexmk -pdf main.tex main-pt-BR.tex`

## Configuração

As configurações são lidas do `.env` (ver [`env.sample`](env.sample)):

| Variável | Padrão | Finalidade |
|----------|--------|------------|
| `SECRET_KEY` | valor inseguro de desenvolvimento | assinatura da sessão; a aplicação não inicia com o padrão fora do modo debug |
| `ENCRYPTION_KEY` | nenhum | chave Fernet dos campos criptografados; obrigatória fora do modo debug |
| `DATABASE_URL` | `sqlite:///backlogforge.sqlite3` | URL do banco no SQLAlchemy |
| `ADMIN_EMAIL` / `ADMIN_PASSWORD` | nenhum | conta de administrador criada na primeira execução |
| `FORCE_HTTPS` | `false` | redireciona HTTP para HTTPS (ative atrás de TLS) |
| `FLASK_DEBUG` | `false` | modo debug; também gera uma `ENCRYPTION_KEY` descartável se nenhuma for definida |

As notas de implantação estão em [`docs/pt-BR/infrastructure.md`](docs/pt-BR/infrastructure.md).

## Testes

`pytest` executa 25 testes sobre um banco SQLite em memória:

| Arquivo | Testes | O que é verificado |
|---------|-------:|--------------------|
| `test_flow.py` | 9 | hash da senha no cadastro, falhas de login auditadas, redirecionamento para o login, criação do product backlog, isolamento de projetos entre usuários, ciclo de vida completo de uma história, painel restrito ao administrador, exclusão do projeto em cascata (histórias e critérios) |
| `test_sorting.py` | 4 | ordenação por RICE e MoSCoW, ordem original sem ordenação e o endpoint de ordenação |
| `test_security_fixes.py` | 3 | a criação do administrador nunca promove uma conta existente, `SECRET_KEY` insegura rejeitada, mesmo caminho de login para e-mail desconhecido e senha errada |
| `test_rice.py` | 2 | pontuação RICE e rejeição de esforço zero |
| `test_crypto.py` | 1 | ida e volta de um campo criptografado |
| `test_audit_and_encryption.py` | 4 | notas privadas cifradas no arquivo SQLite, filtro de período da auditoria, falha de login auditada com o e-mail tentado, admin barrado em projetos alheios |
| `test_estimate_form.py` | 1 | impacto RICE pré-selecionado ao editar uma estimativa |
| `test_pages_render.py` | 1 | páginas principais renderizam sob a Content Security Policy |

## Documentação

Todos os entregáveis existem em português ([`docs/pt-BR/`](docs/pt-BR)), a versão entregue para avaliação, e em inglês ([`docs/en/`](docs/en)):

| # | Artefato | Português | English |
|---|----------|-----------|---------|
| 1 | Processo de gerenciamento (quadro e cartões Kanban) | [`kanban-board.md`](docs/pt-BR/kanban-board.md) | [`kanban-board.md`](docs/en/kanban-board.md) |
| 2 | Visão e escopo | [`vision-and-scope.md`](docs/pt-BR/vision-and-scope.md) | [`vision-and-scope.md`](docs/en/vision-and-scope.md) |
| 3 | Requisitos não funcionais | [`non-functional-requirements.md`](docs/pt-BR/non-functional-requirements.md) | [`non-functional-requirements.md`](docs/en/non-functional-requirements.md) |
| 4 | Histórias de usuário | [`user-stories.md`](docs/pt-BR/user-stories.md) | [`user-stories.md`](docs/en/user-stories.md) |
| 5 | Architecture notebook | [`architecture-notebook.md`](docs/pt-BR/architecture-notebook.md) | [`architecture-notebook.md`](docs/en/architecture-notebook.md) |
| 6 | Projeto de interface (storyboards e wireframes) | [`ui-design.md`](docs/pt-BR/ui-design.md) | [`ui-design.md`](docs/en/ui-design.md) |
| 7 | Projeto físico de banco de dados | [`database-design.md`](docs/pt-BR/database-design.md) | [`database-design.md`](docs/en/database-design.md) |
| 8 | Protótipo e roteiro do vídeo | [`app/`](app), [`video-script.md`](docs/pt-BR/video-script.md) | [`app/`](app), [`video-script.md`](docs/en/video-script.md) |
| 9 | Infraestrutura de implantação | [`infrastructure.md`](docs/pt-BR/infrastructure.md) | [`infrastructure.md`](docs/en/infrastructure.md) |
| — | Autoria | [`autoria.md`](docs/pt-BR/autoria.md) | [`authorship.md`](docs/en/authorship.md) |
| — | Stack tecnológica | [`tech-stack.md`](docs/pt-BR/tech-stack.md) | [`tech-stack.md`](docs/en/tech-stack.md) |

O vídeo de demonstração é gravado a partir do roteiro do artefato 8.

## Estrutura do repositório

- `app/` — aplicação Flask: Blueprints (`auth`, `projects`, `backlogs`, `stories`, `epics`, `criteria`, `admin`), modelos, RICE, criptografia, auditoria, templates e arquivos estáticos
- `tests/` — suíte `pytest`
- `docs/` — entregáveis em `pt-BR/` e `en/`, diagramas em `assets/` e o enunciado original em `spec/`
- `report/` — relatório IEEE em LaTeX em inglês (`main.tex`) e português (`main-pt-BR.tex`), com suas figuras
- `scripts/` — script de geração dos PDFs
- `config.py`, `run.py` — configuração e ponto de entrada

## Relatório

O relatório segue o formato de conferência IEEE com o template da UnB. A versão em inglês é `report/main.tex` e a tradução em português, entregue à disciplina, é `report/main-pt-BR.tex`. Os PDFs compilados (relatório e `dist/pdf/`) são gerados no build e não são versionados.

## Autor

Navinchandry Bittencourt Ruas (241034353). Ver [`docs/pt-BR/autoria.md`](docs/pt-BR/autoria.md).

## Licença

Os arquivos deste projeto são fornecidos nos termos do arquivo [`LICENSE`](LICENSE) incluído (MIT).
