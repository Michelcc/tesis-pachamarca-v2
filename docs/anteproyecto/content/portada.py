"""Portada institucional Universidad Continental."""
from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

from styles import FONT_FAMILY


TITULO_TESIS = (
    "Sistema móvil inteligente basado en Machine Learning y geolocalización para la "
    "predicción de cultivos y generación de alertas tempranas ante riesgos climáticos "
    "como soporte a la toma de decisiones agrícolas en zonas rurales del distrito "
    "de Pachamarca, Huancavelica – 2026"
)

AUTORES = [
    "Ccente Quispe, Michel Frederik",
    "Salazar Espinoza, Gimena",
    "Maglioni Arana, Caparachin",
]

ASESOR = "Asesor: [Por designar]"

UNIVERSIDAD = "UNIVERSIDAD CONTINENTAL"
FACULTAD = "FACULTAD DE INGENIERÍA"
ESCUELA = "Escuela Académico Profesional de Ingeniería de Sistemas e Informática"
TIPO_DOCUMENTO = "PROYECTO DE INVESTIGACIÓN"
CIUDAD = "Huancayo – Perú"
ANIO = "2026"


def add_portada(document: Document, *, logo_path: Path | None = None) -> None:
    """Agrega la portada institucional al documento."""

    def _centered(text: str, *, size_pt: int = 12, bold: bool = False, italic: bool = False) -> None:
        paragraph = document.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_after = Pt(0)
        run = paragraph.add_run(text)
        run.font.name = FONT_FAMILY
        run.font.size = Pt(size_pt)
        run.bold = bold
        run.italic = italic

    def _spacer(lines: int = 1) -> None:
        for _ in range(lines):
            paragraph = document.add_paragraph()
            paragraph.paragraph_format.space_after = Pt(0)
            paragraph.add_run("")

    _centered(UNIVERSIDAD, size_pt=16, bold=True)
    _centered(FACULTAD, size_pt=14, bold=True)
    _centered(ESCUELA, size_pt=12, bold=True)
    _spacer(2)

    if logo_path and logo_path.exists():
        paragraph = document.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = paragraph.add_run()
        run.add_picture(str(logo_path), width=Cm(4.5))
        _spacer(1)
    else:
        _spacer(4)

    _centered(TIPO_DOCUMENTO, size_pt=14, bold=True)
    _spacer(1)

    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.line_spacing = 1.5
    run = paragraph.add_run(f"\u201c{TITULO_TESIS}\u201d")
    run.bold = True
    run.font.name = FONT_FAMILY
    run.font.size = Pt(13)
    run.italic = True

    _spacer(2)
    _centered("PRESENTADO POR:", size_pt=12, bold=True)
    _spacer(1)
    for autor in AUTORES:
        _centered(autor, size_pt=12, bold=False)
    _spacer(2)
    _centered(ASESOR, size_pt=12, italic=True)
    _spacer(3)

    _centered(CIUDAD, size_pt=12, bold=True)
    _centered(ANIO, size_pt=12, bold=True)

    document.add_page_break()
