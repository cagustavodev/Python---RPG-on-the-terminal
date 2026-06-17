from personagem import Personagem

class Espadachim(Personagem):
    def __init__(self, nome):
        super().__init__(
            nome,
            vida=90,
            ataque=17,
            defesa=6,
            cura=10
        )

    def habilidade(self):
        print("\nGOLPE RÁPIDO!")
        return self.get_ataque() + 8