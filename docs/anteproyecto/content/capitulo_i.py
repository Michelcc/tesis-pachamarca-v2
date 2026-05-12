"""Capítulo I – Planteamiento del estudio."""
from __future__ import annotations

from docx import Document

from helpers import add_table, add_table_caption, write_section
from styles import add_chapter_title


def add_capitulo_i(document: Document) -> None:
    add_chapter_title(document, "I", "PLANTEAMIENTO DEL ESTUDIO")

    write_section(
        document,
        "1.1 Planteamiento del problema",
        [
            "El sector agrícola constituye uno de los pilares de la economía peruana y "
            "concentra una proporción relevante de la población económicamente activa, "
            "especialmente en las regiones altoandinas donde la agricultura de "
            "subsistencia y semi-comercial sostiene la seguridad alimentaria de "
            "millones de familias [1][3][27]. En este contexto, la región Huancavelica "
            "presenta indicadores de pobreza monetaria y multidimensional superiores al "
            "promedio nacional, con una estructura productiva fuertemente dependiente de "
            "la actividad agrícola y ganadera [3][28].",
            "El distrito de Pachamarca, ubicado en la provincia de Churcampa, se "
            "caracteriza por una topografía accidentada, altitudes variables entre los "
            "2 800 y 4 200 m s. n. m. aproximadamente, y una diversidad agroecológica "
            "que favorece el cultivo de especies andinas como la papa, el maíz "
            "amiláceo, la quinua, la haba, la cebada y el trigo [26][29]. Sin embargo, "
            "los productores enfrentan limitaciones estructurales asociadas a la "
            "variabilidad climática, la escasez de información agrometeorológica en "
            "tiempo real, la fragmentación de parcelas y la baja adopción de "
            "tecnologías digitales [2][6][11].",
            "La variabilidad climática se ha intensificado en las últimas décadas "
            "debido al cambio climático y a fenómenos como El Niño-Oscilación del Sur, "
            "incrementando la frecuencia de heladas, granizadas, sequías prolongadas y "
            "lluvias extremas [4][5][9]. Estudios de percepción remota han demostrado "
            "que variables como la temperatura y la precipitación explican una "
            "fracción sustancial de la dinámica de la vegetación en cuencas "
            "hidrográficas de China, evidenciando la sensibilidad del sector agrícola "
            "ante perturbaciones climáticas [13]. En el Perú, el Plan Multisectorial "
            "ante Heladas y Friaje reconoce la vulnerabilidad de los pequeños "
            "productores altoandinos y plantea la necesidad de fortalecer la "
            "información, la capacidad de respuesta y la resiliencia comunitaria [2].",
            "Paralelamente, el avance de técnicas de aprendizaje automático ha "
            "permitido integrar datos climáticos, edafológicos y geográficos para "
            "optimizar la recomendación de cultivos y anticipar riesgos asociados al "
            "clima [11][12][14]. Las revisiones sistemáticas señalan que algoritmos "
            "como Random Forest y Extreme Gradient Boosting (XGBoost) son ampliamente "
            "utilizados en agricultura de precisión debido a su capacidad para "
            "modelar relaciones no lineales y su robustez frente a datos ruidosos "
            "[11][56][57]. No obstante, la mayoría de implementaciones reportadas en "
            "la literatura internacional se desarrollan para entornos con alta "
            "conectividad y recursos computacionales abundantes, lo cual limita su "
            "transferencia directa a contextos rurales con infraestructura "
            "tecnológica reducida [15][21].",
            "En este marco, se identifica una brecha relevante: la ausencia de "
            "sistemas móviles accesibles que integren geolocalización, modelos de "
            "Machine Learning eficientes y alertas tempranas contextualizadas para "
            "pequeños agricultores de Pachamarca. La presente investigación busca "
            "cerrar dicha brecha mediante el desarrollo de un aplicativo móvil "
            "inteligente que combine inferencia local (formato ONNX) con servicios "
            "en la nube para el monitoreo climático, alineado a las políticas nacionales "
            "de modernización agraria y protección de datos personales [7][10].",
            "Desde el punto de vista territorial, Pachamarca concentra parcelas de "
            "menor tamaño medio y rotaciones tradicionales que dificultan la "
            "homogeneización estadística de los datos; ello refuerza la necesidad de "
            "un enfoque híbrido que combine reglas agronómicas locales con modelos "
            "entrenados sobre series históricas regionales [26][29].",
            "La brecha digital rural no se reduce únicamente con conectividad: también "
            "requiere interfaces simples, soporte en quechua o castellano según "
            "preferencia del usuario, y mecanismos de retroalimentación que permitan "
            "corregir predicciones erróneas sin exponer datos sensibles [10][21]. "
            "Por ello, el planteamiento incorpora principios de diseño centrado en el "
            "usuario y de privacidad por diseño desde la fase de requisitos [44].",
        ],
        level=2,
    )

    write_section(
        document,
        "1.2 Formulación del problema",
        [
            "Problema general: ¿De qué manera un sistema móvil inteligente basado en "
            "Machine Learning y geolocalización influye en la predicción del cultivo "
            "óptimo y la generación de alertas tempranas como soporte a la toma de "
            "decisiones agrícolas mediante el análisis de datos climáticos en zonas "
            "rurales del distrito de Pachamarca, Huancavelica?",
            "Problemas específicos: (a) ¿Cómo influyen las variables climáticas en la "
            "productividad agrícola de los cultivos andinos en Pachamarca? [13][27]. "
            "(b) ¿De qué manera el Machine Learning mejora la precisión en la "
            "predicción del cultivo óptimo al integrar datos climáticos y edafológicos? "
            "[11][12][56]. (c) ¿Cómo impacta la geolocalización en la personalización "
            "de recomendaciones agrícolas? [14][39]. (d) ¿Cómo contribuyen las alertas "
            "tempranas basadas en datos abiertos a la reducción del riesgo climático "
            "percibido por los agricultores? [2][6][36].",
        ],
        level=2,
    )

    write_section(
        document,
        "1.3 Objetivos",
        [
            "Objetivo general: Desarrollar un sistema móvil inteligente basado en "
            "Machine Learning y geolocalización para la predicción del cultivo óptimo "
            "y la generación de alertas tempranas como soporte a la toma de decisiones "
            "agrícolas mediante el análisis de datos climáticos en zonas rurales del "
            "distrito de Pachamarca, Huancavelica.",
            "Objetivos específicos: (1) Analizar la influencia de las variables "
            "climáticas en la producción agrícola considerando temperatura, humedad "
            "relativa y precipitación [13][27]. (2) Diseñar un modelo de Machine "
            "Learning que permita predecir el cultivo óptimo en función de datos "
            "climáticos y del suelo utilizando Random Forest y XGBoost [11][12][56][57]. "
            "(3) Implementar un subsistema de geolocalización que adapte las "
            "recomendaciones a la parcela del usuario [14][39]. (4) Desarrollar un "
            "sistema de alertas tempranas integrado con fuentes oficiales y satelitales "
            "[6][36][37].",
        ],
        level=2,
    )

    write_section(
        document,
        "1.4 Justificación",
        [
            "Justificación práctica: El sistema propuesto permitirá a los agricultores "
            "acceder a recomendaciones basadas en evidencia científica, reduciendo la "
            "incertidumbre asociada a la selección de cultivos y mejorando la "
            "planificación frente a eventos extremos [2][11]. La interoperabilidad con "
            "datos abiertos de SENAMHI y NASA POWER fortalece la trazabilidad de las "
            "alertas [6][36].",
            "Justificación teórica: La investigación contribuye al cuerpo de "
            "conocimiento sobre agricultura inteligente en contextos de conectividad "
            "heterogénea, articulando aprendizaje supervisado, ingeniería de software "
            "seguro y geoinformación [11][15][35].",
            "Justificación metodológica: Se adopta un diseño experimental "
            "pretest-postest complementado con métricas de desempeño de modelos "
            "predictivos y validación psicométrica del instrumento [58][59][60][61].",
            "Justificación social: El proyecto beneficia directamente a familias "
            "rurales cuya economía depende de la agricultura, alineándose con los "
            "objetivos de desarrollo sostenible relacionados con hambre cero y "
            "acción climática [1][4].",
            "Justificación económica: La reducción de pérdidas post-cosecha y la "
            "optimización del uso de insumos pueden incrementar el margen de utilidad "
            "de los pequeños productores [27].",
            "Justificación tecnológica: La arquitectura propuesta (Flutter, FastAPI, "
            "PostgreSQL/PostGIS, ONNX) representa un stack moderno, auditable y "
            "escalable para proyectos de innovación en ingeniería de sistemas "
            "[43][44][52][53][54][55].",
        ],
        level=2,
    )

    write_section(
        document,
        "1.5 Importancia",
        [
            "La importancia del estudio radica en su capacidad para traducir modelos "
            "predictivos de vanguardia en herramientas usables por agricultores con "
            "formación heterogénea, fortaleciendo la resiliencia climática y la "
            "gobernanza de datos en el ámbito local [2][10]. Asimismo, el proyecto "
            "aporta evidencia empírica sobre la adopción de tecnologías móviles en "
            "Huancavelica, una región poco representada en la literatura nacional "
            "sobre agricultura digital [28][29].",
            "A nivel institucional, el proyecto fortalece competencias de la carrera "
            "de Ingeniería de Sistemas en integración de datos geoespaciales, "
            "despliegue seguro de APIs y evaluación empírica con usuarios reales, "
            "lineamientos alineados a la acreditación universitaria y a la "
            "Resolución N.º 0170-2006-ED [62].",
        ],
        level=2,
    )

    write_section(
        document,
        "1.6 Delimitación",
        [
            "Delimitación espacial: Distrito de Pachamarca, provincia de Churcampa, "
            "región Huancavelica, Perú [29].",
            "Delimitación temporal: Año académico 2026, incluyendo campañas agrícolas "
            "2025-2026 y 2026-2027 para la validación de campo.",
            "Delimitación conceptual: Uso de Machine Learning clásico (Random Forest, "
            "XGBoost) y exclusión de arquitecturas profundas complejas en el "
            "dispositivo móvil, conforme a restricciones de hardware rural [15].",
            "Delimitación tecnológica: Aplicación móvil multiplataforma Flutter, "
            "backend FastAPI, base de datos PostgreSQL con PostGIS, inferencia ONNX "
            "on-device y servicios de pronóstico vía APIs públicas [36][37][38][39][40][52][53][54][55].",
        ],
        level=2,
    )

    write_section(
        document,
        "1.7 Limitaciones",
        [
            "La disponibilidad de estaciones meteorológicas de alta resolución en "
            "Pachamarca puede ser limitada; se mitigará mediante datos de grilla "
            "NASA POWER y pronósticos de OpenWeatherMap [36][37].",
            "La muestra de agricultores puede ser no probabilística, lo cual restringe "
            "la generalización estadística estricta; no obstante, es coherente con "
            "estudios aplicados en contextos rurales [58].",
            "La conectividad intermitente puede afectar la sincronización de datos; se "
            "implementará almacenamiento local cifrado y colas diferidas [10][53].",
        ],
        level=2,
    )

    write_section(
        document,
        "1.8 Hipótesis",
        [
            "Hipótesis general: El uso de un sistema móvil inteligente basado en "
            "Machine Learning y geolocalización mejora significativamente la predicción "
            "del cultivo óptimo y la generación de alertas tempranas, optimizando la "
            "toma de decisiones agrícolas mediante el análisis de datos climáticos "
            "[11][12].",
            "Hipótesis específicas: (H1) Las variables climáticas influyen "
            "significativamente en la productividad agrícola [13]. (H2) Los modelos de "
            "Machine Learning incrementan la precisión de la recomendación de cultivos "
            "[12][56][57]. (H3) La geolocalización mejora la personalización de las "
            "recomendaciones [14]. (H4) Las alertas tempranas reducen el riesgo "
            "percibido frente a heladas y granizadas [2][6].",
        ],
        level=2,
    )

    write_section(
        document,
        "1.9 Variables",
        [
            "Variable independiente: Aplicativo móvil inteligente (dimensión técnica: "
            "funcionalidades de predicción, geolocalización y alertas).",
            "Variable dependiente: Optimización de cultivos agrícolas (medida como "
            "mejora en decisiones de siembra, reducción de pérdidas y eficiencia en el "
            "uso de recursos).",
            "Variable intermedia: Modelo predictivo (calidad de datos, desempeño "
            "algorítmico y tiempo de respuesta) [11][57].",
        ],
        level=2,
    )

    write_section(
        document,
        "1.10 Matriz de operacionalización de variables",
        [
            "La siguiente matriz resume la operacionalización de las variables "
            "independiente y dependiente, alineada al instrumento de investigación "
            "descrito en el Anexo 04.",
        ],
        level=2,
    )

    add_table_caption(document, 1, "Matriz de operacionalización de la variable independiente")
    add_table(
        document,
        headers=["Dimensión", "Indicador", "Instrumento", "Escala"],
        rows=[
            [
                "Procesamiento de datos",
                "Calidad y consistencia de datos climáticos",
                "Dataset validado + bitácora técnica",
                "Numérica (0-100 %)",
            ],
            [
                "Algoritmos de ML",
                "Precisión del modelo predictivo (Accuracy, F1)",
                "Informe de evaluación + matriz de confusión",
                "Numérica (0-1)",
            ],
            [
                "Predicción",
                "Tiempo de respuesta del sistema",
                "Logs del backend + pruebas de carga",
                "Segundos",
            ],
            [
                "Geolocalización",
                "Precisión de ubicación GPS",
                "Módulo de mapas + validación en campo",
                "Metros",
            ],
            [
                "Alertas tempranas",
                "Generación oportuna de alertas",
                "Registro de eventos FCM",
                "Binaria / minutos",
            ],
        ],
        column_widths_cm=[3.5, 4.5, 4.5, 3.5],
    )

    add_table_caption(document, 2, "Matriz de operacionalización de la variable dependiente")
    add_table(
        document,
        headers=["Dimensión", "Indicador", "Instrumento", "Escala"],
        rows=[
            [
                "Rendimiento",
                "Producción estimada por hectárea",
                "Encuesta + registros agrícolas",
                "kg/ha",
            ],
            [
                "Eficiencia",
                "Uso de agua y fertilizantes",
                "Encuesta estructurada",
                "Ordinal Likert",
            ],
            [
                "Toma de decisiones",
                "Nivel de confianza en la decisión de siembra",
                "Encuesta",
                "Ordinal Likert",
            ],
            [
                "Optimización",
                "Reducción de pérdidas climáticas percibidas",
                "Comparación pretest-postest",
                "Ordinal / porcentaje",
            ],
        ],
        column_widths_cm=[3.5, 4.5, 4.5, 3.5],
    )

    document.add_page_break()
