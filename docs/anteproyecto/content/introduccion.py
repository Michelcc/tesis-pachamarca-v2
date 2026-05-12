"""Introducción del proyecto de investigación."""
from __future__ import annotations

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH

from styles import (
    FONT_FAMILY,
    H1_FONT_SIZE,
    add_justified_paragraph,
)


def add_introduccion(document: Document) -> None:
    """Introducción de tres a cuatro páginas con contextualización académica."""
    p = document.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("INTRODUCCIÓN")
    run.bold = True
    run.font.name = FONT_FAMILY
    run.font.size = H1_FONT_SIZE
    document.add_paragraph()

    parrafos = [
        "La agricultura constituye una de las actividades económicas más "
        "antiguas y trascendentes para el desarrollo de las sociedades. En "
        "el caso del Perú, el sector agrícola representa una de las "
        "principales fuentes de empleo y subsistencia, con una participación "
        "que, según el Ministerio de Desarrollo Agrario y Riego, sostiene a "
        "más del veinticinco por ciento de la población económicamente "
        "activa del país, particularmente en las regiones altoandinas. La "
        "región Huancavelica, ubicada en la sierra central, presenta una "
        "estructura productiva fuertemente ligada a la agricultura de "
        "subsistencia, en la que predominan cultivos andinos como la papa, "
        "el maíz amiláceo, la quinua, la haba, la cebada y el trigo, "
        "sembrados por pequeños productores en parcelas dispersas y con "
        "alta variabilidad agroecológica.",
        "Sin embargo, este sector enfrenta múltiples desafíos estructurales "
        "asociados a la variabilidad climática, la limitada disponibilidad "
        "de información en tiempo real, la insuficiente cobertura de "
        "estaciones meteorológicas en zonas rurales y la escasa adopción de "
        "tecnologías digitales en contextos de pobreza monetaria como el "
        "distrito de Pachamarca. Las heladas, granizadas, sequías "
        "prolongadas y eventos extremos asociados al fenómeno El "
        "Niño-Oscilación del Sur ponen en riesgo cada campaña agrícola, "
        "generando pérdidas económicas significativas, reducción del "
        "rendimiento de los cultivos e incertidumbre en la planificación "
        "productiva. Estas condiciones afectan directamente la "
        "sostenibilidad y el ingreso de las familias rurales, que sostienen "
        "su seguridad alimentaria con la actividad agrícola.",
        "En este escenario, el avance de tecnologías emergentes como el "
        "aprendizaje automático (Machine Learning), los sistemas de "
        "información geográfica, el cómputo en la nube y los dispositivos "
        "móviles ha abierto nuevas posibilidades para fortalecer la toma "
        "de decisiones agrícolas. Diversos estudios internacionales han "
        "demostrado que algoritmos como Random Forest y Extreme Gradient "
        "Boosting permiten alcanzar niveles de precisión superiores al "
        "noventa y cinco por ciento en la recomendación de cultivos cuando "
        "se integran adecuadamente variables climáticas, edafológicas y "
        "geográficas. De manera complementaria, los sistemas de alerta "
        "temprana basados en aprendizaje automático han contribuido a "
        "anticipar eventos extremos y a reducir la exposición al riesgo en "
        "regiones agrícolas vulnerables.",
        "A pesar de estos avances, las soluciones existentes en su mayoría "
        "han sido diseñadas para entornos con alta conectividad, "
        "infraestructura tecnológica robusta o cultivos extensivos, "
        "presentando una limitada adaptación a contextos rurales como el de "
        "la sierra peruana. La cobertura intermitente de Internet, los "
        "dispositivos móviles de gama baja, la diversidad lingüística "
        "(quechua y español) y la heterogeneidad geográfica del territorio "
        "altoandino exigen el diseño de aplicativos que combinen modelos de "
        "Machine Learning livianos con un funcionamiento mayoritariamente "
        "fuera de línea, sin perder rigurosidad metodológica ni capacidad "
        "predictiva.",
        "En este sentido, el presente proyecto de investigación propone el "
        "desarrollo de un sistema móvil inteligente que integra Machine "
        "Learning y geolocalización para la predicción del cultivo óptimo "
        "y la generación de alertas tempranas ante riesgos climáticos en "
        "zonas rurales del distrito de Pachamarca, Huancavelica. La "
        "propuesta combina un componente embebido en el dispositivo móvil "
        "—mediante modelos exportados al formato Open Neural Network "
        "Exchange (ONNX)— con un componente del lado del servidor que "
        "consume información actualizada de NASA POWER, OpenWeatherMap y "
        "el Servicio Nacional de Meteorología e Hidrología del Perú "
        "(SENAMHI), garantizando así la operatividad incluso en escenarios "
        "de baja conectividad.",
        "Desde una perspectiva metodológica, la investigación se orienta "
        "bajo el enfoque ASITDD (AI-Symbiotic Integrity Test-Driven "
        "Development), articulando prácticas de Test-Driven Development, "
        "Behavior-Driven Development y Security-Driven Development, así "
        "como estándares internacionales como ISO/IEC 25010, OWASP Top 10 "
        "y NIST SP 800-218. La validación experimental adopta un diseño "
        "pretest-postest con análisis estadístico inferencial, "
        "complementado con un instrumento validado por juicio de expertos "
        "mediante el coeficiente V de Aiken y un coeficiente Alfa de "
        "Cronbach orientado a una confiabilidad mínima de 0,80. Con esta "
        "estructura se busca asegurar la objetividad, la reproducibilidad "
        "y el rigor académico exigidos por la Universidad Continental.",
        "El presente trabajo se estructura en siete capítulos. El "
        "Capítulo I aborda el planteamiento del problema, la formulación, "
        "los objetivos, la justificación, la delimitación, las "
        "limitaciones, las hipótesis y las variables de estudio. El "
        "Capítulo II desarrolla el marco teórico, incluyendo antecedentes "
        "internacionales, latinoamericanos y nacionales, las bases teóricas, "
        "el estado del arte, el marco conceptual y el marco legal aplicable. "
        "El Capítulo III describe la metodología empleada, detallando el "
        "enfoque, tipo, nivel y diseño de la investigación, así como la "
        "población, la muestra, las técnicas e instrumentos de recolección "
        "de datos, los procedimientos experimentales y los métodos de "
        "análisis estadístico. El Capítulo IV presenta los aspectos "
        "administrativos, incluyendo el cronograma, el presupuesto y la "
        "operacionalización de las fases ASITDD para el desarrollo del "
        "sistema. El Capítulo V detalla el desarrollo del sistema con sus "
        "diagramas UML, modelo de datos y especificaciones de interfaz. El "
        "Capítulo VI prepara la estructura para los resultados y la "
        "discusión que se obtendrán tras la implementación y validación. "
        "Finalmente, el Capítulo VII presenta las conclusiones y "
        "recomendaciones derivadas del proceso de investigación.",
        "En términos de aporte disciplinar, la propuesta integra tres ejes que "
        "raramente se documentan de forma conjunta en tesis de pregrado: "
        "modelamiento predictivo reproducible, arquitectura de software con "
        "criterios de seguridad desde el diseño y validación con usuarios "
        "reales en entorno rural. Esta integración eleva el valor académico del "
        "trabajo, pues conecta la teoría de sistemas inteligentes con evidencia "
        "de uso y aceptación tecnológica en campo.",
        "Además, la investigación se alinea con prioridades regionales de "
        "competitividad agraria y transformación digital del Estado peruano, "
        "aportando un marco técnico transferible a municipios y agencias "
        "agrarias distritales. El documento se diseña para ser útil no solo "
        "como requisito de titulación, sino como hoja de ruta para un piloto "
        "institucional escalable en Huancavelica.",
        "Para la exposición parcial, este informe enfatiza la viabilidad "
        "integral del plan: problema claramente delimitado, sustento teórico "
        "actualizado, metodología robusta, presupuesto realista con énfasis en "
        "capacitación en IA y un diseño de implementación técnicamente "
        "coherente con restricciones de conectividad y capacidades locales.",
    ]
    for parr in parrafos:
        add_justified_paragraph(document, parr, indent=True)

    document.add_page_break()
