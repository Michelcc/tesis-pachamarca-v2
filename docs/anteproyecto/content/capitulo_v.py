"""Capítulo V – Desarrollo del sistema."""
from __future__ import annotations

from pathlib import Path

from docx import Document

from helpers import add_figure_with_image, add_table, add_table_caption, write_section
from styles import add_chapter_title

_FIGURAS = Path(__file__).resolve().parent.parent / "recursos" / "figuras"


def add_capitulo_v(document: Document) -> None:
    add_chapter_title(document, "V", "DESARROLLO DEL SISTEMA")

    write_section(
        document,
        "5.1 Visión general de la arquitectura",
        [
            "El sistema se organiza en tres capas: presentación (Flutter), aplicación "
            "(FastAPI + servicios de ML) y datos (PostgreSQL/PostGIS + Redis). La "
            "Figura 4 resume el flujo principal de información.",
        ],
        level=2,
    )

    add_figure_with_image(
        document,
        _FIGURAS / "figura_4.png",
        4,
        "Arquitectura lógica del sistema",
        fuente="Elaboración propia.",
    )

    write_section(
        document,
        "5.2 Casos de uso principales",
        [
            "Los actores identificados son: agricultor, administrador del sistema y "
            "servicio programado de alertas. Los casos de uso prioritarios incluyen "
            "registrar parcela, solicitar recomendación de cultivo, consultar "
            "pronóstico, recibir alerta y sincronizar datos offline.",
        ],
        level=2,
    )

    add_table_caption(document, 8, "Matriz actor–caso de uso (extracto)")
    add_table(
        document,
        headers=["Caso de uso", "Agricultor", "Administrador", "Scheduler"],
        rows=[
            ["CU-01 Registrar parcela", "X", "", ""],
            ["CU-02 Recomendar cultivo (ONNX)", "X", "", ""],
            ["CU-03 Consultar clima 7 días", "X", "", ""],
            ["CU-04 Generar alerta temprana", "", "X", "X"],
            ["CU-05 Gestionar usuarios", "", "X", ""],
        ],
        column_widths_cm=[5.5, 3.0, 3.5, 3.0],
    )

    write_section(
        document,
        "5.3 Modelo de datos lógico",
        [
            "La Tabla 9 describe las entidades principales y sus relaciones en el "
            "modelo lógico. Los tipos geometry se almacenan en PostGIS para consultas "
            "espaciales eficientes [39][55].",
        ],
        level=2,
    )

    add_table_caption(document, 9, "Entidades principales del modelo de datos")
    add_table(
        document,
        headers=["Entidad", "Atributos clave", "Relaciones"],
        rows=[
            ["Usuario", "id, nombres, rol, hash_password", "1:N Parcela"],
            ["Parcela", "id, usuario_id, geom, altitud, cultivo_actual", "N:1 Usuario"],
            ["MedicionClima", "id, parcela_id, fecha, temperatura, precipitacion", "N:1 Parcela"],
            ["PrediccionCultivo", "id, parcela_id, modelo, top3, confianza", "N:1 Parcela"],
            ["Alerta", "id, parcela_id, tipo, severidad, fecha_envio", "N:1 Parcela"],
        ],
        column_widths_cm=[3.5, 6.0, 5.5],
    )

    write_section(
        document,
        "5.4 Especificación de la API REST",
        [
            "La API se documenta automáticamente con OpenAPI 3.1. La Tabla 10 lista los "
            "endpoints esenciales [52].",
        ],
        level=2,
    )

    add_table_caption(document, 10, "Endpoints REST principales")
    add_table(
        document,
        headers=["Método", "Ruta", "Descripción"],
        rows=[
            ["POST", "/auth/login", "Autenticación JWT"],
            ["POST", "/parcelas", "Crear parcela con geometría"],
            ["GET", "/parcelas/{id}", "Detalle de parcela"],
            ["POST", "/predicciones/cultivo", "Inferencia servidor (opcional)"],
            ["GET", "/clima/pronostico", "Pronóstico agregado 7 días"],
            ["POST", "/alertas/evaluar", "Evalúa reglas + modelos de riesgo"],
            ["POST", "/dispositivos/fcm-token", "Registro/actualización token FCM"],
        ],
        column_widths_cm=[2.5, 5.5, 7.0],
    )

    write_section(
        document,
        "5.5 Estrategia de Machine Learning híbrida",
        [
            "Cultivos: se entrena Random Forest y XGBoost, se compara desempeño y se "
            "exporta el mejor modelo a ONNX para ejecución local en Flutter [56][57][54].",
            "Alertas: modelo XGBoost entrenado con series temporales y pronósticos "
            "actualizados; se ejecuta en el servidor y notifica vía FCM [56][40].",
        ],
        level=2,
    )

    write_section(
        document,
        "5.6 Seguridad y privacidad",
        [
            "Se aplicará cifrado TLS 1.2+, control de acceso basado en roles, "
            "hashing Argon2 para contraseñas y principios Zero Trust en la "
            "comunicación entre microservicios [43][44][45]. Los datos personales se "
            "tratan conforme a la Ley N.º 29733 [10].",
        ],
        level=2,
    )

    write_section(
        document,
        "5.7 Pruebas y despliegue",
        [
            "Las pruebas unitarias cubren servicios de dominio, repositorios y "
            "serialización de geometrías. Las pruebas de integración validan flujos "
            "completos con bases de datos efímeras en Docker [41][51].",
        ],
        level=2,
    )

    write_section(
        document,
        "5.8 Flujo de datos para recomendación de cultivo (vista lógica)",
        [
            "El agricultor registra o selecciona una parcela; la app obtiene la "
            "geometría y atributos edafoclimáticos. El cliente Flutter ejecuta el "
            "modelo ONNX con un vector de características normalizado; si el nivel de "
            "confianza es inferior al umbral configurado, se solicita una segunda "
            "opinión al endpoint /predicciones/cultivo del servidor, que puede "
            "emplear un ensamble más pesado [52][54][56].",
            "Los resultados se almacenan en PostgreSQL para auditoría y se muestran "
            "como ranking top-3 de cultivos con barras de confianza y texto explicativo "
            "basado en importancia de variables (SHAP ligero o importancias del bosque) "
            "[11][57].",
        ],
        level=2,
    )

    write_section(
        document,
        "5.9 Modelo entidad–relación (descripción textual)",
        [
            "Usuario (1) posee muchas Parcelas; cada Parcela tiene muchas MedicionesClima "
            "históricas y muchas PrediccionesCultivo versionadas. Las Alertas se "
            "vinculan a Parcela y a un CatálogoTipoAlerta para facilitar reportes "
            "agregados por distrito. Las tablas de auditoría registran usuario, "
            "timestamp y hash del payload para trazabilidad [39][44].",
        ],
        level=2,
    )

    write_section(
        document,
        "5.10 Diseño de componentes del cliente móvil",
        [
            "La aplicación Flutter se organiza en capas de presentación, dominio y "
            "datos locales/remotos, utilizando Riverpod para gestión de estado y "
            "go_router para navegación declarativa.",
            "El módulo de recomendación consume inferencia ONNX local para latencia "
            "baja, mientras el módulo de sincronización resuelve colas offline cuando "
            "se restablece conectividad. Esta estrategia garantiza continuidad "
            "operativa en comunidades con señal intermitente.",
            "Se contempla diseño responsivo para teléfonos de gama media y validación "
            "de accesibilidad básica (tipografía legible, contraste y flujo lineal de tareas).",
        ],
        level=2,
    )

    write_section(
        document,
        "5.11 Diseño de componentes del backend",
        [
            "El backend FastAPI expone endpoints desacoplados por dominio: autenticación, "
            "parcelas, pronóstico climático, predicción y alertas. La persistencia se "
            "implementa con SQLAlchemy sobre PostgreSQL/PostGIS y se emplea caché para "
            "consultas de alta frecuencia.",
            "La lógica de riesgo se encapsula en servicios reutilizables para facilitar "
            "pruebas unitarias y evolución del modelo. Se privilegia trazabilidad de "
            "eventos mediante historial de alertas y bitácora de inferencias.",
        ],
        level=2,
    )

    write_section(
        document,
        "5.12 Estrategia de interoperabilidad con fuentes externas",
        [
            "La integración con NASA POWER, OpenWeatherMap y SENAMHI se diseña con "
            "adaptadores por proveedor para manejar diferencias de formato, latencia y "
            "disponibilidad. Cada adaptador normaliza unidades y fechas antes de "
            "persistir en el esquema interno.",
            "Se definen políticas de reintento y degradación elegante: ante falla de "
            "una fuente, el sistema utiliza respaldo alterno y marca calidad de dato "
            "para mantener transparencia en recomendaciones.",
        ],
        level=2,
    )

    add_table_caption(document, 11, "Matriz de calidad y pruebas por componente")
    add_table(
        document,
        headers=["Componente", "Prueba principal", "Herramienta", "Criterio de aceptación"],
        rows=[
            ["API autenticación", "Login y refresh token", "pytest", "100 % casos críticos"],
            ["Módulo parcelas", "CRUD + validación geométrica", "pytest + PostGIS", "Sin errores de integridad"],
            ["Motor alertas", "Reglas + umbrales", "pytest", "Recall >= 0.90 en eventos críticos"],
            ["Cliente Flutter", "Flujo de tareas clave", "flutter_test", ">= 85 % tareas completadas"],
            ["ONNX local", "Latencia inferencia", "benchmark interno", "<= 2 segundos"],
        ],
        column_widths_cm=[3.8, 5.0, 3.0, 4.2],
    )

    write_section(
        document,
        "5.13 Consideraciones de despliegue y operación",
        [
            "Para desarrollo se utiliza Docker Compose con servicios API y base de datos "
            "PostGIS; para ambientes de prueba se propone despliegue en VPS con "
            "backups programados y monitoreo básico de disponibilidad.",
            "La operación contempla rutinas de mantenimiento: revisión de logs, "
            "actualización de dependencias críticas y recalibración periódica de modelos "
            "según nueva evidencia climática y agronómica.",
            "Este esquema de operación prioriza sostenibilidad y continuidad del servicio "
            "en escenarios de recursos limitados.",
        ],
        level=2,
    )

    document.add_page_break()
