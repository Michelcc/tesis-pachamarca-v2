"""Capítulo III – Metodología."""
from __future__ import annotations

from docx import Document

from helpers import add_table, add_table_caption, write_section
from styles import add_chapter_title


def add_capitulo_iii(document: Document) -> None:
    add_chapter_title(document, "III", "METODOLOGÍA")

    write_section(
        document,
        "3.1 Enfoque de la investigación",
        [
            "La investigación adopta un enfoque cuantitativo, orientado a la medición "
            "de variables climáticas, agronómicas y de desempeño del software mediante "
            "instrumentos estructurados y métricas reproducibles [58].",
        ],
        level=2,
    )

    write_section(
        document,
        "3.2 Tipo y nivel de la investigación",
        [
            "Tipo: investigación aplicada, orientada a resolver un problema concreto "
            "del sector agrícola mediante el desarrollo de un sistema móvil [11].",
            "Nivel: explicativo, pues busca establecer relaciones entre el uso del "
            "aplicativo, la calidad de las predicciones y la mejora en la toma de "
            "decisiones agrícolas [58].",
        ],
        level=2,
    )

    write_section(
        document,
        "3.3 Diseño de investigación",
        [
            "Se emplea un diseño experimental con mediciones pretest y postest en un "
            "grupo intacto de agricultores de Pachamarca. El pretest captura la línea "
            "base de prácticas y percepciones de riesgo; el postest evalúa cambios "
            "tras la intervención con el sistema [58][59].",
        ],
        level=2,
    )

    write_section(
        document,
        "3.4 Población, muestra y muestreo",
        [
            "Población: agricultores del distrito de Pachamarca que cultivan al menos "
            "una parcela durante la campaña agrícola 2026 [29].",
            "Muestreo: no probabilístico por conveniencia, dada la disponibilidad de "
            "participantes y la logística de campo en zonas de difícil acceso [58].",
            "Tamaño de muestra: se calculará con G*Power para prueba t pareada, "
            "considerando tamaño del efecto medio (d = 0,5), potencia estadística "
            "0,80 y nivel de significancia 0,05, lo cual arroja un mínimo de 34 "
            "observaciones pareadas [59].",
        ],
        level=2,
    )

    write_section(
        document,
        "3.5 Variables e indicadores",
        [
            "Las variables se operacionalizan según las matrices del Capítulo I y el "
            "instrumento del Anexo 04. Los indicadores de usabilidad y confianza en "
            "las recomendaciones se miden con escala Likert de cinco puntos.",
        ],
        level=2,
    )

    write_section(
        document,
        "3.6 Técnicas e instrumentos",
        [
            "Técnicas: encuesta estructurada, revisión documental de fuentes oficiales "
            "y análisis de logs del sistema.",
            "Instrumentos: cuestionario (Anexo 04), ficha de observación de campo y "
            "registro de métricas del modelo (matrices de confusión, curvas ROC/PR).",
        ],
        level=2,
    )

    write_section(
        document,
        "3.7 Validez y confiabilidad del instrumento",
        [
            "Validez de contenido: juicio de cinco expertos en agronomía, "
            "metodología y ingeniería de software, aplicando el coeficiente V de Aiken "
            "con punto de corte V ≥ 0,75 [60].",
            "Confiabilidad: coeficiente Alfa de Cronbach, esperando α ≥ 0,80 para "
            "escalas Likert agrupadas por dimensión [61].",
        ],
        level=2,
    )

    write_section(
        document,
        "3.8 Procedimiento experimental",
        [
            "Las etapas se detallan en la Tabla 4.",
        ],
        level=2,
    )

    add_table_caption(document, 4, "Etapas del procedimiento experimental")
    add_table(
        document,
        headers=["Etapa", "Actividad", "Responsable", "Producto"],
        rows=[
            ["E1", "Levantamiento bibliográfico y normativo", "Equipo completo", "Fichas de análisis"],
            ["E2", "Recolección de datos climáticos y agrícolas", "ML + documentación", "Dataset versionado"],
            ["E3", "Preprocesamiento y validación de datos", "ML", "Informe de calidad"],
            ["E4", "Entrenamiento y selección de modelos", "ML", "Modelos ONNX/PKL"],
            ["E5", "Implementación backend y app móvil", "Ingeniería", "Releases estables"],
            ["E6", "Pretest con agricultores", "Campo", "Resultados pretest"],
            ["E7", "Capacitación y despliegue piloto", "Campo", "Bitácoras de uso"],
            ["E8", "Postest y análisis estadístico", "Estadística", "Informe de hipótesis"],
        ],
        column_widths_cm=[1.5, 5.5, 3.5, 3.5],
    )

    write_section(
        document,
        "3.9 Técnicas de análisis de datos",
        [
            "Estadística descriptiva: medias, medianas, desviaciones estándar y "
            "tabulaciones cruzadas [58].",
            "Estadística inferencial: prueba de Shapiro-Wilk para normalidad; si se "
            "cumple normalidad, prueba t pareada; caso contrario, prueba de Wilcoxon "
            "para muestras relacionadas [58][59].",
            "Métricas de Machine Learning: accuracy, precisión, recall, F1-score, "
            "matriz de confusión y curva precision-recall para umbrales de alerta "
            "[11][12].",
        ],
        level=2,
    )

    write_section(
        document,
        "3.10 Aspectos éticos",
        [
            "Se solicitará consentimiento informado (Anexo 05), garantizando "
            "confidencialidad, anonimización de datos personales y almacenamiento "
            "seguro conforme a la Ley N.º 29733 [10]. Los participantes podrán "
            "retirarse en cualquier momento sin penalidad académica.",
        ],
        level=2,
    )

    write_section(
        document,
        "3.11 Amenazas a la validez interna y externa",
        [
            "Validez interna: se controlará el sesgo de historia mediante bitácoras de "
            "eventos climáticos extremos durante la ventana pretest-postest; el sesgo "
            "de maduración se mitigará documentando versiones del software y del "
            "modelo ONNX [58].",
            "Validez externa: la generalización a otros distritos de Huancavelica será "
            "prudente dado el muestreo por conveniencia; se reportarán intervalos de "
            "confianza y tamaños del efecto para facilitar comparaciones meta-analíticas "
            "futuras [59].",
        ],
        level=2,
    )

    write_section(
        document,
        "3.12 Protocolo de recolección de datos climáticos y agrícolas",
        [
            "Los datos de temperatura, precipitación y radiación solar se obtendrán "
            "mediante consultas versionadas a la API NASA POWER y se cruzarán con "
            "series oficiales SENAMHI cuando existan estaciones cercanas [6][36].",
            "Los datos edafológicos se capturarán con formularios digitales en campo, "
            "validando rangos físico-químicos y georreferenciando cada muestra con "
            "PostGIS para evitar duplicados espaciales [39][38].",
            "El dataset de entrenamiento se particionará en conjuntos de "
            "entrenamiento, validación y prueba (70/15/15) con semilla fija para "
            "reproducibilidad; se documentarán hiperparámetros y curvas de aprendizaje "
            "[11][12].",
        ],
        level=2,
    )

    write_section(
        document,
        "3.13 Plan de aseguramiento de calidad de datos",
        [
            "Antes del entrenamiento de modelos se ejecutará un flujo de control de "
            "calidad compuesto por validación de esquema, verificación de rangos "
            "físicos plausibles, detección de duplicados y auditoría de valores "
            "faltantes por variable y por periodo.",
            "Las transformaciones aplicadas al dataset (normalización, imputación, "
            "codificación y particionamiento) se registrarán en bitácoras "
            "versionadas para trazabilidad. Cada corrida experimental tendrá un "
            "identificador único que relaciona datos, parámetros y resultados.",
            "Este procedimiento permite garantizar reproducibilidad científica, "
            "criterio central para la evaluación de resultados en investigación "
            "aplicada con componentes de inteligencia artificial.",
        ],
        level=2,
    )

    write_section(
        document,
        "3.14 Diseño de evaluación de usabilidad y adopción",
        [
            "La evaluación de usabilidad seguirá una lógica de tareas: registro de "
            "parcela, consulta de recomendación, revisión de alerta y lectura de "
            "explicación de resultado. Se medirá tiempo de completitud, tasa de error "
            "y satisfacción percibida por dimensión.",
            "La adopción se observará mediante métricas de uso real en piloto "
            "(frecuencia semanal, persistencia de sesión y acciones completadas), "
            "combinadas con percepción de utilidad y confianza en las salidas del sistema.",
            "El análisis integrará evidencia cuantitativa y observacional para explicar "
            "brechas entre disponibilidad tecnológica y uso efectivo.",
        ],
        level=2,
    )

    add_table_caption(document, 5, "Matriz de métricas para evaluación del piloto")
    add_table(
        document,
        headers=["Dimensión", "Indicador", "Métrica", "Criterio de logro"],
        rows=[
            ["Usabilidad", "Tasa de tareas completadas", "% tareas exitosas", ">= 85 %"],
            ["Eficiencia", "Tiempo medio por tarea", "Minutos", "<= 4 min"],
            ["Utilidad percibida", "Puntuación Likert", "Promedio (1-5)", ">= 4.0"],
            ["Adopción", "Frecuencia de uso", "Sesiones por semana", ">= 2"],
            ["Confiabilidad", "Errores reportados", "Incidencias por semana", "<= 3"],
        ],
        column_widths_cm=[3.3, 4.8, 3.5, 4.4],
    )

    write_section(
        document,
        "3.15 Estrategia de análisis inferencial y tamaño del efecto",
        [
            "La decisión entre prueba t pareada y Wilcoxon se basará en la evaluación "
            "de normalidad de diferencias. Junto al valor p se reportarán tamaños de "
            "efecto (Cohen d o r) para interpretar magnitud práctica de cambios.",
            "Se incorporarán intervalos de confianza al 95 %, permitiendo una lectura "
            "más robusta que el contraste dicotómico de hipótesis. Este enfoque mejora "
            "la calidad metodológica de la discusión en la fase final.",
        ],
        level=2,
    )

    write_section(
        document,
        "3.16 Consideraciones de replicabilidad y transparencia",
        [
            "Se documentará un protocolo de replicación con estructura de carpetas, "
            "dependencias, semillas aleatorias y scripts de ejecución para generar "
            "resultados comparables por terceros.",
            "La transparencia se reforzará con anexos de instrumentos, diccionario de "
            "datos, criterios de exclusión y reglas de limpieza del dataset. Esta "
            "práctica fortalece la credibilidad del estudio ante jurado y lector técnico.",
        ],
        level=2,
    )

    document.add_page_break()
