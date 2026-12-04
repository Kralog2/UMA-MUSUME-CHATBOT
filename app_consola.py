"""
Interfaz de consola del chatbot de Umamusume (requerimiento 3.6).
Para usar en modo normal python app_consola.py
Para mostrar intencion, confianza y origen en las respuestas python app_consola.py --debug

Comandos dentro del chat:
    /reiniciar  -> nueva conversación (borra el contexto)
    /debug      -> activa/desactiva la información de depuración
    /salir      -> termina el programa
"""
import argparse
import sys
import warnings

warnings.filterwarnings("ignore")

from src.chatbot import Chatbot

BIENVENIDA = """Asistente de Umamusume: Pretty Derby  (URA Finale y Unity Cup)"""


def main():
    parser = argparse.ArgumentParser(description="Chatbot de Umamusume en consola")
    parser.add_argument("--debug", action="store_true", help="muestra la intención detectada y la confianza")
    args = parser.parse_args()

    bot = Chatbot()
    debug = args.debug
    print(BIENVENIDA)
    while True:
        try:
            mensaje = input("Tú: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n¡Hasta luego, entrenador!")
            break
        comando = mensaje.lower()
        if comando in ("/salir", "salir", "/exit"):
            print("Bot: ¡Hasta luego, entrenador!")
            break
        if comando == "/debug":
            debug = not debug
            print(f"[debug {'activado' if debug else 'desactivado'}]")
            continue
        if comando == "/reiniciar":
            mensaje = "reiniciar"

        r = bot.responder(mensaje)
        print(f"Bot: {r.texto}")
        if debug:
            conf = f"{r.confianza:.2f}" if r.confianza is not None else "-"
            top = ", ".join(f"{i} {p:.2f}" for i, p in r.candidatas[:3])
            ctx = bot.gestor.ctx
            print(f"     [intención={r.intencion} | confianza={conf} | origen={r.origen}]")
            if top:
                print(f"     [top-3: {top}]")
            if r.correcciones:
                print("     [correcciones: " + ", ".join(f"{a} -> {b}" for a, b, _ in r.correcciones) + "]")
            print(f"     [contexto: personaje={ctx['personaje']} carta={ctx['carta']} "
                  f"escenario={ctx['escenario']} última={ctx['ultima_intencion']}]")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
