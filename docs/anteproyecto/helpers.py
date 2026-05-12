"""Funciones auxiliares para construir tablas, figuras y citas en el documento."""
from __future__ import annotations

from typing import Iterable, Sequence

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path

from docx.shared import Cm, Pt, RGBColor

from styles import (
    BODY_FONT_SIZE,
    CAPTION_FONT_SIZE,
    FONT_FAMILY,
    H1_FONT_SIZE,
    UC_DARK,
    add_justified_paragraph,
    add_section_heading,
)


def _set_cell_shading(cell, color_hex: str) -> None:
    """Aplica color de fondo a una celda de tabla."""
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color_hex)
    tc_pr.append(shd)


def _set_cell_borders(cell, color: str = "000000", size: int = 4) -> None:
    """Define bordes uniformes para una celda."""
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_borders = OxmlElement("w:tcBorders")
    for border_name in ("top", "left", "bottom", "right"):
        border = OxmlElement(f"w:{border_name}")
        border.set(qn("w:val"), "single")
        border.set(qn("w:sz"), str(size))
        border.set(qn("w:color"), color)
        tc_borders.append(border)
    tc_pr.append(tc_borders)


def add_table_caption(document: Document, number: int, title: str) -> None:
    """Caption de tabla en la parte superior, formato UC."""
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.space_after = Pt(2)
    paragraph.paragraph_format.first_line_indent = Cm(0)
    paragraph.style = "Caption" if "Caption" in [s.name for s in document.styles] else "Normal"
    run_label = paragraph.add_run(f"Tabla {number}. ")
    run_label.bold = True
    run_label.font.name = FONT_FAMILY
    run_label.font.size = BODY_FONT_SIZE
    run_title = paragraph.add_run(title)
    run_title.font.name = FONT_FAMILY
    run_title.font.size = BODY_FONT_SIZE


def add_figure_with_image(
    document: Document,
    image_path: Path | str,
    number: int,
    title: str,
    *,
    width_cm: float = 14.0,
    fuente: str | None = None,
    missing_note: str = "Ejecute: python recursos/figuras/generate_figuras.py",
) -> None:
    """Inserta imagen centrada, leyenda y fuente opcional (orden UC: figura, título abajo)."""
    path = Path(image_path)
    if path.is_file():
        paragraph = document.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_after = Pt(4)
        run = paragraph.add_run()
        run.add_picture(str(path), width=Cm(width_cm))
    else:
        paragraph = document.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = paragraph.add_run(f"[{missing_note}]")
        run.font.name = FONT_FAMILY
        run.font.size = Pt(10)
        run.italic = True
    add_figure_caption(document, number, title)
    if fuente:
        add_source(document, fuente)


def add_figure_caption(document: Document, number: int, title: str) -> None:
    """Caption de figura debajo de la imagen, centrado."""
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_after = Pt(6)
    paragraph.paragraph_format.first_line_indent = Cm(0)
    run_label = paragraph.add_run(f"Figura {number}. ")
    run_label.bold = True
    run_label.font.name = FONT_FAMILY
    run_label.font.size = BODY_FONT_SIZE
    run_title = paragraph.add_run(title)
    run_title.italic = True
    run_title.font.name = FONT_FAMILY
    run_title.font.size = BODY_FONT_SIZE


def add_source(document: Document, fuente: str) -> None:
    """Línea de fuente debajo de tablas y figuras."""
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    paragraph.paragraph_format.space_after = Pt(8)
    paragraph.paragraph_format.first_line_indent = Cm(0)
    run_label = paragraph.add_run("Nota. ")
    run_label.italic = True
    run_label.font.name = FONT_FAMILY
    run_label.font.size = CAPTION_FONT_SIZE
    run_text = paragraph.add_run(fuente)
    run_text.font.name = FONT_FAMILY
    run_text.font.size = CAPTION_FONT_SIZE
    run_text.italic = True


def add_table(
    document: Document,
    headers: Sequence[str],
    rows: Sequence[Sequence[str]],
    *,
    column_widths_cm: Sequence[float] | None = None,
    header_color: str = "C8102E",
    header_font_color: RGBColor = RGBColor(0xFF, 0xFF, 0xFF),
) -> None:
    """Inserta una tabla con encabezado coloreado y bordes."""
    table = document.add_table(rows=1 + len(rows), cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    if column_widths_cm:
        for idx, width in enumerate(column_widths_cm):
            for cell in table.columns[idx].cells:
                cell.width = Cm(width)

    header_row = table.rows[0]
    for idx, header in enumerate(headers):
        cell = header_row.cells[idx]
        cell.text = ""
        _set_cell_shading(cell, header_color)
        _set_cell_borders(cell)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        paragraph = cell.paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.paragraph_format.space_after = Pt(0)
        run = paragraph.add_run(header)
        run.bold = True
        run.font.name = FONT_FAMILY
        run.font.size = Pt(11)
        run.font.color.rgb = header_font_color

    for row_idx, row in enumerate(rows, start=1):
        for col_idx, content in enumerate(row):
            cell = table.rows[row_idx].cells[col_idx]
            cell.text = ""
            _set_cell_borders(cell)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            paragraph = cell.paragraphs[0]
            paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
            paragraph.paragraph_format.space_after = Pt(0)
            paragraph.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            run = paragraph.add_run(content)
            run.font.name = FONT_FAMILY
            run.font.size = Pt(10)


def write_paragraphs(
    document: Document,
    paragraphs: Iterable[str],
    *,
    indent: bool = True,
) -> None:
    """Escribe una secuencia de párrafos justificados."""
    for parr in paragraphs:
        add_justified_paragraph(document, parr, indent=indent)


def write_section(
    document: Document,
    heading: str,
    paragraphs: Iterable[str],
    *,
    level: int = 2,
) -> None:
    """Escribe un título con sus párrafos."""
    add_section_heading(document, heading, level=level)
    write_paragraphs(document, paragraphs, indent=True)


def write_chapter_intro(document: Document, paragraphs: Iterable[str]) -> None:
    """Texto introductorio inmediatamente después del título de capítulo."""
    write_paragraphs(document, paragraphs, indent=True)


def add_bullet_list(document: Document, items: Iterable[str]) -> None:
    """Lista con viñetas estilo Word."""
    for item in items:
        paragraph = document.add_paragraph(style="List Bullet")
        paragraph.paragraph_format.left_indent = Cm(1.27)
        paragraph.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        run = paragraph.add_run(item)
        run.font.name = FONT_FAMILY
        run.font.size = BODY_FONT_SIZE


def add_numbered_list(document: Document, items: Iterable[str]) -> None:
    """Lista numerada simple."""
    for idx, item in enumerate(items, start=1):
        paragraph = document.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        paragraph.paragraph_format.left_indent = Cm(1.27)
        paragraph.paragraph_format.first_line_indent = Cm(-0.6)
        paragraph.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        run = paragraph.add_run(f"{idx}. ")
        run.bold = True
        run.font.name = FONT_FAMILY
        run.font.size = BODY_FONT_SIZE
        run_text = paragraph.add_run(item)
        run_text.font.name = FONT_FAMILY
        run_text.font.size = BODY_FONT_SIZE
