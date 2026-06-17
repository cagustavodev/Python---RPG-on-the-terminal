from random import choice

class Combate:
    def __init__(self, jogadores, monstros):
        self.jogadores = jogadores
        self.monstros = monstros
    # ============================
    # STATUS
    # ============================

    def mostrar_status(self):
        print("\n")
        print("=" * 60)
        print("JOGADORES")
        print("=" * 60)

        for i, jogador in enumerate(self.jogadores):
            estado = "VIVO"
            if not jogador.esta_vivo():
                estado = "MORTO"

            print(
                f"{i+1} - {jogador.get_nome():12}"
                f" HP {jogador.get_vida():3}/{jogador.get_vida_max():3}"
                f"  Nv {jogador.get_nivel()}"
                f"  {estado}"
            )
        print("\nMONSTROS")
        print("=" * 60)

        for i, monstro in enumerate(self.monstros):
            estado = "VIVO"
            if not monstro.esta_vivo():
                estado = "MORTO"
            print(
                f"{i+1} - {monstro.get_nome():12}"
                f" HP {monstro.get_vida():3}"
                f"  {estado}"
            )
        print("=" * 60)

    # ============================
    # ESCOLHER MONSTRO
    # ============================

    def escolher_alvo(self):
        vivos = []
        for monstro in self.monstros:
            if monstro.esta_vivo():
                vivos.append(monstro)
        if len(vivos) == 0:
            return None

        while True:
            print("\nEscolha o alvo:")
            for i, monstro in enumerate(vivos):
                print(
                    f"{i+1} - {monstro.get_nome()} ({monstro.get_vida()} HP)"
                )

            try:
                opcao = int(input("> ")) - 1
                if 0 <= opcao < len(vivos):
                    return vivos[opcao]
            except:
                pass

            print("Escolha inválida.")

    # ============================
    # TURNO DOS JOGADORES
    # ============================
    def turno_jogadores(self):
        for jogador in self.jogadores:
            if not jogador.esta_vivo():
                continue

            self.mostrar_status()

            print(f"\nTurno de {jogador.get_nome()}")
            print("1 - Ataque")
            print("2 - Habilidade")
            print("3 - Curar")

            escolha = input("> ")
            if escolha == "3":
                jogador.curar()
                continue
            alvo = self.escolher_alvo()

            if alvo is None:
                return

            if escolha == "2":
                dano = jogador.habilidade()

            else:
                dano = jogador.atacar()

            if dano > 0:
                recebido = alvo.receber_dano(dano)
                print(
                    f"\n{jogador.get_nome()} causou {recebido} de dano em {alvo.get_nome()}!"
                )

                if not alvo.esta_vivo():
                    print(f"{alvo.get_nome()} foi derrotado!")

    # ============================
    # TURNO DOS MONSTROS
    # ============================
    def turno_monstros(self):
        jogadores_vivos = [
            j for j in self.jogadores if j.esta_vivo()
        ]
        if len(jogadores_vivos) == 0:
            return

        print("\nTurno dos monstros!")

        for monstro in self.monstros:
            if not monstro.esta_vivo():
                continue
            alvo = choice(jogadores_vivos)
            dano = monstro.atacar()
            recebido = alvo.receber_dano(dano)

            print(
                f"{monstro.get_nome()} atacou "
                f"{alvo.get_nome()} causando "
                f"{recebido} de dano!"
            )

            if not alvo.esta_vivo():
                print(f"{alvo.get_nome()} morreu!")
                jogadores_vivos = [
                    j for j in self.jogadores
                    if j.esta_vivo()
                ]
                if len(jogadores_vivos) == 0:
                    return

    # ============================
    # VERIFICAÇÕES
    # ============================

    def jogadores_venceram(self):
        for monstro in self.monstros:
            if monstro.esta_vivo():
                return False
        return True

    def monstros_venceram(self):
        for jogador in self.jogadores:
            if jogador.esta_vivo():
                return False
        return True

    # ============================
    # XP
    # ============================
    def distribuir_xp(self):
        print("\nTodos os sobreviventes ganharam 50 XP!")
        for jogador in self.jogadores:
            if jogador.esta_vivo():
                jogador.ganhar_xp(50)

    # ============================
    # COMBATE
    # ============================
    def iniciar(self):
        print("\nA batalha começou!")
        while True:
            self.turno_jogadores()
            if self.jogadores_venceram():
                print("\nTodos os monstros foram derrotados!")
                self.distribuir_xp()
                return True
            self.turno_monstros()

            if self.monstros_venceram():
                print("\nTodos os jogadores morreram!")
                return False