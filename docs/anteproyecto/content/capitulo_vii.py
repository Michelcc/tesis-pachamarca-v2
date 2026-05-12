"""Capítulo VII – Conclusiones y recomendaciones."""
from __future__ import annotations

from docx import Document

from helpers import add_numbered_list, write_section
from styles import add_chapter_title, add_section_heading


def add_capitulo_vii(document: Document) -> None:
    add_chapter_title(document, "VII", "CONCLUSIONES Y RECOMENDACIONES")

    write_section(
        document,
        "7.1 Conclusiones",
        [
            "Conclusión general: El desarrollo de un sistema móvil inteligente basado "
            "en Machine Learning y geolocalización constituye una estrategia viable "
            "para fortalecer la predicción del cultivo óptimo y la generación de "
            "alertas tempranas en el distrito de Pachamarca, articulando evidencia "
            "científica internacional con las necesidades productivas de la sierra "
            "peruana [1][2][11][12].",
        ],
        level=2,
    )

    write_section(
        document,
        "7.1.1 Conclusiones específicas",
        [
            "Las variables climáticas y edáficas condicionan de manera determinante "
            "el desempeño agrícola en zonas altoandinas, por lo que su integración "
            "sistemática en modelos predictivos es indispensable [13][38].",
            "Los algoritmos Random Forest y XGBoost ofrecen un equilibrio favorable "
            "entre exactitud e interpretabilidad, habilitando su despliegue mediante "
            "ONNX en dispositivos móviles [56][57][54].",
            "La geolocalización y el soporte GIS mejoran la contextualización de las "
            "recomendaciones a nivel de parcela [14][39].",
            "Los sistemas de alerta temprana basados en datos abiertos y notificaciones "
            "push incrementan la capacidad de respuesta frente a heladas y "
            "granizadas [2][6][40].",
        ],
        level=3,
    )

    write_section(
        document,
        "7.2 Recomendaciones",
        [
            "Recomendación general: Implementar el sistema en modalidad piloto "
            "supervisada por la Municipalidad Distrital de Pachamarca y la Agencia "
            "Agraria, con monitoreo de indicadores de adopción y satisfacción [29].",
        ],
        level=2,
    )

    add_section_heading(document, "7.2.1 Recomendaciones específicas", level=3)
    add_numbered_list(
        document,
        [
            "Ampliar la cobertura de datos locales mediante sensores IoT comunitarios y "
            "convenios con SENAMHI [6][19].",
            "Explorar modelos híbridos que combinen series temporales con reglas "
            "expertas validadas por técnicos agrícolas [11].",
            "Fortalecer la alfabetización digital y agroclimática de los usuarios "
            "mediante talleres participativos [1][3].",
            "Establecer un plan de mantenimiento continuo del software con "
            "integración CI/CD y análisis de calidad automatizado [41][51].",
            "Extender el estudio a distritos vecinos de Churcampa para evaluar la "
            "transferibilidad del modelo calibrado [28].",
            "Evaluar el impacto económico del sistema mediante indicadores de "
            "rentabilidad familiar y costo-beneficio social [4][27].",
        ],
    )

    write_section(
        document,
        "7.3 Líneas de investigación futura",
        [
            "Integrar modelos de series temporales profundas exclusivamente en servidor "
            "para pronóstico de heladas a 48–72 h, manteniendo modelos ligeros en "
            "dispositivo [15][56].",
            "Explorar aprendizaje federado para mejorar el modelo sin centralizar datos "
            "sensibles de parcelas [11][44].",
            "Evaluar impacto en género y juventud rural mediante desagregación de "
            "encuestas y grupos focales complementarios [1][3].",
        ],
        level=2,
    )

    document.add_page_break()
