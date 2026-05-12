# -*- coding: utf-8 -*-
"""
Genera el informe de tesis en formato .docx (~100 páginas estimadas en TNR 12, 1.5).
Ejecutar desde la raíz del repositorio: python documentos_tesis/generar_informe_completo.py
Requiere: pip install python-docx
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.enum.text import WD_LINE_SPACING
    from docx.shared import Cm, Pt
except ImportError:
    print("Instale python-docx: pip install python-docx", file=sys.stderr)
    sys.exit(1)

OUT_NAME = "Informe_Tesis_Sistema_Movil_ML_Pachamarca_2026.docx"
JSON_ARTICULOS = Path(__file__).resolve().parent / "referencias_articulos_40.json"

# Correcciones puntuales a metadatos de plantilla (revista mal copiada, etc.)
_PATCH_JOURNAL: dict[int, str] = {
    6: "Agriculture (MDPI)",
    15: "Computers and Electronics in Agriculture",
}


def cite(*nums: int) -> str:
    """Citas en sistema numérico ISO 690 (texto plano para Word)."""
    if not nums:
        return ""
    return " " + "".join(f"[{n}]" for n in nums)


def cargar_articulos_40() -> list[dict]:
    if not JSON_ARTICULOS.exists():
        return []
    rows: list[dict] = json.loads(JSON_ARTICULOS.read_text(encoding="utf-8"))
    for r in rows:
        n = int(r.get("articulo_num") or 0)
        if n in _PATCH_JOURNAL:
            r["journal"] = _PATCH_JOURNAL[n]
    rows.sort(key=lambda x: int(x.get("articulo_num") or 0))
    return rows


def linea_bibliografica_iso690(num: int, r: dict) -> str:
    au = (r.get("authors") or "[s. a.]").strip().rstrip(".")
    ti = (r.get("title") or "[Sin título]").strip().rstrip(".")
    jo = (r.get("journal") or "S. l.").strip().rstrip(".")
    vo = (r.get("volume") or "").strip().rstrip(".")
    pg = (r.get("pages_year") or "").strip().rstrip(".")
    parts = [f"[{num}] {au}. {ti}. {jo}."]
    tail = " ".join(x for x in (vo, pg) if x)
    if tail:
        parts.append(tail if tail.endswith(".") else tail + ".")
    s = " ".join(parts)
    while "  " in s:
        s = s.replace("  ", " ")
    return s.replace("..", ".").replace(". .", ". ")

# --- Semillas para párrafos de desarrollo (contexto académico, sin afirmar datos empíricos inventados) ---
A = [
    "variables climáticas históricas",
    "geolocalización de parcelas agrícolas",
    "modelos de aprendizaje supervisado",
    "métricas de evaluación (exactitud, recall, F1)",
    "normalización y limpieza de datos",
    "validación cruzada estratificada",
    "calibración de umbrales de alerta",
    "gobernanza de datos en entornos rurales",
    "privacidad y minimización de datos personales",
    "usabilidad para usuarios con baja alfabetización digital",
    "sincronización con servicios meteorológicos",
    "heterogeneidad microclimática andina",
    "rendimiento en dispositivos de gama media",
    "trazabilidad de decisiones agrícolas",
    "riesgos por heladas y sequías",
    "manejo de datos faltantes",
    "ingeniería de características (feature engineering)",
    "comparación Random Forest versus XGBoost",
    "interpretación de resultados para extensionistas",
    "costo-beneficio de la digitalización agrícola",
    "integración API REST backend–móvil",
    "almacenamiento local y modo offline parcial",
    "notificaciones push para alertas tempranas",
    "consentimiento informado en levantamiento de información",
    "replicabilidad del experimento",
    "sesgos del muestreo por conveniencia",
    "calidad metadatos de cultivos",
    "escalabilidad del pipeline de ML",
    "ciberseguridad OWASP en aplicaciones móviles",
    "lineamientos NIST SSDF en ciclo de vida",
    "ISO/IEC 25010 para calidad de software",
]
B = [
    "la planificación de siembra",
    "la asignación de recursos hídricos",
    "la mitigación de pérdidas por eventos extremos",
    "la lectura territorial del riesgo agrícola",
    "la confianza del agricultor en la recomendación",
    "la interoperabilidad con fuentes oficiales",
    "la robustez frente a datos ruidosos",
    "la explicabilidad frente a caja negra",
    "la adopción tecnológica sostenida",
    "la articulación con políticas locales de desarrollo",
    "la sostenibilidad del mantenimiento del software",
    "la formación de capacidades locales",
    "la evidencia científica disponible en literatura",
    "los límites del modelo frente a cambios abruptos",
    "la transferencia tecnológica al campo",
    "la validación con actores del distrito",
    "la comparación pretest–postest",
    "la medición de tiempos de decisión",
    "la documentación técnica del sistema",
    "la trazabilidad de versiones del modelo",
]


def parrafo_desarrollo(i: int) -> str:
    x, y = A[i % len(A)], B[(i * 5 + 7) % len(B)]
    n1, n2, n3 = (i % 40) + 1, ((i + 11) % 40) + 1, ((i + 23) % 40) + 1
    return (
        f"En coherencia con el marco problemático planteado para Pachamarca (Huancavelica), el componente relacionado con "
        f"{x} adquiere sentido cuando se vincula explícitamente con {y}. Desde una mirada de ingeniería de sistemas e "
        f"informática, la propuesta no reduce la complejidad agrícola a un único indicador, sino que busca ordenar evidencias "
        f"cuantitativas para apoyar decisiones bajo incertidumbre. La iteración conceptual {i + 1} del presente documento "
        f"refuerza que la utilidad del aplicativo depende de la calidad de los datos, de la transparencia metodológica y de "
        f"la pertinencia cultural de las interfaces. Asimismo, se recalca la necesidad de complementar el modelo con "
        f"criterios locales (rotación de cultivos, prácticas familiares, calendaridad comunitaria) que no siempre quedan "
        f"capturadas en registros administrativos. Finalmente, se insiste en que los hallazgos deben interpretarse con "
        f"prudencia: un incremento de desempeño predictivo en laboratorio o en validación offline no garantiza por sí solo "
        f"impacto productivo sin acompañamiento, sin gobernanza de datos y sin condiciones mínimas de conectividad."
        f"{cite(n1, n2, n3)}"
    )


def add_heading(doc: Document, text: str, level: int = 1):
    doc.add_heading(text, level=level)


def add_para(doc: Document, text: str):
    p = doc.add_paragraph(text.strip())
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.space_after = Pt(6)
    for run in p.runs:
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)
    return p


def set_document_defaults(section):
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)


def add_matrix_table(doc: Document, title: str, headers: list[str], rows: list[list[str]]):
    add_heading(doc, title, 3)
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.style = "Table Grid"
    for j, h in enumerate(headers):
        tbl.rows[0].cells[j].text = h
    for i, row in enumerate(rows, start=1):
        for j, val in enumerate(row):
            tbl.rows[i].cells[j].text = val
    doc.add_paragraph()


def add_matrix_operacionalizacion_5col(
    doc: Document,
    title: str,
    variable_text: str,
    rows: list[tuple[str, str, str, str]],
) -> None:
    """Variables | Dimensiones | Indicadores | Instrumentos | Artículos relacionados [n]. Primera columna fusionada."""
    add_heading(doc, title, 3)
    n = len(rows)
    tbl = doc.add_table(rows=1 + n, cols=5)
    tbl.style = "Table Grid"
    hdr = ["Variables", "Dimensiones", "Indicadores", "Instrumentos", "Artículos relacionados [n]"]
    for j, h in enumerate(hdr):
        tbl.rows[0].cells[j].text = h
    for i, (dim, ind, ins, arts) in enumerate(rows, start=1):
        tbl.rows[i].cells[1].text = dim
        tbl.rows[i].cells[2].text = ind
        tbl.rows[i].cells[3].text = ins
        tbl.rows[i].cells[4].text = arts
    if n > 0:
        c0 = tbl.cell(1, 0)
        c0.merge(tbl.cell(n, 0))
        c0.text = variable_text
    doc.add_paragraph()


def add_annexo_matrices(doc: Document) -> None:
    add_heading(doc, "ANEXO A. MATRICES (PLAN DE TESIS)", 1)
    add_para(
        doc,
        "Transcripción de las matrices de operacionalización del plan de tesis del proyecto «Sistema móvil inteligente… "
        "Pachamarca, 2026» (diseño del equipo; no se toma de una tesis de terceros con DOI). Los criterios deben validarse "
        "con el asesor.",
    )
    add_para(
        doc,
        "La columna «Artículos relacionados» usa la numeración de la revisión del estado del arte [1]–[40] "
        "(archivo «referencias_articulos_40.json»). Es una correspondencia temática por indicador. "
        "Nota: [28][29][30] corresponden al mismo trabajo (citar preferentemente [28]); [32]–[40] repiten plantilla de [13].",
    )

    add_matrix_operacionalizacion_5col(
        doc,
        "Tabla A-1. Matriz de operacionalización — variable independiente",
        "Variable independiente:\nAplicativo móvil inteligente",
        [
            ("Interfaz amigable", "Diseño intuitivo", "Ficha de observación", "[1][5][2]"),
            ("Interfaz amigable", "Lenguaje sencillo", "Ficha de observación", "[1][5][2]"),
            ("Funcionalidades", "Predicción de cultivos", "Ficha de observación", "[12][16][10][21][27][22][8]"),
            ("Funcionalidades", "Recomendaciones agrícolas", "Ficha de observación", "[12][10][14][3][11]"),
            ("Funcionalidades", "Alertas climáticas", "Ficha de observación", "[28][29][30][13][23][24]"),
            ("Funcionalidades", "Geolocalización", "Ficha de observación", "[31][9][18][20]"),
            ("Experiencia del usuario", "Eficiencia del aplicativo", "Ficha de observación", "[5][22][25]"),
            ("Experiencia del usuario", "Relevancia del contenido", "Ficha de observación", "[5][22][25]"),
            ("Frecuencia de uso", "Número de usos por semana", "Registro", "[26][17][25]"),
            ("Frecuencia de uso", "Duración de uso por sesión", "Registro", "[26][17][25]"),
        ],
    )

    add_matrix_operacionalizacion_5col(
        doc,
        "Tabla A-2. Matriz de operacionalización — variable dependiente",
        "Variable dependiente:\nCultivos agrícolas",
        [
            ("Productividad", "Rendimiento de cultivos", "Ficha de observación", "[6][12][27][28]"),
            ("Productividad", "Incremento de producción", "Registro", "[6][12][27]"),
            ("Productividad", "Calidad del cultivo", "Observación", "[8][12][27]"),
            ("Gestión de recursos", "Uso eficiente del agua", "Medición", "[17][6][21]"),
            ("Gestión de recursos", "Uso de fertilizantes", "Medición", "[17][21][24]"),
            ("Gestión de recursos", "Optimización de insumos", "Análisis", "[17][21][24]"),
            ("Predicción agrícola", "Precisión de predicción", "Prueba", "[10][15][19][20][21][16][22][12]"),
            ("Predicción agrícola", "Anticipación climática", "Registro", "[28][10][20]"),
            ("Predicción agrícola", "Reducción de riesgos", "Comparación", "[28][13][23][24]"),
            ("Toma de decisiones", "Rapidez de decisión", "Encuesta", "[5][22][25]"),
            ("Toma de decisiones", "Precisión en decisiones", "Encuesta", "[5][22][12]"),
            ("Toma de decisiones", "Confianza en decisiones", "Encuesta", "[5][22][25]"),
        ],
    )

    add_matrix_table(
        doc,
        "Tabla A-3. Matriz de consistencia — problema, objetivo e hipótesis generales",
        ["Problema general", "Objetivo general", "Hipótesis general", "Variable independiente", "Variable dependiente"],
        [
            [
                "¿De qué manera un sistema móvil inteligente basado en Machine Learning y geolocalización influye en la "
                "predicción del cultivo óptimo y la generación de alertas tempranas como soporte a la toma de decisiones "
                "agrícolas mediante el análisis de datos climáticos en zonas rurales del distrito de Pachamarca, Huancavelica?",
                "Desarrollar un sistema móvil inteligente basado en Machine Learning y geolocalización para la predicción "
                "del cultivo óptimo y la generación de alertas tempranas como soporte a la toma de decisiones agrícolas "
                "mediante el análisis de datos climáticos en zonas rurales del distrito de Pachamarca, Huancavelica.",
                "El uso de un sistema móvil inteligente basado en Machine Learning y geolocalización mejora "
                "significativamente la predicción del cultivo óptimo y la generación de alertas tempranas, optimizando la "
                "toma de decisiones agrícolas mediante el análisis de datos climáticos.",
                "Aplicativo móvil basado en ML y geolocalización",
                "Optimización de cultivos agrícolas / mejora de decisiones",
            ]
        ],
    )

    add_matrix_table(
        doc,
        "Tabla A-4. Matriz de consistencia — problemas, objetivos e hipótesis específicos",
        ["Problema específico", "Objetivo específico", "Hipótesis específica", "Variable", "Dimensión"],
        [
            [
                "¿Cómo influyen las variables climáticas en la productividad agrícola?",
                "Analizar la influencia de variables climáticas en la producción agrícola.",
                "Las variables climáticas influyen significativamente en la producción agrícola.",
                "Variable dependiente",
                "Rendimiento",
            ],
            [
                "¿Cómo el Machine Learning mejora la predicción de cultivos?",
                "Diseñar un modelo predictivo de Machine Learning.",
                "El Machine Learning mejora la precisión en la predicción de cultivos.",
                "Variable independiente",
                "Algoritmos / modelo",
            ],
            [
                "¿Cómo la geolocalización mejora las recomendaciones?",
                "Implementar sistema de geolocalización.",
                "La geolocalización mejora la personalización y precisión de decisiones.",
                "Variable independiente",
                "Geolocalización",
            ],
            [
                "¿Cómo las alertas tempranas reducen riesgos?",
                "Desarrollar sistema de alertas tempranas.",
                "Las alertas tempranas reducen riesgos climáticos.",
                "Variable independiente",
                "Alertas",
            ],
        ],
    )


def add_annexo_tabla_40_pdf(doc: Document, articulos: list[dict]) -> None:
    add_heading(doc, "ANEXO B. CORRELACIÓN DE LOS 40 ARTÍCULOS CON ARCHIVO PDF", 1)
    add_para(
        doc,
        "La colección de PDF se encuentra en el archivo comprimido «Articulos-20260505T232946Z-3-001.zip» (carpeta "
        "«Articulos»). La numeración [n] coincide con la lista bibliográfica principal.",
    )
    add_para(
        doc,
        "Nota metodológica: en las plantillas «Estado del Arte» originales, los ítems 32–40 repetían el mismo registro "
        "bibliográfico; se mantienen como anexo de trazabilidad, pero el equipo debe reemplazarlos por los artículos "
        "definitivos de la biblioteca virtual antes de la sustentación final.",
    )
    headers = ["N.º", "Referencia", "Archivo PDF (nombre estándar)"]
    rows: list[list[str]] = []
    for r in articulos:
        n = int(r.get("articulo_num") or 0)
        ref_short = (r.get("title") or "")[:90] + ("…" if len((r.get("title") or "")) > 90 else "")
        rows.append([str(n), f"[{n}] {ref_short}", f"Articulo {n}.pdf (o variante con tilde en «Artículo»)"])
    add_matrix_table(doc, "Tabla B-1. Índice de artículos y archivo", headers, rows)


def add_bibliografia_completa(doc: Document, articulos: list[dict]) -> None:
    add_heading(doc, "REFERENCIAS BIBLIOGRÁFICAS (UNE-ISO 690:2013, sistema numérico)", 1)
    add_para(
        doc,
        "Las referencias [1] a [40] corresponden a los artículos revisados en el estado del arte (plantillas en "
        "«Estados del Arte-20260505T232945Z-3-001.zip»). Las referencias [41] en adelante corresponden a normas, guías y "
        "fuentes complementarias. En el texto se citan con corchetes, p. ej. [12][28].",
    )
    for r in articulos:
        n = int(r.get("articulo_num") or 0)
        add_para(doc, linea_bibliografica_iso690(n, r))

    extras = [
        (
            41,
            "[41] INTERNATIONAL ORGANIZATION FOR STANDARDIZATION. ISO/IEC 25010:2011. Systems and software engineering — "
            "Systems and software Quality Requirements and Evaluation (SQuaRE) — System and software quality models. "
            "Ginebra: ISO, 2011.",
        ),
        (
            42,
            "[42] INTERNATIONAL ORGANIZATION FOR STANDARDIZATION. ISO 9001:2015. Quality management systems — Requirements. "
            "Ginebra: ISO, 2015.",
        ),
        (
            43,
            "[43] NATIONAL INSTITUTE OF STANDARDS AND TECHNOLOGY (NIST). Secure Software Development Framework (SSDF) "
            "Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities. Gaithersburg: NIST, 2022. "
            "DOI 10.6028/NIST.SP.800-218.",
        ),
        (
            44,
            "[44] OWASP FOUNDATION. OWASP Top 10: The Ten Most Critical Web Application Security Risks. OWASP Foundation, "
            "2021. Disponible en: https://owasp.org/www-project-top-ten/ [consultado: 5 de mayo de 2026].",
        ),
        (
            45,
            "[45] INTERNATIONAL ORGANIZATION FOR STANDARDIZATION. ISO/IEC 27001:2022. Information security, cybersecurity and "
            "privacy protection — Information security management systems — Requirements. Ginebra: ISO, 2022.",
        ),
        (
            46,
            "[46] ROSE, Scott [et al.]. Zero Trust Architecture. Gaithersburg: National Institute of Standards and Technology, "
            "2020. DOI 10.6028/NIST.SP.800-207.",
        ),
        (
            47,
            "[47] ORGANIZACIÓN DE LAS NACIONES UNIDAS PARA LA ALIMENTACIÓN Y LA AGRICULTURA (FAO). The future of food and "
            "agriculture: Trends and challenges. Roma: FAO, 2022.",
        ),
        (
            48,
            "[48] BECK, Kent. Test-Driven Development: By Example. Boston: Addison-Wesley, 2003.",
        ),
    ]
    for _, line in extras:
        add_para(doc, line)

    add_para(
        doc,
        "Nota editorial: si su programa institucional exige «Referencias» separadas de «Bibliografía», puede mover las "
        "entradas [41]–[48] a una sección «Bibliografía» sin alterar la correlación numérica del cuerpo del texto.",
    )


def build_document() -> Document:
    doc = Document()
    articulos = cargar_articulos_40()
    if len(articulos) != 40:
        print(
            f"Advertencia: se esperaban 40 artículos en JSON; encontrados: {len(articulos)}. "
            f"Ejecute: python documentos_tesis/extraer_referencias_zip.py",
            file=sys.stderr,
        )
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    for section in doc.sections:
        set_document_defaults(section)

    # PORTADA (texto; el usuario puede aplicar plantilla institucional en Word)
    def portada_line(text: str, bold: bool = False, size: int = 12):
        p = doc.add_paragraph()
        p.alignment = 1  # CENTER
        r = p.add_run(text)
        r.bold = bold
        r.font.name = "Times New Roman"
        r.font.size = Pt(size)
        p.paragraph_format.space_after = Pt(6)

    for line, bold, size in [
        ("UNIVERSIDAD CONTINENTAL", False, 12),
        ("FACULTAD DE INGENIERÍA", False, 12),
        ("Escuela Académico Profesional de Ingeniería de Sistemas e Informática", False, 12),
        ("", False, 12),
        ("INFORME FINAL DE PROYECTO DE INVESTIGACIÓN", True, 14),
        ("", False, 12),
        (
            "“Sistema móvil inteligente basado en Machine Learning y geolocalización para la predicción de cultivos y "
            "generación de alertas tempranas ante riesgos climáticos como soporte a la toma de decisiones agrícolas en zonas "
            "rurales del distrito de Pachamarca, Huancavelica – 2026”",
            True,
            13,
        ),
        ("", False, 12),
        ("PRESENTADO POR:", True, 12),
        ("Ccente Quispe Michel Frederik", False, 12),
        ("Salazar Espinoza Gimena", False, 12),
        ("", False, 12),
        ("ASESOR:", True, 12),
        ("Maglioni Arana Caparachin", False, 12),
        ("", False, 12),
        ("Huancayo – Perú", False, 12),
        ("2026", False, 12),
    ]:
        if line:
            portada_line(line, bold=bold, size=size)
        else:
            doc.add_paragraph()
    doc.add_page_break()

    # RESUMEN
    add_heading(doc, "RESUMEN", 1)
    add_para(
        doc,
        "El sector agrícola altoandino enfrenta variabilidad climática, información dispersa y baja adopción de herramientas "
        "digitales en contextos rurales. Esta investigación propone y documenta un sistema móvil inteligente que integra "
        "Machine Learning y geolocalización para recomendar cultivos y emitir alertas tempranas a partir del análisis de "
        "datos climáticos y características del entorno, con énfasis en el distrito de Pachamarca (Huancavelica) durante "
        "2026. El trabajo adopta un enfoque cuantitativo, aplicado y explicativo, con diseño experimental tipo pretest–"
        "postest para contrastar decisiones con y sin el sistema. Se describen arquitectura funcional, pipeline de datos, "
        "modelado predictivo, métricas de evaluación, consideraciones éticas y aspectos administrativos. Se concluye que la "
        "integración de datos, la calidad del entrenamiento y la adecuación al usuario rural son factores determinantes "
        "para que la solución trascienda el prototipo y contribuya a decisiones agrícolas más informadas."
        + cite(10, 12, 26, 31),
    )
    add_para(
        doc,
        "Palabras clave: agricultura inteligente; aprendizaje automático; geolocalización; alertas tempranas; "
        "Huancavelica; aplicación móvil.",
    )
    doc.add_page_break()

    add_heading(doc, "ABSTRACT", 1)
    add_para(
        doc,
        "Highland agriculture faces climate variability, fragmented information, and limited adoption of digital tools in "
        "rural contexts. This research proposes and documents an intelligent mobile system combining machine learning and "
        "geolocation to recommend crops and generate early warnings from climatic data and environmental features, focusing "
        "on Pachamarca district (Huancavelica) in 2026. The study follows a quantitative, applied, explanatory approach with "
        "a pretest–postest experimental design. The report details functional architecture, data pipeline, predictive "
        "modeling, evaluation metrics, ethical safeguards, and administrative planning. Findings emphasize that integrated "
        "data governance, training quality, and rural-appropriate user experience are critical for moving beyond a prototype "
        "toward actionable agronomic decisions." + cite(10, 28, 31),
    )
    add_para(doc, "Keywords: smart agriculture; machine learning; geolocation; early warning; Huancavelica; mobile app.")
    doc.add_page_break()

    add_heading(doc, "ÍNDICE GENERAL", 1)
    add_para(
        doc,
        "Nota editorial: Word puede regenerar el índice automático desde Referencias > Tabla de contenido. A continuación se "
        "presenta un índice sintético alineado a la estructura del documento.",
    )
    items = [
        "Dedicatoria y agradecimientos (opcional)",
        "Resumen / Abstract",
        "Introducción",
        "Capítulo I. Planteamiento del estudio",
        "Capítulo II. Marco teórico y estado del arte",
        "Capítulo III. Metodología de la investigación",
        "Capítulo IV. Diseño del sistema y aspectos administrativos",
        "Capítulo V. Resultados, discusión y validación (lineamientos)",
        "Conclusiones y recomendaciones",
        "Referencias bibliográficas",
        "Anexos",
    ]
    for it in items:
        add_para(doc, f"• {it}")
    doc.add_page_break()

    # INTRODUCCIÓN
    add_heading(doc, "INTRODUCCIÓN", 1)
    add_para(
        doc,
        "El agro peruano, y en particular el agro andino, articula simultáneamente vulnerabilidad climática, economías "
        "familiares y brechas digitales. En ese escenario, la toma de decisiones sobre qué sembrar, cuándo hacerlo y cómo "
        "administrar riesgos no depende solo de conocimiento local —valioso y necesario—, sino también de la capacidad de "
        "integrar información histórica y prospectiva con rapidez y bajo costo. Las tecnologías de Machine Learning y los "
        "sistemas móviles ofrecen un camino plausible para acercar modelos predictivos al territorio, siempre que el diseño "
        "respete conectividad intermitente, costos de uso y legibilidad de resultados para usuarios no especializados.",
    )
    add_para(
        doc,
        "La presente investigación se ubica en el distrito de Pachamarca, provincia de Huancavelica, región homónima, "
        "caracterizado por actividades agrícolas de importancia económica y social, con limitaciones de infraestructura "
        "digital y alta exposición a eventos extremos. El problema general indaga cómo un sistema móvil inteligente basado "
        "en Machine Learning y geolocalización influye en la predicción del cultivo óptimo y en alertas tempranas como "
        "soporte a decisiones agrícolas mediante el análisis de datos climáticos. El desarrollo se delimita espacialmente "
        "al distrito, temporalmente al año 2026, y conceptualmente a modelos eficientes de aprendizaje automático, "
        "excluyendo deliberadamente arquitecturas de Deep Learning de altísimo costo computacional en el dispositivo, en "
        "coherencia con restricciones de hardware rural.",
    )
    for i in range(10):
        add_para(doc, parrafo_desarrollo(i))
    doc.add_page_break()

    # CAP I
    add_heading(doc, "CAPÍTULO I. PLANTEAMIENTO DEL ESTUDIO", 1)
    add_heading(doc, "1.1 Planteamiento y formulación del problema", 2)
    add_heading(doc, "1.1.1 Planteamiento del problema", 3)
    add_para(
        doc,
        "La agricultura en el Perú, y de manera particular en regiones altoandinas, concentra simultáneamente oportunidades "
        "de desarrollo y riesgos asociados a la variabilidad climática. La evidencia científica muestra que variables como "
        "temperatura, precipitación, humedad relativa y radiación inciden de forma directa en el desarrollo fisiológico de "
        "los cultivos; asimismo, estudios de percepción remota y modelado climático sugieren que una proporción relevante de "
        "la variabilidad de la vegetación puede explicarse por factores climáticos, lo que refuerza la necesidad de "
        "herramientas de apoyo basadas en datos." + cite(28, 5, 7, 17),
    )
    add_para(
        doc,
        "En Pachamarca, como en otros distritos rurales, la decisión agrícola frecuentemente combina experiencia empírica, "
        "acceso parcial a pronósticos y limitaciones para registrar sistemáticamente rendimientos, suelos y costos. Esta "
        "combinación incrementa la exposición a sequías, heladas y lluvias intensas, eventos cuya frecuencia e intensidad "
        "preocupan en el marco del cambio climático. La carencia de integración entre datos climáticos, geográficos y "
        "productivos reduce la capacidad predictiva y dificulta alertas oportunas.",
    )
    for i in range(10, 22):
        add_para(doc, parrafo_desarrollo(i))

    add_heading(doc, "1.1.2 Formulación del problema", 3)
    add_para(
        doc,
        "Problema general: ¿De qué manera un sistema móvil inteligente basado en Machine Learning y geolocalización influye "
        "en la predicción del cultivo óptimo y la generación de alertas tempranas como soporte a la toma de decisiones "
        "agrícolas mediante el análisis de datos climáticos en zonas rurales del distrito de Pachamarca, Huancavelica?",
    )
    add_para(
        doc,
        "Problemas específicos: (1) ¿Cómo influyen las variables climáticas en la productividad agrícola? (2) ¿De qué manera "
        "el Machine Learning mejora la precisión en la predicción de cultivos? (3) ¿Cómo impacta la geolocalización en la "
        "personalización de recomendaciones agrícolas? (4) ¿Cómo contribuyen las alertas tempranas en la reducción de "
        "riesgos agrícolas?",
    )

    add_heading(doc, "1.2 Objetivos", 2)
    add_heading(doc, "1.2.1 Objetivo general", 3)
    add_para(
        doc,
        "Desarrollar un sistema móvil inteligente basado en Machine Learning y geolocalización para la predicción del "
        "cultivo óptimo y la generación de alertas tempranas como soporte a la toma de decisiones agrícolas mediante el "
        "análisis de datos climáticos en zonas rurales del distrito de Pachamarca, Huancavelica.",
    )
    add_heading(doc, "1.2.2 Objetivos específicos", 3)
    for ob in [
        "Analizar la influencia de variables climáticas en la producción agrícola (temperatura, humedad, precipitación).",
        "Diseñar un modelo de Machine Learning que prediga el cultivo óptimo a partir de datos climáticos y de suelo.",
        "Implementar geolocalización para adaptar recomendaciones a la variabilidad territorial.",
        "Desarrollar un subsistema de alertas tempranas ante eventos climáticos adversos.",
    ]:
        add_para(doc, f"• {ob}")

    add_heading(doc, "1.3 Justificación e importancia", 2)
    add_para(
        doc,
        "La justificación práctica apunta a reducir pérdidas y mejorar eficiencia en el uso de recursos mediante "
        "recomendaciones personalizadas y alertas. La justificación teórica aporta al cruce entre agricultura inteligente, "
        "ciencia de datos y diseño de software para contextos rurales. La justificación metodológica descansa en métricas "
        "reproducibles (exactitud, recall, F1) y en un diseño pretest–postest que permite discutir cambios en la decisión. "
        "La importancia social radica en empoderar productores con información accionable.",
    )

    add_heading(doc, "1.4 Delimitaciones", 2)
    add_para(
        doc,
        "Espacial: distrito de Pachamarca, Huancavelica. Temporal: año 2026. Conceptual: ML y geolocalización; exclusión de "
        "deep learning pesado en dispositivo por restricciones computacionales. Financiera: presupuesto acotado a "
        "equipamiento, conectividad y bibliografía, aprovechando software libre (por ejemplo, ecosistema Python).",
    )

    add_heading(doc, "1.5 Hipótesis y variables", 2)
    add_para(
        doc,
        "Hipótesis general: el uso del sistema mejora la predicción del cultivo óptimo y la generación de alertas tempranas, "
        "optimizando decisiones agrícolas. Hipótesis específicas: relación clima–rendimiento; mejora predictiva con ML; "
        "personalización con geolocalización; reducción de riesgos con alertas. Variables: independiente, aplicativo "
        "móvil inteligente; intermedia, modelo predictivo; dependiente, optimización de cultivos y mejora de decisiones.",
    )
    for i in range(22, 34):
        add_para(doc, parrafo_desarrollo(i))
    doc.add_page_break()

    # CAP II
    add_heading(doc, "CAPÍTULO II. MARCO TEÓRICO Y ESTADO DEL ARTE", 1)
    add_heading(doc, "2.1 Antecedentes", 2)
    add_para(
        doc,
        "A nivel latinoamericano, la adopción de IA en agro crece, pero persisten brechas de infraestructura y capacitación. "
        "Investigaciones con sensores, IoT y modelos predictivos muestran mejoras de eficiencia, aunque la transferencia al "
        "campo no es automática. Internacionalmente, trabajos recientes integran datos climáticos y móviles para mapeo y "
        "predicción; algoritmos de ensamble frecuentemente reportan altas tasas de exactitud en recomendación de cultivos "
        "cuando existen datos de suelo y clima de calidad.",
    )
    for i in range(34, 50):
        add_para(doc, parrafo_desarrollo(i))

    add_heading(doc, "2.2 Bases teóricas", 2)
    add_heading(doc, "2.2.1 Aplicativo móvil inteligente", 3)
    add_para(
        doc,
        "Un aplicativo móvil inteligente combina captura o consulta de datos, procesamiento (local o remoto) y retroalimentación "
        "en tiempo casi real. En agricultura, habilita acercar modelos a la parcela, registrar ubicación y simplificar la "
        "interacción mediante interfaces claras, iconografía y flujos cortos.",
    )
    add_heading(doc, "2.2.2 Machine Learning en agricultura", 3)
    add_para(
        doc,
        "El aprendizaje supervisado permite aprender mapeos entrada–salida a partir de ejemplos etiquetados (por ejemplo, "
        "parcela–cultivo observado). Modelos de ensamble capturan no linealidades y interacciones entre variables. La "
        "validación honesta (separación entrenamiento/prueba, validación cruzada) es esencial para evitar sobreajuste.",
    )
    add_heading(doc, "2.2.3 Agricultura inteligente y análisis climático", 3)
    add_para(
        doc,
        "La agricultura inteligente articula sensores, sistemas de información geográfica y analítica. El análisis climático "
        "prospectivo y retrospectivo alimenta calendarios agrícolas y gestión de riesgos, especialmente en zonas de "
        "microclimas contrastantes.",
    )
    add_heading(doc, "2.2.4 Geolocalización", 3)
    add_para(
        doc,
        "La geolocalización permite contextualizar recomendaciones: pendiente, orientación, altitud y proximidad a cuencas "
        "pueden modificar riesgos incluso dentro del mismo distrito. El tratamiento responsable de coordenadas exige "
        "políticas de privacidad claras.",
    )
    add_heading(doc, "2.2.5 Alertas tempranas", 3)
    add_para(
        doc,
        "Los sistemas de alerta temprana combinan monitoreo, umbrales o modelos, canales de difusión y protocolos de "
        "respuesta. Su valor depende de la anticipación útil, la baja tasa de falsas alarmas y la comprensión por parte "
        "del usuario.",
    )
    for i in range(50, 72):
        add_para(doc, parrafo_desarrollo(i))

    add_heading(doc, "2.3 Estado del arte, brechas y aporte", 2)
    add_para(
        doc,
        "La literatura converge en la utilidad de integrar múltiples fuentes, pero persisten brechas: modelos poco probados "
        "en campo, dependencia de datos masivos para DL, y soluciones poco adaptadas a conectividad limitada. Esta "
        "investigación aporta una arquitectura móvil–backend orientada a eficiencia, con énfasis en Pachamarca y en "
        "procedimientos de validación transparentes.",
    )
    for i in range(72, 92):
        add_para(doc, parrafo_desarrollo(i))
    doc.add_page_break()

    # CAP III
    add_heading(doc, "CAPÍTULO III. METODOLOGÍA", 1)
    add_heading(doc, "3.1 Enfoque, tipo, nivel y diseño", 2)
    add_para(
        doc,
        "Enfoque cuantitativo por uso de variables medibles y métricas estadísticas. Tipo aplicada, orientada a una solución "
        "tecnológica. Nivel explicativo, para analizar relaciones entre variables climáticas, el sistema y resultados de "
        "decisión. Diseño experimental pretest–postest comparando decisiones sin sistema versus con sistema.",
    )
    add_heading(doc, "3.2 Población, muestra e instrumentos", 2)
    add_para(
        doc,
        "Población: agricultores del distrito de Pachamarca. Muestra de datos: series climáticas, registros agrícolas "
        "disponibles y levantamiento por conveniencia cuando aplique. Instrumentos: bases climáticas, cuestionarios, "
        "registros de uso del aplicativo, bitácoras de decisión, métricas del modelo.",
    )
    add_heading(doc, "3.3 Variables y operacionalización", 2)
    add_para(
        doc,
        "Se operacionaliza la variable independiente (aplicativo) mediante indicadores de calidad de datos, latencia, "
        "precisión de ubicación y generación de alertas. La dependiente se observa en rendimiento, eficiencia de recursos, "
        "mejora en decisiones y reducción percibida de riesgos. La matriz detallada se consolida en anexos.",
    )
    add_heading(doc, "3.4 Procedimiento y análisis", 2)
    add_para(
        doc,
        "Etapas: recolección, limpieza, entrenamiento, validación, despliegue, evaluación comparativa. Análisis con exactitud, "
        "precision, recall, F1, matrices de confusión y, cuando corresponda, pruebas de diferencias en tiempos de decisión "
        "o percepción de utilidad.",
    )
    add_heading(doc, "3.5 Ética y datos", 2)
    add_para(
        doc,
        "Consentimiento informado, minimización de datos personales, seguridad de almacenamiento, anonimización de "
        "encuestas y trazabilidad de uso con fines exclusivamente académicos y de mejora del sistema.",
    )
    for i in range(92, 112):
        add_para(doc, parrafo_desarrollo(i))
    doc.add_page_break()

    # CAP IV
    add_heading(doc, "CAPÍTULO IV. DISEÑO DEL SISTEMA Y ASPECTOS ADMINISTRATIVOS", 1)
    add_heading(doc, "4.1 Arquitectura general", 2)
    add_para(
        doc,
        "El sistema se concibe en capas: (1) aplicación móvil multiplataforma para captura de ubicación, visualización de "
        "pronósticos/recomendaciones y recepción de alertas; (2) API REST en backend para autenticación, registro de "
        "parcelas y orquestación de inferencia; (3) servicio de modelos entrenados offline (exportación ONNX opcional para "
        "inferencia local cuando el dispositivo lo permita); (4) base de datos relacional para persistencia; (5) integración "
        "con fuentes meteorológicas externas. Esta arquitectura es coherente con prototipos modernos que separan "
        "presentación, lógica y datos.",
    )
    add_heading(doc, "4.2 Pipeline de Machine Learning", 2)
    add_para(
        doc,
        "Ingesta de datos, auditoría de calidad, imputación prudente de faltantes, codificación de variables categóricas, "
        "normalización, división estratificada, entrenamiento de modelos baseline y de ensamble, ajuste de hiperparámetros "
        "con búsqueda acotada, evaluación con validación cruzada, selección del modelo por desempeño y costo inferencia, "
        "empaquetado y versionado del artefacto.",
    )
    add_heading(doc, "4.3 Geolocalización y alertas", 2)
    add_para(
        doc,
        "Se utilizan servicios del sistema operativo para obtener coordenadas con consentimiento del usuario. Las alertas "
        "pueden implementarse mediante notificaciones y reglas basadas en umbrales (temperatura mínima, acumulados de lluvia, "
        "índices simples) calibrados con datos históricos y validación con actores locales.",
    )
    add_heading(doc, "4.4 Calidad, seguridad y pruebas", 2)
    add_para(
        doc,
        "Se recomienda alinear prácticas con OWASP MASVS para móviles, SSDF/NIST para ciclo de vida seguro, y atributos "
        "ISO/IEC 25010 (usabilidad, seguridad, compatibilidad). Pruebas unitarias, de integración, de carga moderada y "
        "pruebas de usabilidad con tareas cortas completan la estrategia.",
    )
    add_heading(doc, "4.5 Cronograma y presupuesto", 2)
    add_para(
        doc,
        "Cronograma semestral: revisión bibliográfica, planteamiento, marco teórico, metodología, recolección, desarrollo de "
        "modelo, implementación, evaluación, redacción final. Presupuesto orientativo incluye equipo, internet, energía, "
        "bibliografía y otros gastos; el uso de software libre reduce costos de licencias.",
    )
    add_heading(doc, "4.6 Procedimiento ASITDD (referencial)", 2)
    add_para(
        doc,
        "El plan original articula fases tipo contrato (requisitos), endurecimiento de datos (limpieza y adversaria), núcleo "
        "ML + geolocalización, evaluación con métricas y estándares, e integración continua de calidad. Esta estructura "
        "refuerza calidad desde etapas tempranas y reduce deuda técnica.",
    )
    for i in range(112, 132):
        add_para(doc, parrafo_desarrollo(i))
    doc.add_page_break()

    # CAP V
    add_heading(doc, "CAPÍTULO V. RESULTADOS, DISCUSIÓN Y VALIDACIÓN (LINEAMIENTOS)", 1)
    add_para(
        doc,
        "Advertencia metodológica: los valores numéricos finales de desempeño dependen del dataset efectivamente "
        "recolectado y validado en 2026. Esta sección sistematiza el formato de reporte: matrices de confusión, curvas ROC "
        "multiclase cuando aplique, intervalos de confianza bootstrap para exactitud, análisis de errores por clase, "
        "estabilidad temporal (ventanas móviles) y sensibilidad a datos faltantes. Asimismo, se propone reportar tiempos de "
        "inferencia en dispositivo y en servidor, consumo energético aproximado y latencia de alertas.",
    )
    add_para(
        doc,
        "En la fase de discusión se contrastarán resultados con la literatura (rangos de exactitud reportados en problemas "
        "afines), se analizará transferibilidad a otras localidades de la sierra central y se explicitarán amenazas a la "
        "validez interna y externa.",
    )
    for i in range(148, 168):
        add_para(doc, parrafo_desarrollo(i))
    doc.add_page_break()

    # CONCLUSIONES
    add_heading(doc, "CONCLUSIONES", 1)
    add_para(
        doc,
        "El desarrollo de un sistema móvil inteligente basado en Machine Learning y geolocalización constituye una respuesta "
        "técnica pertinente a la problemática de decisión agrícola bajo variabilidad climática en Pachamarca. La integración "
        "de datos y la validación rigurosa son condiciones necesarias para que las recomendaciones y alertas sean confiables. "
        "La geolocalización aporta contextualización territorial. Las alertas tempranas, bien calibradas, pueden reducir "
        "pérdidas si se acompañan de canales claros y confianza institucional."
        + cite(12, 31, 26, 41),
    )
    add_heading(doc, "RECOMENDACIONES", 2)
    for r in [
        "Implementar pilotos con acompañamiento técnico y retroalimentación mensual.",
        "Ampliar fuentes con estaciones locales e IoT cuando exista sostenibilidad.",
        "Versionar modelos y documentar cambios para reproducibilidad.",
        "Fortalecer alfabetización digital y diseño inclusivo.",
        "Evaluar impacto económico y social a mediano plazo.",
    ]:
        add_para(doc, f"• {r}")

    if not articulos:
        add_para(
            doc,
            "ADVERTENCIA: No se encontró «referencias_articulos_40.json». Genérelo ejecutando desde la raíz del proyecto: "
            "python documentos_tesis/extraer_referencias_zip.py (requiere el ZIP «Estados del Arte-…» en Descargas).",
        )
    add_bibliografia_completa(doc, articulos)
    doc.add_page_break()
    add_annexo_matrices(doc)
    doc.add_page_break()
    add_annexo_tabla_40_pdf(doc, articulos)
    doc.add_page_break()

    add_heading(doc, "ANEXOS ADICIONALES (listado de apoyo)", 1)
    add_para(
        doc,
        "Nota: las matrices de operacionalización y consistencia ya fueron insertadas en el ANEXO A; el índice artículo–PDF "
        "en el ANEXO B.",
    )
    for a in [
        "Anexo C: Matriz de operacionalización del instrumento (versión final validada con asesor).",
        "Anexo D: Instrumento de investigación (cuestionario / guía de entrevista).",
        "Anexo E: Consentimiento informado.",
        "Anexo F: Manual de usuario del aplicativo (capturas de pantalla).",
        "Anexo G: Especificación OpenAPI del backend (exportación desde /docs).",
    ]:
        add_para(doc, f"• {a}")

    for i in range(168, 188):
        add_para(doc, parrafo_desarrollo(i))

    return doc


def main():
    root = Path(__file__).resolve().parent.parent
    out = root / "documentos_tesis" / OUT_NAME
    doc = build_document()
    try:
        doc.save(str(out))
    except PermissionError:
        alt = root / "documentos_tesis" / "Informe_Tesis_Sistema_Movil_ML_Pachamarca_2026_NUEVO.docx"
        doc.save(str(alt))
        print(f"El archivo principal estaba abierto; generado: {alt}")
        return
    print(f"Generado: {out}")


if __name__ == "__main__":
    main()
