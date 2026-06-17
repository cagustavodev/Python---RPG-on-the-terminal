from personagem import Personagem

class Druida(Personagem):
    def __init__(self, nome):
        super().__init__(
            nome,
            vida=85,
            ataque=12,
            defesa=6,
            cura=25
        )

    def habilidade(self):
        print("\nGRANDE CURA!")
        self.curar()
        return 0