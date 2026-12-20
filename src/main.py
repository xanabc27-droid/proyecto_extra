import os
import sys

CARPETA_SRC = os.path.dirname(os.path.abspath(__file__))
if CARPETA_SRC not in sys.path:
    sys.path.insert(0, CARPETA_SRC)

from juego import Juego


def main() -> None:
    juego = Juego()
    juego.iniciar()

    while juego.tablero.quedan_numeros() and juego.errores < juego.max_errores:
        jugada = input("\nIntroduce coordenadas (ej. 0,0 0,1) o 'salir': ").strip()
        if jugada.lower() == "salir":
            print("Partida cerrada.")
            break

        partes = jugada.split()
        if len(partes) != 2:
            print("Formato no válido. Usa: fila,col fila,col")
            continue

        ok = juego.procesar_jugada(partes[0], partes[1])
        if not ok:
            juego.errores += 1
            print(f"Jugada no válida. Errores: {juego.errores}/{juego.max_errores}")

        juego.tablero.mostrar()


if __name__ == "__main__":
    main()