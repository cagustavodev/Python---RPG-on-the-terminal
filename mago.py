from personagem import Personagem

class Mago(Personagem):
    def __init__(self, nome):
        super().__init__(
            nome,
            vida=70,
            ataque=22,
            defesa=3,
            cura=15
        )

    def habilidade(self):
        print("\nBOLA DE FOGO!")
        return self.get_ataque() * 2 + 5
