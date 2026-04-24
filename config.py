"""Configuración global del subagente Programador."""

# Nombre y versión
AGENT_NAME = "Programador"
VERSION = "0.1.0"

# Proyectos bajo su responsabilidad
PROJECTS = [
    "Agente_Contenido",  # Bot de contenido viral
    "Ecoventas",         # Bot de ventas / e‑commerce
    "Mis-XV-Camila",     # Web para XV
]

# Rutas locales (ajusta según tu VPS)
LOCAL_REPOS_PATH = "/root/repos"

# Configuración de CI
CI_ENABLED = True
CI_LINTER = "ruff"  # "ruff", "flake8", "pylint"
CI_TEST_FRAMEWORK = "pytest"

# Configuración de despliegue
DEPLOY_METHOD = "git"  # "git", "docker", "supervisor"
DEPLOY_USER = "root"
DEPLOY_HOST = "tu_vps_ip"  # Cambiar

# Notificaciones
NOTIFY_ON_SUCCESS = True
NOTIFY_ON_FAILURE = True
NOTIFY_VIA = "telegram"  # "telegram", "slack", "email"

# Límites
MAX_RETRIES = 3
TASK_TIMEOUT = 600  # 10 minutos por tarea