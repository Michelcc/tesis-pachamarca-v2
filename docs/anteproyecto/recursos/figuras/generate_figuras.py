"""Genera PNG de figuras para el anteproyecto (elaboración propia).

Ejecutar desde cualquier cwd:
    python docs/anteproyecto/recursos/figuras/generate_figuras.py
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
W, H = 1400, 780
RED = "#C8102E"
DK = "#1A1A1A"
GR = "#666666"


def _font(size: int):
    try:
        return ImageFont.truetype("arial.ttf", size)
    except OSError:
        try:
            return ImageFont.truetype("C:/Windows/Fonts/arial.ttf", size)
        except OSError:
            return ImageFont.load_default()


def _box(d: ImageDraw.ImageDraw, xy, text: str, font) -> None:
    d.rounded_rectangle(xy, radius=14, outline=RED, width=4, fill="#FAFAFA")
    fs = getattr(font, "size", 10) or 10
    bbox = d.multiline_textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = xy[0] + (xy[2] - xy[0] - tw) / 2
    y = xy[1] + (xy[3] - xy[1] - th) / 2
    d.text((x, y), text, fill=DK, font=font)


def figura_1() -> None:
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f = _font(22)
    f_small = _font(18)
    t1 = "Integración de datos para agricultura digital"
    bb = d.textbbox((0, 0), t1, font=f)
    d.text(((W - (bb[2] - bb[0])) // 2, 36), t1, fill=RED, font=f)
    boxes = [
        (60, 160, 300, 280, "Sensores\nIoT / suelo"),
        (340, 160, 580, 280, "SENAMHI\nNASA POWER"),
        (620, 160, 860, 280, "Entrenamiento\nML (RF / XGB)"),
        (900, 160, 1320, 280, "App móvil\nFlutter + ONNX"),
    ]
    for x1, y1, x2, y2, t in boxes:
        _box(d, (x1, y1, x2, y2), t, f_small)
    for x1, x2 in [(300, 340), (580, 620), (860, 900)]:
        d.line([(x1, 220), (x2, 220)], fill=DK, width=3)
        d.polygon([(x2, 220), (x2 - 18, 210), (x2 - 18, 230)], fill=DK)
    d.text((60, 360), "Flujo: captura → datos abiertos → modelos → decisión en campo.", fill=GR, font=f_small)
    img.save(OUT / "figura_1.png", "PNG")


def figura_2() -> None:
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f = _font(22)
    f2 = _font(20)
    t1 = "Geolocalización y recomendación de cultivos"
    bb = d.textbbox((0, 0), t1, font=f)
    d.text(((W - (bb[2] - bb[0])) // 2, 36), t1, fill=RED, font=f)
    _box(d, (120, 140, 480, 300), "GPS\n(lat, lon, altitud)", f2)
    _box(d, (520, 140, 880, 300), "Variables\nclima / suelo / mes", f2)
    _box(d, (920, 140, 1280, 300), "Modelo ONNX\n(top cultivos)", f2)
    d.line([(480, 220), (520, 220)], fill=DK, width=3)
    d.polygon([(520, 220), (500, 210), (500, 230)], fill=DK)
    d.line([(880, 220), (920, 220)], fill=DK, width=3)
    d.polygon([(920, 220), (900, 210), (900, 230)], fill=DK)
    d.text((120, 400), "La ubicación ancla el contexto agroclimático para personalizar la recomendación.", fill=GR, font=_font(18))
    img.save(OUT / "figura_2.png", "PNG")


def figura_3() -> None:
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f = _font(22)
    f2 = _font(19)
    t1 = "ML clásico vs. Deep Learning (agricultura)"
    bb = d.textbbox((0, 0), t1, font=f)
    d.text(((W - (bb[2] - bb[0])) // 2, 36), t1, fill=RED, font=f)
    _box(d, (80, 120, 660, 420), "Random Forest / XGBoost\n• Menor costo inferencia\n• Export ONNX móvil\n• Datos tabulares", f2)
    _box(d, (720, 120, 1320, 420), "Redes profundas (CNN, LSTM)\n• Imágenes / series largas\n• Mayor demanda GPU\n• Más datos etiquetados", f2)
    d.line([(W // 2, 440), (W // 2, 520)], fill=GR, width=2)
    t2 = "Proyecto prioriza modelos clásicos + ONNX para zonas con conectividad limitada."
    bb2 = d.textbbox((0, 0), t2, font=_font(18))
    d.text(((W - (bb2[2] - bb2[0])) // 2, 540), t2, fill=GR, font=_font(18))
    img.save(OUT / "figura_3.png", "PNG")


def figura_4() -> None:
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f = _font(22)
    f2 = _font(17)
    t1 = "Arquitectura lógica del sistema"
    bb = d.textbbox((0, 0), t1, font=f)
    d.text(((W - (bb[2] - bb[0])) // 2, 28), t1, fill=RED, font=f)
    _box(d, (80, 100, 420, 260), "Cliente\nFlutter\n(ONNX local)", f2)
    _box(d, (500, 100, 900, 260), "API REST\nFastAPI + JWT", f2)
    _box(d, (980, 100, 1320, 260), "Datos\nPostgreSQL\nPostGIS + cache", f2)
    _box(d, (260, 360, 620, 520), "Firebase\nFCM (push)", f2)
    _box(d, (780, 360, 1140, 520), "Fuentes externas\nNASA POWER, OWM, SENAMHI", f2)
    d.line([(420, 180), (500, 180)], fill=DK, width=3)
    d.polygon([(500, 180), (485, 170), (485, 190)], fill=DK)
    d.line([(900, 180), (980, 180)], fill=DK, width=3)
    d.polygon([(980, 180), (965, 170), (965, 190)], fill=DK)
    d.line([(250, 260), (250, 360)], fill=DK, width=2)
    d.line([(1120, 260), (1120, 360)], fill=DK, width=2)
    d.text((60, 600), "HTTPS/JSON entre app y API; alertas y modelo servidor-side en backend.", fill=GR, font=_font(17))
    img.save(OUT / "figura_4.png", "PNG")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    figura_1()
    figura_2()
    figura_3()
    figura_4()
    print(f"[OK] Figuras guardadas en: {OUT}")


if __name__ == "__main__":
    main()
