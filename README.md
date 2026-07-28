# 🔔 Servicio de Notificaciones Multi-Canal

![Version](https://img.shields.io/badge/version-2.0.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-green)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-009688)
![Redis](https://img.shields.io/badge/Redis-7.0-red)
![RQ](https://img.shields.io/badge/RQ-1.15.1-orange)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

> Servicio centralizado de notificaciones con soporte para escritorio, email, Telegram y Slack, con autenticación, cifrado de datos sensibles, cola de trabajos, tareas programadas y despliegue Docker.

---

## 📋 Tabla de Contenidos

- [Descripción](#descripción)
- [Características](#características)
- [Requisitos previos](#requisitos-previos)
- [Instalación y ejecución](#instalación-y-ejecución)
  - [Con Docker](#con-docker-recomendado)
  - [Sin Docker](#sin-docker-entorno-local)
- [Configuración](#configuración)
- [Uso de la API](#uso-de-la-api)
- [Tareas programadas](#tareas-programadas)
- [Seguridad](#seguridad)
- [Pruebas](#pruebas)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Contribuciones](#contribuciones)
- [Licencia](#licencia)

---

## 📝 Descripción

Este proyecto proporciona una **API REST** para enviar notificaciones a múltiples canales (escritorio, email, Telegram, Slack) de forma asíncrona y segura. Está diseñado para ser utilizado por cualquier aplicación cliente (web, móvil, scripts) mediante peticiones HTTP con autenticación por API Key.

La lógica de envío se ejecuta en **workers** independientes, gestionados con **Redis** y **RQ**, lo que permite escalar horizontalmente. Además, incorpora un **planificador de tareas** para notificaciones periódicas definidas en un archivo JSON, y un sistema de **automatización** para mantenimiento (limpieza de logs).

---

## ✨ Características

- ✅ **Múltiples canales**: Desktop (notify-py), Email (SMTP), Telegram Bot, Slack Webhook.
- ✅ **Autenticación**: API Key en header (`X-API-Key`).
- ✅ **Cifrado**: Datos sensibles (como email del destinatario) se cifran con **AES-GCM** antes de encolarlos.
- ✅ **Cola de trabajos**: Usa Redis + RQ para procesamiento asíncrono y desacoplado.
- ✅ **Tareas programadas**: Define notificaciones recurrentes vía JSON (soporte cron).
- ✅ **Manejo de errores**: Captura y registro de fallos por canal; respuesta 202 inmediata al cliente.
- ✅ **Dockerizado**: Entorno completo con `docker-compose` (API, worker, Redis).
- ✅ **Pruebas**: Tests unitarios e integración con pytest.
- ✅ **Logging**: Registro estructurado en archivos y consola.
- ✅ **Automatización**: Limpieza automática de logs antiguos cada 24h.

---

## 📦 Requisitos previos

- Python 3.10+
- Docker y Docker Compose (opcional pero recomendado)
- Redis (si no se usa Docker, debe estar instalado)
- Credenciales para los canales que se vayan a usar (SMTP, Telegram Bot Token, Slack Webhook)

---

## 🚀 Instalación y ejecución

### Con Docker (recomendado)

1. Clona el repositorio:
   ```bash
   git clone https://github.com/MauroKpoxD/NotificationsService.git
   cd NotificationsService/servidor   # si el proyecto está dentro de /servidor
   ```

2. Copia y configura el archivo de entorno:
   ```bash
   cp .env.example .env
   # Edita .env con tus credenciales
   ```

3. Levanta los servicios:
   ```bash
   docker-compose up -d --build
   ```

4. Verifica que esté funcionando:
   ```bash
   curl http://localhost:8000/health
   ```

### Sin Docker (entorno local)

1. Crea un entorno virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   # o venv\Scripts\activate en Windows
   ```

2. Instala dependencias:
   ```bash
   pip install -r requirements.txt
   ```

3. Configura el archivo `.env` (copia `.env.example`).

4. Inicia Redis (asegúrate de que esté corriendo).

5. Ejecuta la API:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```

6. En otra terminal, inicia el worker:
   ```bash
   rq worker --url redis://localhost:6379/0
   ```

---

## ⚙️ Configuración

El archivo `.env` contiene todas las variables necesarias:

| Variable | Descripción | Obligatorio |
|----------|-------------|-------------|
| `API_KEY` | Clave para autenticar las peticiones | ✅ |
| `ENCRYPTION_KEY` | Clave de 32 bytes en hex para AES-GCM | ✅ |
| `REDIS_URL` | URL de conexión a Redis | ✅ |
| `SMTP_HOST` | Servidor SMTP para email | Si usas email |
| `SMTP_PORT` | Puerto SMTP | Si usas email |
| `SMTP_USER` | Usuario SMTP | Si usas email |
| `SMTP_PASS` | Contraseña SMTP | Si usas email |
| `TELEGRAM_BOT_TOKEN` | Token del bot de Telegram | Si usas Telegram |
| `TELEGRAM_CHAT_ID` | Chat ID donde enviar | Si usas Telegram |
| `SLACK_WEBHOOK_URL` | URL de webhook de Slack | Si usas Slack |
| `LOG_LEVEL` | Nivel de logging (DEBUG, INFO, WARNING, ERROR) | No (default INFO) |
| `ENABLE_DESKTOP` | Activar/desactivar canal desktop | No (default true) |
| `ENABLE_EMAIL` | Activar/desactivar canal email | No (default true) |
| `ENABLE_TELEGRAM` | Activar/desactivar canal telegram | No (default true) |
| `ENABLE_SLACK` | Activar/desactivar canal slack | No (default true) |

---

## 📡 Uso de la API

### Endpoints disponibles

| Método | Ruta | Descripción |
|--------|------|-------------|
| `GET`  | `/health` | Verifica el estado del servicio |
| `POST` | `/notify` | Envía una notificación (requiere API Key) |

### Ejemplo de petición `POST /notify`

**Headers**:
```
X-API-Key: tu_clave_secreta
Content-Type: application/json
```

**Body**:
```json
{
  "title": "Alerta de sistema",
  "message": "El servidor tiene uso de CPU alto",
  "channels": ["desktop", "email"],
  "recipient": "admin@empresa.com",
  "icon": "/app/img/alerta.png",
  "sound": "/app/audios/beep.wav"
}
```

**Respuesta** (código 202):
```json
{
  "status": "accepted",
  "task_id": "a1b2c3d4-..."
}
```

### Canales soportados

- `desktop`: Notificación en el escritorio del servidor (requiere `notify-py`).
- `email`: Envío por correo electrónico (requiere `recipient`).
- `telegram`: Mensaje vía bot de Telegram (configurado en `.env`).
- `slack`: Mensaje a un canal de Slack (configurado en `.env`).

> **Nota**: Puedes enviar a múltiples canales a la vez especificándolos en `channels`.

---

## ⏰ Tareas programadas

Puedes definir notificaciones recurrentes en el archivo `scheduled_tasks.json` (debe estar en la raíz). Ejemplo:

```json
{
  "tasks": [
    {
      "id": "recordatorio_diario",
      "trigger": {
        "type": "cron",
        "args": {"hour": 9, "minute": 0}
      },
      "request_data": {
        "title": "Recordatorio diario",
        "message": "Hora de revisar las tareas",
        "channels": ["desktop", "email"],
        "recipient": "usuario@example.com"
      }
    }
  ]
}
```

El servicio carga este archivo al inicio y programa las tareas usando `apscheduler`.

---

## 🔐 Seguridad

### Autenticación
- Se usa una **API Key** fija en el header `X-API-Key`. Es recomendable rotarla periódicamente y almacenarla de forma segura (por ejemplo, en un gestor de secretos).

### Cifrado de datos sensibles
- Los datos como `recipient` (email o número de teléfono) se **cifran** antes de ser encolados en Redis, usando **AES-GCM** con una clave de 32 bytes.
- La clave se define en `ENCRYPTION_KEY` (hexadecimal de 64 caracteres). Genera una con:
  ```bash
  python -c "import os; print(os.urandom(32).hex())"
  ```
- El descifrado ocurre dentro del worker justo antes de enviar la notificación.

### Recomendaciones adicionales
- Usar **HTTPS** en producción (mediante un proxy inverso como Nginx).
- Limitar los intentos de conexión y rate limiting (se puede añadir con `slowapi`).
- Mantener actualizadas las dependencias para evitar vulnerabilidades conocidas.
- Revisar los logs periódicamente (se almacenan en `logs/app.log`).

---

## 🧪 Pruebas

Ejecuta los tests con pytest:

```bash
pytest tests/
```

Cobertura actual:
- Test de rutas de la API (autenticación, validación, respuestas).
- Test de la función de despacho a canales (con mocks).

---

## 📂 Estructura del proyecto

```
servidor/
├── app/
│   ├── __init__.py
│   ├── main.py                 # Punto de entrada FastAPI (lifespan)
│   ├── config.py               # Configuración desde .env
│   ├── auth.py                 # Autenticación con API Key
│   ├── encryption.py           # Cifrado AES-GCM
│   ├── models.py               # Modelos Pydantic (con field_validator)
│   ├── exceptions.py           # Excepciones personalizadas y manejadores
│   ├── tasks.py                # Encolado y procesamiento de tareas (RQ)
│   ├── scheduler.py            # Tareas programadas (APScheduler)
│   ├── automation.py           # Tareas automáticas (limpieza de logs)
│   ├── utils.py                # Logging y utilidades
│   └── channels/
│       ├── __init__.py
│       ├── desktop.py          # Notificaciones de escritorio (notify-py)
│       ├── email.py            # Envío de correos (SMTP)
│       ├── telegram.py         # Mensajes por Telegram Bot
│       └── slack.py            # Mensajes por Slack Webhook
├── tests/
│   ├── conftest.py
│   ├── test_api.py
│   └── test_worker.py
├── img/                        # Iconos para notificaciones de escritorio
├── audios/                     # Sonidos para notificaciones
├── logs/                       # Archivos de log (creados automáticamente)
├── scheduled_tasks.json        # Definición de tareas programadas
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue o un pull request con tus mejoras.

---

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Ver el archivo [LICENSE](LICENSE) para más detalles.

---

**¡Regalame una estrella!** ⭐