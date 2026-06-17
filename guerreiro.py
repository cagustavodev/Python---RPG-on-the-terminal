from personagem import Personagem

class Guerreiro(Personagem):

    def __init__(self, nome):
        super().__init__(
            nome,
            vida=100,
            ataque=16,
            defesa=8,
            cura=10
        )

    def habilidade(self):
        print("\nATAQUE PESADO!")
        return self.get_ataque() * 2