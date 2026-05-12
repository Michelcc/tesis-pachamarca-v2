"""Generador del anteproyecto / proyecto de investigación en Word (Universidad Continental).

Uso:
    pip install -r requirements.txt
    python recursos/figuras/generate_figuras.py
    python export_template_uc.py   # opcional: plantilla vacía con estilos UC
    python generate_docx.py [--output output/anteproyecto_completo.docx]

Genera el documento completo: portada, preliminares, introducción, capítulos I–VII,
referencias ISO 690 y anexos 01–07. Tras abrir el .docx en Word, actualice los campos
del índice (clic derecho → Actualizar campo) para materializar el TOC.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from png_fallback import ensure_figure_pngs

from content.anexos import add_anexos
from content.bibliografia import add_referencias_bibliograficas
from content.capitulo_i import add_capitulo_i
from content.capitulo_ii import add_capitulo_ii
from content.capitulo_iii import add_capitulo_iii
from content.capitulo_iv import add_capitulo_iv
from content.capitulo_v import add_capitulo_v
from content.capitulo_vi import add_capitulo_vi
from content.capitulo_vii import add_capitulo_vii
from content.introduccion import add_introduccion
from content.portada import add_portada
from content.preliminares import (
    add_abstract,
    add_agradecimiento,
    add_dedicatoria,
    add_hoja_aprobacion,
    add_indices,
    add_lista_simbolos,
    add_resumen,
)
from styles import (
    configure_footer_page_number,
    initialize_document,
    insert_section_break,
)


def build_document(output_path: Path) -> None:
    fig_dir = ROOT / "recursos" / "figuras"
    needed = [fig_dir / f"figura_{i}.png" for i in range(1, 5)]
    if not all(p.is_file() for p in needed):
        try:
            import runpy

            runpy.run_path(str(fig_dir / "generate_figuras.py"), run_name="__main__")
        except Exception:
            pass
        if not all(p.is_file() for p in needed):
            ensure_figure_pngs(fig_dir)

    document = initialize_document()

    # Sección 1: portada (sin numerar).
    add_portada(document)

    # Sección 2: preliminares con números romanos.
    insert_section_break(document, restart_page_number=True, page_format="roman")
    add_hoja_aprobacion(document)
    add_dedicatoria(document)
    add_agradecimiento(document)
    add_resumen(document)
    add_abstract(document)
    add_indices(document)
    add_lista_simbolos(document)

    # Sección 3: cuerpo principal con números arábigos.
    insert_section_break(document, restart_page_number=True, page_format="arabic")
    add_introduccion(document)
    add_capitulo_i(document)
    add_capitulo_ii(document)
    add_capitulo_iii(document)
    add_capitulo_iv(document)
    add_capitulo_v(document)
    add_capitulo_vi(document)
    add_capitulo_vii(document)

    # Referencias y anexos (continúan la numeración arábiga de la sección 3).
    add_referencias_bibliograficas(document)
    add_anexos(document)

    # Configura pies de página con numeración romana/arábiga.
    sections = list(document.sections)
    if len(sections) >= 3:
        configure_footer_page_number(sections[1], page_format="roman")
        configure_footer_page_number(sections[2], page_format="arabic")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    document.save(output_path)
    print(f"[OK] Documento generado en: {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "output" / "anteproyecto_completo.docx",
        help="Ruta de salida del archivo .docx",
    )
    args = parser.parse_args()
    build_document(args.output)


if __name__ == "__main__":
    main()
