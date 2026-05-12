# -*- coding: utf-8 -*-
"""Crea un ZIP del proyecto para entrega, excluyendo carpetas regenerables y entornos virtuales."""
from __future__ import annotations

import zipfile
from pathlib import Path

SKIP_DIR_NAMES = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    ".dart_tool",
    ".gradle",
    "build",
    "node_modules",
    ".idea",
    "DerivedData",
    "Pods",
    ".pytest_cache",
    ".mypy_cache",
    "htmlcov",
}
MAX_FILE_BYTES = 80 * 1024 * 1024  # 80 MB por archivo (evita basura enorme accidental)


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    out = Path.home() / "Downloads" / "tesis-pachamarca-PROYECTO-COMPLETO-2026.zip"
    out.parent.mkdir(parents=True, exist_ok=True)

    added = 0
    skipped = 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for path in root.rglob("*"):
            if path.is_dir():
                continue
            rel = path.relative_to(root)
            if any(part in SKIP_DIR_NAMES for part in rel.parts):
                skipped += 1
                continue
            try:
                sz = path.stat().st_size
            except OSError:
                skipped += 1
                continue
            if sz > MAX_FILE_BYTES:
                skipped += 1
                continue
            zf.write(path, arcname=rel.as_posix())
            added += 1

    print(f"ZIP creado: {out}")
    print(f"Archivos incluidos: {added} (omitidos por regla: {skipped})")


if __name__ == "__main__":
    main()
