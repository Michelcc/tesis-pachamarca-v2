"""PNG RGB simple (solo biblioteca estándar) para figuras cuando Pillow no está disponible."""
from __future__ import annotations

import struct
import zlib
from pathlib import Path


def _chunk(chunk_type: bytes, data: bytes) -> bytes:
    crc = zlib.crc32(chunk_type + data) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + chunk_type + data + struct.pack(">I", crc)


def write_solid_png(path: Path, width: int, height: int, rgb: tuple[int, int, int]) -> None:
    """Escribe un PNG RGB8 de color uniforme (una fila comprimible)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    r, g, b = rgb
    row = bytes([0]) + bytes([r, g, b]) * width
    raw = row * height
    compressed = zlib.compress(raw, 9)
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    signature = b"\x89PNG\r\n\x1a\n"
    blob = signature + _chunk(b"IHDR", ihdr) + _chunk(b"IDAT", compressed) + _chunk(b"IEND", b"")
    path.write_bytes(blob)


def ensure_figure_pngs(fig_dir: Path, *, width: int = 1200, height: int = 680) -> None:
    """Crea figura_1.png … figura_4.png si no existen (colores distintos por figura)."""
    specs = [
        ("figura_1.png", (0xF5, 0xFA, 0xFF)),  # azul muy claro
        ("figura_2.png", (0xFF, 0xF8, 0xF0)),  # crema
        ("figura_3.png", (0xF5, 0xFF, 0xF5)),  # verde muy claro
        ("figura_4.png", (0xFA, 0xFA, 0xFA)),  # gris claro
    ]
    for name, color in specs:
        target = fig_dir / name
        if not target.is_file():
            write_solid_png(target, width, height, color)
