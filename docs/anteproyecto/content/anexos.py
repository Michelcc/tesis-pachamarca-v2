"""Anexos del proyecto de investigación."""
from __future__ import annotations

from docx import Document

from helpers import add_table, add_table_caption, write_section
from styles import BODY_FONT_SIZE, FONT_FAMILY, H1_FONT_SIZE
from docx.enum.text import WD_ALIGN_PARAGRAPH


def _append_title(document: Document, text: str) -> None:
    paragraph = document.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run(text)
    run.bold = True
    run.font.name = FONT_FAMILY
    run.font.size = H1_FONT_SIZE
    document.add_paragraph()


def add_anexos(document: Document) -> None:
    _append_title(document, "ANEXOS")

    # Anexo 01
    _append_title(document, "ANEXO 01 – MATRIZ DE CONSISTENCIA")
    add_table_caption(document, 11, "Matriz de consistencia (problema, objetivo e hipótesis)")
    add_table(
        document,
        headers=["Problema general", "Objetivo general", "Hipótesis general"],
        rows=[
            [
                "¿De qué manera un sistema móvil inteligente basado en ML y "
                "geolocalización influye en la predicción del cultivo óptimo y en "
                "alertas tempranas en Pachamarca?",
                "Desarrollar un sistema móvil inteligente basado en ML y "
                "geolocalización para la predicción del cultivo óptimo y alertas "
                "tempranas en Pachamarca.",
                "El sistema mejora significativamente la predicción y reduce el "
                "riesgo climático percibido.",
            ],
        ],
        column_widths_cm=[5.5, 5.5, 5.0],
    )
    document.add_page_break()

    # Anexo 02
    _append_title(document, "ANEXO 02 – MATRIZ DE OPERACIONALIZACIÓN DE VARIABLES")
    write_section(
        document,
        "Variable independiente: Aplicativo móvil inteligente",
        [
            "Ver Tabla 1 del Capítulo I para el detalle de dimensiones e indicadores.",
        ],
        level=3,
    )
    write_section(
        document,
        "Variable dependiente: Optimización de cultivos agrícolas",
        [
            "Ver Tabla 2 del Capítulo I para el detalle de dimensiones e indicadores.",
        ],
        level=3,
    )
    document.add_page_break()

    # Anexo 03
    _append_title(document, "ANEXO 03 – MATRIZ DE OPERACIONALIZACIÓN DEL INSTRUMENTO")
    add_table_caption(document, 12, "Relación pregunta–indicador–dimensión")
    add_table(
        document,
        headers=["Ítem", "Pregunta", "Dimensión", "Indicador"],
        rows=[
            [
                "P01",
                "¿Qué cultivo sembró en su última campaña?",
                "Rendimiento",
                "Tipo de cultivo",
            ],
            [
                "P02",
                "¿Ha perdido más del 30 % de su cosecha por clima en los últimos dos años?",
                "Riesgo climático",
                "Pérdidas percibidas",
            ],
            [
                "P03",
                "¿Con qué frecuencia consulta información meteorológica?",
                "Toma de decisiones",
                "Uso de información",
            ],
            [
                "P04",
                "¿Qué tan útil consideraría una app que recomiende cultivos según su parcela?",
                "Adopción tecnológica",
                "Intención de uso",
            ],
        ],
        column_widths_cm=[1.5, 6.5, 3.5, 3.5],
    )
    document.add_page_break()

    # Anexo 04
    _append_title(document, "ANEXO 04 – INSTRUMENTO DE INVESTIGACIÓN (CUESTIONARIO)")
    write_section(
        document,
        "Sección A. Datos generales",
        [
            "Edad: ______   Sexo: ( ) M ( ) F   Años de experiencia agrícola: ______",
            "Comunidad: ______________________   Superficie total (ha): ______",
        ],
        level=3,
    )
    write_section(
        document,
        "Sección B. Prácticas agrícolas y percepción de riesgo (Likert 1–5)",
        [
            "1 = Totalmente en desacuerdo … 5 = Totalmente de acuerdo",
        ],
        level=3,
    )
    items = [
        "Conozco la fecha óptima de siembra para mis principales cultivos.",
        "Tengo acceso confiable a pronósticos del clima para mi comunidad.",
        "Las heladas o granizadas han afectado seriamente mis cultivos en los últimos años.",
        "Utilizo información de suelo (textura, pH) para decidir fertilización.",
        "Confiaría en una aplicación móvil que recomiende cultivos según datos científicos.",
        "Estaría dispuesto(a) a recibir alertas automáticas en mi celular.",
        "Mi conectividad a Internet es suficiente para usar apps agrícolas diariamente.",
        "Participaría en talleres para aprender a usar la aplicación propuesta.",
        "La recomendación de cultivos debería considerar la altitud de mi parcela.",
        "Necesito alertas con al menos 24 horas de anticipación para organizarme.",
        "Me resultaría útil registrar observaciones de campo dentro de la app.",
        "Comprendo la diferencia entre probabilidad alta y media en una alerta.",
        "Puedo interpretar gráficos simples de temperatura y precipitación.",
        "La app debería funcionar aun cuando no haya Internet en la comunidad.",
        "Prefiero recibir recomendaciones en lenguaje sencillo y directo.",
        "Confío en el uso académico de mis datos cuando existe consentimiento.",
        "Las decisiones de siembra en mi hogar se toman de manera planificada.",
        "Estoy dispuesto(a) a compartir datos históricos de rendimiento de cultivos.",
        "El asesoramiento técnico local mejora cuando se usan datos climáticos.",
        "Considero importante que la app explique por qué recomienda un cultivo.",
        "Puedo utilizar el GPS del celular para ubicar mi parcela.",
        "La app debería incluir acciones preventivas ante helada y granizada.",
        "Estoy dispuesto(a) a participar en evaluaciones pretest y postest.",
        "El costo de datos móviles limita el uso continuo de aplicaciones.",
        "La capacitación práctica mejora mi confianza para usar tecnologías.",
        "El idioma y la terminología deben adaptarse a mi contexto local.",
        "La coordinación con autoridades comunales facilita la adopción tecnológica.",
        "Percibo que la IA puede apoyar, pero no reemplazar, la experiencia agrícola.",
        "Usaría la app al menos una vez por semana durante campaña agrícola.",
        "Recomendaría el uso del sistema a otros agricultores de la comunidad.",
    ]
    for idx, texto in enumerate(items, start=1):
        paragraph = document.add_paragraph()
        paragraph.paragraph_format.line_spacing = 1.5
        run = paragraph.add_run(f"P{idx:02d}. {texto}")
        run.font.name = FONT_FAMILY
        run.font.size = BODY_FONT_SIZE

    write_section(
        document,
        "Sección C. Preguntas abiertas complementarias",
        [
            "C1. ¿Qué dificultades enfrenta para decidir qué cultivo sembrar cada campaña?",
            "C2. ¿Qué tipo de alerta le sería más útil (helada, granizada, lluvia intensa, sequía)?",
            "C3. ¿Qué mejoras sugiere para que la aplicación sea más útil en su comunidad?",
            "C4. ¿Qué horario y modalidad de capacitación considera más conveniente?",
        ],
        level=3,
    )
    document.add_page_break()

    # Anexo 05
    _append_title(document, "ANEXO 05 – CONSENTIMIENTO INFORMADO")
    write_section(
        document,
        "Declaración del participante",
        [
            "Yo, __________________________________________, mayor de edad, declaro "
            "haber sido informado(a) acerca de los objetivos del estudio "
            "“Sistema móvil inteligente basado en Machine Learning y geolocalización…”, "
            "los procedimientos de recolección de datos, el uso responsable de la "
            "información y la posibilidad de retirarme sin consecuencias negativas.",
            "Autorizo el uso de mis respuestas con fines estrictamente académicos y "
            "estadísticos, garantizando la confidencialidad conforme a la Ley N.º "
            "29733 y su reglamento [10].",
        ],
        level=3,
    )
    document.add_paragraph()
    document.add_paragraph("Firma del participante: ____________________   DNI: ____________")
    document.add_paragraph("Lugar y fecha: ________________________________________________")
    document.add_page_break()

    # Anexo 06
    _append_title(document, "ANEXO 06 – VALIDACIÓN POR JUICIO DE EXPERTOS")
    add_table_caption(document, 13, "Ficha de valoración para expertos (escala 1–4)")
    add_table(
        document,
        headers=["Criterio", "Pregunta", "Puntuación"],
        rows=[
            ["Claridad", "¿Las preguntas son comprensibles?", "___"],
            ["Relevancia", "¿Los ítems miden los constructos planteados?", "___"],
            ["Suficiencia", "¿El instrumento cubre el universo del contenido?", "___"],
        ],
        column_widths_cm=[3.5, 9.0, 3.5],
    )
    write_section(
        document,
        "Cálculo del coeficiente V de Aiken",
        [
            "Para cada ítem se calcula V = 1 − (S / (n · (c − 1))), donde S es la suma "
            "de diferencias entre la puntuación otorgada y el máximo, n el número de "
            "expertos y c el número de categorías de la escala [60].",
            "Se considerará aceptable un valor V mayor o igual a 0,80 para mantener "
            "el ítem sin modificaciones. Los ítems con V entre 0,70 y 0,79 serán "
            "revisados y reformulados; valores menores a 0,70 implicarán descarte.",
        ],
        level=3,
    )
    write_section(
        document,
        "Formato de consolidado por juez",
        [
            "Juez 1: ____________________  Especialidad: ____________________",
            "Juez 2: ____________________  Especialidad: ____________________",
            "Juez 3: ____________________  Especialidad: ____________________",
            "Observaciones cualitativas clave por dimensión: claridad, relevancia y suficiencia.",
        ],
        level=3,
    )
    document.add_page_break()

    # Anexo 07
    _append_title(document, "ANEXO 07 – MODELOS DE CARTAS DE PRESENTACIÓN")
    write_section(
        document,
        "Carta a la Municipalidad Distrital de Pachamarca",
        [
            "Huancayo, ___ de __________ de 2026.\n\n"
            "Señores:\n"
            "MUNICIPALIDAD DISTRITAL DE PACHAMARCA\n"
            "Presente. –\n\n"
            "De mi consideración:\n\n"
            "Por medio de la presente, los estudiantes de la Universidad Continental "
            "solicitan autorización para aplicar un instrumento de investigación a "
            "agricultores del distrito, en el marco del proyecto titulado “Sistema "
            "móvil inteligente basado en Machine Learning y geolocalización…”. "
            "Adjuntamos el proyecto aprobado por la escuela profesional.\n\n"
            "Atentamente,\n\n"
            "__________________________\n"
            "Asesor del proyecto",
        ],
        level=3,
    )
    write_section(
        document,
        "Carta a la Agencia Agraria",
        [
            "Huancayo, ___ de __________ de 2026.\n\n"
            "Señores:\n"
            "AGENCIA AGRARIA DE CHURCAMPA\n"
            "Presente. –\n\n"
            "Por medio de la presente solicitamos su apoyo técnico para validar el "
            "instrumento y facilitar la coordinación con agricultores del distrito de "
            "Pachamarca, en el marco del proyecto de tesis de pregrado de la "
            "Universidad Continental.\n\n"
            "Agradecemos la designación de un responsable técnico para articulación "
            "interinstitucional durante la etapa de campo.\n\n"
            "Atentamente,\n\n"
            "__________________________\n"
            "Tesistas y asesor",
        ],
        level=3,
    )
    write_section(
        document,
        "Carta al Gobierno Regional de Huancavelica",
        [
            "Huancayo, ___ de __________ de 2026.\n\n"
            "Señores:\n"
            "GOBIERNO REGIONAL DE HUANCAVELICA\n"
            "Presente. –\n\n"
            "Nos dirigimos a ustedes para comunicar la ejecución del plan de tesis "
            "orientado al fortalecimiento de decisiones agrícolas en Pachamarca, "
            "solicitando facilidades para acceso a información pública y orientación "
            "técnica complementaria.\n\n"
            "La investigación tiene fines estrictamente académicos y sus productos "
            "serán compartidos con las entidades colaboradoras.\n\n"
            "Atentamente,\n\n"
            "__________________________\n"
            "Tesistas y asesor",
        ],
        level=3,
    )
    document.add_page_break()

    _append_title(document, "ANEXO 08 – FORMATOS DE LEVANTAMIENTO DE CAMPO")
    write_section(
        document,
        "Ficha de parcela (levantamiento técnico)",
        [
            "Código de parcela: ____________   Fecha: ____________   Encuestador: ____________",
            "Coordenadas (lat, lon): ____________________   Altitud: ____________________",
            "Cultivo actual: ____________________   Estado fenológico: ____________________",
            "Tipo de suelo reportado: ____________________   Riego: ____________________",
            "Observaciones de riesgo climático reciente: ________________________________",
        ],
        level=3,
    )
    write_section(
        document,
        "Lista de verificación de calidad de datos",
        [
            "1. Verificación de coordenadas dentro del distrito objetivo.",
            "2. Consistencia de unidades (mm, °C, ha) en todas las variables.",
            "3. Registro de consentimiento informado firmado antes de la encuesta.",
            "4. Validación de rango para precipitación, temperatura y altitud.",
            "5. Carga y respaldo diario de formularios digitalizados.",
        ],
        level=3,
    )
    document.add_page_break()
    document.add_page_break()
