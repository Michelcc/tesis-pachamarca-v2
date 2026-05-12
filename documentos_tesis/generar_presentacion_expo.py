# -*- coding: utf-8 -*-
"""
Genera PowerPoint para exposición de tesis (Pachamarca / ML / móvil).
Requiere: pip install python-pptx
"""
from __future__ import annotations

import sys
from pathlib import Path

try:
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN
    from pptx.util import Inches, Pt
except ImportError:
    print("Instale: pip install python-pptx", file=sys.stderr)
    sys.exit(1)

OUT_NAME = "Exposicion_Tesis_Pachamarca_ML_2026.pptx"

# Colores (verde agro + gris oscuro)
COLOR_TITLE = RGBColor(15, 77, 52)
COLOR_ACCENT = RGBColor(34, 139, 34)
COLOR_TEXT = RGBColor(40, 40, 40)


def _set_title_font(shape, size=Pt(32), bold=True):
    tf = shape.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    font = p.font
    font.name = "Calibri"
    font.size = size
    font.bold = bold
    font.color.rgb = COLOR_TITLE


def _fill_body_placeholder(slide, idx_placeholder, bullets: list[str], title: str | None = None):
    """Layout 1: placeholder 0 title, 1 body."""
    if title and slide.shapes.title:
        slide.shapes.title.text = title
        _set_title_font(slide.shapes.title, Pt(28))
    ph = slide.placeholders[idx_placeholder]
    tf = ph.text_frame
    tf.clear()
    tf.word_wrap = True
    for i, line in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = line
        p.level = 0
        p.font.name = "Calibri"
        p.font.size = Pt(20)
        p.font.color.rgb = COLOR_TEXT
        p.space_after = Pt(10)


def build_presentation() -> Presentation:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # --- 1. Portada ---
    s0 = prs.slides.add_slide(prs.slide_layouts[0])
    s0.shapes.title.text = (
        "Sistema móvil inteligente basado en\nMachine Learning y geolocalización"
    )
    s0.shapes.title.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    s0.shapes.title.text_frame.paragraphs[0].font.size = Pt(30)
    s0.shapes.title.text_frame.paragraphs[0].font.bold = True
    s0.shapes.title.text_frame.paragraphs[0].font.color.rgb = COLOR_TITLE
    s0.shapes.title.text_frame.paragraphs[0].font.name = "Calibri"

    sub = s0.placeholders[1]
    sub.text = (
        "Predicción de cultivos y alertas tempranas ante riesgos climáticos\n"
        "Distrito de Pachamarca, Huancavelica – 2026\n\n"
        "Universidad Continental\n"
        "Facultad de Ingeniería – E.A.P. Ingeniería de Sistemas e Informática\n\n"
        "Ccente Quispe Michel Frederik\n"
        "Salazar Espinoza Gimena\n\n"
        "Asesor: Maglioni Arana Caparachin\n\n"
        "Huancayo – Perú, 2026"
    )
    for p in sub.text_frame.paragraphs:
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(16)
        p.font.name = "Calibri"
        p.font.color.rgb = COLOR_TEXT

    # --- 2. Agenda ---
    s1 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s1,
        1,
        [
            "Contexto y problema de investigación",
            "Objetivos, hipótesis y delimitaciones",
            "Marco teórico (síntesis)",
            "Metodología",
            "Propuesta tecnológica (app + API + ML)",
            "Avance / demostración",
            "Resultados esperados y validación",
            "Conclusiones y trabajo futuro",
        ],
        "Agenda",
    )

    # --- 3. Contexto ---
    s2 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s2,
        1,
        [
            "Agricultura altoandina: economías familiares y alta variabilidad climática.",
            "Huancavelica: importancia del agro y brechas de información en tiempo oportuno.",
            "Pachamarca: escenario de aplicación; decisiones de siembra con incertidumbre.",
            "Oportunidad: combinar datos climáticos + ubicación + modelos predictivos en el móvil.",
        ],
        "Contexto",
    )

    # --- 4. Problema ---
    s3 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s3,
        1,
        [
            "Problema general:",
            "¿De qué manera un sistema móvil inteligente basado en ML y geolocalización influye en la predicción del cultivo óptimo y en alertas tempranas como soporte a decisiones agrícolas mediante datos climáticos en zonas rurales de Pachamarca, Huancavelica?",
        ],
        "Planteamiento del problema",
    )

    # --- 5. Objetivos ---
    s4 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s4,
        1,
        [
            "Objetivo general: desarrollar el sistema móvil inteligente descrito para Pachamarca (2026).",
            "Específicos:",
            "  • Analizar influencia de variables climáticas en la producción.",
            "  • Diseñar modelo ML para cultivo óptimo (clima + suelo).",
            "  • Implementar geolocalización para recomendaciones contextualizadas.",
            "  • Desarrollar alertas tempranas ante eventos climáticos adversos.",
        ],
        "Objetivos",
    )

    # --- 6. Hipótesis y variables ---
    s5 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s5,
        1,
        [
            "Hipótesis general: el sistema mejora predicción de cultivo y alertas, optimizando decisiones.",
            "Variables: VI = aplicativo móvil inteligente; intermedia = modelo predictivo; VD = optimización agrícola.",
            "Diseño: cuantitativo, aplicado, explicativo; pretest–postest.",
        ],
        "Hipótesis y enfoque",
    )

    # --- 7. Justificación ---
    s6 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s6,
        1,
        [
            "Práctica: reducir pérdidas y mejorar uso de agua/insumos con recomendaciones basadas en datos.",
            "Teórica: aporte a agricultura inteligente y ciencia de datos aplicada al agro rural.",
            "Metodológica: métricas reproducibles (exactitud, recall, F1) y validación cruzada.",
        ],
        "Justificación",
    )

    # --- 8. Marco teórico ---
    s7 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s7,
        1,
        [
            "Aplicativo móvil: UX simple, datos en campo, notificaciones.",
            "Machine Learning: modelos supervisados (p. ej. ensambles) para recomendación de cultivo.",
            "Geolocalización: microclimas y heterogeneidad territorial.",
            "Alertas tempranas: umbrales + pronóstico + comunicación oportuna al usuario.",
            "Estado del arte: 40 artículos revisados (tesis documentada en informe Word).",
        ],
        "Marco teórico (síntesis)",
    )

    # --- 9. Metodología ---
    s8 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s8,
        1,
        [
            "Población: agricultores del distrito de Pachamarca.",
            "Datos: series climáticas, registros agrícolas, uso del sistema.",
            "Procedimiento: recolección → limpieza → entrenamiento → validación → despliegue → evaluación.",
            "Ética: consentimiento informado, minimización de datos personales.",
            "Calidad de software: prácticas alineadas a OWASP / NIST SSDF / ISO 25010 (referencial).",
        ],
        "Metodología",
    )

    # --- 10. Arquitectura ---
    s9 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s9,
        1,
        [
            "Cliente: Flutter (login, mapa/parcelas, clima, recomendación, alertas).",
            "Backend: FastAPI REST (JWT, persistencia SQLAlchemy, pronóstico, predicción, alertas).",
            "ML: Python → modelo exportable ONNX para inferencia local opcional en el móvil.",
            "Infra: Docker Compose para despliegue de prueba.",
        ],
        "Propuesta tecnológica",
    )

    # --- 11. Demo / avance ---
    s10 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s10,
        1,
        [
            "Demostración sugerida (3–5 min):",
            "  1. Login (usuario demo del backend).",
            "  2. Registro/visualización de parcela con ubicación.",
            "  3. Pantalla clima + evaluación de alertas.",
            "  4. Recomendación de cultivo (API / modelo).",
            "Inserte aquí capturas de pantalla o video corto desde el repositorio «mobile/».",
        ],
        "Avance y demostración",
    )

    # --- 12. Resultados ---
    s11 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s11,
        1,
        [
            "Indicadores: exactitud del modelo, tiempos de respuesta, percepción de utilidad (encuesta).",
            "Comparación pretest–postest en toma de decisiones.",
            "Espacio para tablas/matrices (copiar desde informe Word o anexos).",
        ],
        "Resultados y validación",
    )

    # --- 13. Cronograma / presupuesto (una diapositiva) ---
    s12 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s12,
        1,
        [
            "Cronograma 2026: revisión bibliográfica → diseño → implementación → evaluación → informe final.",
            "Presupuesto: equipo, conectividad, capacitación en IA/herramientas, bibliografía (detalle en Cap. IV del informe).",
        ],
        "Planificación",
    )

    # --- 14. Conclusiones ---
    s13 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s13,
        1,
        [
            "La integración ML + geolocalización en un móvil es una respuesta pertinente al problema planteado.",
            "La calidad de datos y la adopción rural condicionan el impacto.",
            "Las alertas tempranas suman valor si están calibradas y son comprensibles.",
        ],
        "Conclusiones",
    )

    # --- 15. Trabajo futuro ---
    s14 = prs.slides.add_slide(prs.slide_layouts[1])
    _fill_body_placeholder(
        s14,
        1,
        [
            "Pilotos con productores y retroalimentación continua.",
            "Más fuentes: IoT / estaciones meteorológicas locales.",
            "Mejora de modelos y versionado; análisis de impacto económico.",
        ],
        "Recomendaciones y trabajo futuro",
    )

    # --- 16. Cierre ---
    s15 = prs.slides.add_slide(prs.slide_layouts[0])
    s15.shapes.title.text = "¡Gracias!"
    s15.shapes.title.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    s15.shapes.title.text_frame.paragraphs[0].font.size = Pt(44)
    s15.shapes.title.text_frame.paragraphs[0].font.color.rgb = COLOR_TITLE
    s15.placeholders[1].text = "¿Preguntas?\n\nContacto: equipo de tesis – Universidad Continental – 2026"
    for p in s15.placeholders[1].text_frame.paragraphs:
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(22)

    return prs


def main():
    root = Path(__file__).resolve().parent.parent
    out = root / "documentos_tesis" / OUT_NAME
    prs = build_presentation()
    try:
        prs.save(str(out))
    except PermissionError:
        alt = root / "documentos_tesis" / "Exposicion_Tesis_Pachamarca_ML_2026_NUEVO.pptx"
        prs.save(str(alt))
        print(f"Archivo bloqueado; guardado: {alt}")
        return
    print(f"Generado: {out}")


if __name__ == "__main__":
    main()
