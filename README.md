# BacklogForge

English | [Português](README_PT_BR.md)

BacklogForge is a web system for agile requirements management, built as the individual practical assignment for CIC0105 — Software Engineering at the University of Brasília. It demonstrates:

- projects with an automatically created product backlog and any number of sprint backlogs
- epics and user stories in the **As a / I want / So that** format
- acceptance criteria in the **Given / When / Then** format
- estimation with story points, MoSCoW labels and RICE, with the score `(R × I × C) / E` computed automatically
- backlog sorting by RICE score or MoSCoW priority
- role-based access control (User / Administrator), an administrator dashboard and an audit log
- Argon2 password hashing, CSRF protection, a strict Content Security Policy and encryption at rest

## Project goals covered

- all nine required artifacts, each in English and Brazilian Portuguese (the delivery language)
- project management with Kanban, from backlog to done
- vision and scope, non-functional requirements and 38 user stories grouped into 9 epics
- architecture notebook, UI design (storyboards and wireframes) and physical database design
- a working prototype covering every user story, with 20 automated tests
- deployment infrastructure description and a demo video script
- textual artifacts exported as PDF (Instruction 7) and a final report in IEEE format

## Tech stack

- Python 3 and Flask (one Blueprint per area)
- Jinja2 server-rendered templates, plain CSS and JavaScript
- SQLite through Flask-SQLAlchemy
- Flask-Login, Flask-WTF and Flask-Talisman
- `argon2-cffi` and `cryptography` (Fernet)
- `pytest`
- Pandoc and LaTeX (`IEEEtran`) for the PDFs and the report (optional)

The rationale for each choice is in [`docs/en/tech-stack.md`](docs/en/tech-stack.md).

## Quick start

1. Create a virtual environment and install the dependencies.
1. Copy `env.sample` to `.env` and fill in the keys.
1. Run the tests.
1. Start the server and log in as the seeded administrator.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp env.sample .env
pytest
flask --app run.py run    # http://127.0.0.1:5000
```

## Reproducibility (step-by-step)

Prerequisites:

- Python 3.9 or newer
- `pip` and `venv`
- Pandoc, `latexmk` and TeX Live with XeLaTeX (only for the PDFs and the report)

1. Clone the repository and install the dependencies:

```bash
git clone https://github.com/naviNBRuas/BacklogForge.git
cd BacklogForge
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
```

1. Create the configuration file and generate an encryption key:

```bash
cp env.sample .env
python3 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

Paste the key into `ENCRYPTION_KEY` and set `SECRET_KEY`, `ADMIN_EMAIL` and `ADMIN_PASSWORD`.

1. Run the test suite (25 tests):

```bash
pytest
```

1. Start the application:

```bash
flask --app run.py run
```

Open <http://127.0.0.1:5000>. On the first run the administrator account is created from `ADMIN_EMAIL` and `ADMIN_PASSWORD`; other users sign up from the login page.

1. Build the deliverable PDFs (both languages):

```bash
sudo apt-get install -y pandoc latexmk texlive-xetex texlive-latex-extra texlive-fonts-recommended texlive-lang-portuguese
python3 scripts/build_pdfs.py
# dist/pdf/pt-BR/*.pdf and dist/pdf/en/*.pdf
```

1. Build the final report:

```bash
cd report && latexmk -pdf main.tex main-pt-BR.tex
# report/main.pdf (English) and report/main-pt-BR.pdf (Portuguese)
```

## Commands

- `pip install -r requirements-dev.txt`
- `pytest`
- `flask --app run.py run`
- `python3 scripts/build_pdfs.py`
- `cd report && latexmk -pdf main.tex main-pt-BR.tex`

## Configuration

Settings are read from `.env` (see [`env.sample`](env.sample)):

| Variable | Default | Purpose |
|----------|---------|---------|
| `SECRET_KEY` | insecure dev value | session signing; the app refuses to start with the default outside debug mode |
| `ENCRYPTION_KEY` | none | Fernet key for encrypted fields; required outside debug mode |
| `DATABASE_URL` | `sqlite:///backlogforge.sqlite3` | SQLAlchemy database URL |
| `ADMIN_EMAIL` / `ADMIN_PASSWORD` | none | administrator account seeded on the first run |
| `FORCE_HTTPS` | `false` | redirect HTTP to HTTPS (enable behind TLS) |
| `FLASK_DEBUG` | `false` | debug mode; also generates a throwaway `ENCRYPTION_KEY` if none is set |

Deployment notes are in [`docs/en/infrastructure.md`](docs/en/infrastructure.md).

## Testing

`pytest` runs 25 tests against an in-memory SQLite database:

| File | Tests | What is checked |
|------|------:|-----------------|
| `test_flow.py` | 9 | sign-up hashing, audited login failures, login redirects, product backlog creation, project isolation between users, the full story lifecycle, admin-only dashboard, project deletion cascading to stories and criteria |
| `test_sorting.py` | 4 | RICE and MoSCoW ordering, unsorted fallback and the sort endpoint |
| `test_security_fixes.py` | 3 | admin seeding never promotes an existing account, insecure `SECRET_KEY` rejected, uniform login path for unknown e-mail and wrong password |
| `test_rice.py` | 2 | RICE score and zero-effort rejection |
| `test_crypto.py` | 1 | encrypted field round trip |
| `test_audit_and_encryption.py` | 4 | private project notes encrypted in the SQLite file, audit-log period filter, failed-login audit with attempted e-mail, admin barred from other users' projects |
| `test_estimate_form.py` | 1 | RICE impact preselected when editing an estimate |
| `test_pages_render.py` | 1 | key pages render under the Content Security Policy |

## Documentation

Every deliverable exists in English ([`docs/en/`](docs/en)) and in Brazilian Portuguese ([`docs/pt-BR/`](docs/pt-BR)), the version submitted for grading:

| # | Artifact | English | Português |
|---|----------|---------|-----------|
| 1 | Management process (Kanban board and cards) | [`kanban-board.md`](docs/en/kanban-board.md) | [`kanban-board.md`](docs/pt-BR/kanban-board.md) |
| 2 | Vision and scope | [`vision-and-scope.md`](docs/en/vision-and-scope.md) | [`vision-and-scope.md`](docs/pt-BR/vision-and-scope.md) |
| 3 | Non-functional requirements | [`non-functional-requirements.md`](docs/en/non-functional-requirements.md) | [`non-functional-requirements.md`](docs/pt-BR/non-functional-requirements.md) |
| 4 | User stories | [`user-stories.md`](docs/en/user-stories.md) | [`user-stories.md`](docs/pt-BR/user-stories.md) |
| 5 | Architecture notebook | [`architecture-notebook.md`](docs/en/architecture-notebook.md) | [`architecture-notebook.md`](docs/pt-BR/architecture-notebook.md) |
| 6 | User interface design (storyboards and wireframes) | [`ui-design.md`](docs/en/ui-design.md) | [`ui-design.md`](docs/pt-BR/ui-design.md) |
| 7 | Physical database design | [`database-design.md`](docs/en/database-design.md) | [`database-design.md`](docs/pt-BR/database-design.md) |
| 8 | Prototype and demo video script | [`app/`](app), [`video-script.md`](docs/en/video-script.md) | [`app/`](app), [`video-script.md`](docs/pt-BR/video-script.md) |
| 9 | Deployment infrastructure | [`infrastructure.md`](docs/en/infrastructure.md) | [`infrastructure.md`](docs/pt-BR/infrastructure.md) |
| — | Authorship | [`authorship.md`](docs/en/authorship.md) | [`autoria.md`](docs/pt-BR/autoria.md) |
| — | Tech stack | [`tech-stack.md`](docs/en/tech-stack.md) | [`tech-stack.md`](docs/pt-BR/tech-stack.md) |

The demo video is recorded from the script in artifact 8.

## Repository layout

- `app/` — Flask application: Blueprints (`auth`, `projects`, `backlogs`, `stories`, `epics`, `criteria`, `admin`), models, RICE, encryption, audit, templates and static files
- `tests/` — `pytest` suite
- `docs/` — deliverables in `en/` and `pt-BR/`, diagrams in `assets/` and the original assignment in `spec/`
- `report/` — IEEE LaTeX report in English (`main.tex`) and Portuguese (`main-pt-BR.tex`) with its figures
- `scripts/` — PDF build script
- `config.py`, `run.py` — configuration and entry point

## Report

The report follows the IEEE conference format with the UnB template. The English version is `report/main.tex` and its Portuguese translation, submitted to the course, is `report/main-pt-BR.tex`. Compiled PDFs (report and `dist/pdf/`) are build outputs and are not versioned.

## Author

Navinchandry Bittencourt Ruas (241034353). See [`docs/en/authorship.md`](docs/en/authorship.md).

## License

Files of this project are provided under the terms of the included [`LICENSE`](LICENSE) file (MIT).
