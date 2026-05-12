"""Capítulo II – Marco teórico."""
from __future__ import annotations

from pathlib import Path

from docx import Document

from helpers import add_figure_with_image, add_source, add_table, add_table_caption, write_section
from styles import add_chapter_title

_FIGURAS = Path(__file__).resolve().parent.parent / "recursos" / "figuras"


def add_capitulo_ii(document: Document) -> None:
    add_chapter_title(document, "II", "MARCO TEÓRICO")

    write_section(
        document,
        "2.1 Antecedentes de la investigación",
        [
            "La literatura internacional evidencia un crecimiento sostenido en la "
            "aplicación de aprendizaje automático para la agricultura de precisión, "
            "con énfasis en la integración de datos climáticos, edafológicos y "
            "teledetección [11][24][35]. En América Latina, los estudios se concentran "
            "en automatización de riego, monitoreo IoT y modelos de recomendación de "
            "cultivos con datos de laboratorio y campo [16][17][18]. En el Perú, los "
            "avances documentados incluyen pilotos de agricultura digital y "
            "plataformas de información agroclimática impulsadas por el sector público "
            "[2][6][7][27].",
        ],
        level=2,
    )

    write_section(
        document,
        "2.1.1 Antecedentes internacionales",
        [
            "Afzal et al. demostraron que la incorporación de información de suelo "
            "mediante Random Forest y XGBoost mejora la recomendación de cultivos y el "
            "rendimiento agrícola en condiciones de alta variabilidad edáfica [12]. "
            "Lee et al. combinaron crowdsourcing móvil con modelos de aprendizaje "
            "automático para mapear cultivos extensivos, resaltando el rol de la "
            "geolocalización en la calidad del entrenamiento [14]. Jiang et al. "
            "cuantificaron la sensibilidad de la vegetación a sequías y variables "
            "climáticas en grandes cuencas, proporcionando evidencia cuantitativa de "
            "la relación clima-vegetación [13].",
            "Kamilaris y Prenafeta-Boldú sintetizaron más de doscientas referencias "
            "sobre Deep Learning en agricultura, concluyendo que, si bien las redes "
            "profundas alcanzan alta exactitud, su costo computacional limita el "
            "despliegue en dispositivos móviles de gama baja [15]. Esta limitación "
            "motiva el uso de modelos clásicos exportables a ONNX para inferencia "
            "on-device [54].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.1.2 Antecedentes latinoamericanos",
        [
            "Escalante contrastó el estado de la inteligencia artificial en la "
            "agricultura colombiana frente al panorama global, identificando brechas "
            "en conectividad y capacitación técnica [17]. Patiño Perdomo et al. "
            "analizaron tendencias de IA en agricultura de precisión en América "
            "Latina, enfatizando la necesidad de interoperabilidad entre sensores, "
            "nubes públicas y aplicaciones móviles [18]. García y Pardo resaltaron "
            "el potencial de las tecnologías emergentes para cerrar la brecha digital "
            "en pequeña agricultura [30].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.1.3 Antecedentes nacionales",
        [
            "El Censo Agropecuario 2012 del INEI caracterizó la estructura agraria "
            "peruana, evidenciando la predominancia de minifundios y la alta "
            "dependencia de la lluvia en la sierra [3]. El MIDAGRI publica anualmente "
            "estadísticas agrarias y mantiene el SIEA como fuente oficial de "
            "información de cultivos y superficies [7][27]. El Plan Multisectorial "
            "ante Heladas y Friaje establece lineamientos para la prevención y la "
            "atención de emergencias agroclimáticas [2].",
            "El SENAMHI provee series históricas y pronósticos que constituyen la "
            "base institucional para sistemas de alerta temprana en el Perú [6]. "
            "Complementariamente, NASA POWER ofrece datos meteorológicos de grilla "
            "útiles en zonas con cobertura limitada de estaciones [36].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.2 Bases teóricas",
        [
            "Las bases teóricas articulan conceptos de agricultura sostenible, "
            "aprendizaje automático, sistemas de información geográfica, "
            "arquitecturas de software seguro y gobernanza de datos personales.",
        ],
        level=2,
    )

    write_section(
        document,
        "2.2.1 Agricultura y agricultura de precisión",
        [
            "La agricultura de precisión busca optimizar insumos y decisiones "
            "mediante el uso intensivo de datos espaciales y temporales [24][30]. "
            "La FAO enfatiza la necesidad de incrementar la productividad sin "
            "comprometer los recursos naturales, lo cual requiere innovación "
            "tecnológica y políticas públicas coherentes [1].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.2.2 Agricultura inteligente y smart farming",
        [
            "La agricultura inteligente integra sensores, actuadores, plataformas "
            "cloud y analítica avanzada para monitorear cultivos en tiempo casi real "
            "[11][19]. Los sistemas IoT permiten medir humedad de suelo, radiación y "
            "temperatura, habilitando reglas de control y modelos predictivos "
            "[19][20].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.2.3 Inteligencia artificial y Machine Learning",
        [
            "El aprendizaje automático supervisado utiliza conjuntos etiquetados para "
            "estimar funciones de predicción. Random Forest combina múltiples árboles "
            "de decisión entrenados con submuestras bootstrap y subconjuntos "
            "aleatorios de variables, reduciendo la varianza y mejorando la "
            "generalización [57]. XGBoost implementa boosting regularizado con "
            "optimización numérica eficiente, siendo ampliamente usado en competencias "
            "y aplicaciones productivas [56].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.2.4 Deep Learning en agricultura",
        [
            "Las redes neuronales profundas han demostrado alto desempeño en "
            "clasificación de imágenes agrícolas y detección de enfermedades [15][33]. "
            "No obstante, su entrenamiento y despliegue demandan GPU y grandes "
            "volúmenes de datos etiquetados, lo cual representa una restricción en "
            "zonas rurales [15]. Por ello, el presente proyecto prioriza modelos "
            "clásicos exportables a ONNX [54].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.2.5 Datos climáticos y agrometeorología",
        [
            "La agrometeorología estudia la interacción entre el clima y los sistemas "
            "agrícolas [5][6]. Las variables de temperatura, precipitación, humedad "
            "relativa, radiación y evapotranspiración condicionan fenología, "
            "distribución de plagas y riesgo de heladas [13].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.2.6 Geolocalización y sistemas de información geográfica",
        [
            "La geolocalización mediante GPS permite registrar parcelas con "
            "coordenadas WGS84 y asociarlas a capas de suelo, pendiente y exposición "
            "solar [14][39]. PostGIS extiende PostgreSQL con tipos geométricos, "
            "índices espaciales y funciones de análisis territorial [39][55].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.2.7 Datos de suelo y SoilGrids",
        [
            "SoilGrids proporciona mapas globales de propiedades edáficas con "
            "resolución de 250 m, incluyendo pH, contenido de materia orgánica y "
            "texturas, útiles cuando no existen muestreos locales densos [38].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.2.8 Sistemas de alerta temprana",
        [
            "Los sistemas de alerta temprana combinan monitoreo, predicción y "
            "comunicación oportuna para reducir el impacto de amenazas [2][4]. La "
            "integración de FCM permite notificaciones push en dispositivos Android "
            "[40].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.2.9 Aplicaciones móviles y experiencia de usuario",
        [
            "Flutter permite construir interfaces nativas compiladas para Android e "
            "iOS con un solo código base, facilitando el mantenimiento y la "
            "internacionalización [53]. En contextos de conectividad limitada, se "
            "recomienda almacenamiento local y sincronización diferida [53].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.2.10 APIs REST y FastAPI",
        [
            "FastAPI es un framework asíncrono de Python que genera documentación "
            "OpenAPI automáticamente y reduce el tiempo de desarrollo de servicios "
            "REST seguros [52].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.2.11 Calidad de software y seguridad",
        [
            "ISO/IEC 25010 define atributos de calidad como seguridad, usabilidad, "
            "confiabilidad y mantenibilidad [46]. OWASP Top 10 orienta la mitigación "
            "de vulnerabilidades web [43], mientras que SSDF y Zero Trust fortalecen "
            "el ciclo de vida seguro del software [44][45].",
        ],
        level=3,
    )

    write_section(
        document,
        "2.2.12 Metodologías de prueba y ASITDD",
        [
            "TDD y BDD promueven la especificación ejecutable y la trazabilidad entre "
            "requisitos y pruebas [41][42]. SonarQube automatiza revisiones de "
            "calidad y deuda técnica [51]. ASITDD articula IA, integridad y pruebas "
            "continuas para sistemas con componentes de Machine Learning.",
        ],
        level=3,
    )

    write_section(
        document,
        "2.3 Estado del arte",
        [
            "La Tabla 3 sintetiza estudios representativos sobre Machine Learning en "
            "agricultura, destacando variables, algoritmos y limitaciones.",
        ],
        level=2,
    )

    add_table_caption(document, 3, "Comparación de estudios sobre Machine Learning en agricultura")
    add_table(
        document,
        headers=["Autor", "Año", "Técnica", "Variables", "Resultado", "Limitación"],
        rows=[
            ["Afzal et al.", "2025", "RF + XGBoost", "Suelo + clima", "Alta precisión", "Datos masivos"],
            ["Lee et al.", "2022", "ML + smartphone", "GPS + imágenes", "Mejor mapeo", "Región específica"],
            ["Jiang et al.", "2022", "Modelos climáticos", "Temperatura + lluvia", "Impacto vegetación", "Sin app móvil"],
            ["Kamilaris et al.", "2018", "Deep Learning", "Imágenes", "Alta exactitud", "Costo computacional"],
            ["Botero et al.", "2025", "Revisión sistemática", "Multivariable", "Mapa de tendencias", "Heterogeneidad"],
        ],
        column_widths_cm=[2.5, 1.5, 2.8, 3.0, 3.2, 3.0],
    )
    add_source(
        document,
        "Elaboración propia con base en Afzal et al. [12], Lee et al. [14], Jiang et al. [13], "
        "Kamilaris y Prenafeta-Boldú [15] y Botero-Valencia et al. [11].",
    )

    write_section(
        document,
        "2.4 Brecha de investigación y aporte",
        [
            "A partir del estado del arte se identifican brechas: (1) escasa "
            "integración simultánea de datos climáticos, edafológicos y geográficos en "
            "aplicaciones móviles offline-first para la sierra peruana; (2) limitada "
            "evidencia empírica de despliegue en Pachamarca; (3) necesidad de alinear "
            "ingeniería de software seguro con pipelines de Machine Learning [11][43][44]. "
            "El aporte del presente proyecto consiste en un sistema integral que "
            "combina ONNX on-device, backend FastAPI, PostGIS y alertas tempranas "
            "basadas en datos abiertos [36][37][39][52][54][55].",
        ],
        level=2,
    )

    write_section(
        document,
        "2.5 Marco conceptual",
        [
            "Aplicativo móvil inteligente: software que procesa datos sensibles y "
            "genera recomendaciones mediante modelos de aprendizaje automático "
            "embebidos o remotos [11][53].",
            "Optimización agrícola: mejora medible en decisiones de siembra, uso de "
            "insumos y gestión del riesgo climático [1][2].",
            "Alerta temprana: flujo de información oportuna que permite a los usuarios "
            "adoptar medidas preventivas antes de que ocurra el evento adverso [4][40].",
        ],
        level=2,
    )

    write_section(
        document,
        "2.6 Marco legal y normativo",
        [
            "Ley N.º 29733 regula el tratamiento de datos personales, exigiendo "
            "consentimiento informado, finalidad legítima y medidas de seguridad "
            "[10]. La Resolución N.º 0170-2006-ED establece lineamientos académicos "
            "para trabajos de investigación en universidades peruanas [62].",
        ],
        level=2,
    )

    write_section(
        document,
        "2.7 Cultivos andinos y sistemas de producción en la sierra central",
        [
            "Los sistemas andinos de producción combinan rotación de cultivos, "
            "asociación papa-maíz-haba y manejo comunal de pastos y agua, lo que "
            "incrementa la resiliencia frente a heladas localizadas y sequías cortas "
            "[26][29]. La papa nativa y la papa comercial constituyen el principal "
            "rubro de seguridad alimentaria; la quinua y la cañahua aportan diversidad "
            "nutricional y mercados de valor agregado [26][27].",
            "En Huancavelica, la heterogeneidad altitudinal implica que una misma "
            "comunidad pueda cultivar simultáneamente especies de valle interandino y "
            "de puna, requiriendo recomendaciones finamente espacializadas [28][29]. "
            "El atlas de cultivos andinos del INIA y los boletines técnicos regionales "
            "constituyen referencias agronómicas para validar las salidas del modelo "
            "de Machine Learning [8][26].",
        ],
        level=2,
    )

    write_section(
        document,
        "2.8 Riesgos climáticos y vulnerabilidad en Pachamarca",
        [
            "Las heladas radiativas y advectivas, las granizadas y las sequías "
            "asociadas a El Niño constituyen las amenazas más frecuentes reportadas "
            "en la sierra sur y central [2][4][9]. El mapa nacional de peligros del "
            "CENEPRED y los planes regionales de prevención orientan la priorización "
            "de medidas de mitigación comunitaria [9][28].",
            "Desde la perspectiva de sistemas de información, la escasez de estaciones "
            "automáticas en microcuencas rurales incrementa la incertidumbre de los "
            "pronósticos locales; por ello, la fusión de datos satelitales (NASA POWER) "
            "con observaciones puntuales (SENAMHI) es una estrategia robusta de "
            "imputación y downscaling conceptual [6][36].",
        ],
        level=2,
    )

    write_section(
        document,
        "2.9 Calidad de datos, gobernanza y trazabilidad en pipelines de ML agrícola",
        [
            "La calidad del dato determina el techo de desempeño de cualquier modelo "
            "predictivo [11][38]. En agricultura, los errores de medición en pH, "
            "conductividad eléctrica o textura pueden derivar en recomendaciones "
            "contradictorias; por ello, se aplicarán controles de rango, detección de "
            "outliers multivariante y registro de versiones del dataset [12][38].",
            "La trazabilidad exige documentar origen, fecha de descarga, transformaciones "
            "y hash de integridad para cada conjunto de entrenamiento, alineado a "
            "buenas prácticas de MLOps y a los lineamientos de seguridad de la "
            "información ISO/IEC 27001 [47][44].",
        ],
        level=2,
    )

    write_section(
        document,
        "2.10 Síntesis integradora del marco teórico",
        [
            "En conjunto, el marco teórico sustenta que la combinación de aprendizaje "
            "automático clásico, geolocalización, datos abiertos y desarrollo seguro "
            "de software permite construir un sistema móvil pertinente para Pachamarca. "
            "Los capítulos posteriores operacionalizan estas bases en metodología, "
            "arquitectura y validación experimental [1][11][36][39][46].",
        ],
        level=2,
    )

    add_figure_with_image(
        document,
        _FIGURAS / "figura_1.png",
        1,
        "Esquema conceptual de integración de datos climáticos para agricultura digital",
        fuente=(
            "Elaboración propia. Las flechas representan flujos de datos desde sensores, "
            "APIs públicas y modelos predictivos hacia el aplicativo móvil."
        ),
    )

    add_figure_with_image(
        document,
        _FIGURAS / "figura_2.png",
        2,
        "Relación entre geolocalización, variables ambientales y recomendación de cultivos",
        fuente="Elaboración propia con base en Lee et al. [14] y Afzal et al. [12].",
    )

    add_figure_with_image(
        document,
        _FIGURAS / "figura_3.png",
        3,
        "Comparación conceptual entre Machine Learning clásico y Deep Learning en agricultura",
        fuente="Elaboración propia con base en Kamilaris y Prenafeta-Boldú [15].",
    )

    document.add_page_break()
