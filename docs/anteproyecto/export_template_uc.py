"""Exporta `recursos/template_uc.docx` (márgenes y estilos UC, sin contenido del cuerpo).

Uso:
    python export_template_uc.py
"""
from __future__ import annotations

from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from styles import initialize_document  # noqa: E402


def main() -> None:
    out = ROOT / "recursos" / "template_uc.docx"
    out.parent.mkdir(parents=True, exist_ok=True)
    doc = initialize_document()
    doc.add_paragraph("[Plantilla Universidad Continental — reemplazar con docxtpl o contenido programático]")
    doc.save(out)
    print(f"[OK] Plantilla base guardada en: {out}")


if __name__ == "__main__":
    main()
