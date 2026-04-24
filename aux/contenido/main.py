# Sub‑agente: Contenido

def handle(task, args):
    if task == "ping":
        return "pong"
    if task == "generar_video":
        tema = args.get("tema", "sin tema")
        return f"\U0001F3AC Video generado: {tema}"
    return f"\u26a0\ufe0f Tarea desconocida: {task}"
