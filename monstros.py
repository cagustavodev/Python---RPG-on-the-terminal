from personagem import Personagem


class Monstro(Personagem):

    def __init__(self, nome, vida, ataque, defesa):
        super().__init__(
            nome,
            vida,
            ataque,
            defesa,
            0
        )


class Goblin(Monstro):

    def __init__(self):
        super().__init__(
            "Goblin",
            40,
            8,
            2
        )


class Aranha (Monstro):

    def __init__(self):
        super().__init__(
            "Aranha",
            60,
            12,
            4
        )


class Dragao(Monstro):

    def __init__(self):
        super().__init__(
            "Dragão",
            150,
            22,
            8
        )



#escolhidos = aranha, goblin, dragão


























#monstros = dragão, aranha, orc, goblin, troll, bruxo, fantasma, esqueleto, golem, 