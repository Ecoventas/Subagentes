# Sub‑agente: Programación

def handle(task, args):
    if task == "ping":
        return "pong"
    if task == "crear_repo":
        name = args.get("name", "sin‑nombre")
        return f"✅ Repo creado: {name}"
    return f"⚠️ Tarea desconocida: {task}"
