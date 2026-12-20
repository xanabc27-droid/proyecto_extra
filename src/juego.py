from modelos import ReglaFase
from tablero import Tablero


class Juego:
    def __init__(self, max_errores: int = 3, comodines: int = 2):
        self.tablero = Tablero()
        self.regla_actual = ReglaFase(1, "Parejas iguales o que suman 10")
        self.racha = 0
        self.comodines = comodines
        self.errores = 0
        self.max_errores = max_errores

    def iniciar(self) -> None:
        self.tablero.inicializar()
        print(f"Fase {self.regla_actual.numero_fase}: {self.regla_actual.descripcion}")
        self.tablero.mostrar()

    def procesar_jugada(self, coord1: str, coord2: str, usar_comodin: bool = False) -> bool:
        return False

    def avanzar_fase(self) -> None:
        numero = self.regla_actual.numero_fase + 1
        self.regla_actual = ReglaFase(numero, f"Regla de fase {numero}")