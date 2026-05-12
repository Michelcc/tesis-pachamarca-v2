"""Páginas preliminares del anteproyecto: aprobación, dedicatoria, agradecimiento,
resumen, abstract, índices.
"""
from __future__ import annotations

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.shared import Cm, Pt

from styles import (
    BODY_FONT_SIZE,
    FONT_FAMILY,
    H1_FONT_SIZE,
    add_centered_paragraph,
    add_justified_paragraph,
    add_table_of_figures,
    add_table_of_tables,
    add_toc,
)


def add_hoja_aprobacion(document: Document) -> None:
    """Hoja de aprobación con espacios para firma del asesor y jurado."""
    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("HOJA DE APROBACIÓN")
    run.bold = True
    run.font.name = FONT_FAMILY
    run.font.size = H1_FONT_SIZE

    document.add_paragraph()
    document.add_paragraph()

    add_justified_paragraph(
        document,
        "El presente proyecto de investigación, presentado por los bachilleres "
        "Ccente Quispe, Michel Frederik; Salazar Espinoza, Gimena y Maglioni Arana, "
        "Caparachin, ha sido revisado y aprobado por el asesor y los miembros del "
        "jurado evaluador, conforme a los lineamientos establecidos por la Escuela "
        "Académico Profesional de Ingeniería de Sistemas e Informática de la "
        "Universidad Continental.",
        indent=False,
    )

    for _ in range(3):
        document.add_paragraph()

    for rol in ["Asesor", "Presidente del Jurado", "Secretario del Jurado", "Vocal del Jurado"]:
        firma_p = document.add_paragraph()
        firma_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        firma_p.add_run("_" * 50)

        rol_p = document.add_paragraph()
        rol_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        rol_run = rol_p.add_run(rol)
        rol_run.bold = True
        rol_run.font.name = FONT_FAMILY
        rol_run.font.size = BODY_FONT_SIZE

        nombre_p = document.add_paragraph()
        nombre_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        nombre_p.add_run("[Nombre completo y grado académico]").italic = True

        document.add_paragraph()

    document.add_page_break()


def add_dedicatoria(document: Document) -> None:
    """Dedicatoria del equipo de tesis."""
    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = p.add_run("DEDICATORIA")
    run.bold = True
    run.font.name = FONT_FAMILY
    run.font.size = H1_FONT_SIZE

    for _ in range(8):
        document.add_paragraph()

    texto = (
        "A nuestros padres, quienes con su sacrificio diario nos brindaron la "
        "oportunidad de estudiar; a los agricultores del distrito de Pachamarca, "
        "cuya labor silenciosa sustenta la mesa de millones de peruanos; y a "
        "todos los docentes que con paciencia y compromiso forjan profesionales "
        "al servicio del desarrollo del país."
    )
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    paragraph.paragraph_format.right_indent = Cm(2)
    paragraph.paragraph_format.left_indent = Cm(6)
    paragraph.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    run = paragraph.add_run(texto)
    run.italic = True
    run.font.name = FONT_FAMILY
    run.font.size = BODY_FONT_SIZE

    paragraph_firma = document.add_paragraph()
    paragraph_firma.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    paragraph_firma.paragraph_format.right_indent = Cm(2)
    run_firma = paragraph_firma.add_run("Los autores")
    run_firma.italic = True
    run_firma.bold = True
    run_firma.font.name = FONT_FAMILY
    run_firma.font.size = BODY_FONT_SIZE

    document.add_page_break()


def add_agradecimiento(document: Document) -> None:
    """Agradecimientos del equipo."""
    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("AGRADECIMIENTO")
    run.bold = True
    run.font.name = FONT_FAMILY
    run.font.size = H1_FONT_SIZE

    document.add_paragraph()
    document.add_paragraph()

    parrafos = [
        "Expresamos nuestro más sincero agradecimiento a la Universidad Continental "
        "y, en particular, a la Facultad de Ingeniería y a la Escuela Académico "
        "Profesional de Ingeniería de Sistemas e Informática, por la formación "
        "académica integral y los recursos brindados durante nuestra etapa de pregrado.",
        "Agradecemos a nuestro asesor por su orientación rigurosa, sus observaciones "
        "constructivas y su disposición para acompañarnos a lo largo de la "
        "elaboración del presente proyecto de investigación.",
        "Reconocemos también la valiosa colaboración de las autoridades de la "
        "Municipalidad Distrital de Pachamarca, de la Agencia Agraria de Churcampa "
        "y del Servicio Nacional de Meteorología e Hidrología del Perú (SENAMHI), "
        "cuya información y apertura institucional permitieron contextualizar el "
        "estudio en condiciones reales de la sierra de Huancavelica.",
        "Finalmente, agradecemos a los agricultores y comuneros del distrito de "
        "Pachamarca, cuya sabiduría ancestral, paciencia y disposición para "
        "compartir sus experiencias dieron sentido y propósito al presente trabajo.",
    ]
    for parr in parrafos:
        add_justified_paragraph(document, parr, indent=True)

    document.add_paragraph()

    p_firma = document.add_paragraph()
    p_firma.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = p_firma.add_run("Los autores")
    run.italic = True
    run.bold = True
    run.font.name = FONT_FAMILY
    run.font.size = BODY_FONT_SIZE

    document.add_page_break()


def add_resumen(document: Document) -> None:
    """Resumen del proyecto en español (250-300 palabras) + palabras clave."""
    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("RESUMEN")
    run.bold = True
    run.font.name = FONT_FAMILY
    run.font.size = H1_FONT_SIZE

    document.add_paragraph()

    parrafos = [
        "El presente proyecto de investigación tiene por objetivo desarrollar un "
        "sistema móvil inteligente basado en Machine Learning y geolocalización "
        "para la predicción del cultivo óptimo y la generación de alertas "
        "tempranas ante riesgos climáticos en el distrito de Pachamarca, "
        "provincia de Churcampa, región Huancavelica. La investigación se "
        "fundamenta en la creciente necesidad de fortalecer la toma de "
        "decisiones agrícolas en zonas altoandinas, donde la variabilidad "
        "climática, la limitada adopción tecnológica y la escasa integración "
        "de datos comprometen la productividad y la sostenibilidad del sector.",
        "El estudio adopta un enfoque cuantitativo, de tipo aplicado y nivel "
        "explicativo, con diseño experimental pretest-postest. La población "
        "está conformada por agricultores del distrito de Pachamarca, "
        "considerando una muestra no probabilística por conveniencia. Para el "
        "componente predictivo se entrenan y comparan modelos de Random Forest "
        "y XGBoost utilizando variables climáticas (temperatura, humedad, "
        "precipitación), del suelo (pH, nitrógeno, fósforo, potasio) y "
        "geográficas (latitud, longitud, altitud). El modelo de "
        "recomendación de cultivos se exporta al formato ONNX para su "
        "ejecución sin conexión en la aplicación móvil, mientras que el "
        "modelo de alertas tempranas opera en el servidor con datos "
        "actualizados de NASA POWER, OpenWeatherMap y SENAMHI.",
        "El sistema se desarrolla bajo el enfoque ASITDD (AI-Symbiotic "
        "Integrity Test-Driven Development), integrando Test-Driven "
        "Development, Behavior-Driven Development y Security-Driven "
        "Development, así como los estándares ISO/IEC 25010, OWASP Top 10 "
        "y NIST SP 800-218. La validación contempla métricas de aprendizaje "
        "automático (accuracy, precisión, recall y F1), pruebas estadísticas "
        "inferenciales (prueba t pareada o Wilcoxon) y un instrumento "
        "validado por juicio de expertos mediante el coeficiente V de Aiken. "
        "Se espera que el sistema mejore significativamente la precisión en "
        "la predicción de cultivos y reduzca la exposición al riesgo "
        "climático, contribuyendo al desarrollo sostenible de las "
        "comunidades agrícolas de la sierra peruana.",
    ]
    for parr in parrafos:
        add_justified_paragraph(document, parr, indent=True)

    document.add_paragraph()

    p_pc = document.add_paragraph()
    p_pc.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_pc.paragraph_format.first_line_indent = Cm(0)
    run_label = p_pc.add_run("Palabras clave: ")
    run_label.bold = True
    run_label.font.name = FONT_FAMILY
    run_label.font.size = BODY_FONT_SIZE
    run_keys = p_pc.add_run(
        "Machine Learning; geolocalización; predicción de cultivos; alertas "
        "tempranas; agricultura inteligente; sierra peruana; Pachamarca; ONNX."
    )
    run_keys.font.name = FONT_FAMILY
    run_keys.font.size = BODY_FONT_SIZE

    document.add_page_break()


def add_abstract(document: Document) -> None:
    """Abstract en inglés + keywords."""
    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("ABSTRACT")
    run.bold = True
    run.font.name = FONT_FAMILY
    run.font.size = H1_FONT_SIZE

    document.add_paragraph()

    parrafos = [
        "This research project aims to develop an intelligent mobile system "
        "based on Machine Learning and geolocation to predict the optimal "
        "crop and to issue early warnings against climatic risks in the "
        "rural district of Pachamarca, province of Churcampa, region of "
        "Huancavelica, Peru. The study addresses the need to strengthen "
        "agricultural decision-making in high-Andean areas, where climate "
        "variability, limited technology adoption, and scarce data "
        "integration compromise productivity and sustainability.",
        "The study follows a quantitative, applied and explanatory approach "
        "with a pretest-postest experimental design. The population "
        "comprises farmers of the Pachamarca district, with a non-"
        "probabilistic convenience sample. The predictive component trains "
        "and compares Random Forest and XGBoost models using climatic "
        "variables (temperature, humidity, precipitation), soil variables "
        "(pH, nitrogen, phosphorus, potassium), and geographic variables "
        "(latitude, longitude, altitude). The crop recommendation model is "
        "exported to ONNX format for offline on-device inference within the "
        "mobile application, while the early warning model runs on the "
        "server using up-to-date data from NASA POWER, OpenWeatherMap and "
        "SENAMHI.",
        "The system is developed under the ASITDD (AI-Symbiotic Integrity "
        "Test-Driven Development) approach, integrating Test-Driven "
        "Development, Behavior-Driven Development and Security-Driven "
        "Development, as well as the ISO/IEC 25010, OWASP Top 10 and NIST "
        "SP 800-218 standards. Validation includes machine learning metrics "
        "(accuracy, precision, recall, and F1-score), inferential "
        "statistical tests (paired t-test or Wilcoxon), and an instrument "
        "validated by expert judgement through Aiken's V coefficient. The "
        "expected outcome is a significant improvement in crop prediction "
        "accuracy and a reduction of exposure to climatic risk, contributing "
        "to the sustainable development of agricultural communities in the "
        "Peruvian highlands.",
    ]
    for parr in parrafos:
        add_justified_paragraph(document, parr, indent=True)

    document.add_paragraph()

    p_kw = document.add_paragraph()
    p_kw.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_kw.paragraph_format.first_line_indent = Cm(0)
    run_label = p_kw.add_run("Keywords: ")
    run_label.bold = True
    run_label.font.name = FONT_FAMILY
    run_label.font.size = BODY_FONT_SIZE
    run_keys = p_kw.add_run(
        "Machine Learning; geolocation; crop prediction; early warning; "
        "smart agriculture; Peruvian Andes; Pachamarca; ONNX."
    )
    run_keys.font.name = FONT_FAMILY
    run_keys.font.size = BODY_FONT_SIZE

    document.add_page_break()


def add_indices(document: Document) -> None:
    """Inserta el índice general, de tablas y de figuras."""
    add_toc(document)
    document.add_page_break()

    add_table_of_tables(document)
    document.add_page_break()

    add_table_of_figures(document)
    document.add_page_break()


def add_lista_simbolos(document: Document) -> None:
    """Lista de símbolos y abreviaturas utilizados en el documento."""
    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("LISTA DE SÍMBOLOS Y ABREVIATURAS")
    run.bold = True
    run.font.name = FONT_FAMILY
    run.font.size = H1_FONT_SIZE
    document.add_paragraph()

    abreviaturas = [
        ("AI", "Artificial Intelligence (Inteligencia Artificial)."),
        ("ASITDD", "AI-Symbiotic Integrity Test-Driven Development."),
        ("API", "Application Programming Interface."),
        ("BDD", "Behavior-Driven Development."),
        ("CENEPRED", "Centro Nacional de Estimación, Prevención y Reducción del Riesgo de Desastres."),
        ("DOI", "Digital Object Identifier."),
        ("DEM", "Digital Elevation Model (Modelo Digital de Elevación)."),
        ("FAO", "Food and Agriculture Organization of the United Nations."),
        ("FCM", "Firebase Cloud Messaging."),
        ("F1", "Métrica armónica entre precisión y recall."),
        ("GPS", "Global Positioning System."),
        ("INEI", "Instituto Nacional de Estadística e Informática."),
        ("INIA", "Instituto Nacional de Innovación Agraria."),
        ("IoT", "Internet of Things (Internet de las Cosas)."),
        ("ISO", "International Organization for Standardization."),
        ("JWT", "JSON Web Token."),
        ("LSTM", "Long Short-Term Memory."),
        ("MAE", "Mean Absolute Error."),
        ("MIDAGRI", "Ministerio de Desarrollo Agrario y Riego del Perú."),
        ("ML", "Machine Learning (Aprendizaje Automático)."),
        ("NASA POWER", "NASA Prediction of Worldwide Energy Resources."),
        ("NIST", "National Institute of Standards and Technology."),
        ("NPK", "Nitrógeno, Fósforo y Potasio."),
        ("ONNX", "Open Neural Network Exchange."),
        ("OWASP", "Open Worldwide Application Security Project."),
        ("PostGIS", "Extensión espacial de PostgreSQL."),
        ("REST", "Representational State Transfer."),
        ("SDD", "Security-Driven Development."),
        ("SENAMHI", "Servicio Nacional de Meteorología e Hidrología del Perú."),
        ("SIEA", "Sistema Integrado de Estadísticas Agrarias."),
        ("SIG", "Sistema de Información Geográfica."),
        ("SUNEDU", "Superintendencia Nacional de Educación Superior Universitaria."),
        ("SVM", "Support Vector Machine."),
        ("TDD", "Test-Driven Development."),
        ("TIC", "Tecnologías de la Información y la Comunicación."),
        ("UC", "Universidad Continental."),
        ("UML", "Unified Modeling Language."),
        ("XGBoost", "Extreme Gradient Boosting."),
    ]
    for sigla, descripcion in abreviaturas:
        paragraph = document.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        paragraph.paragraph_format.first_line_indent = Cm(0)
        paragraph.paragraph_format.left_indent = Cm(2.5)
        paragraph.paragraph_format.first_line_indent = Cm(-2.5)
        run_sigla = paragraph.add_run(f"{sigla}\t")
        run_sigla.bold = True
        run_sigla.font.name = FONT_FAMILY
        run_sigla.font.size = BODY_FONT_SIZE
        run_desc = paragraph.add_run(descripcion)
        run_desc.font.name = FONT_FAMILY
        run_desc.font.size = BODY_FONT_SIZE

    document.add_page_break()
