# BacklogForge

🇧🇷 [Leia em português](README_PT_BR.md)

BacklogForge is a web system for **agile requirements management**: projects, product backlogs, sprint backlogs, epics, user stories with acceptance criteria, story points, MoSCoW, and RICE. It is the practical assignment for the Software Engineering course (CIC0105) at the University of Brasília.

- **Mode**: individual. Author: Navinchandry Bittencourt Ruas (241034353).
- **Platform**: web (browser-based GUI).
- **Stack**: Python + Flask + Jinja2 (server-rendered) + SQLite. See [`docs/en/tech-stack.md`](docs/en/tech-stack.md) for the rationale.
- **Project management**: Kanban. See [`docs/en/kanban-board.md`](docs/en/kanban-board.md).

## Features

- Sign up, log in, and log out; every page requires authentication.
- CRUD for projects, the product backlog (one per project, created automatically), sprint backlogs, user stories, epics, and acceptance criteria.
- User stories in the **As a / I want / So that** format; acceptance criteria in the **Given / When / Then** format.
- Move stories between the product backlog and sprints; link stories to epics.
- Story points (0, 1, 2, 3, 5, 8, 13, 21, 34, 55), MoSCoW labels, and RICE inputs, with the score `(R × I × C) / E` calculated automatically.
- Sort a backlog by RICE score or MoSCoW priority.
- Role-based access control (User/Administrator), an administrator dashboard, and an audit log.
- Argon2 password hashing, CSRF protection, a strict Content Security Policy, secure cookies, and encryption at rest for sensitive fields.

## Status

All nine required artifacts are done, the prototype is implemented (38 user stories, 9 epics) and tested (20 automated tests), and the report is written. Only the demo video is left to record ([`docs/en/video-script.md`](docs/en/video-script.md)).

## Running Locally

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp env.sample .env   # then set SECRET_KEY, ENCRYPTION_KEY, ADMIN_EMAIL, ADMIN_PASSWORD
pytest               # 20 tests: auth, RBAC, CRUD, RICE, sorting, encryption
flask --app run.py run
```

Generate an `ENCRYPTION_KEY` with:

```bash
python3 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

The first run creates an administrator account from `ADMIN_EMAIL`/`ADMIN_PASSWORD` (see [`docs/en/infrastructure.md`](docs/en/infrastructure.md)).

## Documentation

Every deliverable exists in English and in Brazilian Portuguese (the course language, used for grading):

- [`docs/en/`](docs/en): English.
- [`docs/pt-BR/`](docs/pt-BR): Brazilian Portuguese (delivery version).
- [`docs/spec/`](docs/spec): the original assignment spec (pt-BR).
- [`report/`](report): the final report in IEEE format ([`main.tex`](report/main.tex) in English, [`main-pt-BR.tex`](report/main-pt-BR.tex) in Portuguese).

| # | Artifact | English | Português |
|---|---|---|---|
| 1 | Management process (Kanban board and cards) | [`kanban-board.md`](docs/en/kanban-board.md) | [`kanban-board.md`](docs/pt-BR/kanban-board.md) |
| 2 | Vision and scope | [`vision-and-scope.md`](docs/en/vision-and-scope.md) | [`vision-and-scope.md`](docs/pt-BR/vision-and-scope.md) |
| 3 | Non-functional requirements | [`non-functional-requirements.md`](docs/en/non-functional-requirements.md) | [`non-functional-requirements.md`](docs/pt-BR/non-functional-requirements.md) |
| 4 | User stories | [`user-stories.md`](docs/en/user-stories.md) | [`user-stories.md`](docs/pt-BR/user-stories.md) |
| 5 | Architecture notebook | [`architecture-notebook.md`](docs/en/architecture-notebook.md) | [`architecture-notebook.md`](docs/pt-BR/architecture-notebook.md) |
| 6 | User interface design (storyboards + wireframes) | [`ui-design.md`](docs/en/ui-design.md) | [`ui-design.md`](docs/pt-BR/ui-design.md) |
| 7 | Physical database design | [`database-design.md`](docs/en/database-design.md) | [`database-design.md`](docs/pt-BR/database-design.md) |
| 8 | Prototype + demo video script | [`app/`](app), [`video-script.md`](docs/en/video-script.md) | [`app/`](app), [`video-script.md`](docs/pt-BR/video-script.md) |
| 9 | Deployment infrastructure | [`infrastructure.md`](docs/en/infrastructure.md) | [`infrastructure.md`](docs/pt-BR/infrastructure.md) |
| — | Authorship | [`authorship.md`](docs/en/authorship.md) | [`autoria.md`](docs/pt-BR/autoria.md) |
| — | Tech stack | [`tech-stack.md`](docs/en/tech-stack.md) | [`tech-stack.md`](docs/pt-BR/tech-stack.md) |

## Building the PDFs and the Report

The assignment requires textual artifacts as PDF (Instruction 7). PDFs are build output and are not committed:

```bash
sudo apt-get install -y pandoc latexmk texlive-xetex texlive-latex-extra texlive-fonts-recommended texlive-lang-portuguese
python3 scripts/build_pdfs.py            # dist/pdf/pt-BR/*.pdf and dist/pdf/en/*.pdf
cd report && latexmk -pdf main.tex main-pt-BR.tex
```

## Repository Structure

- `app/`: the Flask application (one Blueprint per area: `auth`, `projects`, `backlogs`, `stories`, `epics`, `criteria`, `admin`), models, templates, and static files.
- `tests/`: the `pytest` suite.
- `docs/`: the deliverables in English and Portuguese, plus the assignment spec.
- `report/`: the final report (LaTeX, IEEE format) and its figures.
- `scripts/`: the PDF build script.

## License

[MIT](LICENSE)
