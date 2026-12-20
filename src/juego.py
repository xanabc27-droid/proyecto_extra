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

    @staticmethod
    def _parsear_coord(coord: str) -> tuple[int, int] | None:
        partes = coord.split(",")
        if len(partes) != 2:
            return None
        try:
            return int(partes[0].strip()), int(partes[1].strip())
        except ValueError:
            return None

    def procesar_jugada(self, coord1: str, coord2: str, usar_comodin: bool = False) -> bool:
        p1 = self._parsear_coord(coord1)
        p2 = self._parsear_coord(coord2)
        if p1 is None or p2 is None:
            return False

        f1, c1 = p1
        f2, c2 = p2
        if not (
            0 <= f1 < self.tablero.filas
            and 0 <= c1 < self.tablero.columnas
            and 0 <= f2 < self.tablero.filas
            and 0 <= c2 < self.tablero.columnas
        ):
            return False

        celda1 = self.tablero.rejilla[f1][c1]
        celda2 = self.tablero.rejilla[f2][c2]
        if celda1.eliminada or celda2.eliminada:
            return False

        if not self.tablero.estan_conectadas(f1, c1, f2, c2):
            return False

        if usar_comodin:
            if self.comodines <= 0:
                return False
            self.comodines -= 1
            valida = True
        else:
            valida = self.regla_actual.es_pareja_valida(celda1.valor, celda2.valor)

        if not valida:
            self.racha = 0
            return False

        self.tablero.eliminar_pareja(f1, c1, f2, c2)
        self.racha += 1

        if not self.tablero.quedan_numeros():
            self.avanzar_fase()
            self.tablero.inicializar()

        return True

    def avanzar_fase(self) -> None:
        numero = self.regla_actual.numero_fase + 1
        self.regla_actual = ReglaFase(numero, f"Regla de fase {numero}")