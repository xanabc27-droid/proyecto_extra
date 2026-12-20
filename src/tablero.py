import random
from modelos import Celda


class Tablero:
    def __init__(self, filas: int = 4, columnas: int = 5):
        self.filas = filas
        self.columnas = columnas
        self.rejilla: list[list[Celda]] = []

    def inicializar(self) -> None:
        self.rejilla = [
            [Celda(random.randint(1, 9)) for _ in range(self.columnas)]
            for _ in range(self.filas)
        ]

    def estan_conectadas(self, f1: int, c1: int, f2: int, c2: int) -> bool:
        if f1 == f2 and c1 == c2:
            return False
        return abs(f1 - f2) + abs(c1 - c2) == 1

    def eliminar_pareja(self, f1: int, c1: int, f2: int, c2: int) -> None:
        self.rejilla[f1][c1].eliminada = True
        self.rejilla[f2][c2].eliminada = True

    def quedan_numeros(self) -> bool:
        return any(
            not celda.eliminada
            for fila in self.rejilla
            for celda in fila
        )

    def mostrar(self) -> None:
        for fila in self.rejilla:
            print(" ".join("." if c.eliminada else str(c.valor) for c in fila))