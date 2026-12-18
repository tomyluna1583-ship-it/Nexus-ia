from core.engine import NexusEngine

def main():
    db = NexusEngine()
    print("\n=== NEXUS AI 2.2 | RESEARCH TERMINAL ===")
    print("Comandos: help, add-note, search, questions, add-device, devices, add-module, modules, status, exit")
    while True:
        cmd = input("\nNEXUS> ").strip().lower()
        try:
            if cmd == "exit": break
            elif cmd == "help":
                print("add-note | search | questions | add-device | devices | add-module | modules | status | exit")
            elif cmd == "add-note":
                db.add_research(input("Tema: "), input("Notas: "), input("Fuente (opcional): "))
                print("Investigación guardada.")
            elif cmd == "search":
                rows = db.search_research(input("Buscar: "))
                for topic, notes, source, date in rows:
                    print(f"\n[{topic}] {date}\n{notes}\nFuente: {source}")
                if not rows: print("Sin resultados.")
            elif cmd == "questions":
                for i, question in enumerate(db.suggest_research_questions(), 1):
                    print(f"{i}. {question}")
            elif cmd == "add-device":
                db.add_device(input("Nombre/modelo: "), input("Tipo: "),
                              input("Funciones documentadas: "), input("Alcance autorizado: "))
                print("Dispositivo registrado.")
            elif cmd == "devices":
                for row in db.list_devices(): print(" | ".join(map(str, row)))
            elif cmd == "add-module":
                name=input("Nombre del módulo: "); platform=input("Plataforma: ")
                permissions=input("Permisos solicitados: ")
                approved=input("¿Autorizado por el propietario? (s/N): ").strip().lower() == "s"
                db.register_module(name, platform, permissions, approved)
                print("Ficha de módulo guardada; no se instaló ni ejecutó código.")
            elif cmd == "modules":
                for row in db.list_modules(): print(" | ".join(map(str, row)))
            elif cmd == "status": print(db.stats())
            else: print("Comando desconocido. Escribe help.")
        except Exception as e: print("Error:", e)

if __name__ == "__main__": main()
