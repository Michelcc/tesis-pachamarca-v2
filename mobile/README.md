# Agro Pachamarca (React Native + Expo)

Cliente movil del sistema de prediccion de cultivos y alertas tempranas para Pachamarca (migrado desde Flutter).

## Stack

- Expo SDK 54 + React Native 0.81
- TypeScript
- React Navigation (stack + tabs modales)
- Axios (JWT en header)
- Expo Secure Store (token + URL API)
- Expo SQLite (parcelas, outbox, productos)
- react-native-maps (parcelas; en web solo listado)

## Requisitos

- Node.js LTS + npm
- Android Studio / Xcode para builds nativos

## Arranque

```powershell
npm install
npm run start
```

Android:

```powershell
npm run android
```

## API

- **Dominio por defecto (sin configurar servidor):** `https://agro-pachamarca-api.onrender.com`
- **Producción personalizada:** al construir la app define  
  `EXPO_PUBLIC_API_BASE_URL=https://tu-api-publica.com`  
  (sin barra final).
- **Desarrollo local:** Android emulador `http://10.0.2.2:8000`, iOS/sim `http://127.0.0.1:8000`. Celular físico: usa **Servidor personalizado** en el login o Wi‑Fi con la IP de tu PC.
- **Panel administrador web:** va en el backend (`/admin/panel`), no en la app móvil; revisa `backend/README.md`.
- Credenciales de prueba: `agricultor` / `demo2026`.

## Experiencia por plataforma

- **Celular (Android/iOS):** flujo usuario agrícola (tabs de inicio, parcelas, clima, cultivo, productos).
- **Web (Expo Web):** flujo administrativo. Si inicias con `admin`, muestra panel web con KPIs y gestión (usuarios, catálogo de productos, config clima).

## Modulos migrados (paridad con `lib/`)

| Modulo | Comportamiento |
|--------|----------------|
| Login | `POST /auth/login`, `POST /auth/register`, servidor por env `EXPO_PUBLIC_API_BASE_URL` o modo avanzado |
| Inicio | `GET /health`, cerrar sesion |
| Parcelas | SQLite + outbox FIFO, `POST /parcelas`, mapa + lista, modal nueva parcela |
| Clima | `GET /clima/pronostico`, `POST /alertas/evaluar`, `GET /alertas/recientes`, sugeridos por alerta |
| Cultivo | `POST /predicciones/cultivo`, sugeridos por cultivo a SQLite |
| Productos | CRUD local (lista, alta modal, disponible on/off) |

## No migrado 1:1 (requiere proyecto nativo extra)

- **FCM / Firebase**: en Flutter `firebase_messaging` + `POST /dispositivos/fcm-token`. En Expo hace falta configurar FCM (EAS + `expo-notifications` o dev client con `@react-native-firebase/messaging`).
- **ONNX on-device**: en Flutter `onnxruntime` + `assets/models/crop_model.onnx`. En RN existe `onnxruntime-react-native` pero implica binarios nativos y pipeline aparte.

## Estructura `src/`

- `api/` — `client`, `config` (URL persistida + hidratar axios)
- `auth/` — login, registro, token, `AuthContext`
- `data/database.ts` — SQLite (mismo esquema que Flutter)
- `features/parcelas/parcelasRepository.ts` — outbox
- `features/productos/` — repo + catalogo de sugeridos
- `navigation/` — stack + tabs
- `screens/` — pantallas por modulo

El codigo Flutter original sigue en `lib/` por referencia; puedes archivarlo cuando ya no lo necesites.
