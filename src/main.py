class JuegoTargetMatch:
    def __init__(self, objetivo: int = 100):
        self.objetivo = objetivo
        self.puntuacion = 0

    def iniciar(self):
        print(f"Target Match iniciado. Objetivo: {self.objetivo}")


def main():
    juego = JuegoTargetMatch()
    juego.iniciar()


if __name__ == "__main__":
    main()