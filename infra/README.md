# Infraestructura

## Docker (API sola)

Desde la raíz del repositorio:

```bash
docker compose -f infra/docker-compose.yml up --build
```

API en `http://localhost:8000` · documentación interactiva: `http://localhost:8000/docs`.

PostgreSQL + PostGIS se puede añadir en una siguiente iteración (Cap. V / despliegue).
