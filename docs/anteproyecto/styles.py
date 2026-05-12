"""Estilos institucionales Universidad Continental para el anteproyecto.

Define márgenes, fuentes, tamaños, interlineado y reglas de paginación
acorde al Manual de Tesis y Trabajos de Investigación de la Universidad
Continental, Facultad de Ingeniería.
"""
from __future__ import annotations

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Cm, Pt, RGBColor


FONT_FAMILY = "Times New Roman"
BODY_FONT_SIZE = Pt(12)
H1_FONT_SIZE = Pt(14)
H2_FONT_SIZE = Pt(13)
H3_FONT_SIZE = Pt(12)
TABLE_FONT_SIZE = Pt(11)
CAPTION_FONT_SIZE = Pt(10)

LINE_SPACING = 1.5
FIRST_LINE_INDENT = Cm(1.27)

MARGIN_LEFT = Cm(4)
MARGIN_RIGHT = Cm(2.5)
MARGIN_TOP = Cm(2.5)
MARGIN_BOTTOM = Cm(2.5)

UC_RED = RGBColor(0xC8, 0x10, 0x2E)
UC_DARK = RGBColor(0x1A, 0x1A, 0x1A)


def set_default_font(document: Document) -> None:
    """Establece Times New Roman 12 pt como fuente por defecto del documento."""
    style = document.styles["Normal"]
    font = style.font
    font.name = FONT_FAMILY
    font.size = BODY_FONT_SIZE
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), FONT_FAMILY)
    rfonts.set(qn("w:hAnsi"), FONT_FAMILY)
    rfonts.set(qn("w:cs"), FONT_FAMILY)
    rfonts.set(qn("w:eastAsia"), FONT_FAMILY)

    paragraph_format = style.paragraph_format
    paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    paragraph_format.space_after = Pt(0)
    paragraph_format.space_before = Pt(0)


def set_section_margins(document: Document) -> None:
    """Aplica los márgenes institucionales (4 cm izquierdo, 2.5 cm resto)."""
    for section in document.sections:
        section.left_margin = MARGIN_LEFT
        section.right_margin = MARGIN_RIGHT
        section.top_margin = MARGIN_TOP
        section.bottom_margin = MARGIN_BOTTOM
        section.gutter = Cm(0)


def add_page_break(document: Document) -> None:
    paragraph = document.add_paragraph()
    run = paragraph.add_run()
    run.add_break(6)


def configure_heading_styles(document: Document) -> None:
    """Define estilos de encabezado consistentes con UC."""
    for level, size in [(1, H1_FONT_SIZE), (2, H2_FONT_SIZE), (3, H3_FONT_SIZE)]:
        try:
            style = document.styles[f"Heading {level}"]
        except KeyError:
            continue
        font = style.font
        font.name = FONT_FAMILY
        font.size = size
        font.bold = True
        font.color.rgb = UC_DARK
        rpr = style.element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.append(rfonts)
        rfonts.set(qn("w:ascii"), FONT_FAMILY)
        rfonts.set(qn("w:hAnsi"), FONT_FAMILY)
        paragraph_format = style.paragraph_format
        paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        paragraph_format.keep_with_next = True
        paragraph_format.space_before = Pt(12)
        paragraph_format.space_after = Pt(6)


def add_chapter_title(document: Document, roman: str, title: str) -> None:
    """Agrega un título de capítulo centrado en mayúsculas."""
    document.add_paragraph()
    p_roman = document.add_paragraph()
    p_roman.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_roman = p_roman.add_run(f"CAPÍTULO {roman}")
    run_roman.bold = True
    run_roman.font.name = FONT_FAMILY
    run_roman.font.size = H1_FONT_SIZE

    p_title = document.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run(title.upper())
    run_title.bold = True
    run_title.font.name = FONT_FAMILY
    run_title.font.size = H1_FONT_SIZE
    document.add_paragraph()


def add_section_heading(document: Document, text: str, level: int = 1) -> None:
    """Agrega un subtítulo numerado decimal (1.1, 1.1.1, etc.)."""
    style_name = f"Heading {min(level, 3)}"
    paragraph = document.add_paragraph(text, style=style_name)
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    return paragraph


def add_justified_paragraph(document: Document, text: str, indent: bool = True) -> None:
    """Agrega un párrafo justificado con sangría de primera línea."""
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    paragraph_format = paragraph.paragraph_format
    paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    if indent:
        paragraph_format.first_line_indent = FIRST_LINE_INDENT
    run = paragraph.add_run(text)
    run.font.name = FONT_FAMILY
    run.font.size = BODY_FONT_SIZE
    return paragraph


def add_centered_paragraph(document: Document, text: str, *, bold: bool = False, size: Pt | None = None) -> None:
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run(text)
    run.font.name = FONT_FAMILY
    run.font.size = size or BODY_FONT_SIZE
    run.bold = bold
    return paragraph


def add_caption(document: Document, text: str, position: str = "below") -> None:
    """Agrega un caption de figura/tabla."""
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run(text)
    run.font.name = FONT_FAMILY
    run.font.size = CAPTION_FONT_SIZE
    run.bold = False
    run.italic = True
    return paragraph


def _add_field(paragraph, instr: str) -> None:
    """Inserta un campo de Word (TOC, PAGE, etc.) en el párrafo."""
    run = paragraph.add_run()

    fld_char_begin = OxmlElement("w:fldChar")
    fld_char_begin.set(qn("w:fldCharType"), "begin")
    run._r.append(fld_char_begin)

    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = instr
    run._r.append(instr_text)

    fld_char_separate = OxmlElement("w:fldChar")
    fld_char_separate.set(qn("w:fldCharType"), "separate")
    run._r.append(fld_char_separate)

    fld_char_end = OxmlElement("w:fldChar")
    fld_char_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char_end)


def add_page_number(paragraph, *, format_type: str = "arabic") -> None:
    """Agrega un campo de número de página al pie."""
    instr = "PAGE \\* MERGEFORMAT" if format_type == "arabic" else "PAGE \\* roman"
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _add_field(paragraph, instr)


def add_toc(document: Document, *, title: str = "ÍNDICE GENERAL", levels: str = "1-3") -> None:
    """Inserta una tabla de contenido automática."""
    p_title = document.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run(title)
    run_title.bold = True
    run_title.font.name = FONT_FAMILY
    run_title.font.size = H1_FONT_SIZE
    document.add_paragraph()

    paragraph = document.add_paragraph()
    instr = f'TOC \\o "{levels}" \\h \\z \\u'
    _add_field(paragraph, instr)


def add_table_of_tables(document: Document, *, title: str = "ÍNDICE DE TABLAS") -> None:
    p_title = document.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run(title)
    run_title.bold = True
    run_title.font.name = FONT_FAMILY
    run_title.font.size = H1_FONT_SIZE
    document.add_paragraph()

    paragraph = document.add_paragraph()
    _add_field(paragraph, 'TOC \\h \\z \\c "Tabla"')


def add_table_of_figures(document: Document, *, title: str = "ÍNDICE DE FIGURAS") -> None:
    p_title = document.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run(title)
    run_title.bold = True
    run_title.font.name = FONT_FAMILY
    run_title.font.size = H1_FONT_SIZE
    document.add_paragraph()

    paragraph = document.add_paragraph()
    _add_field(paragraph, 'TOC \\h \\z \\c "Figura"')


def insert_section_break(document: Document, *, restart_page_number: bool = False, page_format: str = "arabic") -> None:
    """Inserta un salto de sección con configuración de paginación.

    Args:
        document: documento al que se le agrega la sección.
        restart_page_number: si True, reinicia la numeración a 1.
        page_format: 'arabic' o 'roman'.
    """
    new_section = document.add_section(WD_SECTION.NEW_PAGE)
    new_section.left_margin = MARGIN_LEFT
    new_section.right_margin = MARGIN_RIGHT
    new_section.top_margin = MARGIN_TOP
    new_section.bottom_margin = MARGIN_BOTTOM

    sect_pr = new_section._sectPr
    pg_num_type = sect_pr.find(qn("w:pgNumType"))
    if pg_num_type is None:
        pg_num_type = OxmlElement("w:pgNumType")
        sect_pr.append(pg_num_type)
    if restart_page_number:
        pg_num_type.set(qn("w:start"), "1")
    pg_num_type.set(qn("w:fmt"), "decimal" if page_format == "arabic" else "lowerRoman")


def configure_footer_page_number(section, *, page_format: str = "arabic") -> None:
    """Configura el pie de página con número centrado."""
    footer = section.footer
    footer.is_linked_to_previous = False
    paragraph = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.text = ""
    add_page_number(paragraph, format_type=page_format)


def initialize_document() -> Document:
    """Crea un documento Word listo con formato Universidad Continental."""
    document = Document()
    set_default_font(document)
    set_section_margins(document)
    configure_heading_styles(document)
    return document
