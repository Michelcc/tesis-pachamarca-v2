"""Capítulo IV – Aspectos administrativos."""
from __future__ import annotations

from docx import Document

from helpers import add_table, add_table_caption, write_section
from styles import add_chapter_title


def add_capitulo_iv(document: Document) -> None:
    add_chapter_title(document, "IV", "ASPECTOS ADMINISTRATIVOS")

    write_section(
        document,
        "4.1 Cronograma de actividades",
        [
            "El cronograma se estructura en doce meses para asegurar una ejecución "
            "realista del plan de tesis y una exposición parcial sólida. Se integra "
            "la etapa documental (Fase 1), la implementación incremental (Fase 2), "
            "la validación de campo y la consolidación de resultados con trazabilidad.",
            "La planificación se alinea al calendario académico 2026 de la Universidad "
            "Continental y considera ventanas de contingencia para variaciones "
            "climáticas, disponibilidad de agricultores y periodos de evaluación docente.",
        ],
        level=2,
    )

    add_table_caption(document, 5, "Cronograma macro de desarrollo del proyecto (2026)")
    add_table(
        document,
        headers=["Actividad", "M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9", "M10", "M11", "M12"],
        rows=[
            ["Planificación, revisión bibliográfica y ajuste metodológico", "X", "X", "", "", "", "", "", "", "", "", "", ""],
            ["Diseño de instrumentos, validación por expertos y piloto", "", "X", "X", "", "", "", "", "", "", "", "", ""],
            ["Levantamiento de datos y construcción de dataset base", "", "", "X", "X", "X", "", "", "", "", "", "", ""],
            ["Desarrollo backend + app + integración geoespacial", "", "", "", "X", "X", "X", "X", "", "", "", "", ""],
            ["Entrenamiento ML, exportación ONNX y pruebas técnicas", "", "", "", "", "X", "X", "X", "X", "", "", "", ""],
            ["Capacitación en IA para equipo y usuarios piloto", "", "", "", "", "", "X", "X", "X", "X", "", "", ""],
            ["Aplicación pretest/postest y evaluación de impacto", "", "", "", "", "", "", "", "X", "X", "X", "", ""],
            ["Análisis estadístico, discusión y cierre de tesis", "", "", "", "", "", "", "", "", "", "X", "X", "X"],
        ],
        column_widths_cm=[5.2, 0.95, 0.95, 0.95, 0.95, 0.95, 0.95, 0.95, 0.95, 0.95, 1.05, 1.05, 1.05],
    )

    write_section(
        document,
        "4.2 Presupuesto de investigación",
        [
            "El presupuesto se formula bajo un enfoque de costo total de propiedad "
            "(TCO) para un ciclo anual, incorporando infraestructura mínima, licencias, "
            "movilidad de campo, validación de instrumentos y un componente reforzado "
            "de capacitación en uso de IA y alfabetización digital rural.",
            "Conforme al requerimiento de exposición parcial, el monto total se fija "
            "en un mínimo de S/ 10 000. Se presenta una propuesta conservadora de "
            "S/ 12 540, con margen para contingencias y mejoras pedagógicas.",
        ],
        level=2,
    )

    add_table_caption(document, 6, "Presupuesto estimado (soles)")
    add_table(
        document,
        headers=["Concepto", "Cantidad", "Costo unitario (S/)", "Total (S/)"],
        rows=[
            ["Laptop de desarrollo (entrenamiento y pruebas)", "1", "4 500,00", "4 500,00"],
            ["Smartphone de pruebas Android", "1", "1 200,00", "1 200,00"],
            ["Internet y datos móviles", "12 meses", "100,00", "1 200,00"],
            ["Servicios cloud / VPS / respaldo", "12 meses", "90,00", "1 080,00"],
            ["Traslados y viáticos de campo (Pachamarca)", "12 salidas", "120,00", "1 440,00"],
            ["Impresiones, encuestas y material de difusión", "1 lote", "520,00", "520,00"],
            ["Capacitación en IA para equipo (curso + talleres)", "1 paquete", "1 800,00", "1 800,00"],
            ["Capacitación digital para agricultores piloto", "4 talleres", "250,00", "1 000,00"],
            ["Contingencia operativa y mantenimiento", "1 fondo", "800,00", "800,00"],
            ["TOTAL", "", "", "12 540,00"],
        ],
        column_widths_cm=[5.5, 3.0, 4.0, 3.5],
    )

    write_section(
        document,
        "4.2.1 Justificación del incremento presupuestal",
        [
            "El incremento sobre un presupuesto base reducido responde a tres criterios: "
            "(i) asegurar continuidad operativa en campo durante doce meses, "
            "(ii) fortalecer competencias de IA aplicada del equipo investigador y "
            "(iii) financiar transferencia tecnológica a usuarios finales mediante "
            "capacitaciones focalizadas.",
            "El enfoque prioriza no solo el desarrollo técnico del software, sino la "
            "adopción efectiva en contexto rural. Esta decisión reduce el riesgo de "
            "generar un prototipo técnicamente correcto pero con bajo uso real por parte "
            "de agricultores y agentes locales.",
        ],
        level=3,
    )

    write_section(
        document,
        "4.3 Recursos humanos y materiales",
        [
            "Recursos humanos: tres bachilleres de la carrera de Ingeniería de Sistemas "
            "e Informática, un asesor titulado y, opcionalmente, un especialista en "
            "agronomía para validación del instrumento.",
            "Recursos materiales: estaciones de trabajo con Python 3.11+, Android "
            "Studio / Flutter SDK, acceso a APIs públicas y repositorio Git para control "
            "de versiones [52][53][55].",
        ],
        level=2,
    )

    write_section(
        document,
        "4.4 Metodología de desarrollo ASITDD",
        [
            "El desarrollo del software se guía por ASITDD, integrando TDD, BDD, SDD "
            "y verificación automática con SonarQube [41][42][43][44][51].",
        ],
        level=2,
    )

    write_section(
        document,
        "4.4.1 Fase Blue-Contract",
        [
            "Definición de contratos OpenAPI, historias de usuario y criterios de "
            "aceptación Gherkin. Validación inicial del esquema de datos y de las "
            "fuentes climáticas [52][55].",
        ],
        level=3,
    )

    write_section(
        document,
        "4.4.2 Fase Shield-Red",
        [
            "Preprocesamiento de datos, pruebas adversariales sobre entradas corruptas "
            "y modelado de amenazas OWASP Top 10 [43].",
        ],
        level=3,
    )

    write_section(
        document,
        "4.4.3 Fase Core-Green",
        [
            "Implementación del backend FastAPI, microservicios de inferencia, base de "
            "datos PostgreSQL/PostGIS, integración con NASA POWER, OpenWeatherMap y "
            "SENAMHI, aplicación Flutter y exportación ONNX [36][37][39][52][53][54][55].",
        ],
        level=3,
    )

    write_section(
        document,
        "4.4.4 Fase Sonar-Gold",
        [
            "Evaluación de calidad ISO/IEC 25010, pruebas unitarias y de integración, "
            "análisis estático con SonarQube y revisión de cumplimiento SSDF [46][51][44].",
        ],
        level=3,
    )

    write_section(
        document,
        "4.5 Herramientas tecnológicas",
        [
            "Frontend móvil: Flutter 3.x, Riverpod, go_router, Drift, flutter_map, "
            "onnxruntime [53][54].",
            "Backend: FastAPI, SQLAlchemy, Alembic, Redis, Celery/APScheduler [52][55].",
            "Machine Learning: scikit-learn, XGBoost, pandas, Jupyter, ONNX Runtime "
            "[56][57][54].",
            "Infraestructura: Docker Compose, GitHub Actions (opcional), despliegue en "
            "VPS o PaaS.",
        ],
        level=2,
    )

    write_section(
        document,
        "4.6 Resultados esperados del producto software",
        [
            "Se espera accuracy ≥ 0,90 en validación cruzada para el modelo de cultivos "
            "y recall ≥ 0,90 en la clase positiva de heladas, manteniendo latencia "
            "inferior a dos segundos en dispositivos gama media [12][46].",
        ],
        level=2,
    )

    write_section(
        document,
        "4.7 Gestión de riesgos del proyecto",
        [
            "Riesgo tecnológico: indisponibilidad temporal de APIs externas. Mitigación: "
            "caché local, datos de respaldo NASA POWER y degradación elegante del "
            "módulo de pronóstico [36][37].",
            "Riesgo de campo: baja asistencia de agricultores por labores agrícolas. "
            "Mitigación: coordinación previa con autoridades comunales y visitas en "
            "horarios no conflictivos con la siembra [58].",
            "Riesgo académico: retrasos en la validación del instrumento. Mitigación: "
            "calendario de juicio de expertos con dos semanas de holgura [60][62].",
        ],
        level=2,
    )

    write_section(
        document,
        "4.8 Indicadores de gestión y seguimiento",
        [
            "Se monitorearán semanalmente: porcentaje de avance del cronograma, "
            "cobertura de pruebas automatizadas, deuda técnica reportada por SonarQube "
            "y número de historias de usuario completadas según Definition of Done "
            "[41][51].",
        ],
        level=2,
    )

    write_section(
        document,
        "4.9 Plan de capacitación en IA y apropiación tecnológica",
        [
            "Para la exposición parcial y la ejecución anual se implementará un plan de "
            "capacitación en dos niveles: nivel técnico (equipo tesista) y nivel "
            "operativo (usuarios finales). El nivel técnico cubre MLOps básico, "
            "preprocesamiento reproducible, exportación ONNX y validación estadística; "
            "el nivel operativo aborda uso de la app, lectura de alertas y acciones "
            "preventivas ante heladas y granizadas.",
            "La capacitación se diseña con metodología aprender-haciendo, sesiones "
            "demostrativas y microguías impresas bilingües (castellano y vocabulario "
            "quechua local cuando sea posible).",
        ],
        level=2,
    )

    add_table_caption(document, 7, "Programa de capacitación en IA y uso del sistema")
    add_table(
        document,
        headers=["Módulo", "Público objetivo", "Horas", "Entregable"],
        rows=[
            ["Fundamentos de IA aplicada a agricultura", "Tesistas", "12", "Guía técnica y ejercicios reproducibles"],
            ["Calidad de datos y trazabilidad experimental", "Tesistas", "10", "Checklist de calidad y bitácora"],
            ["ONNX y despliegue móvil con Flutter", "Tesistas", "10", "Modelo exportado + pruebas en dispositivo"],
            ["Interpretación de alertas climáticas", "Agricultores piloto", "8", "Cartilla práctica comunitaria"],
            ["Uso de la app y registro de parcelas", "Agricultores piloto", "8", "Sesiones prácticas supervisadas"],
            ["Retroalimentación y mejora continua", "Tesistas y líderes locales", "6", "Acta de compromisos y backlog"],
        ],
        column_widths_cm=[5.6, 4.1, 1.8, 4.5],
    )

    write_section(
        document,
        "4.10 Sostenibilidad técnica y financiera",
        [
            "La sostenibilidad técnica se soporta en componentes open source, "
            "contenedores Docker para reproducibilidad y documentación de operación. "
            "La sostenibilidad financiera contempla cofinanciamiento por etapas: "
            "aporte del equipo, apoyo institucional y potencial articulación con "
            "programas locales de innovación agraria.",
            "Se propone un esquema de mantenimiento trimestral posterior al piloto, "
            "centrado en actualización de fuentes climáticas, recalibración del modelo "
            "de cultivos y revisión de reglas de alertamiento según estacionalidad.",
        ],
        level=2,
    )

    write_section(
        document,
        "4.11 Criterios de éxito para la exposición parcial",
        [
            "Para la exposición parcial se consideran hitos verificables: "
            "(i) documento entre 80 y 100 páginas, "
            "(ii) presupuesto sustentado con mínimo S/ 10 000, "
            "(iii) cronograma anual con actividades medibles y "
            "(iv) plan de capacitación en IA con productos concretos.",
            "Estos criterios permiten demostrar viabilidad académica, factibilidad "
            "operativa y pertinencia social del plan de tesis ante jurado y asesoría.",
        ],
        level=2,
    )

    document.add_page_break()
