#personagens
from guerreiro import Guerreiro
from arqueiro import Arqueiro
from mago import Mago
from druida import Druida
from espadachim import Espadachim

from monstros import Goblin, Aranha, Dragao

from combate import Combate


# ============================================
# ESCOLHER PERSONAGEM
# ============================================
def escolher_personagem(numero):
    print("\n")
    print("=" * 40)
    print(f"JOGADOR {numero}")
    print("=" * 40)

    nome = input("Nome do personagem: ")

    while len(nome) > 50:
        nome = input("Erro!!! Digite um nome válido: ")

    print("\nEscolha a classe")
    print("1 - Guerreiro")
    print("2 - Arqueiro")
    print("3 - Mago")
    print("4 - Druida")
    print("5 - Espadachim")

    while True:
        escolha = input("> ")
        if escolha == "1":
            return Guerreiro(nome)
        elif escolha == "2":
            return Arqueiro(nome)
        elif escolha == "3":
            return Mago(nome)
        elif escolha == "4":
            return Druida(nome)
        elif escolha == "5":
            return Espadachim(nome)
        print("Classe inválida.")


# ============================================
# MENU
# ============================================

print("=" * 50)
print("        RPG - ATIVIDADE AVALIATIVA")
print("=" * 50)

while True:
    try:
        quantidade = int(input("Quantidade de jogadores (1-3): "))
        if 1 <= quantidade <= 3:
            break
    except:
        pass
    print("Digite um número entre 1 e 3.")

# ============================================
# CRIA JOGADORES
# ============================================
jogadores = []
for i in range(quantidade):
    jogadores.append(
        escolher_personagem(i + 1)
    )

# ============================================
# FASE 1
# ============================================
print("\n")
print("=" * 50)
print("            FASE 1")
print("=" * 50)

if quantidade == 1:
    monstros = [
        Goblin()
    ]

elif quantidade == 2:
    monstros = [
        Goblin(),
        Aranha()
    ]

else:
    monstros = [
        Goblin(),
        Goblin(),
        Aranha()
    ]

combate = Combate(jogadores, monstros)
venceu = combate.iniciar()

# ============================================
# BOSS
# ============================================
if venceu:
    print("\n")
    print("=" * 50)
    print("      O DRAGÃO APARECEU!")
    print("=" * 50)
    boss = [
        Dragao()
    ]

    combate = Combate(jogadores, boss)
    venceu = combate.iniciar()

# ============================================
# FINAL
# ============================================
print("\n")

if venceu:
    print("=" * 50)
    print("        PARABÉNS!")
    print("Vocês derrotaram o Dragão!")
    print("=" * 50)

else:
    print("=" * 50)
    print("          GAME OVER")
    print("=" * 50)
























# adicionar input para colocar nomes de cada menbro
# vida 2400 - 500 (dano) * 0,95
# turnos dos jogadores e contagem de turnos
# proteção = redução de porcentagem 
# os personagens de mostros devem subir de nivel 
# escolher qual inimigo quer atacar 
# mensagem de personagem que morreu 
# imagem de abertura de trofeu 
# barbaro, assassino, ladrão, cavaleiro, espadachin, necromante, 
