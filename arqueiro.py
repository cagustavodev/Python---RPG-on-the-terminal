from personagem import Personagem

class Arqueiro(Personagem):
    def __init__(self, nome):
        super().__init__(
            nome,
            vida=80,
            ataque=18,
            defesa=5,
            cura=8
        )

    def habilidade(self):
        print("\nDISPARO DUPLO!")
        return self.get_ataque() + self.get_ataque()