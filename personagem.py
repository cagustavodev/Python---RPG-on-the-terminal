from random import randint

class Personagem:

    def __init__(self, nome, vida, ataque, defesa, cura):

        self.__nome = nome
        self.__vida_max = vida
        self.__vida = vida

        self.__ataque = ataque
        self.__defesa = defesa
        self.__cura = cura

        self.__nivel = 1
        self.__xp = 0

    # --------------------
    # GETTERS
    # --------------------

    def get_nome(self):
        return self.__nome

    def get_vida(self):
        return self.__vida

    def get_vida_max(self):
        return self.__vida_max

    def get_ataque(self):
        return self.__ataque

    def get_defesa(self):
        return self.__defesa

    def get_nivel(self):
        return self.__nivel

    def get_xp(self):
        return self.__xp

    # --------------------
    # COMBATE
    # --------------------

    def atacar(self):

        dano = self.__ataque

        # 10% crítico
        if randint(1, 100) <= 10:
            dano *= 2
            print("\n>>> CRÍTICO <<<")

        return dano

    def receber_dano(self, dano):

        dano_real = dano - self.__defesa

        if dano_real < 1:
            dano_real = 1

        self.__vida -= dano_real

        if self.__vida < 0:
            self.__vida = 0

        return dano_real

    def curar(self):

        self.__vida += self.__cura

        if self.__vida > self.__vida_max:
            self.__vida = self.__vida_max

        print(f"\n{self.__nome} recuperou {self.__cura} HP!")

    # --------------------
    # STATUS
    # --------------------

    def esta_vivo(self):
        return self.__vida > 0

    def ganhar_xp(self, xp):

        self.__xp += xp

        while self.__xp >= 100:

            self.__xp -= 100
            self.__nivel += 1

            self.__vida_max += 15
            self.__vida = self.__vida_max

            self.__ataque += 3
            self.__defesa += 2

            print("\n==========================")
            print(f"{self.__nome} SUBIU DE NÍVEL!")
            print(f"Agora é nível {self.__nivel}")
            print("==========================")