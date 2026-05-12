# -*- coding: utf-8 -*-
"""Extrae metadatos de los .docx 'Estado del Arte Artículo N' y genera JSON para ISO 690."""
from __future__ import annotations

import io
import json
import re
import zipfile
from pathlib import Path

ZIP_PATH = Path(r"c:\Users\USER\Downloads\Estados del Arte-20260505T232945Z-3-001.zip")
OUT_JSON = Path(__file__).resolve().parent / "referencias_articulos_40.json"


def parse_lines(lines: list[str]) -> dict[str, str]:
    data: dict[str, str] = {}
    for raw in lines:
        line = raw.replace("\t", " ").strip()
        low = line.lower()
        if low.startswith("author"):
            data["authors"] = line.split(":", 1)[-1].strip()
        elif "tle of paper" in low or low.startswith("title of paper"):
            data["title"] = line.split(":", 1)[-1].strip()
        elif low.startswith("journal"):
            data["journal"] = line.split(":", 1)[-1].strip()
        elif low.startswith("volume"):
            data["volume"] = line.split(":", 1)[-1].strip()
        elif "pag" in low[:6] and "year" in low:
            data["pages_year"] = line.split(":", 1)[-1].strip()
    return data


def article_num_from_name(name: str) -> int | None:
    m = re.search(r"Art[ií]culo\s*(\d+)", name, re.I)
    return int(m.group(1)) if m else None


def main() -> None:
    from docx import Document

    zf = zipfile.ZipFile(ZIP_PATH)
    items: list[dict] = []
    for name in zf.namelist():
        if not name.lower().endswith(".docx") or "Plantilla" in name:
            continue
        num = article_num_from_name(name)
        if num is None:
            continue
        doc = Document(io.BytesIO(zf.read(name)))
        lines = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
        meta = parse_lines(lines)
        meta["articulo_num"] = num
        meta["archivo_plantilla"] = name.split("/")[-1]
        items.append(meta)

    items.sort(key=lambda x: x["articulo_num"])
    OUT_JSON.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Escrito {OUT_JSON} ({len(items)} artículos)")


if __name__ == "__main__":
    main()
