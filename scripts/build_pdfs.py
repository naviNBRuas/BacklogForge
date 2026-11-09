#!/usr/bin/env python3
"""Converts the delivery docs (docs/<lang>/*.md) to PDF via pandoc + xelatex.

Usage:
    python3 scripts/build_pdfs.py            # both languages
    python3 scripts/build_pdfs.py pt-BR      # only Portuguese (delivery version)
    python3 scripts/build_pdfs.py en         # only English

Output: dist/pdf/<lang>/NN-<name>.pdf, numbered in the assignment's artifact
order so the delivery ZIP reads in the same order as the spec.

Mermaid code fences are swapped for the pre-rendered PNG in docs/assets/,
since pandoc/LaTeX can't render mermaid directly.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER = ROOT / "scripts" / "pandoc-header.tex"

# (source file, output name, title) in assignment artifact order.
DOCS = {
    "pt-BR": [
        ("kanban-board.md", "01-processo-de-gerenciamento-kanban", "Quadro Kanban"),
        ("vision-and-scope.md", "02-visao-e-escopo", "Visão e Escopo"),
        ("non-functional-requirements.md", "03-requisitos-nao-funcionais", "Requisitos Não Funcionais"),
        ("user-stories.md", "04-historias-de-usuario", "Histórias de Usuário"),
        ("architecture-notebook.md", "05-architecture-notebook", "Architecture Notebook"),
        ("ui-design.md", "06-projeto-de-interface", "Projeto de Interface"),
        ("database-design.md", "07-projeto-fisico-de-banco-de-dados", "Projeto Físico de Banco de Dados"),
        ("video-script.md", "08-roteiro-do-video-de-demonstracao", "Roteiro do Vídeo de Demonstração"),
        ("infrastructure.md", "09-infraestrutura-de-implantacao", "Infraestrutura de Implantação"),
        ("autoria.md", "10-autoria", "Autoria"),
        ("tech-stack.md", "11-stack-tecnologica", "Stack Tecnológica"),
    ],
    "en": [
        ("kanban-board.md", "01-management-process-kanban", "Kanban Board"),
        ("vision-and-scope.md", "02-vision-and-scope", "Vision and Scope"),
        ("non-functional-requirements.md", "03-non-functional-requirements", "Non-Functional Requirements"),
        ("user-stories.md", "04-user-stories", "User Stories"),
        ("architecture-notebook.md", "05-architecture-notebook", "Architecture Notebook"),
        ("ui-design.md", "06-user-interface-design", "User Interface Design"),
        ("database-design.md", "07-physical-database-design", "Physical Database Design"),
        ("video-script.md", "08-demo-video-script", "Demo Video Script"),
        ("infrastructure.md", "09-deployment-infrastructure", "Deployment Infrastructure"),
        ("authorship.md", "10-authorship", "Authorship"),
        ("tech-stack.md", "11-tech-stack", "Tech Stack"),
    ],
}

MERMAID_IMAGE = {
    ("pt-BR", "database-design.md"): ("database-design-er.png", "Diagrama entidade-relacionamento"),
    ("en", "database-design.md"): ("database-design-er-en.png", "Entity-relationship diagram"),
}


# Docs whose tables have many columns — printed in landscape.
LANDSCAPE = {"kanban-board.md"}

SEPARATOR = re.compile(r"^\|(\s*:?-+:?\s*\|)+\s*$")


def _cells(row: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]


def size_table_columns(text: str) -> str:
    """Rewrite each pipe table's separator row so dash counts are proportional
    to the widest cell in each column. Pandoc uses these relative widths for
    wide tables; with equal dashes every column gets the same width and long
    text gets crushed into narrow columns."""
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if not SEPARATOR.match(line) or i == 0:
            continue
        table = [lines[i - 1]]
        j = i + 1
        while j < len(lines) and lines[j].lstrip().startswith("|"):
            table.append(lines[j])
            j += 1
        widths = [0] * len(_cells(lines[i]))
        for row in table:
            for k, cell in enumerate(_cells(row)[: len(widths)]):
                widths[k] = max(widths[k], len(cell))
        # Long first-row text forces pandoc to honour relative widths.
        widths = [min(max(w, 11), 70) for w in widths]
        lines[i] = "|" + "|".join("-" * w for w in widths) + "|"
    return "\n".join(lines)


def prepare_markdown(lang: str, name: str, out_dir: Path) -> Path:
    text = (ROOT / "docs" / lang / name).read_text()
    image = MERMAID_IMAGE.get((lang, name))
    if image:
        image_path = (ROOT / "docs" / "assets" / image[0]).resolve()
        text = re.sub(
            r"```mermaid\n.*?\n```",
            lambda _match: f"![{image[1]}]({image_path}){{ width=70% }}",
            text,
            flags=re.S,
        )
    text = size_table_columns(text)
    tmp = out_dir / f"_{name}"
    tmp.write_text(text)
    return tmp


def build(lang: str, name: str, out_name: str, title: str) -> None:
    out_dir = ROOT / "dist" / "pdf" / lang
    out_dir.mkdir(parents=True, exist_ok=True)
    src = prepare_markdown(lang, name, out_dir)
    out = out_dir / f"{out_name}.pdf"
    subprocess.run(
        [
            "pandoc", str(src),
            "-o", str(out),
            "--pdf-engine=xelatex",
            "-V", "geometry:margin=2cm" + (",landscape" if name in LANDSCAPE else ""),
            "-V", f"title={title}",
            "-V", "author=Navinchandry Bittencourt Ruas — 241034353",
            "-V", f"lang={'pt-BR' if lang == 'pt-BR' else 'en-US'}",
            "-V", "colorlinks=true",
            "-V", "mainfont=DejaVu Sans",
            "-V", "monofont=DejaVu Sans Mono",
            "-H", str(HEADER),
        ],
        check=True,
        cwd=out_dir,
    )
    src.unlink()
    print(f"built {out.relative_to(ROOT)}")


def main() -> None:
    langs = sys.argv[1:] or list(DOCS)
    for lang in langs:
        if lang not in DOCS:
            sys.exit(f"unknown language {lang!r}; choose from {', '.join(DOCS)}")
        for name, out_name, title in DOCS[lang]:
            build(lang, name, out_name, title)


if __name__ == "__main__":
    main()
