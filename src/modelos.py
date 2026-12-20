class Celda:
    def __init__(self, valor: int, eliminada: bool = False):
        self.valor = valor
        self.eliminada = eliminada

    def es_comodin(self) -> bool:
        return self.valor == 0


class ReglaFase:
    def __init__(self, numero_fase: int, descripcion: str = ""):
        self.numero_fase = numero_fase
        self.descripcion = descripcion

    def es_pareja_valida(self, a: int, b: int) -> bool:
        return a == b or (a + b) == 10