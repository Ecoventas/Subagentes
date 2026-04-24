# Programador

Subagente dedicado a **programación, bots, automatizaciones y despliegues** en la organización Ecoventas.  

Este repo será la base para que cualquier proyecto de **software** (Agente_Contenido, Ecoventas, Mis‑XV‑Camila, etc.) tenga:

* Plantilla de proyecto
* Configuración de CI/CD
* Herramientas comunes (p. ej., `black`, `pytest`, `ruff`)
* Documentación de despliegue
* Un script de orquestación (`orchestrator.py`) que delega tareas a los sub‑agentes especializados.

---

## Estructura inicial
```
Programador/
├─ .github/
│   └─ workflows/ci.yml          # CI básica
├─ aux/                           # Sub‑agentes (bot, scraper…)
│   └─ __init__.py
├─ scripts/                       # Herramientas reutilizables
│   └─ create_subagent.py          # Generador de nuevos sub‑agentes
├─ config.py                      # Configuración global
├─ orchestrator.py                # Punto de entrada de orquestación
└─ README.md
```

---

## Uso rápido
```bash
# Clonar el subagente
git clone https://github.com/Ecoventas/Programador.git
cd Programador

# Instalar dependencias (se crearán en un venv)
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Ejecutar orquestador (creará/administrará los sub‑agentes)
python orchestrator.py --help
```

---

## Próximos pasos (a definir contigo)
1. **Crear sub‑agentes** para cada proyecto (Agente_Contenido, Ecoventas, Mis‑XV‑Camila).  
2. **Definir pipelines** de CI (tests, lint, deploy).  
3. **Implementar webhook** para recibir órdenes desde Telegram.

---
