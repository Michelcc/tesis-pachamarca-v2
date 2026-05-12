"""Capítulo VI – Resultados (estructura preparada)."""
from __future__ import annotations

from docx import Document

from helpers import write_section
from styles import add_chapter_title


def add_capitulo_vi(document: Document) -> None:
    add_chapter_title(document, "VI", "RESULTADOS Y DISCUSIÓN")

    write_section(
        document,
        "6.1 Resultados del entrenamiento de modelos de Machine Learning",
        [
            "[Espacio reservado] Se reportará la comparación entre Random Forest y "
            "XGBoost utilizando validación cruzada estratificada (k = 5), incluyendo "
            "accuracy, precision, recall, F1-macro y matriz de confusión para el "
            "conjunto de prueba [11][12][56][57].",
            "Se documentará el tamaño del modelo ONNX exportado y el tiempo de "
            "inferencia promedio en dispositivos de referencia [54][53].",
            "Además, se registrará la importancia de variables para cada modelo, "
            "identificando cuáles factores (temperatura mínima, precipitación semanal, "
            "altitud y estacionalidad) explican con mayor peso la recomendación de "
            "cultivos en el contexto de Pachamarca.",
            "La versión final del modelo incluirá ficha técnica reproducible: origen "
            "de datos, fecha de entrenamiento, semilla aleatoria, hiperparámetros y "
            "hash del artefacto ONNX para auditoría académica.",
        ],
        level=2,
    )

    write_section(
        document,
        "6.2 Resultados del pretest",
        [
            "[Espacio reservado] Se presentarán estadísticos descriptivos del "
            "instrumento aplicado antes de la intervención, incluyendo distribución de "
            "edad, superficie cultivada, principales cultivos y percepción de riesgo "
            "climático [58].",
            "Se incorporarán tablas de frecuencias y gráficos de barras por comunidad "
            "para identificar heterogeneidad en alfabetización digital, acceso a "
            "Internet y experiencia previa con aplicaciones móviles.",
            "Este bloque permitirá establecer una línea base sólida para la comparación "
            "post intervención y para el contraste de hipótesis inferencial.",
        ],
        level=2,
    )

    write_section(
        document,
        "6.3 Resultados del postest",
        [
            "[Espacio reservado] Se compararán las puntuaciones Likert antes y después "
            "del uso del sistema, destacando mejoras en confianza en la decisión de "
            "siembra y en la comprensión de alertas [58][59].",
            "Se reportarán diferencias absolutas y relativas por dimensión "
            "(usabilidad percibida, utilidad agronómica y capacidad de respuesta "
            "frente a eventos extremos), incluyendo intervalos de confianza.",
            "Asimismo, se documentarán testimonios breves de usuarios para respaldar "
            "la interpretación cuantitativa con evidencia cualitativa contextual.",
        ],
        level=2,
    )

    write_section(
        document,
        "6.4 Contraste de hipótesis",
        [
            "[Espacio reservado] Se reportará el valor p de la prueba seleccionada "
            "(t pareada o Wilcoxon) y el tamaño del efecto (Cohen d o r de correlación "
            "biserial) [59].",
            "Se explicitarán supuestos, criterios de decisión y validez interna de la "
            "comparación pretest/postest, además de un análisis de sensibilidad frente "
            "a posibles valores atípicos o datos faltantes.",
        ],
        level=2,
    )

    write_section(
        document,
        "6.5 Discusión",
        [
            "[Espacio reservado] Se contrastarán los hallazgos con los antecedentes "
            "del Capítulo II y se analizarán limitaciones prácticas del despliegue en "
            "Pachamarca [11][13][14].",
            "La discusión incluirá implicancias para política pública local, viabilidad "
            "de escalamiento a distritos vecinos y condiciones mínimas para "
            "sostenibilidad tecnológica en escenarios de baja conectividad.",
        ],
        level=2,
    )

    write_section(
        document,
        "6.6 Plan de tablas, figuras y anexos de resultados",
        [
            "Al cierre del trabajo de campo se incorporarán: (1) tabla comparativa de "
            "métricas RF vs. XGBoost; (2) matrices de confusión por cultivo; (3) "
            "diagramas de cajas para puntuaciones Likert pretest vs. postest; (4) "
            "capturas del aplicativo en modo offline; (5) extracto de logs de alertas "
            "FCM anonimizados [58][59][40].",
            "Los anexos se actualizarán con las versiones firmadas de actas comunales, "
            "consentimientos y hojas de validación de expertos [60][62].",
        ],
        level=2,
    )

    write_section(
        document,
        "6.7 Esquema preliminar de interpretación para la exposición parcial",
        [
            "En la exposición parcial se presentará un avance metodológico de resultados, "
            "sin afirmar hipótesis finales. Se destacará la preparación experimental, "
            "la consistencia de instrumentos y la trazabilidad del pipeline de datos.",
            "Este enfoque permite sustentar rigor científico antes del cierre de campo, "
            "manteniendo coherencia entre objetivos, hipótesis, variables y métodos de análisis.",
        ],
        level=2,
    )

    document.add_page_break()
